"""W071 static fictional evidence review only; no dispatch, route or owner runtime."""
from copy import deepcopy
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).parent
DRIVER_FIELDS = ("load", "dock", "appointment", "revision")


def digest(record):
    return sha256(json.dumps(record, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def chronology(*values):
    try:
        dates = [datetime.fromisoformat(v) for v in values]
        return all(a <= b for a, b in zip(dates, dates[1:]))
    except (ValueError, TypeError):
        return False


def minutes(start, finish):
    return int((datetime.fromisoformat(finish) - datetime.fromisoformat(start)).total_seconds() // 60)


def driver_projection(sheet, expected_sheet, authorization, *, scope, load, trip, audience):
    """Fictional minimized trip-specific projection; never an actual grant."""
    if (sheet != expected_sheet or sheet.get("revision") != 2
            or (sheet.get("scope"), sheet.get("load"), sheet.get("id")) != (scope, load, trip)
            or (authorization.get("scope"), authorization.get("load"), authorization.get("trip")) != (scope, load, trip)
            or authorization.get("sheet_sha256") != digest(sheet)
            or authorization.get("revision") != 2 or audience != "truck-driver"
            or authorization.get("audience") != audience
            or authorization.get("approved") is not True or authorization.get("fictional") is not True):
        return None
    return {k: sheet[k] for k in DRIVER_FIELDS}


def receipt_projection(receipt, auth, *, scope, load, trip, audience):
    if ((receipt.get("scope"), receipt.get("load"), receipt.get("trip")) != (scope, load, trip)
            or (auth.get("scope"), auth.get("load"), auth.get("trip")) != (scope, load, trip)
            or auth.get("receipt_id") != receipt.get("id") or auth.get("receipt_sha256") != digest(receipt)
            or audience not in {"receiving-clerk", "transport-dispatcher"}
            or audience not in auth.get("audiences", [])
            or auth.get("approved") is not True or auth.get("fictional") is not True):
        return None
    return {"load": load, "receipt_id": receipt["id"], "status": "completed"}


def replay_fixture(scenario, f, *, recovered=False):
    scope, load, trip = f["scope"], f["load"], f["trip"]
    steps = {s["id"]: s for s in scenario["steps"]}
    evidence = f["evidence"]
    initial = f["initial"]
    old_sheet = initial["sheet"]
    old = [b for b in initial["bookings"] if b["load"] == load][0]
    other = [b for b in initial["bookings"] if b["load"] != load]
    current_bookings = initial["bookings"]
    done = set()
    reasons = {}
    receiving_latency = confirmation_latency = None
    mobile_projection = status_projection = None

    def eligible(sid):
        step, e = steps[sid], evidence[sid]
        return (set(step["needs"]) <= done and step["scope"] == scope + "-trip-private"
                and e.get("scope") == scope and e.get("load") == load
                and e.get("actor") == step["role"] and e.get("fictional") is True
                and e.get("version") == "fixture-v1")

    def check(sid, condition):
        if eligible(sid) and condition:
            done.add(sid)
        else:
            reasons[sid] = "missing, stale, mismatched or blocked fictional evidence"

    q, receiving, match, amend, read, close = [
        evidence[f"step-{i:02}"]["data"] for i in range(1, 7)]
    message = q["message"]
    # The initial message is a claim, not authoritative confirmation.
    check("step-01", q["at_scheduled_stop"] is True and q["stationary_fixture"] is True
          and q["requested_from"] == "transport-dispatcher" and q["load"] == load
          and q["manifest"] == old_sheet and old_sheet["scope"] == scope
          and old_sheet["load"] == load and old_sheet["id"] == trip
          and old_sheet["booking"] == old["id"] and old_sheet["dock"] == old["dock"]
          and old_sheet["appointment"] == old["appointment"] and old_sheet["revision"] == 1
          and (message["scope"], message["load"]) == (scope, load)
          and message["status"] == "unconfirmed" and message["dock"] != old_sheet["dock"]
          and chronology(q["query_at"], old_sheet["appointment"]))
    replacement = receiving["register"]
    disposition = ("confirmed_same_time" if message["appointment"] == replacement["appointment"]
                   else "corrected_time")
    check("step-02", receiving["reviewed"] is True and receiving["reviewed_by"] == "receiving-clerk"
          and (replacement["scope"], replacement["load"]) == (scope, load)
          and replacement["status"] == "confirmed" and replacement["dock"] == message["dock"]
          and replacement["id"] != old["id"] and receiving["message_disposition"] == disposition
          and chronology(q["query_at"], receiving["confirmed_at"], replacement["appointment"]))
    if "step-02" in done:
        receiving_latency = minutes(q["query_at"], receiving["confirmed_at"])
    # D03 is independent of D02 once the query is recorded.
    check("step-03", match["matched_load"] == load and match["booking"] == old
          and (old["scope"], old["load"]) == (scope, load) and old["status"] == "active"
          and len([b for b in initial["bookings"] if b["load"] == load]) == 1
          and chronology(q["query_at"], match["matched_at"]))
    expected_sheet = {"id": trip, "scope": scope, "load": load, "revision": 2,
                      "booking": replacement["id"], "dock": replacement["dock"],
                      "appointment": replacement["appointment"]}
    sheet = amend["sheet"]
    expected_amended = [dict(old, status="withdrawn"), dict(replacement, status="active")] + other
    check("step-04", amend["approved_fixture"] is True and sheet == expected_sheet
          and amend["sheet_sha256"] == digest(sheet) and amend["bookings"] == expected_amended
          and chronology(receiving["confirmed_at"], amend["confirmed_at"], replacement["appointment"])
          and chronology(match["matched_at"], amend["confirmed_at"]))
    if "step-04" in done:
        confirmation_latency = minutes(q["query_at"], amend["confirmed_at"])
        current_bookings = amend["bookings"]

    # A stale display is never accepted just because the dock label happens to match.
    interruption = f["interruption"]
    rec = interruption["recovery_evidence"]
    auth = rec["projection_authorization"]
    stale_denied = driver_projection(interruption["cached_sheet"], expected_sheet, auth,
                                     scope=scope, load=load, trip=trip, audience="truck-driver") is None
    refreshed = driver_projection(rec["sheet"], expected_sheet, auth,
                                  scope=scope, load=load, trip=trip, audience="truck-driver")
    recovery_ok = (recovered and interruption["before"] == "step-05"
                   and interruption["owner"] == "truck-driver" and stale_denied
                   and interruption["cached_sheet"].get("revision") != expected_sheet["revision"]
                   and (rec["scope"], rec["load"], rec["trip"]) == (scope, load, trip)
                   and rec["at_scheduled_stop"] is True and rec["fictional"] is True
                   and rec["verified_by"] == "transport-dispatcher"
                   and rec["verified_booking"] == replacement
                   and rec["sheet"] == sheet and rec["sheet_sha256"] == digest(sheet)
                   and rec["retained_notes"] == initial["prior_notes"]
                   and chronology(amend["confirmed_at"], rec["refreshed_at"], read["ack"]["at"], replacement["appointment"])
                   and refreshed is not None)
    readback = {"scope": scope, "load": load, "trip": trip, "dock": sheet["dock"],
                "appointment": sheet["appointment"], "sheet_sha256": digest(sheet), "sheet_revision": 2}
    check("step-05", recovery_ok and read["readback"] == readback
          and all(read["ack"].get(k) == v for k, v in readback.items())
          and read["ack"]["accepted"] is True and read["ack"]["fictional"] is True
          and read["ack"]["actor"] == "transport-dispatcher")
    if "step-05" in done:
        mobile_projection = refreshed
    receipt = close["receipt"]
    expected_receipt = {"scope": scope, "load": load, "trip": trip, "booking": replacement["id"],
                        "dock": replacement["dock"], "appointment": replacement["appointment"],
                        "sheet_revision": 2, "sheet_sha256": digest(sheet),
                        "signer": "receiving-clerk", "fictional_signature": True}
    check("step-06", all(receipt.get(k) == v for k, v in expected_receipt.items())
          and bool(receipt["id"]) and chronology(read["ack"]["at"], receipt["dated_at"], close["closed_at"])
          and chronology(replacement["appointment"], receipt["dated_at"])
          and close["bookings"] == [dict(old, status="withdrawn"), dict(replacement, status="completed")] + other)
    if "step-06" in done:
        current_bookings = close["bookings"]
        status_projection = receipt_projection(receipt, close["projection_receipt"], scope=scope,
                                               load=load, trip=trip, audience="transport-dispatcher")
    # Only final target booking state is exposed in this fictional test result.
    target = [b for b in current_bookings if b["load"] == load and b["status"] != "withdrawn"]
    return {"completed": sorted(done), "blocked": sorted(set(steps) - done),
            "query_to_confirmed_minutes": confirmation_latency,
            "receiving_confirmation_minutes": receiving_latency,
            "target_booking_status": target[0]["status"] if len(target) == 1 else None,
            "target_booking_id": target[0]["id"] if len(target) == 1 else None,
            "independent_bookings_unchanged": [b for b in current_bookings if b["load"] != load] == other,
            "driver_projection": mobile_projection, "receipt_projection": status_projection,
            "prior_notes_retained": deepcopy(initial["prior_notes"]) == (rec["retained_notes"] if "step-05" in done else initial["prior_notes"]),
            "reasons": reasons, "native_effect": False, "actual_permission_granted": False,
            "public_release_authorized": False}


def main():
    pack = json.loads((ROOT / "pack.json").read_text())
    replay = json.loads((ROOT / "replay.json").read_text())
    scenarios = {s["id"]: s for s in pack["models"][0]["scenarios"]}
    mapping = {m["local_step"]: m for m in replay["decision_mapping"]}
    assert [(m["native_decision"], m["pattern"], m["source_guard"]) for m in mapping.values()] == [
        ("D01", "M40", True), ("D02", "M38", True), ("D03", "M23", False),
        ("D04", "M43", True), ("D05", "M37", False), ("D06", "M53", True)]
    assert replay["source_exception"]["native_before"] == "D05" and replay["source_exception"]["pattern"] == "M45"
    assert set(scenarios) == {f["scenario"] for f in replay["scenarios"]}
    assert len({f["scope"] for f in replay["scenarios"]}) == len(scenarios)
    checks = 4
    results = []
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
        assert before["target_booking_id"] == after["target_booking_id"] == f["evidence"]["step-02"]["data"]["register"]["id"]
        assert before["independent_bookings_unchanged"] and after["independent_bookings_unchanged"]
        assert before["prior_notes_retained"] and after["prior_notes_retained"]
        assert not after["native_effect"] and not after["actual_permission_granted"] and not after["public_release_authorized"]
        checks += 8

        def negative(change, blocked, retain=(), *, metric_retained=False):
            nonlocal checks
            bad = deepcopy(f)
            change(bad)
            result = replay_fixture(s, bad, recovered=True)
            assert blocked in result["blocked"] and set(retain) <= set(result["completed"])
            assert result["receipt_projection"] is None and result["target_booking_status"] != "completed"
            assert result["independent_bookings_unchanged"] and not result["native_effect"]
            if metric_retained:
                assert result["query_to_confirmed_minutes"] == before["query_to_confirmed_minutes"]
            else:
                assert result["query_to_confirmed_minutes"] is None
            checks += 1

        def item(b, sid): return b["evidence"][sid]["data"]
        def recover(b): return b["interruption"]["recovery_evidence"]

        for k, v in (("at_scheduled_stop", False), ("stationary_fixture", False), ("load", "foreign-load")):
            negative(lambda b: item(b, "step-01").update({k: v}), "step-01")
        for k, v in (("scope", "alien-scope"), ("load", "foreign-load"), ("version", "withdrawn"), ("fictional", False)):
            negative(lambda b: b["evidence"]["step-02"].update({k: v}), "step-02", ["step-03"])
        negative(lambda b: item(b, "step-02").update(reviewed=False), "step-02", ["step-03"])
        negative(lambda b: item(b, "step-02")["register"].update(load="foreign-load"), "step-02", ["step-03"])
        negative(lambda b: item(b, "step-02").update(message_disposition="unverified"), "step-02", ["step-03"])
        negative(lambda b: item(b, "step-03").update(matched_load="foreign-load"), "step-03", ["step-02"])
        negative(lambda b: item(b, "step-04").update(confirmed_at="2030-01-01T00:00:00"), "step-04", ["step-02", "step-03"])
        negative(lambda b: item(b, "step-04")["bookings"][0].update(status="active"), "step-04", ["step-03"])
        negative(lambda b: item(b, "step-04").update(sheet_sha256="0"*64), "step-04", ["step-03"])
        negative(lambda b: item(b, "step-04")["sheet"].update(load="foreign-load"), "step-04", ["step-03"])
        if len(f["initial"]["bookings"]) > 1:
            negative(lambda b: item(b, "step-04")["bookings"][-1].update(status="withdrawn"), "step-04", ["step-03"])
            negative(lambda b: item(b, "step-06")["bookings"].pop(), "step-06", ["step-05"], metric_retained=True)
        for k, v in (("scope", "alien-scope"), ("load", "foreign-load"), ("at_scheduled_stop", False),
                     ("sheet_sha256", "0"*64), ("retained_notes", []), ("verified_by", "truck-driver"),
                     ("refreshed_at", "2030-01-01T00:00:00")):
            negative(lambda b: recover(b).update({k: v}), "step-05", ["step-01", "step-02", "step-03", "step-04"], metric_retained=True)
        negative(lambda b: recover(b).update(sheet=b["interruption"]["cached_sheet"]), "step-05", ["step-04"], metric_retained=True)
        for k, v in (("approved", False), ("scope", "alien-scope"), ("revision", 1), ("audience", "receiving-clerk")):
            negative(lambda b: recover(b)["projection_authorization"].update({k: v}), "step-05", ["step-04"], metric_retained=True)
        negative(lambda b: item(b, "step-05")["readback"].update(appointment="2030-01-01T00:00:00"), "step-05", ["step-04"], metric_retained=True)
        negative(lambda b: item(b, "step-05")["ack"].update(accepted=False), "step-05", ["step-04"], metric_retained=True)
        for k, v in (("load", "foreign-load"), ("dock", "foreign-dock"), ("scope", "alien-scope"),
                     ("sheet_revision", 1), ("fictional_signature", False), ("dated_at", "2030-01-01T00:00:00")):
            negative(lambda b: item(b, "step-06")["receipt"].update({k: v}), "step-06", ["step-05"], metric_retained=True)
        negative(lambda b: item(b, "step-06")["bookings"][1].update(status="active"), "step-06", ["step-05"], metric_retained=True)
        # Receipt sharing denial is independent of a valid local completed booking.
        for field, value in (("scope", "alien-scope"), ("approved", False), ("receipt_sha256", "0"*64), ("audiences", [])):
            bad = deepcopy(f)
            item(bad, "step-06")["projection_receipt"][field] = value
            result = replay_fixture(s, bad, recovered=True)
            assert not result["blocked"] and result["target_booking_status"] == "completed" and result["receipt_projection"] is None
            checks += 1
        sheet = item(f, "step-04")["sheet"]
        rec = recover(f)
        receipt = item(f, "step-06")["receipt"]
        receipt_auth = item(f, "step-06")["projection_receipt"]
        assert driver_projection(sheet, sheet, rec["projection_authorization"], scope=f["scope"], load=f["load"], trip=f["trip"], audience="visitor") is None
        assert driver_projection(sheet, sheet, rec["projection_authorization"], scope="foreign", load=f["load"], trip=f["trip"], audience="truck-driver") is None
        assert receipt_projection(receipt, receipt_auth, scope=f["scope"], load=f["load"], trip=f["trip"], audience="receiving-clerk") == after["receipt_projection"]
        assert receipt_projection(receipt, receipt_auth, scope=f["scope"], load=f["load"], trip=f["trip"], audience="visitor") is None
        assert receipt_projection(receipt, receipt_auth, scope="foreign", load=f["load"], trip=f["trip"], audience="transport-dispatcher") is None
        assert set(after["driver_projection"]) == set(replay["projection"]["driver_allowlist"])
        assert set(after["receipt_projection"]) == set(replay["projection"]["receipt_allowlist"])
        assert not set(replay["projection"]["private_fields"]) & (set(after["driver_projection"]) | set(after["receipt_projection"]))
        checks += 8
        results.append({"scenario": f["scenario"], "scope": f["scope"], "before_recovery": before, "after_recovery": after})
    a, b = replay["scenarios"][:2]
    foreign = deepcopy(a)
    foreign["evidence"]["step-02"] = deepcopy(b["evidence"]["step-02"])
    assert "step-02" in replay_fixture(scenarios[a["scenario"]], foreign, recovered=True)["blocked"]
    checks += 1
    print(json.dumps({"assignment": "R071", "fixture_checks": checks, "scenarios": len(results),
                      "status": "pass", "native_effect": False, "results": results}, indent=2))


if __name__ == "__main__":
    main()
