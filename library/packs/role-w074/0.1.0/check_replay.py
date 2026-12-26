"""W074 static trip/semantic descriptor evidence review, not scheduling or audio playback."""
from copy import deepcopy
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).parent
PARTICIPANTS = {"transport-dispatcher", "carrier-coordinator", "language-liaison", "traveller"}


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


def descriptor_valid(ref, media, *, kind, expected_notice):
    obj = media.get(ref.get("asset_id"))
    return (obj is not None and ref.get("descriptor_sha256") == pin(obj)
            and obj.get("classification") == "fictional_semantic_descriptor_not_media"
            and obj.get("kind") == kind and obj.get("notice") == expected_notice
            and obj.get("actual_media_available") is False and obj.get("qualified_linguistic_review") is False
            and obj.get("english_metadata_only") is True)


def pickup_projection(notice, review, identity, audience):
    """A minimized fictional projection, never an actual permission."""
    if (not matches(notice, identity) or not matches(review, identity)
            or review.get("notice_sha256") != pin(notice) or review.get("revision") != notice.get("revision")
            or audience not in PARTICIPANTS or audience not in review.get("audience_roles", [])
            or review.get("fictional") is not True or review.get("approved") is not True):
        return None
    return {"pickup_at": notice["pickup_at"], "pickup_place": notice["pickup_place"],
            "door": notice["door"], "language_preference": notice["requested_language"]}


def replay_fixture(s, f, media, *, recovered=False):
    identity = {k: f[k] for k in ("scope", "trip_id", "return_leg_id")}
    ev = f["evidence"]
    steps = {step["id"]: step for step in s["steps"]}
    initial = f["initial"]
    outbound = initial["outbound_receipt"]
    original = [b for b in initial["bookings"] if b["trip_id"] == identity["trip_id"]][0]
    others = [b for b in initial["bookings"] if b["trip_id"] != identity["trip_id"]]
    current = initial["bookings"]
    done, reasons = set(), {}
    elapsed, projection = None, None

    def check(sid, condition):
        e, step = ev[sid], steps[sid]
        if (condition and set(step["needs"]) <= done and matches(e, identity)
                and e["actor"] == step["role"] and e["fictional"] is True
                and e["version"] == "fixture-v1" and step["scope"] == identity["scope"] + "-trip-private"):
            done.add(sid)
            return True
        reasons[sid] = "missing, stale, mismatched or blocked fictional evidence"
        return False

    report, held, agreement, booking, review, confirm, close = [
        ev[f"step-{i:02}"]["data"] for i in range(1, 8)]
    delay = report["delay"]
    check("step-01", matches(delay, identity) and delay["missed_return"] is True
          and delay["old_booking_id"] == original["booking_id"] and matches(original, identity)
          and original["status"] == "active" and report["return_booking"] == original
          and matches(outbound, identity) and outbound["status"] == "complete" and outbound["fictional"] is True
          and outbound["leg_id"] != identity["return_leg_id"] and bool(outbound["receipt_id"])
          and report["outbound_receipt"] == outbound
          and len([b for b in initial["bookings"] if b["trip_id"] == identity["trip_id"]]) == 1
          and chronology(outbound["completed_at"], delay["reported_at"], original["pickup_at"]))
    check("step-02", matches(held, identity) and held["status"] == "held" and held["held_by"] == "carrier-coordinator"
          and held["booking_id"] != original["booking_id"] and bool(held["door"]) and bool(held["pickup_place"])
          and (held["door"], held["pickup_at"], held["pickup_place"]) !=
              (original["door"], original["pickup_at"], original["pickup_place"])
          and chronology(delay["reported_at"], held["held_at"], held["reply_deadline"], held["pickup_at"]))
    exact = dict(identity, **{k: held[k] for k in ("booking_id", "pickup_place", "door", "pickup_at")})
    check("step-03", matches(agreement, exact) and agreement["accepted"] is True
          and agreement["accepted_by"] == "traveller"
          and chronology(held["held_at"], agreement["accepted_at"], held["reply_deadline"]))
    carrier, cancellation = booking["carrier_confirmation"], booking["cancellation_receipt"]
    active = dict(held, status="active")
    if check("step-04", matches(carrier, exact) and carrier["accepted"] is True
             and carrier["confirmed_by"] == "carrier-coordinator"
             and chronology(agreement["accepted_at"], carrier["confirmed_at"], held["reply_deadline"])
             and matches(cancellation, identity) and cancellation["booking_id"] == original["booking_id"]
             and cancellation["replacement_id"] == active["booking_id"]
             and cancellation["issuer"] == "carrier-coordinator" and cancellation["fictional_receipt"] is True
             and cancellation["cancelled_at"] == carrier["confirmed_at"]
             and booking["outbound_receipt"] == outbound
             and booking["bookings"] == [dict(original, status="cancelled"), active] + others):
        current = booking["bookings"]
    notice = review["notice"]
    expected_notice = dict(exact, notice_id=notice["notice_id"], revision=2, requested_language=initial["language_preference"])
    pair = {"text": review["text"], "audio": review["audio"]}
    check("step-05", notice == expected_notice and bool(notice["notice_id"])
          and matches(review, identity) and review["reviewed_by"] == "language-liaison"
          and review["fictional_semantic_review"] is True and review["actual_linguistic_review"] is False
          and review["actual_audio_playback"] is False
          and chronology(carrier["confirmed_at"], review["reviewed_at"], held["pickup_at"])
          and all(descriptor_valid(pair[k], media, kind=k, expected_notice=expected_notice) for k in pair))
    # A cached audio descriptor is stale even if the door happens to be correct.
    inter = f["interruption"]
    rec = inter["recovery_evidence"]
    stale = rec["cached_before"]
    corrected = rec["cached_after"]
    stale_denied = (stale != pair and not descriptor_valid(stale["audio"], media, kind="audio", expected_notice=expected_notice))
    recovery_ok = (recovered and inter["before"] == "step-06" and inter["owner"] == "language-liaison"
                   and matches(rec, identity) and rec["notice_id"] == notice["notice_id"] and rec["revision"] == 2
                   and rec["refreshed_by"] == "language-liaison" and rec["offline"] is True
                   and rec["semantic_descriptor_replayed"] is True and rec["actual_playback"] is False
                   and stale_denied and corrected == pair
                   and all(descriptor_valid(corrected[k], media, kind=k, expected_notice=expected_notice) for k in corrected)
                   and chronology(review["reviewed_at"], rec["refreshed_at"]))
    acknowledgement = confirm["acknowledgement"]
    ack_expected = dict(exact, notice_id=notice["notice_id"], revision=2,
                        language_preference=initial["language_preference"], traveller_ref=initial["traveller_ref"],
                        text_sha256=pair["text"]["descriptor_sha256"], audio_sha256=pair["audio"]["descriptor_sha256"])
    if check("step-06", recovery_ok and matches(acknowledgement, ack_expected)
             and acknowledgement["confirmed_by"] == "traveller" and acknowledgement["confirmed"] is True
             and acknowledgement["offline"] is True
             and chronology(rec["refreshed_at"], acknowledgement["confirmed_at"], held["pickup_at"])):
        elapsed = minutes(delay["reported_at"], acknowledgement["confirmed_at"])
        projection = pickup_projection(notice, confirm["projection_review"], identity, "traveller")
    arrival = close["arrival"]
    if check("step-07", matches(arrival, identity) and arrival["booking_id"] == active["booking_id"]
             and arrival["confirmed_by"] == "traveller" and arrival["traveller_ref"] == initial["traveller_ref"]
             and arrival["fictional"] is True and arrival["arrived_home"] is True
             and chronology(acknowledgement["confirmed_at"], held["pickup_at"], arrival["arrived_at"], close["closed_at"])
             and close["outbound_receipt"] == outbound
             and close["bookings"] == [dict(original, status="cancelled"), dict(active, status="completed")] + others):
        current = close["bookings"]
    return_bookings = [b for b in current if b["trip_id"] == identity["trip_id"] and b["status"] != "cancelled"]
    return {"completed": sorted(done), "blocked": sorted(set(steps) - done),
            "minutes_to_traveller_confirmation": elapsed,
            "return_booking_status": return_bookings[0]["status"] if len(return_bookings) == 1 else None,
            "return_booking_id": return_bookings[0]["booking_id"] if len(return_bookings) == 1 else None,
            "outbound_receipt": deepcopy(outbound), "independent_bookings": [b for b in current if b["trip_id"] != identity["trip_id"]],
            "pickup_projection": projection, "reasons": reasons, "native_effect": False,
            "actual_permission_granted": False, "public_release_authorized": False,
            "actual_linguistic_review": False, "actual_audio_playback": False}


def main():
    pack = json.loads((ROOT / "pack.json").read_text())
    replay = json.loads((ROOT / "replay.json").read_text())
    # This local JSON is not playable audio, a translated text or verified linguistic evidence.
    assert replay["media_manifest"] == "offline-media-descriptors.json"
    media = json.loads((ROOT / replay["media_manifest"]).read_text())["descriptors"]
    scenarios = {s["id"]: s for s in pack["models"][0]["scenarios"]}
    mapping = {m["local_step"]: m for m in replay["decision_mapping"]}
    assert [(r["native_decision"], r["pattern"], r["source_guard"]) for r in mapping.values()] == [
        ("D01", "M04", True), ("D02", "M10", False), ("D03", "M07", True), ("D04", "M43", True),
        ("D05", "M24", True), ("D06", "M37", True), ("D07", "M59", True)]
    assert replay["source_exception"]["native_before"] == "D06" and replay["source_exception"]["pattern"] == "M45"
    assert set(scenarios) == {x["scenario"] for x in replay["scenarios"]}
    assert len({x["scope"] for x in replay["scenarios"]}) == len(scenarios)
    checks, results = 5, []
    for f in replay["scenarios"]:
        s = scenarios[f["scenario"]]
        for step in s["steps"]:
            m = mapping[step["id"]]
            assert step["pattern_ref"] == "pattern:" + m["pattern"] and step["needs"] == m["needs"]
            assert step["role"] == m["actor"].lower().replace(" ", "-")
            checks += 2
        before, after = replay_fixture(s, f, media), replay_fixture(s, f, media, recovered=True)
        expected_before, expected_after = f["expected_before_recovery"], f["expected_after_recovery"]
        assert before["completed"] == expected_before["retained"]
        assert all(before[k] == v for k, v in expected_before.items() if k != "retained")
        assert all(after[k] == v for k, v in expected_after.items())
        assert before["outbound_receipt"] == after["outbound_receipt"] == f["initial"]["outbound_receipt"]
        assert before["independent_bookings"] == after["independent_bookings"] == [b for b in f["initial"]["bookings"] if b["trip_id"] != f["trip_id"]]
        assert set(before["completed"]) <= set(after["completed"])
        assert not any(after[k] for k in ("native_effect", "actual_permission_granted", "public_release_authorized", "actual_linguistic_review", "actual_audio_playback"))
        checks += 7

        def item(b, sid): return b["evidence"][sid]["data"]
        def rec(b): return b["interruption"]["recovery_evidence"]

        def negative(change, blocked, *, retain=(), metric=False, notice=False):
            nonlocal checks
            bad = deepcopy(f)
            change(bad)
            ans = replay_fixture(s, bad, media, recovered=True)
            assert blocked in ans["blocked"] and set(retain) <= set(ans["completed"])
            assert ans["return_booking_status"] != "completed"
            assert ans["outbound_receipt"] == f["initial"]["outbound_receipt"]
            assert ans["independent_bookings"] == after["independent_bookings"]
            assert ans["minutes_to_traveller_confirmation"] == (after["minutes_to_traveller_confirmation"] if metric else None)
            if not notice: assert ans["pickup_projection"] is None
            assert not ans["native_effect"] and not ans["actual_audio_playback"]
            checks += 1

        for k, v in (("trip_id", "foreign-trip"), ("missed_return", False), ("old_booking_id", "foreign-booking")):
            negative(lambda b: item(b, "step-01")["delay"].update({k: v}), "step-01")
        negative(lambda b: item(b, "step-01")["outbound_receipt"].update(receipt_id="other"), "step-01")
        for k, v in (("status", "active"), ("scope", "foreign-scope"), ("held_by", "transport-dispatcher"), ("reply_deadline", "2030-01-01T00:00:00")):
            negative(lambda b: item(b, "step-02").update({k: v}), "step-02", retain=["step-01"])
        for k, v in (("accepted", False), ("door", "foreign-door"), ("accepted_by", "transport-dispatcher"), ("accepted_at", "2030-12-01T00:00:00")):
            negative(lambda b: item(b, "step-03").update({k: v}), "step-03", retain=["step-02"])
        for k, v in (("accepted", False), ("booking_id", "foreign-booking"), ("pickup_at", "2030-01-01T00:00:00")):
            negative(lambda b: item(b, "step-04")["carrier_confirmation"].update({k: v}), "step-04", retain=["step-03"])
        for k, v in (("fictional_receipt", False), ("booking_id", "unknown"), ("replacement_id", "unknown")):
            negative(lambda b: item(b, "step-04")["cancellation_receipt"].update({k: v}), "step-04", retain=["step-03"])
        negative(lambda b: item(b, "step-04")["bookings"][0].update(status="active"), "step-04", retain=["step-03"])
        negative(lambda b: item(b, "step-04")["outbound_receipt"].update(status="pending"), "step-04", retain=["step-03"])
        if after["independent_bookings"]:
            negative(lambda b: item(b, "step-04")["bookings"][-1].update(status="cancelled"), "step-04", retain=["step-03"])
            negative(lambda b: item(b, "step-07")["bookings"].pop(), "step-07", retain=["step-06"], metric=True, notice=True)
        for k, v in (("fictional_semantic_review", False), ("actual_linguistic_review", True), ("actual_audio_playback", True)):
            negative(lambda b: item(b, "step-05").update({k: v}), "step-05", retain=["step-04"])
        negative(lambda b: item(b, "step-05")["notice"].update(door="wrong"), "step-05", retain=["step-04"])
        negative(lambda b: item(b, "step-05")["audio"].update(descriptor_sha256="0"*64), "step-05", retain=["step-04"])
        negative(lambda b: item(b, "step-05").update(audio=rec(b)["cached_before"]["audio"]), "step-05", retain=["step-04"])
        for k, v in (("scope", "foreign-scope"), ("revision", 1), ("offline", False), ("semantic_descriptor_replayed", False),
                     ("actual_playback", True), ("refreshed_by", "traveller")):
            negative(lambda b: rec(b).update({k: v}), "step-06", retain=["step-04", "step-05"])
        negative(lambda b: rec(b).update(cached_after=rec(b)["cached_before"]), "step-06", retain=["step-05"])
        for k, v in (("confirmed", False), ("door", "other"), ("pickup_at", "2030-01-01T00:00:00"),
                     ("audio_sha256", "0"*64), ("traveller_ref", "foreign-traveller"), ("revision", 1)):
            negative(lambda b: item(b, "step-06")["acknowledgement"].update({k: v}), "step-06", retain=["step-05"])
        for k, v in (("arrived_home", False), ("booking_id", "foreign-booking"), ("confirmed_by", "transport-dispatcher"),
                     ("trip_id", "foreign-trip"), ("arrived_at", "2030-01-01T00:00:00")):
            negative(lambda b: item(b, "step-07")["arrival"].update({k: v}), "step-07", retain=["step-06"], metric=True, notice=True)
        negative(lambda b: item(b, "step-07")["outbound_receipt"].update(receipt_id="wrong"), "step-07", retain=["step-06"], metric=True, notice=True)
        negative(lambda b: item(b, "step-07")["bookings"][1].update(status="active"), "step-07", retain=["step-06"], metric=True, notice=True)
        for k, v in (("approved", False), ("scope", "foreign-scope"), ("notice_sha256", "0"*64), ("audience_roles", [])):
            bad = deepcopy(f)
            item(bad, "step-06")["projection_review"][k] = v
            ans = replay_fixture(s, bad, media, recovered=True)
            assert not ans["blocked"] and ans["pickup_projection"] is None
            checks += 1
        identity = {k: f[k] for k in ("scope", "trip_id", "return_leg_id")}
        notice = item(f, "step-05")["notice"]
        approval = item(f, "step-06")["projection_review"]
        assert pickup_projection(notice, approval, identity, "visitor") is None
        assert pickup_projection(notice, approval, dict(identity, scope="other"), "traveller") is None
        assert set(after["pickup_projection"]) == set(replay["projection"]["allowlist"])
        assert not set(replay["projection"]["private_fields"]) & set(after["pickup_projection"])
        # A media descriptor whose bytes changed after review cannot pass its pin.
        corrupted = deepcopy(media)
        key = item(f, "step-05")["audio"]["asset_id"]
        corrupted[key]["notice"]["pickup_at"] = "2030-01-01T00:00:00"
        assert "step-05" in replay_fixture(s, f, corrupted, recovered=True)["blocked"]
        checks += 5
        results.append({"scenario": f["scenario"], "scope": f["scope"], "before_recovery": before, "after_recovery": after})
    a, b = replay["scenarios"][:2]
    wrong = deepcopy(a)
    wrong["evidence"]["step-05"] = deepcopy(b["evidence"]["step-05"])
    assert "step-05" in replay_fixture(scenarios[a["scenario"]], wrong, media, recovered=True)["blocked"]
    checks += 1
    print(json.dumps({"assignment": "R074", "fixture_checks": checks, "scenarios": len(results),
                      "status": "pass", "native_effect": False, "actual_audio_playback": False,
                      "actual_linguistic_review": False, "results": results}, indent=2))


if __name__ == "__main__":
    main()
