"""Offline regression for the W001 fictional evidence chain, not an owner executor."""
import copy
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
SCENARIOS = {s["id"]: s for s in PACK["models"][0]["scenarios"]}
MAPPING = {s["local_step"]: s for s in REPLAY["decision_mapping"]}


def inspect(fixture, recovered=False):
    """Check only these explicit fictional evidence records; no authorization or effect."""
    f = fixture
    s = SCENARIOS[f["scenario"]]
    ev = f["evidence"]
    recovery = f["interruption"]["recovery_evidence"]
    completed = set()
    scope, case = f["scope"], f["case_ref"]
    ref = lambda name: f"{case}:{name}"

    def envelope(e, name, actor, version, guard):
        return (
            e.get("fictional") is True and e.get("scope") == scope
            and e.get("case_ref") == case and e.get("ref") == ref(name)
            and e.get("version") == version and e.get("actor") == actor
            and type(e.get("minute")) is int and e["minute"] >= 0
            and (not guard or e.get("guard_reviewed") is True)
            and isinstance(e.get("payload"), dict)
        )

    old, new = f["expected_old_map"], f["expected_new_map"]
    crossing, stop, direction = (f[k] for k in ("expected_crossing", "expected_stop", "expected_direction"))
    def payload(name):
        return ev[name]["payload"]

    def proof(name, e):
        p = e["payload"]
        if name == "step-01":
            return p.get("map_version") == old and bool(p.get("landmark"))
        if name == "step-02":
            return p.get("crossing") == crossing and bool(p.get("street_sign")) and p.get("observed_minute") == e["minute"]
        if name == "step-03":
            return p.get("map_version") == old and bool(p.get("start")) and bool(p.get("end")) and p["start"] != p["end"] and p.get("stop_status") in ("ambiguous", "withdrawn")
        if name == "step-04":
            if not recovered or not envelope(recovery, "recovery", "resident", 2, True):
                return False
            r = recovery["payload"]
            sketch = payload("step-03")
            return (
                r.get("prior_sketch_ref") == ref("step-03")
                and r.get("observation_ref") == ref("step-02")
                and r.get("verified_by") == "field-inspector"
                and r.get("stop_number") == stop and r.get("direction") == direction
                and r.get("map_version") == old
                and r.get("start") == sketch["start"] and r.get("end") == sketch["end"]
                and max(ev[k]["minute"] for k in ("step-02", "step-03")) <= recovery["minute"] <= e["minute"]
                and p.get("map_version") == new and p.get("crossing") == crossing
                and p.get("start") == r["start"] and p.get("end") == r["end"]
                and p.get("stop_number") == stop and p.get("direction") == direction
                and p.get("observation_ref") == ref("step-02") and p.get("sketch_ref") == ref("recovery")
            )
        if name == "step-05":
            return (
                p.get("map_version") == new and p.get("crossing") == crossing
                and p.get("draft_ref") == ref("step-04") and p.get("observation_ref") == ref("step-02")
                and p.get("checked_minute") == e["minute"] and p.get("receipt_kind") == "fictional-review-only"
            )
        if name == "step-06":
            return (
                p.get("map_version") == new and p.get("crossing") == crossing
                and p.get("start") == payload("step-04")["start"] and p.get("end") == payload("step-04")["end"]
                and p.get("stop_number") == stop and p.get("direction") == direction
                and p.get("signs_agree") is True and p.get("receipt_ref") == ref("step-05")
            )
        return False

    # Evaluate the exact six-step source graph; this is a fixture assertion, not a generic runtime.
    for t in s["steps"]:
        name = t["id"]
        e = ev.get(name, {})
        if not set(t["needs"]) <= completed:
            continue
        if not envelope(e, name, t["role"], 1, MAPPING[name]["source_guard"]):
            continue
        if any(ev[k]["minute"] > e["minute"] for k in t["needs"]):
            continue
        if proof(name, e):
            completed.add(name)
    blocked = set(MAPPING) - completed
    candidate = None
    if "step-05" in completed:
        # Construct by allowlist, never copy/report private record or metadata.
        candidate = {"crossing": payload("step-05")["crossing"],
                     "check_time_minute": payload("step-05")["checked_minute"]}
    return {"completed": sorted(completed), "blocked": sorted(blocked),
            "minutes": ev["step-06"]["minute"] - ev["step-01"]["minute"] if "step-06" in completed else None,
            "candidate_projection": candidate, "public_release_authorized": False, "native_effect": False}


class ReplayTests(unittest.TestCase):
    def test_mapping(self):
        self.assertEqual(set(SCENARIOS), {f["scenario"] for f in REPLAY["scenarios"]})
        for s in SCENARIOS.values():
            self.assertEqual([t["id"] for t in s["steps"]], list(MAPPING))
            roles = {r["id"]: r["title"] for r in PACK["models"][0]["roles"]}
            for t in s["steps"]:
                m = MAPPING[t["id"]]
                self.assertEqual((t["pattern_ref"], roles[t["role"]], t["needs"]),
                                 ("pattern:" + m["pattern"], m["actor"], m["needs"]))
            self.assertEqual(s["interruption"]["before"], "step-04")

    def test_expected_rehearsals(self):
        for f in REPLAY["scenarios"]:
            with self.subTest(scenario=f["scenario"]):
                before = inspect(f)
                for k, v in f["expected_before_recovery"].items():
                    self.assertEqual(before[k], v)
                self.assertIsNone(before["minutes"])
                self.assertIsNone(before["candidate_projection"])
                after = inspect(f, True)
                for k, v in f["expected_after_recovery"].items():
                    self.assertEqual(after[k], v)
                self.assertEqual(after["minutes"], f["expected_minutes"])
                self.assertEqual(set(after["candidate_projection"]), set(REPLAY["projection"]["allowed_candidate_fields"]))
                self.assertFalse(after["public_release_authorized"])
                self.assertTrue(set(before["completed"]) <= set(after["completed"]))

    def test_negative_step_evidence(self):
        for f in REPLAY["scenarios"]:
            for name in MAPPING:
                for field, value in [("scope", "wrong-scope"), ("case_ref", "wrong-case"), ("ref", "forged-ref"), ("version", 0), ("fictional", False), ("actor", "unassigned-role")]:
                    with self.subTest(scenario=f["scenario"], name=name, field=field):
                        bad = copy.deepcopy(f)
                        bad["evidence"][name][field] = value
                        self.assertIn(name, inspect(bad, True)["blocked"])
                if MAPPING[name]["source_guard"]:
                    bad = copy.deepcopy(f)
                    bad["evidence"][name]["guard_reviewed"] = False
                    self.assertIn(name, inspect(bad, True)["blocked"])

    def test_recovery_rejects_ambiguous_stale_and_foreign_evidence(self):
        for f in REPLAY["scenarios"]:
            for key, value in [("stop_number", "WRONG"), ("direction", "WRONG"), ("prior_sketch_ref", "WRONG"), ("observation_ref", "WRONG"), ("verified_by", "WRONG"), ("map_version", "WRONG")]:
                bad = copy.deepcopy(f)
                bad["interruption"]["recovery_evidence"]["payload"][key] = value
                result = inspect(bad, True)
                self.assertEqual(result["blocked"], ["step-04", "step-05", "step-06"])
                self.assertEqual(result["completed"], ["step-01", "step-02", "step-03"])
            for key, value in [("version", 1), ("scope", "wrong"), ("guard_reviewed", False), ("minute", 1000)]:
                bad = copy.deepcopy(f)
                bad["interruption"]["recovery_evidence"][key] = value
                self.assertIn("step-04", inspect(bad, True)["blocked"])

    def test_missing_observation_does_not_erase_independent_sketch(self):
        for f in REPLAY["scenarios"]:
            bad = copy.deepcopy(f)
            del bad["evidence"]["step-02"]
            self.assertEqual(inspect(bad, True)["completed"], ["step-01", "step-03"])

    def test_wrong_map_or_receipt_or_confirmation_never_completes(self):
        for f in REPLAY["scenarios"]:
            for name, key, val in [("step-04", "sketch_ref", "stale"), ("step-05", "map_version", "stale"), ("step-05", "receipt_kind", "actual"), ("step-06", "signs_agree", False), ("step-06", "receipt_ref", "wrong")]:
                bad = copy.deepcopy(f)
                bad["evidence"][name]["payload"][key] = val
                self.assertIn("step-06", inspect(bad, True)["blocked"])
                self.assertIsNone(inspect(bad, True)["minutes"])

    def test_cross_context_reuse(self):
        a, b, _ = REPLAY["scenarios"]
        bad = copy.deepcopy(a)
        bad["evidence"]["step-02"] = copy.deepcopy(b["evidence"]["step-02"])
        self.assertEqual(inspect(bad, True)["completed"], ["step-01", "step-03"])
        bad = copy.deepcopy(a)
        bad["interruption"]["recovery_evidence"] = copy.deepcopy(b["interruption"]["recovery_evidence"])
        self.assertIn("step-04", inspect(bad, True)["blocked"])

    def test_projection_minimization_and_no_release(self):
        for f in REPLAY["scenarios"]:
            bad = copy.deepcopy(f)
            bad["evidence"]["step-05"]["payload"].update(reporter_name="PRIVATE", reporter_contact="PRIVATE", internal_receipt="PRIVATE")
            result = inspect(bad, True)
            self.assertEqual(result["candidate_projection"], {"crossing": f["expected_crossing"], "check_time_minute": f["evidence"]["step-05"]["minute"]})
            self.assertNotIn("PRIVATE", json.dumps(result))
            self.assertFalse(result["public_release_authorized"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
