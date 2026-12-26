"""W072 static evidence verification, not a carrier/warehouse or permission engine."""
from copy import deepcopy
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).parent


def digest(value):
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


def tracking_projection(receipt, review, identity, audience):
    """Candidate minimized projection; does not grant rights or publish."""
    if (not matches(receipt, identity) or not matches(review, identity)
            or review.get("receipt_sha256") != digest(receipt)
            or review.get("public_alias") != identity["tracking_id"]
            or review.get("audience") != "tracking-reader" or audience != "tracking-reader"
            or review.get("fictional") is not True or review.get("approved") is not True):
        return None
    return {"tracking_id": identity["tracking_id"], "status": "delivered"}


def replay_fixture(scenario, fixture, *, recovered=False):
    identity = {k: fixture[k] for k in ("scope", "parcel_id", "tracking_id")}
    initial, ev = fixture["initial"], fixture["evidence"]
    steps = {s["id"]: s for s in scenario["steps"]}
    completed, reasons = set(), {}
    history = []
    holder = initial["holder"]
    independent = deepcopy(initial["independent_parcels"])
    elapsed = None
    signature_outstanding = initial["signature_outstanding"]
    visit = None
    projection = None

    def eligible(sid):
        e, step = ev[sid], steps[sid]
        return (set(step["needs"]) <= completed and matches(e, identity)
                and e["actor"] == step["role"] and e["version"] == "fixture-v1"
                and e["fictional"] is True and step["scope"] == identity["scope"] + "-parcel-private")

    def check(sid, condition):
        if eligible(sid) and condition:
            completed.add(sid)
            return True
        reasons[sid] = "missing, mismatched, stale or blocked fictional evidence"
        return False

    def event(kind, at, ref, current_holder):
        history.append({"event": kind, "at": at, "reference": ref, "holder": current_holder,
                        **identity})

    def custody(record, from_holder, to_holder, previous_at):
        return (matches(record, identity) and bool(record.get("receipt_id"))
                and record.get("from_holder") == from_holder and record.get("to_holder") == to_holder
                and holder == from_holder and record.get("issuer") == "depot-custodian"
                and record.get("fictional_receipt") is True and chronology(previous_at, record.get("at")))

    def accepted_window(book, minimum_at):
        return (matches(book, identity) and book.get("accepted") is True
                and book.get("accepted_by") == "shop-receiver" and bool(book.get("recipient"))
                and bool(book.get("window_id"))
                and chronology(minimum_at, book.get("accepted_at"), book.get("start"), book.get("end"))
                and book["start"] < book["end"])

    attempt, hold, offer, book, release, close = [ev[f"step-{i:02}"]["data"] for i in range(1, 7)]
    if check("step-01", matches(initial, identity) and matches(attempt, identity)
             and initial["signature_required"] is True and signature_outstanding is True
             and holder == "courier" and attempt["holder"] == "courier"
             and attempt["outcome"] == "failed" and attempt["reason"] in {"closed_counter", "unavailable_desk"}
             and attempt["signature_required"] is True and attempt["signature_outstanding"] is True
             and chronology(attempt["listed_window"]["start"], attempt["at"], attempt["listed_window"]["end"])):
        event("failed_attempt", attempt["at"], "visit-1", holder)
    if check("step-02", custody(hold, "courier", "depot", attempt["at"])):
        holder = "depot"
        event("depot_hold", hold["at"], hold["receipt_id"], holder)
    if check("step-03", holder == "depot" and matches(offer, identity)
             and offer["authorized"] is True and offer["confirmed_by"] == "shop-receiver"
             and bool(offer["recipient"]) and offer["visit"] == 2 and bool(offer["window_id"])
             and chronology(hold["at"], offer["confirmed_at"], offer["start"], offer["end"])
             and offer["start"] < offer["end"]):
        event("staffed_window_confirmed", offer["confirmed_at"], offer["window_id"], holder)
    if check("step-04", holder == "depot" and accepted_window(book, offer["confirmed_at"])
             and book["visit"] == 2 and all(book[k] == offer[k] for k in ("recipient", "window_id", "start", "end"))):
        elapsed = minutes(attempt["at"], book["accepted_at"])
        event("second_window_accepted", book["accepted_at"], book["window_id"], holder)
    if check("step-05", custody(release, "depot", "courier", book["accepted_at"])
             and release["receipt_id"] != hold["receipt_id"]
             and release["hold_receipt_id"] == hold["receipt_id"] and release["window_id"] == book["window_id"]
             and chronology(release["at"], book["end"])):
        holder = "courier"
        event("depot_release", release["at"], release["receipt_id"], holder)

    # The source interruption holds D06. D01–D05 and the second-window metric remain historical evidence.
    interrupt = fixture["interruption"]
    absence, rec = interrupt["absence"], interrupt["recovery_evidence"]
    absence_ok = ("step-05" in completed and interrupt["before"] == "step-06"
                  and interrupt["owner"] == "delivery-courier" and matches(absence, identity)
                  and absence["window_id"] == book["window_id"] and absence["usual_recipient"] == book["recipient"]
                  and absence["reason"] == "usual_receiver_absent" and absence["parcel_still_with"] == "courier"
                  and absence["signature_outstanding"] is True
                  and chronology(release["at"], book["start"], absence["at"], book["end"]))
    if absence_ok:
        event("recipient_absent", absence["at"], book["window_id"], holder)
    active_book, active_release = book, release
    verification_ok = False
    base_recovery_ok = (recovered and absence_ok and matches(rec, identity)
                        and rec["coordinator"] == "delivery-coordinator" and rec["usual_absent"] is True)
    if base_recovery_ok and rec["kind"] == "verified_substitute":
        verification_ok = (rec["shop_confirmed"] is True and rec["verified"] is True
                           and bool(rec["verified_recipient"]) and rec["verified_recipient"] != book["recipient"]
                           and rec["verified_for_window"] == book["window_id"] and rec["visit"] == 2
                           and chronology(absence["at"], rec["verified_at"], book["end"]))
    elif base_recovery_ok and rec["kind"] == "rehold":
        denied = rec["denied_substitute"]
        new_hold, new_book, new_release = rec["new_hold"], rec["new_appointment"], rec["new_release"]
        denial_ok = (matches(denied, identity) and denied["authorized"] is False
                     and denied["confirmed_by"] == "shop-receiver" and bool(denied["recipient"])
                     and denied["window_id"] == book["window_id"]
                     and chronology(absence["at"], denied["verified_at"], book["end"]))
        if denial_ok:
            event("substitute_denied", denied["verified_at"], book["window_id"], holder)
            if custody(new_hold, "courier", "depot", denied["verified_at"]) and new_hold["receipt_id"] not in {hold["receipt_id"], release["receipt_id"]}:
                holder = "depot"
                event("new_depot_hold", new_hold["at"], new_hold["receipt_id"], holder)
                if (accepted_window(new_book, new_hold["at"]) and new_book["visit"] == 3
                        and new_book["window_id"] != book["window_id"]
                        and new_book["recipient"] != denied["recipient"] and chronology(book["end"], new_book["start"])):
                    active_book = new_book
                    event("third_window_accepted", new_book["accepted_at"], new_book["window_id"], holder)
                    if (custody(new_release, "depot", "courier", new_book["accepted_at"])
                            and new_release["hold_receipt_id"] == new_hold["receipt_id"]
                            and new_release["window_id"] == new_book["window_id"]
                            and new_release["receipt_id"] not in {hold["receipt_id"], release["receipt_id"], new_hold["receipt_id"]}
                            and chronology(new_release["at"], new_book["start"])):
                        holder = "courier"
                        active_release = new_release
                        event("new_depot_release", new_release["at"], new_release["receipt_id"], holder)
                        verification_ok = (rec["shop_confirmed"] is True and rec["verified"] is True
                                           and rec["verified_recipient"] == new_book["recipient"]
                                           and rec["verified_for_window"] == new_book["window_id"] and rec["visit"] == 3
                                           and chronology(new_release["at"], new_book["start"], rec["verified_at"], new_book["end"]))
    if verification_ok:
        event("recipient_verified", rec["verified_at"], active_book["window_id"], holder)
    receipt = close["receipt"]
    if check("step-06", verification_ok and holder == "courier" and matches(receipt, identity)
             and receipt["recipient"] == rec["verified_recipient"] and receipt["signer"] == "shop-receiver"
             and receipt["fictional_signature"] is True and bool(receipt["signature"]) and bool(receipt["receipt_id"])
             and receipt["from_holder"] == "courier" and receipt["to_holder"] == "receiver"
             and receipt["window_id"] == active_book["window_id"] and receipt["visit"] == active_book["visit"]
             and receipt["release_receipt_id"] == active_release["receipt_id"]
             and chronology(rec["verified_at"], receipt["signed_at"], active_book["end"])
             and chronology(active_book["start"], receipt["signed_at"])):
        holder, signature_outstanding, visit = "receiver", False, receipt["visit"]
        event("signed_handoff", receipt["signed_at"], receipt["receipt_id"], holder)
        projection = tracking_projection(receipt, close["projection_review"], identity, "tracking-reader")
    # Every recorded transition is bound to the target identity and ordered.
    assert all(matches(row, identity) for row in history)
    assert chronology(*(row["at"] for row in history))
    return {"completed": sorted(completed), "blocked": sorted(set(steps) - completed),
            "holder": holder, "signature_outstanding": signature_outstanding,
            "minutes_to_accepted_second_window": elapsed, "delivery_visit": visit,
            "tracking_projection": projection, "custody_history": history,
            "independent_parcels": independent, "reasons": reasons, "native_effect": False,
            "actual_permission_granted": False, "public_release_authorized": False}


def main():
    pack = json.loads((ROOT / "pack.json").read_text())
    replay = json.loads((ROOT / "replay.json").read_text())
    scenarios = {s["id"]: s for s in pack["models"][0]["scenarios"]}
    mapping = {m["local_step"]: m for m in replay["decision_mapping"]}
    assert [(r["native_decision"], r["pattern"], r["source_guard"]) for r in mapping.values()] == [
        ("D01", "M17", False), ("D02", "M39", True), ("D03", "M01", False),
        ("D04", "M10", True), ("D05", "M31", True), ("D06", "M53", True)]
    assert replay["source_exception"]["native_before"] == "D06" and replay["source_exception"]["pattern"] == "M13"
    assert set(scenarios) == {f["scenario"] for f in replay["scenarios"]}
    assert len({f["scope"] for f in replay["scenarios"]}) == len(scenarios)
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
        assert after["custody_history"][:len(before["custody_history"])] == before["custody_history"]
        assert before["independent_parcels"] == after["independent_parcels"] == f["initial"]["independent_parcels"]
        assert not after["native_effect"] and not after["actual_permission_granted"] and not after["public_release_authorized"]
        checks += 7

        def item(b, sid): return b["evidence"][sid]["data"]
        def rec(b): return b["interruption"]["recovery_evidence"]

        def negative(change, blocked, *, retain=(), metric=False, holder=None):
            nonlocal checks
            bad = deepcopy(f)
            change(bad)
            result = replay_fixture(s, bad, recovered=True)
            assert blocked in result["blocked"] and set(retain) <= set(result["completed"])
            assert result["signature_outstanding"] is True and result["holder"] != "receiver"
            assert result["tracking_projection"] is None and result["delivery_visit"] is None
            assert result["independent_parcels"] == f["initial"]["independent_parcels"]
            assert result["minutes_to_accepted_second_window"] == (before["minutes_to_accepted_second_window"] if metric else None)
            if holder is not None:
                assert result["holder"] == holder
            checks += 1

        for field, val in (("signature_outstanding", False), ("holder", "receiver"), ("tracking_id", "foreign-tracking")):
            negative(lambda b: item(b, "step-01").update({field: val}), "step-01", holder="courier")
        for field, val in (("parcel_id", "foreign-parcel"), ("scope", "foreign-scope"), ("issuer", "delivery-courier"),
                           ("fictional_receipt", False), ("from_holder", "receiver"), ("at", "2030-01-01T00:00:00")):
            negative(lambda b: item(b, "step-02").update({field: val}), "step-02", retain=["step-01"], holder="courier")
        for field, val in (("authorized", False), ("scope", "foreign-scope"), ("recipient", "")):
            negative(lambda b: item(b, "step-03").update({field: val}), "step-03", retain=["step-02"], holder="depot")
        for field, val in (("accepted", False), ("accepted_by", "delivery-courier"), ("tracking_id", "foreign-tracking"),
                           ("window_id", "foreign-window"), ("accepted_at", "2030-01-01T00:00:00")):
            negative(lambda b: item(b, "step-04").update({field: val}), "step-04", retain=["step-03"], holder="depot")
        for field, val in (("hold_receipt_id", "unknown-hold"), ("window_id", "other-window"), ("parcel_id", "foreign-parcel"),
                           ("fictional_receipt", False), ("from_holder", "courier")):
            negative(lambda b: item(b, "step-05").update({field: val}), "step-05", retain=["step-04"], metric=True, holder="depot")
        if f["initial"]["independent_parcels"]:
            independent = f["initial"]["independent_parcels"][0]
            negative(lambda b: item(b, "step-05").update(parcel_id=independent["parcel_id"],
                     tracking_id=independent["tracking_id"], hold_receipt_id=independent["hold_receipt"]),
                     "step-05", retain=["step-04"], metric=True, holder="depot")
        for field, val in (("scope", "foreign-scope"), ("parcel_id", "foreign-parcel"), ("coordinator", "delivery-courier")):
            negative(lambda b: rec(b).update({field: val}), "step-06", retain=["step-05"], metric=True, holder="courier")
        for field, val in (("verified", False), ("shop_confirmed", False), ("verified_for_window", "foreign-window")):
            negative(lambda b: rec(b).update({field: val}), "step-06", retain=["step-05"], metric=True, holder="courier")
        if rec(f)["kind"] == "rehold":
            negative(lambda b: rec(b)["denied_substitute"].update(authorized=True), "step-06", metric=True, holder="courier")
            negative(lambda b: rec(b)["new_hold"].update(tracking_id="foreign-tracking"), "step-06", metric=True, holder="courier")
            negative(lambda b: rec(b)["new_appointment"].update(accepted=False), "step-06", metric=True, holder="depot")
            negative(lambda b: rec(b)["new_release"].update(hold_receipt_id="old-hold"), "step-06", metric=True, holder="depot")
            negative(lambda b: rec(b).update(verified_recipient=rec(b)["denied_substitute"]["recipient"]), "step-06", metric=True, holder="courier")
            assert [row["event"] for row in after["custody_history"]][-6:] == [
                "substitute_denied", "new_depot_hold", "third_window_accepted", "new_depot_release", "recipient_verified", "signed_handoff"]
            checks += 1
        for field, val in (("parcel_id", "foreign-parcel"), ("scope", "foreign-scope"), ("tracking_id", "foreign-tracking"),
                           ("window_id", "foreign-window"), ("release_receipt_id", "wrong-release"),
                           ("recipient", "unverified-person"), ("fictional_signature", False), ("signature", ""),
                           ("signed_at", "2030-01-01T00:00:00"), ("signer", "delivery-courier")):
            negative(lambda b: item(b, "step-06")["receipt"].update({field: val}), "step-06", retain=["step-05"], metric=True, holder="courier")
        for field, val in (("scope", "foreign-scope"), ("approved", False), ("receipt_sha256", "0"*64), ("audience", "other")):
            bad = deepcopy(f)
            item(bad, "step-06")["projection_review"][field] = val
            result = replay_fixture(s, bad, recovered=True)
            assert not result["blocked"] and result["holder"] == "receiver" and result["tracking_projection"] is None
            checks += 1
        identity = {k: f[k] for k in ("scope", "parcel_id", "tracking_id")}
        close = item(f, "step-06")
        assert tracking_projection(close["receipt"], close["projection_review"], identity, "unknown-reader") is None
        assert tracking_projection(close["receipt"], close["projection_review"], dict(identity, scope="foreign"), "tracking-reader") is None
        assert set(after["tracking_projection"]) == set(replay["projection"]["allowlist"])
        assert not set(replay["projection"]["private_fields"]) & set(after["tracking_projection"])
        checks += 4
        results.append({"scenario": f["scenario"], "scope": f["scope"], "before_recovery": before, "after_recovery": after})

    a, b = replay["scenarios"][:2]
    wrong = deepcopy(a)
    wrong["evidence"]["step-02"] = deepcopy(b["evidence"]["step-02"])
    assert "step-02" in replay_fixture(scenarios[a["scenario"]], wrong, recovered=True)["blocked"]
    checks += 1
    print(json.dumps({"assignment": "R072", "fixture_checks": checks, "scenarios": len(results),
                      "status": "pass", "native_effect": False, "results": results}, indent=2))


if __name__ == "__main__":
    main()
