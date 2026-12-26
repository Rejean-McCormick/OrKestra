"""Read-only fictional item reconciliation checks, not a warehouse engine."""
import copy
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STEPS = [f"step-{i:02d}" for i in range(1, 6)]
ACTORS = ["warehouse-material-handler", "warehouse-material-handler",
          "warehouse-supervisor", "receiving-clerk", "warehouse-material-handler"]


def pin(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False).encode()).hexdigest()


def moment(value):
    return datetime.fromisoformat(value)


def replay(f, recover, allowlist):
    identity = (f["scope"], f["transfer_id"])

    def same(obj):
        return (obj.get("scope"), obj.get("transfer_id")) == identity

    def only_packaging(obj):
        return obj.get("contents_assessed") is False and "disposition" in obj and obj["disposition"] is None

    def stage(i):
        e = f["evidence"][STEPS[i]]
        assert same(e) and e["actor"] == ACTORS[i] and e["fictional"] is True
        assert e["version"] == "fixture-v1"
        return e["data"]

    def check(fn):
        try:
            return bool(fn())
        except (AssertionError, KeyError, ValueError, TypeError, OSError, IndexError):
            return False

    initial = f["initial"]
    expected = [x["carton_id"] for x in initial["expected_labels"]]
    a = stage(0) if check(lambda: stage(0)) else {}
    e = a.get("packaging_observation", {})
    bad = e.get("carton_id")
    intact = [x for x in expected if x != bad]
    def arrival():
        ar, img = a["arrival"], e["label_image"]
        path = ROOT / "fixtures" / (f["scenario"] + "-label.png")
        return (f["classification"] == "fictional_simulation" and initial["native_effect"] is False
                and only_packaging(initial) and len(expected) == len(set(expected)) and len(expected) > 1
                and all(same(x) for x in initial["expected_labels"])
                and same(ar) and ar["labels"] == initial["expected_labels"] and ar["declared_count"] == len(expected)
                and same(e) and bad in expected and only_packaging(e) and bool(e["observation"])
                and same(img) and img["carton_id"] == bad
                and img["path"] == path.relative_to(ROOT).as_posix()
                and img["classification"] == "synthetic_label_illustration_not_photo"
                and moment(img["observed_at"]) == moment(ar["at"])
                and path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
                and hashlib.sha256(path.read_bytes()).hexdigest() == img["sha256"])
    done = []
    if check(arrival):
        done.append(STEPS[0])
    def block():
        b = stage(1)
        return same(b) and b["blocked_carton_ids"] == [bad] and Counter(b["routine_batch_carton_ids"]) == Counter(intact) and b["original_transfer_link"] == identity[1] and moment(b["blocked_at"]) >= moment(a["arrival"]["at"])
    if STEPS[0] in done and check(block):
        done.append(STEPS[1])
    def case_ok():
        c = stage(2)
        return (same(c) and c["carton_ids"] == [bad] and bool(c["case_id"])
                and c["assigned_by"] == ACTORS[2] and c["accepted_by"] == "damage-reviewer"
                and c["assignment_accepted"] is True and c["status"] == "held_pending_review"
                and only_packaging(c) and c["observation"] == e["observation"]
                and moment(stage(1)["blocked_at"]) <= moment(c["accepted_at"]) <= moment(c["review_due"]))
    def receipt_ok():
        h = stage(3)
        return (same(h) and h["revision"] == 1 and h["status"] == "historical_signed"
                and h["signed_by"] == ACTORS[3] and h["fictional_signature"] is True
                and Counter(h["carton_ids"]) == Counter(intact) and bool(h["receipt_id"])
                and moment(h["signed_at"]) >= moment(stage(1)["blocked_at"]))
    if STEPS[1] in done:
        if check(case_ok):
            done.append(STEPS[2])
        if check(receipt_ok):
            done.append(STEPS[3])
    missing = repeated = metric = None
    project = None
    status = "reconciliation_blocked"
    if set(STEPS[:4]) <= set(done):
        c, h = stage(2), stage(3)
        intr = f["interruption"]
        d = intr.get("unverified_receipt", {})
        def draft_ok():
            return (same(d) and d["status"] == "unverified_draft" and d["revision"] == 2
                    and d["fictional_signature"] is False and d["receipt_id"] == h["receipt_id"]
                    and intr["owner"] == ACTORS[3] and intr["before"] == STEPS[4]
                    and set(d["carton_ids"]) <= set(intact))
        if check(draft_ok):
            counts = Counter(d["carton_ids"] + c["carton_ids"])
            missing = sorted(k for k in expected if counts[k] == 0)
            repeated = sorted(k for k in expected if counts[k] > 1)
            metric = len(missing) + len(repeated)
            def recovery():
                rc = intr["recovery_evidence"]
                raw, added, history = rc["raw_scan_history"], rc["added_verification_scans"], rc["preserved_scan_history"]
                amended = rc["amended_receipt"]
                assert same(rc) and same(amended) and rc["verified_by"] == ACTORS[3]
                assert [x["carton_id"] for x in raw] == d["carton_ids"]
                assert history == raw + added and history[:len(raw)] == raw
                assert all(same(x) and x["carton_id"] in intact for x in history)
                assert len({x["scan_id"] for x in history}) == len(history)
                times = [moment(x["observed_at"]) for x in history]
                assert times == sorted(times) and all(t >= moment(h["signed_at"]) for t in times)
                seen, duplicates = set(), []
                for x in raw:
                    if x["carton_id"] in seen:
                        duplicates.append(x["scan_id"])
                    seen.add(x["carton_id"])
                assert duplicates and rc["duplicate_scan_ids"] == duplicates
                assert Counter(x["carton_id"] for x in added) == Counter(missing)
                keep = [x for x in history if x["scan_id"] not in duplicates]
                assert Counter(x["carton_id"] for x in keep) == Counter(intact)
                assert sorted([(x["carton_id"], x["scan_id"]) for x in keep]) == sorted([(x["carton_id"], x["scan_id"]) for x in amended["verification"]])
                assert amended["receipt_id"] == h["receipt_id"] and amended["revision"] == 3
                assert amended["status"] == "amended_signed" and amended["supersedes_revision"] == 2
                assert amended["signed_by"] == ACTORS[3] and amended["fictional_signature"] is True
                assert amended["prior_signed_sha256"] == pin(h) and amended["scan_history_sha256"] == pin(history)
                assert Counter(amended["carton_ids"]) == Counter(intact)
                assert Counter(amended["carton_ids"] + c["carton_ids"]) == Counter(expected)
                final = stage(4)
                assert final["amended_receipt_sha256"] == pin(amended) and final["damage_case_sha256"] == pin(c)
                assert final["confirmed_by"] == ACTORS[4] and moment(final["reconciled_at"]) >= max(moment(c["accepted_at"]), moment(amended["signed_at"]))
                assert moment(amended["signed_at"]) >= times[-1]
                return True
            if recover and check(recovery):
                done.append(STEPS[4])
                missing, repeated, metric = [], [], 0
                status = "reconciled_held_pending_review"
                final = stage(4)
                amended = intr["recovery_evidence"]["amended_receipt"]
                def authorized_projection():
                    rv = final["projection_review"]
                    return (same(rv) and rv["approved"] is True and rv["fictional"] is True
                            and rv["audience"] == "receiving-team" and rv["receipt_sha256"] == pin(amended)
                            and rv["case_sha256"] == pin(c))
                if check(authorized_projection):
                    summary = {"transfer_id": identity[1], "received_count": len(intact),
                               "held_count": 1, "review_status": c["status"]}
                    if set(summary) == set(allowlist):
                        project = summary
    return {("completed" if recover and STEPS[4] in done else "retained"): done,
            "blocked": [s for s in STEPS if s not in done], "missing_ids": missing,
            "repeated_ids": repeated, "missing_or_repeated_id_count": metric,
            "status": status, "summary_projection": project}


def main():
    r = json.loads((ROOT / "replay.json").read_text())
    allow = r["projection"]["allowlist"]
    assert r["projection"]["public_release_authorized"] is False
    results, negatives = [], []
    for f in r["scenarios"]:
        preserved = copy.deepcopy(f)
        before, after = replay(f, False, allow), replay(f, True, allow)
        assert before == f["expected_before_recovery"], (f["scenario"], before)
        assert after == f["expected_after_recovery"], (f["scenario"], after)
        assert f == preserved
        results.append({"scenario": f["scenario"], "before": before, "after": after,
                        "independent_transfer_records_unchanged": f["initial"]["independent_transfer_records"],
                        "raw_scan_history_preserved": True})
    original, transfer, correction = r["scenarios"]
    def negative(name, f, mutate, retained, projection_only=False):
        altered = copy.deepcopy(f)
        mutate(altered)
        result = replay(altered, True, allow)
        if projection_only:
            assert result["completed"] == STEPS and result["summary_projection"] is None
        else:
            assert result["retained"] == retained and STEPS[4] in result["blocked"] and result["summary_projection"] is None, (name, result)
        negatives.append({"test": name, "result": result})
    def data(f, step):
        return f["evidence"][step]["data"]
    def rc(f):
        return f["interruption"]["recovery_evidence"]
    negative("foreign label scope", original, lambda f: data(f,"step-01")["packaging_observation"]["label_image"].update(scope="fiction-b"), [])
    negative("label image digest mismatch", original, lambda f: data(f,"step-01")["packaging_observation"]["label_image"].update(sha256="0"*64), [])
    negative("damaged carton in batch", original, lambda f: data(f,"step-02")["routine_batch_carton_ids"].append("08"), STEPS[:1])
    negative("reviewer has not accepted", original, lambda f: data(f,"step-03").update(assignment_accepted=False), [*STEPS[:2], STEPS[3]])
    negative("unauthorized disposition", original, lambda f: data(f,"step-03").update(disposition="released"), [*STEPS[:2], STEPS[3]])
    negative("contents assessment", original, lambda f: data(f,"step-03").update(contents_assessed=True), [*STEPS[:2], STEPS[3]])
    negative("invalid partial receipt signature", original, lambda f: data(f,"step-04").update(fictional_signature=False), STEPS[:3])
    negative("foreign transfer same carton ID", transfer, lambda f: rc(f)["raw_scan_history"][5].update(transfer_id="DON-T18"), STEPS[:4])
    negative("removed historical scan", original, lambda f: rc(f)["preserved_scan_history"].pop(), STEPS[:4])
    negative("missing verification scan", correction, lambda f: rc(f)["added_verification_scans"].clear(), STEPS[:4])
    negative("wrong duplicate marker", original, lambda f: rc(f)["duplicate_scan_ids"].clear(), STEPS[:4])
    negative("unsigned amendment", original, lambda f: rc(f)["amended_receipt"].update(fictional_signature=False), STEPS[:4])
    negative("amendment digest mismatch", original, lambda f: data(f,"step-05").update(amended_receipt_sha256="0"*64), STEPS[:4])
    negative("case digest mismatch", original, lambda f: data(f,"step-05").update(damage_case_sha256="0"*64), STEPS[:4])
    negative("unapproved projection", original, lambda f: data(f,"step-05")["projection_review"].update(approved=False), STEPS, True)
    negative("foreign scope projection", original, lambda f: data(f,"step-05")["projection_review"].update(scope="fiction-b"), STEPS, True)
    negative("wrong projection receipt", original, lambda f: data(f,"step-05")["projection_review"].update(receipt_sha256="0"*64), STEPS, True)
    print(json.dumps({"classification": "fictional_simulation", "scenario_results": results,
                      "negative_tests": negatives, "native_effect": False,
                      "public_release_authorized": False}, indent=2))


if __name__ == "__main__":
    main()
