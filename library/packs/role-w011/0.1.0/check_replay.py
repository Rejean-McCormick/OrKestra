"""R011-specific checks of fictional paper-model fixtures, not a native workflow executor.

No network, external source retrieval, identities, owner grants, or side effects.
Run from any directory using Python 3.11+. This is reviewed test code, not pack payload.
"""
import copy
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
SCENARIOS = {s["id"]: s for s in PACK["models"][0]["scenarios"]}
MAPPING = {m["local_step"]: m for m in REPLAY["decision_mapping"]}
FIXTURES = {f["scenario"]: f for f in REPLAY["scenarios"]}
STEPS = tuple(f"step-{i:02}" for i in range(1, 7))


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def paper_route_valid(grid, path):
    """Check a tiny paper-grid drawing; not construction or real access advice."""
    if not isinstance(path, list) or not path:
        return False
    if not all(isinstance(c, list) and len(c) == 2 and all(type(v) is int for v in c) for c in path):
        return False
    if path[0] != grid["start"] or path[-1] != grid["target"] or grid["door"] not in path:
        return False
    if any(not (0 <= c[0] < grid["size"][0] and 0 <= c[1] < grid["size"][1]) or c in grid["closed_cells"] for c in path):
        return False
    return all(abs(a[0]-b[0]) + abs(a[1]-b[1]) == 1 for a, b in zip(path, path[1:]))


def inspect(fixture, recovered=False):
    """Inspect the fixed W011 rehearsal, not a general task or authorization engine."""
    g = fixture["paper_grid"]
    e = fixture["evidence"]
    r = fixture["interruption"]["recovery_evidence"]
    scope = fixture["scope"]
    rev = g["current_revision"]
    scenario = SCENARIOS[fixture["scenario"]]
    completed = []
    hints = None
    for step in scenario["steps"]:
        sid = step["id"]
        v = e.get(sid, {})
        # Exact fixture identity and actor; learners cannot self-certify peer tests.
        if (v.get("fictional") is not True or v.get("scope") != scope
                or v.get("actor") != step["role"] or v.get("fixture_id") != fixture["scenario"]+":"+sid
                or v.get("revision") != (rev if sid in STEPS[4:] else "history")
                or not set(step["needs"]).issubset(completed)
                or (MAPPING[sid]["source_guard"] and v.get("guard_reviewed") is not True)):
            continue
        payload = v.get("payload")
        if sid == STEPS[0]:
            ok = payload == {"old_path": g["old_path"], "marked_endpoint": g["old_path"][-1]}
        elif sid == STEPS[1]:
            ok = payload == {"door": g["door"], "target": g["target"]}
        elif sid == STEPS[2]:
            ok = payload == {"blocked_old_endpoint": g["old_path"][-1], "new_door": g["door"]} and g["old_path"][-1] in g["closed_cells"]
        elif sid == STEPS[3]:
            ok = payload == {"proposed_path": g["trial_path"], "revision": fixture.get("withdrawn_revision", "draft-v1")} and not paper_route_valid(g, g["trial_path"])
        elif sid == STEPS[4]:
            trial = fixture["partner_trial"]
            refusal = fixture.get("refusal")
            if refusal is not None and (refusal != {"scope": scope, "revision": fixture["withdrawn_revision"], "actor": "classmate", "status": "refused-stale", "native_effect": False}
                                        or refusal["revision"] == rev):
                continue
            if not (recovered and r.get("fictional") is True and r.get("reviewed") is True
                    and r.get("scope") == scope and r.get("revision") == rev
                    and r.get("actor") == scenario["interruption"]["owner"]
                    and r.get("path") == g["corrected_path"] and paper_route_valid(g, r["path"])):
                continue
            events = trial.get("hint_events")
            ok = (payload == trial and trial.get("fictional") is True and trial.get("scope") == scope
                  and trial.get("revision") == rev and trial.get("actor") == "classmate"
                  and trial.get("arrived") is True and trial.get("visited") == r["path"]
                  and isinstance(events, list) and all(isinstance(h, dict) and set(h) == {"at", "kind"}
                      and h["at"] in trial["visited"] and h["kind"] == "spoken-legend-hint" for h in events))
            if ok:
                hints = len(events)
                if scope == "classroom-b12" and hints != 0:
                    ok = False  # source D05 proof explicitly requires no hint
        else:
            ok = (isinstance(payload, dict) and payload.get("drawing_revision") == rev
                  and payload.get("drawing") == g["corrected_path"] and bool(payload.get("explanation"))
                  and hints is not None)
        if ok:
            completed.append(sid)
    return {"completed": completed, "blocked": [s for s in STEPS if s not in completed],
            "hint_count": hints if STEPS[4] in completed else None, "native_effect": False}


def classroom_projection(fixture, requested_scope, requested_revision, audience, recovered):
    """Fixed fixture preview of class-visible fields, never a real access decision."""
    if (audience != "fictional-classmates" or requested_scope != fixture["scope"]
            or requested_revision != fixture["paper_grid"]["current_revision"]
            or inspect(fixture, recovered)["blocked"]):
        return {}
    payload = fixture["evidence"]["step-06"]["payload"]
    return {key: copy.deepcopy(payload[key]) for key in REPLAY["projection"]["allowed_class_fields"]}


def feedback_projection(f, source_scope, revision, recipient, audience):
    """Separate individual feedback fixture; no permission or publication receipt."""
    ref = f["candidate_reference"]
    if not (audience == "fictional-individual" and recipient == f["recipient"]
            and source_scope == f["source_scope"] == ref["scope"]
            and revision == f["current_revision"] == ref["revision"]
            and revision != f["withdrawn_revision"] and ref["reviewed"] is True and ref["fictional"] is True):
        return {}
    return {"drawing_revision": revision, "individual_feedback": f["individual_feedback"]}


def inspect_feedback(f, recovered=False):
    """Inspect only the fixed private-feedback rehearsal and its successor reference."""
    completed = ["inspect-drawing"]
    if recovered and feedback_projection(f, f["source_scope"], f["current_revision"], f["recipient"], "fictional-individual"):
        completed.append("return-feedback")
        if f.get("acknowledgement"):
            completed.append("respond")
    return {"completed": completed, "blocked": [x for x in ("inspect-drawing", "return-feedback", "respond") if x not in completed], "native_effect": False}


class R011Checks(unittest.TestCase):
    def test_exact_source_graph(self):
        self.assertEqual([MAPPING[s]["native_decision"] for s in STEPS], ["D01","D02","D03","D04","D05","D06"])
        self.assertEqual([MAPPING[s]["pattern"] for s in STEPS], ["M31","M17","M06","M42","M32","M56"])
        self.assertEqual([MAPPING[s]["source_guard"] for s in STEPS], [False]*4+[True]*2)
        self.assertEqual(REPLAY["source_exception"]["native_before"], "D05")
        self.assertEqual(REPLAY["source_exception"]["pattern"], "M20")
        for scenario in SCENARIOS.values():
            for step in scenario["steps"]:
                m=MAPPING[step["id"]]
                self.assertEqual(step["pattern_ref"], "pattern:"+m["pattern"])
                self.assertEqual(step["needs"], m["needs"])
                self.assertEqual(step["role"], {"Classmate":"classmate","Primary school pupil, age 8":"primary-school-pupil-age-8"}[m["actor"]])

    def test_hold_recovery_measure(self):
        for f in FIXTURES.values():
            with self.subTest(scenario=f["scenario"]):
                before = inspect(f)
                self.assertEqual(before["completed"], f["expected_before_recovery"]["retained"])
                self.assertEqual(before["blocked"], f["expected_before_recovery"]["blocked"])
                self.assertIsNone(before["hint_count"])
                after = inspect(f, True)
                self.assertEqual(after["completed"], f["expected_after_recovery"]["completed"])
                self.assertFalse(after["blocked"])
                self.assertEqual(after["hint_count"], f["expected_after_recovery"]["hint_count"])
                self.assertFalse(after["native_effect"])

    def test_invalid_drawing_and_forged_recovery(self):
        for f in FIXTURES.values():
            for field, value in [("reviewed", False), ("scope", "another-scope"), ("revision", "stale"),
                                 ("fictional", False), ("path", f["paper_grid"]["trial_path"]), ("actor", "classmate")]:
                with self.subTest(scenario=f["scenario"], field=field):
                    n=copy.deepcopy(f); n["interruption"]["recovery_evidence"][field]=value
                    self.assertEqual(inspect(n, True)["blocked"], list(STEPS[4:]))
            self.assertFalse(paper_route_valid(f["paper_grid"], f["paper_grid"]["old_path"]))
            self.assertFalse(paper_route_valid(f["paper_grid"], f["paper_grid"]["trial_path"]))
            self.assertTrue(paper_route_valid(f["paper_grid"], f["paper_grid"]["corrected_path"]))

    def test_guard_actor_and_version(self):
        for f in FIXTURES.values():
            for sid in STEPS[4:]:
                for field, value in [("guard_reviewed", False), ("scope","other"), ("revision","withdrawn"),
                                     ("actor","wrong-actor"), ("fictional",False), ("fixture_id","forged")]:
                    with self.subTest(scenario=f["scenario"], step=sid, field=field):
                        n=copy.deepcopy(f); n["evidence"][sid][field]=value
                        self.assertIn(sid,inspect(n, True)["blocked"])

    def test_partner_trials(self):
        f=FIXTURES["original"]
        for field,value in [("visited",f["paper_grid"]["trial_path"]),("arrived",False),
                            ("hint_events",[{"at":[1,2],"kind":"spoken-legend-hint"}]),("revision","plan-a")]:
            with self.subTest(field=field):
                n=copy.deepcopy(f); n["partner_trial"][field]=value; n["evidence"]["step-05"]["payload"]=n["partner_trial"]
                self.assertIn("step-05",inspect(n,True)["blocked"])

    def test_correction_preserves_unrelated_attempt(self):
        f=copy.deepcopy(FIXTURES["correction"]); independent=f["independent_attempt_sha256"]
        self.assertEqual(digest(f["independent_attempt"]),independent)
        self.assertEqual(inspect(f)["blocked"],list(STEPS[4:]))
        self.assertFalse(inspect(f,True)["blocked"])
        self.assertEqual(digest(f["independent_attempt"]),independent)
        f["partner_trial"]["revision"]="plan-c2"; f["evidence"]["step-05"]["payload"]=f["partner_trial"]
        self.assertEqual(inspect(f,True)["blocked"],list(STEPS[4:]))
        self.assertEqual(digest(f["independent_attempt"]),independent)

    def test_classroom_scope_and_revision_projection(self):
        for f in FIXTURES.values():
            scope=f["scope"]; rev=f["paper_grid"]["current_revision"]
            allowed=classroom_projection(f,scope,rev,"fictional-classmates",True)
            self.assertEqual(set(allowed),set(REPLAY["projection"]["allowed_class_fields"]))
            self.assertFalse(set(allowed)&set(f["private"]))
            self.assertEqual(allowed["drawing"],f["paper_grid"]["corrected_path"])
            for args in [(scope,rev,"fictional-classmates",False),("different-scope",rev,"fictional-classmates",True),(scope,"withdrawn","fictional-classmates",True),(scope,rev,"public",True)]:
                self.assertEqual(classroom_projection(f,*args),{})

    def test_individual_feedback_boundary(self):
        f=copy.deepcopy(REPLAY["feedback_fixture"])
        args=(f["source_scope"],f["current_revision"],f["recipient"],"fictional-individual")
        self.assertEqual(set(feedback_projection(f,*args)),set(REPLAY["projection"]["allowed_individual_fields"]))
        for bad in [("museum-workshop",*args[1:]),(args[0],"plan-c2",*args[2:]),(*args[:2],"another-learner",args[3]),(*args[:3],"fictional-classmates")]:
            self.assertEqual(feedback_projection(f,*bad),{})
        f["candidate_reference"]["revision"]="plan-c2"
        self.assertEqual(feedback_projection(f,*args),{})
        self.assertFalse(REPLAY["projection"]["public_release_authorized"])
        current=REPLAY["feedback_fixture"]
        self.assertEqual(inspect_feedback(current)["completed"],current["expected_before"])
        self.assertEqual(inspect_feedback(current)["blocked"],current["expected_blocked"])
        self.assertEqual(inspect_feedback(current,True)["completed"],current["expected_after"])
        self.assertFalse(inspect_feedback(current,True)["blocked"])
        self.assertEqual(inspect_feedback(f,True)["blocked"],current["expected_blocked"])


    def test_source_and_overlay_pins(self):
        root=ROOT.parents[3]
        b=json.loads((ROOT/"bindings.json").read_text())
        self.assertEqual(hashlib.sha256((ROOT/"pack.json").read_bytes()).hexdigest(),b["pack_sha256"])
        self.assertEqual(hashlib.sha256((root/"library/upstream/index.json").read_bytes()).hexdigest(),PACK["upstream_sha256"])
        self.assertEqual(hashlib.sha256((root/"library/ecosystem/catalog.json").read_bytes()).hexdigest(),b["ecosystem_sha256"])
        for c in json.loads((ROOT/"assembly.json").read_text())["contexts"]:
            self.assertEqual(c["pack_sha256"],b["pack_sha256"])
            self.assertEqual(c["bindings_sha256"], hashlib.sha256((ROOT/"bindings.json").read_bytes()).hexdigest())


if __name__ == "__main__":
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(R011Checks)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    if result.wasSuccessful():
        print(json.dumps({"assignment":"R011","status":"pass","test_methods":result.testsRun,"scenarios":{name:inspect(f,True) for name,f in FIXTURES.items()},"native_effect":False},indent=2))
    raise SystemExit(not result.wasSuccessful())
