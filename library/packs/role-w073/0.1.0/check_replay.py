"""W073 static fictional transfer evidence; no transit directions, owner runtime or grants."""
from copy import deepcopy
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).parent
NOTICE = ("route", "stop", "meeting_point", "step_free", "effective_from", "effective_until")


def pin(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def chronology(*values):
    try:
        dates = [datetime.fromisoformat(v) for v in values]
        return all(a <= b for a, b in zip(dates, dates[1:]))
    except (ValueError, TypeError):
        return False


def minutes(start, end):
    return int((datetime.fromisoformat(end) - datetime.fromisoformat(start)).total_seconds() // 60)


def matches(record, identity):
    return all(record.get(k) == v for k, v in identity.items())


def approved_bulletin(row, identity):
    return (matches(row, identity) and row.get("approved") is True
            and row.get("approved_by") == "transit-bulletin-owner-fixture"
            and row.get("step_free") is True and bool(row.get("stop")) and bool(row.get("meeting_point"))
            and bool(row.get("bulletin_id")) and chronology(row.get("effective_from"), row.get("reviewed_at"), row.get("effective_until")))


def covers(bulletin, held):
    return chronology(bulletin.get("effective_from"), held.get("start"), held.get("end"), bulletin.get("effective_until"))


def notice_projection(bulletin, review, identity, held, audience):
    """Pure minimization fixture; never an owner-reviewed publication."""
    if (not approved_bulletin(bulletin, identity) or not covers(bulletin, held)
            or not matches(review, identity) or review.get("bulletin_sha256") != pin(bulletin)
            or review.get("bulletin_revision") != bulletin.get("revision")
            or audience != "route-notice-reader" or review.get("audience") != audience
            or review.get("fictional") is not True or review.get("approved") is not True):
        return None
    return {key: bulletin[key] for key in NOTICE}


def replay_fixture(s, f, *, recovered=False):
    identity = {k: f[k] for k in ("scope", "request_id", "trip_id", "route", "shuttle")}
    ev = f["evidence"]
    steps = {step["id"]: step for step in s["steps"]}
    done, reasons = set(), {}
    status, elapsed, notice = f["initial"]["request_status"], None, None
    independent = deepcopy(f["initial"]["independent_reservations"])

    def check(sid, condition):
        e, step = ev[sid], steps[sid]
        if (condition and set(step["needs"]) <= done and matches(e, identity)
                and e["actor"] == step["role"] and e["fictional"] is True
                and e["version"] == "fixture-v1" and step["scope"] == identity["scope"] + "-transfer-private"):
            done.add(sid)
            return True
        reasons[sid] = "missing, stale, mismatched, withheld or blocked fictional evidence"
        return False

    q, review, held, confirmation, notify, ack = [ev[f"step-{i:02}"]["data"] for i in range(1, 7)]
    old = review["bulletin"]
    check("step-01", matches(q, identity) and q["requires_step_free"] is True and bool(q["rider_ref"])
          and chronology(q["requested_at"], q["requested_start"], q["requested_end"])
          and q["requested_start"] < q["requested_end"])
    # D02 is historical verification, not a claim that the old entry is valid at transfer time.
    check("step-02", review["verified_by"] == "transit-dispatcher" and old["revision"] == 1
          and approved_bulletin(old, identity) and chronology(q["requested_at"], old["reviewed_at"]))
    # D03 is independent of D02 after the request. No stop code is promised by the hold.
    if check("step-03", matches(held, identity) and held["status"] == "held_pending_stop"
             and held["attendant"] == "shuttle-attendant" and bool(held["reservation_id"])
             and held["start"] == q["requested_start"] and held["end"] == q["requested_end"]
             and chronology(q["requested_at"], held["held_at"], held["start"], held["end"])):
        status = "held_pending_stop"
    inter = f["interruption"]
    rec = inter["recovery_evidence"]
    replacement = rec["replacement"]
    # Expired record is retained as evidence, but must never become a current notice.
    expiry_ok = (inter["before"] == "step-04" and inter["owner"] == "transit-dispatcher"
                 and rec["expiry_at"] == old["effective_until"]
                 and chronology(old["reviewed_at"], old["effective_until"], held["start"])
                 and old["effective_until"] < held["start"])
    rejection_ok = rec["kind"] == "expired" and replacement["revision"] == 2
    if rec["kind"] == "denied_access":
        refused = rec["rejected_candidate"]
        rejection_ok = (matches(refused, identity) and refused["bulletin_id"] == old["bulletin_id"]
                        and refused["revision"] == 2 and refused["step_free"] is False
                        and refused["approved"] is False and rec["rejection_reason"] == "access_requirement_not_met"
                        and chronology(old["effective_until"], refused["reviewed_at"], replacement["reviewed_at"])
                        and replacement["revision"] == 3)
    recovery_ok = (recovered and expiry_ok and rejection_ok and matches(rec, identity)
                   and rec["verified_by"] == "transit-dispatcher" and rec["withdrawn_revision"] == old["revision"]
                   and rec["other_reservation_unchanged"] is True and replacement["bulletin_id"] == old["bulletin_id"]
                   and approved_bulletin(replacement, identity) and covers(replacement, held)
                   and chronology(old["effective_until"], replacement["reviewed_at"], held["start"])
                   and (replacement["stop"], replacement["meeting_point"]) != (old["stop"], old["meeting_point"]))
    exact = dict(identity, reservation_id=held["reservation_id"], bulletin_id=replacement["bulletin_id"],
                 bulletin_revision=replacement["revision"], bulletin_sha256=pin(replacement),
                 stop=replacement["stop"], meeting_point=replacement["meeting_point"],
                 start=held["start"], end=held["end"])
    bus, shuttle = confirmation["bus_confirmation"], confirmation["shuttle_confirmation"]
    if check("step-04", recovery_ok and confirmation["agreement"] == exact
             and all(matches(x, exact) and x.get("accepted") is True for x in (bus, shuttle))
             and bus["actor"] == "bus-driver" and shuttle["actor"] == "shuttle-attendant"
             and chronology(held["held_at"], bus["confirmed_at"])
             and chronology(replacement["reviewed_at"], bus["confirmed_at"], shuttle["confirmed_at"], held["start"])):
        # Shuttle D04 confirmation is the source metric endpoint, not actual transfer.
        elapsed = minutes(q["requested_at"], shuttle["confirmed_at"])
        status = "confirmed"
    rider = notify["rider_reply"]
    if check("step-05", matches(rider, exact) and rider["rider_ref"] == q["rider_ref"]
             and rider["confirmed"] is True
             and chronology(shuttle["confirmed_at"], rider["notified_at"], rider["confirmed_at"], held["start"])):
        status = "rider_confirmed"
        notice = notice_projection(replacement, notify["notice_review"], identity, held, "route-notice-reader")
    if check("step-06", matches(ack, exact) and ack["actor"] == "shuttle-attendant"
             and ack["acknowledged"] is True and ack["rider_ref"] == q["rider_ref"]
             and chronology(held["start"], ack["actual_meeting_at"], held["end"])
             and chronology(rider["confirmed_at"], ack["actual_meeting_at"], ack["acknowledged_at"])):
        status = "handoff_acknowledged"
    return {"completed": sorted(done), "blocked": sorted(set(steps) - done),
            "minutes_to_shuttle_confirmation": elapsed, "request_status": status,
            "notice_projection": notice, "independent_reservations": independent,
            "effective_bulletin_revision": replacement["revision"] if "step-04" in done else None,
            "reasons": reasons, "native_effect": False, "actual_permission_granted": False,
            "public_release_authorized": False}


def main():
    pack = json.loads((ROOT / "pack.json").read_text())
    replay = json.loads((ROOT / "replay.json").read_text())
    scenarios = {s["id"]: s for s in pack["models"][0]["scenarios"]}
    mapping = {m["local_step"]: m for m in replay["decision_mapping"]}
    assert [(r["native_decision"], r["pattern"], r["source_guard"]) for r in mapping.values()] == [
        ("D01", "M01", False), ("D02", "M38", True), ("D03", "M10", False),
        ("D04", "M29", True), ("D05", "M37", True), ("D06", "M26", True)]
    assert replay["source_exception"]["native_before"] == "D04" and replay["source_exception"]["pattern"] == "M38"
    assert set(scenarios) == {x["scenario"] for x in replay["scenarios"]}
    assert len({x["scope"] for x in replay["scenarios"]}) == len(scenarios)
    checks, results = 4, []
    for f in replay["scenarios"]:
        s = scenarios[f["scenario"]]
        for step in s["steps"]:
            m = mapping[step["id"]]
            assert step["pattern_ref"] == "pattern:" + m["pattern"] and step["needs"] == m["needs"]
            assert step["role"] == m["actor"].lower().replace(" ", "-")
            checks += 2
        before, after = replay_fixture(s, f), replay_fixture(s, f, recovered=True)
        exp_before, exp_after = f["expected_before_recovery"], f["expected_after_recovery"]
        assert before["completed"] == exp_before["retained"]
        assert all(before[k] == v for k, v in exp_before.items() if k != "retained")
        assert all(after[k] == v for k, v in exp_after.items())
        assert set(before["completed"]) <= set(after["completed"])
        assert before["independent_reservations"] == after["independent_reservations"] == f["initial"]["independent_reservations"]
        assert not after["native_effect"] and not after["actual_permission_granted"] and not after["public_release_authorized"]
        checks += 6

        def item(b, sid): return b["evidence"][sid]["data"]
        def rec(b): return b["interruption"]["recovery_evidence"]

        def negative(change, blocked, *, retain=(), metric=False, no_notice=True):
            nonlocal checks
            bad = deepcopy(f)
            change(bad)
            answer = replay_fixture(s, bad, recovered=True)
            assert blocked in answer["blocked"] and set(retain) <= set(answer["completed"])
            assert answer["request_status"] != "handoff_acknowledged" and not answer["native_effect"]
            assert answer["minutes_to_shuttle_confirmation"] == (after["minutes_to_shuttle_confirmation"] if metric else None)
            assert answer["independent_reservations"] == f["initial"]["independent_reservations"]
            if no_notice:
                assert answer["notice_projection"] is None
            checks += 1

        for k, v in (("requires_step_free", False), ("scope", "foreign-scope"), ("trip_id", "foreign-trip")):
            negative(lambda b: item(b, "step-01").update({k: v}), "step-01")
        for k, v in (("approved", False), ("step_free", False), ("scope", "foreign-scope"), ("revision", 0)):
            negative(lambda b: item(b, "step-02")["bulletin"].update({k: v}), "step-02", retain=["step-03"])
        for k, v in (("status", "cancelled"), ("trip_id", "foreign-trip"), ("request_id", "foreign-request"), ("attendant", "bus-driver")):
            negative(lambda b: item(b, "step-03").update({k: v}), "step-03", retain=["step-02"])
        if f["initial"]["independent_reservations"]:
            separate = f["initial"]["independent_reservations"][0]
            negative(lambda b: item(b, "step-03").update(request_id=separate["request_id"], reservation_id=separate["reservation_id"]), "step-03", retain=["step-02"])
        for k, v in (("scope", "foreign-scope"), ("verified_by", "bus-driver"),
                     ("withdrawn_revision", 0), ("other_reservation_unchanged", False)):
            negative(lambda b: rec(b).update({k: v}), "step-04", retain=["step-03"])
        for k, v in (("approved", False), ("step_free", False), ("scope", "foreign-scope"), ("revision", 1),
                     ("approved_by", "rider"), ("effective_until", f["evidence"]["step-03"]["data"]["start"]),
                     ("effective_from", f["evidence"]["step-03"]["data"]["end"])):
            negative(lambda b: rec(b)["replacement"].update({k: v}), "step-04", retain=["step-02", "step-03"])
        if rec(f)["kind"] == "denied_access":
            negative(lambda b: rec(b)["rejected_candidate"].update(approved=True), "step-04", retain=["step-03"])
            negative(lambda b: rec(b).update(replacement=rec(b)["rejected_candidate"]), "step-04", retain=["step-03"])
        for k, v in (("accepted", False), ("stop", "foreign-stop"), ("bulletin_revision", 1),
                     ("bulletin_sha256", "0"*64), ("request_id", "foreign-request"), ("start", "2030-01-01T00:00:00")):
            negative(lambda b: item(b, "step-04")["shuttle_confirmation"].update({k: v}), "step-04", retain=["step-03"])
        negative(lambda b: item(b, "step-04")["bus_confirmation"].update(accepted=False), "step-04", retain=["step-03"])
        for k, v in (("confirmed", False), ("stop", "foreign-stop"), ("shuttle", "foreign-shuttle"),
                     ("rider_ref", "foreign-rider"), ("notified_at", "2030-01-01T00:00:00")):
            negative(lambda b: item(b, "step-05")["rider_reply"].update({k: v}), "step-05", retain=["step-04"], metric=True)
        for k, v in (("acknowledged", False), ("request_id", "foreign-request"), ("stop", "foreign-stop"),
                     ("actual_meeting_at", "2030-01-01T00:00:00"), ("bulletin_sha256", "0"*64)):
            negative(lambda b: item(b, "step-06").update({k: v}), "step-06", retain=["step-05"], metric=True, no_notice=False)
        for k, v in (("approved", False), ("scope", "foreign-scope"), ("bulletin_sha256", "0"*64), ("audience", "unknown")):
            bad = deepcopy(f)
            item(bad, "step-05")["notice_review"][k] = v
            answer = replay_fixture(s, bad, recovered=True)
            assert not answer["blocked"] and answer["notice_projection"] is None
            checks += 1
        identity = {k: f[k] for k in ("scope", "request_id", "trip_id", "route", "shuttle")}
        bulletin = rec(f)["replacement"]
        receipt = item(f, "step-05")["notice_review"]
        held = item(f, "step-03")
        assert notice_projection(bulletin, receipt, dict(identity, scope="other"), held, "route-notice-reader") is None
        assert notice_projection(bulletin, receipt, identity, held, "unknown-reader") is None
        assert notice_projection(item(f, "step-02")["bulletin"], receipt, identity, held, "route-notice-reader") is None
        assert set(after["notice_projection"]) == set(replay["projection"]["allowlist"])
        assert not set(replay["projection"]["private_fields"]) & set(after["notice_projection"])
        checks += 5
        results.append({"scenario": f["scenario"], "scope": f["scope"], "before_recovery": before, "after_recovery": after})
    a, b = replay["scenarios"][:2]
    wrong = deepcopy(a)
    wrong["evidence"]["step-02"] = deepcopy(b["evidence"]["step-02"])
    answer = replay_fixture(scenarios[a["scenario"]], wrong, recovered=True)
    assert "step-02" in answer["blocked"] and "step-03" in answer["completed"]
    checks += 1
    print(json.dumps({"assignment": "R073", "fixture_checks": checks, "scenarios": len(results),
                      "status": "pass", "native_effect": False, "results": results}, indent=2))


if __name__ == "__main__":
    main()
