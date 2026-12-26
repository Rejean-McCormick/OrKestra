"""Reviewer-invoked checks for fixed fictional W076 artifacts, not an owner engine."""
from collections import Counter
import copy
from datetime import datetime, timedelta
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STEPS = [f"step-{i:02d}" for i in range(1, 7)]
ACTORS = ["shipping-and-receiving-clerk", "shipping-and-receiving-clerk",
          "library-coordinator", "quality-inspector", "shipping-and-receiving-clerk",
          "shipping-and-receiving-clerk"]


def pin(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False).encode()).hexdigest()


def time(value):
    return datetime.fromisoformat(value)


def replay(f, recover, allowlist, guards, assignment_allowlist):
    identity = tuple(f[k] for k in ("scope", "order_id", "plan_version"))

    def same(obj):
        return tuple(obj.get(k) for k in ("scope", "order_id", "plan_version")) == identity

    def stage(i):
        e = f["evidence"][STEPS[i]]
        assert same(e) and e["actor"] == ACTORS[i] and e["fictional"] is True
        assert e["version"] == "fixture-v1" and e["guard_reviewed"] is guards[STEPS[i]]
        assert same(e["data"])
        return e["data"]

    def check(fn):
        try:
            return bool(fn())
        except (AssertionError, KeyError, TypeError, ValueError, IndexError, OSError):
            return False

    initial = f["initial"]
    rows = initial["expected_assignments"]
    tags = [x["tag"] for x in rows]
    expected = {x["tag"]: x["room"] for x in rows}
    rooms = list(dict.fromkeys(x["room"] for x in rows))
    held = initial["held_tag"]
    target = {room: [t for t in tags if expected[t] == room] for room in rooms}

    def pairs(items):
        return Counter((x["tag"], x["room"]) for x in items)

    def exact(items):
        return all(same(x) for x in items) and pairs(items) == pairs(rows)

    def by_room(items):
        return {room: [x["tag"] for x in items if x["room"] == room] for room in rooms}

    def room_lists_match(actual, desired):
        return set(actual) == set(desired) and all(Counter(actual[r]) == Counter(desired[r]) for r in desired)

    def intake_ok():
        i = stage(0)
        p, packing, photo = i["plan"], i["packing"], i["private_repair_record"]
        assert f["classification"] == "fictional_simulation" and initial["native_effect"] is False
        assert len(rooms) == 2 and len(tags) == len(set(tags)) and held in expected
        assert all(same(x) for x in rows)
        assert same(p) and exact(p["assignments"]) and p["fictional_approval"] is True
        assert p["plan_status"] == "approved_in_fixture" and p["approved_by"] == ACTORS[2]
        assert time(p["recorded_at"]) <= time(i["recorded_at"])
        assert exact(packing) and i["open_tag"] == held
        assert all(x["packed"] is (x["tag"] != held) and x["release_status"] == ("open" if x["tag"] == held else "cleared") for x in packing)
        path = ROOT / "fixtures" / (f["scenario"] + "-repair-card.png")
        assert same(photo) and photo["tag"] == held and photo["visibility"] == "shop-private"
        assert photo["classification"] == "synthetic_repair_card_not_photo"
        assert photo["path"] == path.relative_to(ROOT).as_posix()
        blob = path.read_bytes()
        return blob.startswith(b"\x89PNG\r\n\x1a\n") and hashlib.sha256(blob).hexdigest() == photo["sha256"]

    def draft_ok():
        d = stage(1)
        assert d["state"] == "draft" and d["revision"] == 1 and bool(d["slip_id"])
        assert exact(d["lines"]) and d["packed_count"] == len(tags)-1 and d["open_tags"] == [held]
        assert all(x["line_state"] == ("open" if x["tag"] == held else "packed") for x in d["lines"])
        return d["plan_sha256"] == pin(stage(0)["plan"]) and time(d["issued_at"]) >= time(stage(0)["recorded_at"])

    def booking_ok():
        b = stage(2)
        assert b["one_appointment"] is True and b["state"] == "confirmed" and bool(b["booking_id"])
        assert b["confirmed_by"] == ACTORS[2] and b["fictional_confirmation"] is True
        assert Counter(b["tag_ids"]) == Counter(tags) and Counter(b["rooms"]) == Counter(rooms)
        return time(stage(0)["recorded_at"]) <= time(b["confirmed_at"]) < time(b["start"]) < time(b["end"]) and time(b["start"]).hour == 8 and time(b["start"]).minute == 0 and time(b["end"]).hour == 9 and time(b["end"]).minute == 0 and time(b["end"]) - time(b["start"]) == timedelta(hours=1) and time(b["start"]).second == 0

    def quality_ok():
        q = stage(3)
        ri, release = q["reinspection"], q["release"]
        assert same(ri) and same(release) and ri["tag"] == release["tag"] == held
        assert ri["result"] == "cleared_in_fixture" and ri["signed_by"] == ACTORS[3]
        assert ri["fictional_signature"] is True and ri["visibility"] == "shop-private"
        assert ri["repair_record_sha256"] == pin(stage(0)["private_repair_record"])
        assert release["status"] == "released_to_shipping_fixture" and release["released_by"] == ACTORS[3]
        assert release["fictional"] is True and release["shipping_acknowledged"] is True and bool(release["release_id"])
        assert release["reinspection_sha256"] == pin(ri) and release["plan_sha256"] == pin(stage(0)["plan"])
        return time(stage(0)["recorded_at"]) <= time(ri["signed_at"]) <= time(release["released_at"])

    def final_ok():
        d, b, release, final = stage(1), stage(2), stage(3)["release"], stage(4)
        assert final["state"] == "final_cleared" and final["revision"] == 2 and final["slip_id"] == d["slip_id"]
        assert final["issued_by"] == ACTORS[4] and final["all_tags_cleared"] is True
        assert exact(final["assignments"]) and final["booking_id"] == b["booking_id"]
        assert all(x["booking_id"] == b["booking_id"] for x in final["assignments"])
        assert final["draft_sha256"] == pin(d) and final["release_sha256"] == pin(release)
        assert final["booking_sha256"] == pin(b) and final["plan_sha256"] == pin(stage(0)["plan"])
        return max(time(d["issued_at"]), time(b["confirmed_at"]), time(release["released_at"])) <= time(final["issued_at"]) <= time(b["start"])

    done = []
    if check(intake_ok):
        done.append(STEPS[0])
        # Three independent branches; failure does not invalidate a valid sibling.
        for i, fn in [(1, draft_ok), (2, booking_ok), (3, quality_ok)]:
            if check(fn):
                done.append(STEPS[i])
    if set(STEPS[:4]) <= set(done) and check(final_ok):
        done.append(STEPS[4])
    missing = repeated = misrouted = metric = None
    project = assignment_project = None
    status = "draft_held" if STEPS[4] not in done else "receipt_blocked"
    if STEPS[4] in done:
        final, b = stage(4), stage(2)
        def assignment_projection_ok():
            rv = f["evidence"][STEPS[4]]["assignment_projection_review"]
            return (same(rv) and rv["audience"] == "receiving-coordinator" and rv["approved"] is True
                    and rv["fictional"] is True and rv["approved_by"] == ACTORS[4]
                    and rv["recipient_acknowledged_by"] == ACTORS[2] and rv["final_slip_sha256"] == pin(final))
        if check(assignment_projection_ok):
            summary = {"order_id": identity[1], "booking_id": b["booking_id"],
                       "room_assignments": [{"tag": x["tag"], "room": x["room"]} for x in final["assignments"]],
                       "slip_status": final["state"]}
            if set(summary) == set(assignment_allowlist):
                assignment_project = summary
        intr = f["interruption"]
        originals, unsigned = intr["observed_labels"], intr["unsigned_receipt"]

        def observation_ok():
            assert intr["before"] == STEPS[5] and intr["owner"] == ACTORS[0] and intr["classification"] == "fictional_simulation"
            assert all(same(x) and x["tag"] in expected and x["room"] in rooms for x in originals)
            assert len({x["label_id"] for x in originals}) == len(originals)
            assert same(unsigned) and unsigned["state"] == "unsigned_conflict" and unsigned["fictional_signature"] is False
            assert unsigned["revision"] == 1 and bool(unsigned["receipt_id"])
            assert room_lists_match(unsigned["room_tags"], by_room(originals)) and unsigned["final_slip_sha256"] == pin(final)
            return time(b["start"]) <= time(unsigned["observed_at"]) <= time(b["end"]) and all(time(final["issued_at"]) <= time(x["printed_at"]) <= time(unsigned["observed_at"]) for x in originals)
        if check(observation_ok):
            counts = Counter(x["tag"] for x in originals)
            missing = sorted(t for t in tags if counts[t] == 0)
            repeated = sorted(t for t in tags if counts[t] > 1)
            misrouted = sorted({x["tag"] for x in originals if x["room"] != expected[x["tag"]]})
            metric = len(set(missing + repeated + misrouted))

            def recovery_ok():
                rc = intr["recovery_evidence"]
                corrected, replacements, recounts = rc["corrected_labels"], rc["replaced_labels"], rc["recounts"]
                assert same(rc) and rc["verified_by"] == ACTORS[0] and rc["final_slip_sha256"] == pin(final)
                assert rc["original_label_history"] == originals and rc["original_label_sha256"] == pin(originals)
                # This scenario is label correction, not recovery of a lost physical item.
                assert not missing and not repeated and misrouted
                assert exact(corrected) and len({x["label_id"] for x in corrected}) == len(corrected)
                assert Counter(x["tag"] for x in replacements) == Counter(misrouted)
                old = {x["tag"]: x for x in originals}
                new = {x["tag"]: x for x in corrected}
                changed_ids = {x["tag"]: x for x in replacements}
                for tag in tags:
                    if tag not in misrouted:
                        assert new[tag] == old[tag]
                        continue
                    x = changed_ids[tag]
                    assert same(x) and x["old_label_id"] == old[tag]["label_id"] and x["new_label_id"] == new[tag]["label_id"]
                    assert x["new_label_id"] not in {o["label_id"] for o in originals}
                    assert x["correct_room"] == expected[tag] and x["replaced_by"] == ACTORS[0]
                    assert time(unsigned["observed_at"]) <= time(x["replaced_at"]) == time(new[tag]["printed_at"])
                assert Counter(x["room"] for x in recounts) == Counter(rooms)
                for x in recounts:
                    assert same(x) and x["confirmed_by"] == ACTORS[2] and x["recorded_by"] == ACTORS[0]
                    assert x["fictional_confirmation"] is True and Counter(x["tags"]) == Counter(target[x["room"]])
                    assert x["count"] == len(target[x["room"]])
                    assert max(time(y["printed_at"]) for y in corrected) <= time(x["counted_at"]) <= time(rc["completed_at"])
                e = stage(5)
                receipt = e["receipt"]
                assert same(receipt) and receipt["revision"] == 2 and receipt["receipt_id"] == unsigned["receipt_id"]
                assert receipt["state"] == "signed_received_fixture" and receipt["signed_by"] == ACTORS[2] and receipt["fictional_signature"] is True
                assert receipt["final_slip_sha256"] == pin(final) and receipt["recount_sha256"] == pin(recounts)
                assert receipt["prior_unsigned_sha256"] == pin(unsigned) and receipt["booking_id"] == b["booking_id"]
                assert room_lists_match(receipt["room_tags"], target) and receipt["room_counts"] == {r:len(target[r]) for r in rooms}
                assert e["verified_by"] == ACTORS[5]
                return time(rc["completed_at"]) <= time(receipt["signed_at"]) <= time(e["verified_at"]) <= time(b["end"])

            if recover and check(recovery_ok):
                done.append(STEPS[5])
                missing, repeated, misrouted, metric = [], [], [], 0
                status = "signed_receipt_fixture"
                e = stage(5)
                receipt = e["receipt"]

                def projection_ok():
                    rv = e["projection_review"]
                    return (same(rv) and rv["audience"] == "receiving-coordinator" and rv["approved_by"] == ACTORS[2]
                            and rv["approved"] is True and rv["fictional"] is True
                            and rv["receipt_sha256"] == pin(receipt) and rv["final_slip_sha256"] == pin(final))
                if check(projection_ok):
                    summary = {"order_id": identity[1], "booking_id": b["booking_id"],
                               "room_assignments": [{"tag": x["tag"], "room": x["room"]} for x in rows],
                               "room_counts": receipt["room_counts"], "receipt_status": receipt["state"]}
                    if set(summary) == set(allowlist):
                        project = summary
    return {("completed" if STEPS[5] in done else "retained"): done,
            "blocked": [s for s in STEPS if s not in done], "missing_tags": missing,
            "repeated_tags": repeated, "misrouted_tags": misrouted, "discrepant_tag_count": metric,
            "status": status, "summary_projection": project, "room_assignment_projection": assignment_project}


def main():
    r = json.loads((ROOT / "replay.json").read_text())
    pack = json.loads((ROOT / "pack.json").read_text())
    guards = {m["local_step"]: m["source_guard"] for m in r["decision_mapping"]}
    allowed = r["projection"]["allowlist"]
    assignment_allowed = r["projection"]["assignment_allowlist"]
    assert r["initial"]["native_effect"] is False and r["projection"]["public_release_authorized"] is False
    scenarios = {s["id"]: s for s in pack["models"][0]["scenarios"]}
    results, negatives = [], []
    assert set(scenarios) == {x["scenario"] for x in r["scenarios"]}
    for f in r["scenarios"]:
        s = scenarios[f["scenario"]]
        for local, mapping in zip(s["steps"], r["decision_mapping"]):
            assert local["id"] == mapping["local_step"] and local["needs"] == mapping["needs"]
            assert local["pattern_ref"] == "pattern:" + mapping["pattern"]
        preserved = copy.deepcopy(f)
        before, after = replay(f, False, allowed, guards, assignment_allowed), replay(f, True, allowed, guards, assignment_allowed)
        assert before == f["expected_before_recovery"], (f["scenario"], before)
        assert after == f["expected_after_recovery"], (f["scenario"], after)
        assert f == preserved
        assert not set(r["projection"]["private_fields"]) & (set(after["summary_projection"]) | set(before["room_assignment_projection"]))
        results.append({"scenario": f["scenario"], "before": before, "after": after,
                        "independent_order_records_unchanged": f["initial"]["independent_order_records"]})
    original, community, correction = r["scenarios"]
    # Correction case: counts are superficially right despite two misrouted identities.
    assert {k: len(v) for k,v in correction["interruption"]["unsigned_receipt"]["room_tags"].items()} == correction["expected_after_recovery"]["summary_projection"]["room_counts"]

    def negative(name, f, mutate, retained, projection_only=False):
        bad = copy.deepcopy(f)
        mutate(bad)
        x = replay(bad, True, allowed, guards, assignment_allowed)
        if projection_only:
            assert x["completed"] == STEPS and x["summary_projection"] is None
        else:
            assert x["retained"] == retained and STEPS[5] in x["blocked"] and x["summary_projection"] is None, (name,x)
        if STEPS[4] not in retained:
            assert x["room_assignment_projection"] is None
        negatives.append({"test": name, "result": x})

    def d(f, i):
        return f["evidence"][STEPS[i-1]]["data"]

    def rc(f):
        return f["interruption"]["recovery_evidence"]

    negative("foreign intake plan", original, lambda f:d(f,1)["plan"].update(scope="fiction-b"), [])
    negative("private repair card hash drift", original, lambda f:d(f,1)["private_repair_record"].update(sha256="0"*64), [])
    negative("draft marked final before release", original, lambda f:d(f,2).update(state="final_cleared"), [STEPS[0],STEPS[2],STEPS[3]])
    negative("open tag represented as packed", original, lambda f:d(f,2)["lines"][16].update(line_state="packed"), [STEPS[0],STEPS[2],STEPS[3]])
    negative("booking missing held tag", original, lambda f:d(f,3)["tag_ids"].remove("17"), [STEPS[0],STEPS[1],STEPS[3]])
    negative("booking wrong duration", original, lambda f:d(f,3).update(end="2030-05-13T09:00:00"), [STEPS[0],STEPS[1],STEPS[3]])
    negative("two separate appointments", original, lambda f:d(f,3).update(one_appointment=False), [STEPS[0],STEPS[1],STEPS[3]])
    negative("missing quality guard review", original, lambda f:f["evidence"]["step-04"].update(guard_reviewed=False), STEPS[:3])
    negative("withdrawn quality fixture version", original, lambda f:f["evidence"]["step-04"].update(version="withdrawn"), STEPS[:3])
    negative("unsigned reinspection", original, lambda f:d(f,4)["reinspection"].update(fictional_signature=False), STEPS[:3])
    negative("wrong plan release", original, lambda f:d(f,4)["release"].update(plan_version="plan-A"), STEPS[:3])
    negative("missing shipping acceptance", original, lambda f:d(f,4)["release"].update(shipping_acknowledged=False), STEPS[:3])
    negative("foreign order same tag", community, lambda f:d(f,4)["release"].update(order_id="CT13"), STEPS[:3])
    negative("duplicate final tag", original, lambda f:d(f,5)["assignments"].append(copy.deepcopy(d(f,5)["assignments"][0])), STEPS[:4])
    negative("second booking in final slip", original, lambda f:d(f,5)["assignments"][16].update(booking_id="alternate"), STEPS[:4])
    negative("final release digest mismatch", original, lambda f:d(f,5).update(release_sha256="0"*64), STEPS[:4])
    negative("wrong label history removed", original, lambda f:rc(f)["original_label_history"].pop(), STEPS[:5])
    negative("unchanged wrong room label", original, lambda f:rc(f)["corrected_labels"][16].update(room="main-hall"), STEPS[:5])
    negative("only one room recounted", original, lambda f:rc(f)["recounts"].pop(), STEPS[:5])
    negative("coordinator confirmation absent", original, lambda f:rc(f)["recounts"][0].update(fictional_confirmation=False), STEPS[:5])
    negative("only one of swapped tags corrected", correction, lambda f:rc(f)["replaced_labels"].pop(), STEPS[:5])
    negative("early signature before recount", original, lambda f:d(f,6)["receipt"].update(signed_at="2030-05-12T08:12:00"), STEPS[:5])
    negative("unsigned library receipt", original, lambda f:d(f,6)["receipt"].update(fictional_signature=False), STEPS[:5])
    negative("wrong receipt final slip digest", original, lambda f:d(f,6)["receipt"].update(final_slip_sha256="0"*64), STEPS[:5])
    negative("denied projection", original, lambda f:d(f,6)["projection_review"].update(approved=False), STEPS, True)
    negative("foreign scope projection", original, lambda f:d(f,6)["projection_review"].update(scope="fiction-b"), STEPS, True)
    negative("stale receipt projection", original, lambda f:d(f,6)["projection_review"].update(receipt_sha256="0"*64), STEPS, True)

    for name, patch in [("denied cleared assignment projection", {"approved":False}),
                         ("foreign cleared assignment projection", {"scope":"fiction-b"}),
                         ("stale cleared assignment projection", {"final_slip_sha256":"0"*64})]:
        bad = copy.deepcopy(original)
        bad["evidence"][STEPS[4]]["assignment_projection_review"].update(patch)
        x = replay(bad, False, allowed, guards, assignment_allowed)
        assert x["retained"] == STEPS[:5] and x["room_assignment_projection"] is None and x["summary_projection"] is None
        negatives.append({"test":name,"result":x})

    # One label omitted, another repeated: count is still 24, metric is not zero.
    bad = copy.deepcopy(original)
    labels = bad["interruption"]["observed_labels"]
    labels[1]["tag"] = labels[0]["tag"]
    room_tags = bad["interruption"]["unsigned_receipt"]["room_tags"]
    room_tags["main-hall"][1] = room_tags["main-hall"][0]
    x = replay(bad, False, allowed, guards, assignment_allowed)
    assert x["missing_tags"] == ["02"] and x["repeated_tags"] == ["01"] and x["misrouted_tags"] == ["17"] and x["discrepant_tag_count"] == 3
    assert STEPS[5] in replay(bad, True, allowed, guards, assignment_allowed)["blocked"]
    negatives.append({"test":"duplicate hides missing tag; no repair by totals","result":x})
    print(json.dumps({"assignment":"R076","classification":"fictional_simulation","scenario_results":results,
                      "negative_tests":negatives,"native_effect":False,"public_release_authorized":False},indent=2))


if __name__ == "__main__":
    main()
