"""Offline assertions over the fixed W041 fictional evidence; not a workflow runtime."""
from copy import deepcopy
from datetime import datetime, timedelta
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
MAP = {m["local_step"]: m for m in REPLAY["decision_mapping"]}
FIXTURES = REPLAY["scenarios"]


def time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def notice_usable(notice, booking, city_scope, expected_version):
    """Assert only the fixture's access evidence, not public or owner authorization."""
    return (
        notice.get("fictional") is True
        and notice.get("issuer") == "city-street-coordinator"
        and notice.get("scope") == city_scope
        and notice.get("version") == expected_version
        and notice.get("mode") == "truck"
        and notice.get("status") == "active"
        and notice.get("block") == booking["order"]["block"]
        and notice.get("entrance") == booking["order"]["entrance"]
        and time(notice["issued_at"]) <= time(notice["reopens_at"])
    )


def expected_slot(booking, notice):
    """Calculate the earliest complete fictional unloading interval from declared windows."""
    duration = timedelta(minutes=booking["unload_minutes"])
    candidates = []
    for w in booking["staffing_schedule"]:
        start = max(time(w["start"]), time(notice["reopens_at"]))
        end = start + duration
        if w["staff_count"] >= 2 and end <= min(time(w["end"]), time(booking["closing_at"])):
            candidates.append((start, end))
    if not candidates:
        return None
    start, end = min(candidates)
    return dict(start=start.isoformat().replace("+00:00", "Z"),
                end=end.isoformat().replace("+00:00", "Z"), entrance=booking["order"]["entrance"],
                block=booking["order"]["block"], access_version=notice["version"],
                case_id=booking["case_id"])


def fixture_projection(notice, booking, city_scope, version, *, reviewed=False):
    """A synthetic allowlist diagnostic. No public publication, no grant, no network."""
    if not reviewed or not notice_usable(notice, booking, city_scope, version):
        return {}
    return {k: notice[k] for k in REPLAY["projection"]["allowed_candidate_fields"]}


def inspect(fixture, recovered=False):
    """Check the six declared checkpoints against fixture evidence; no owner execution."""
    case, scope, city = fixture["case_id"], fixture["scope"], fixture["city_scope"]
    booking, notices, evidence = (fixture[k] for k in ("private_booking", "access_notices", "evidence"))
    current = notices["recovery" if recovered else "interruption"]
    completed = []
    def verified(sid, expected_scope):
        e = evidence[sid]
        m = MAP[sid]
        return (set(m["needs"]) <= set(completed) and e.get("fictional") is True
                and e.get("case_id") == case and e.get("scope") == expected_scope
                and e.get("version") == 1 and e.get("actor") == m["actor"]
                and all(time(e["recorded_at"]) >= time(evidence[dep]["recorded_at"]) for dep in m["needs"])
                and (not m["source_guard"] or e.get("guard_reviewed") is True))
    if verified("step-01", scope) and booking["scope"] == scope and booking["case_id"] == case and evidence["step-01"]["value"] == booking["order"]:
        completed.append("step-01")
    if verified("step-02", city) and evidence["step-02"]["value"] == notices["initial"] and notice_usable(notices["initial"], booking, city, 1):
        completed.append("step-02") # Historical review remains; does NOT authorize using stale notice.
    if verified("step-03", scope) and evidence["step-03"]["value"] == booking["staffing_schedule"]:
        completed.append("step-03")
    usable = (recovered and notice_usable(current, booking, city, 3)
              and current.get("supersedes_version") == notices["interruption"]["version"]
              and time(current["issued_at"]) > time(notices["interruption"]["issued_at"])
              and fixture["interruption"]["recovery_evidence"] == current)
    slot = expected_slot(booking, current) if usable else None
    if verified("step-04", scope) and slot is not None and time(evidence["step-04"]["recorded_at"]) >= time(current["issued_at"]) and evidence["step-04"]["value"] == slot:
        completed.append("step-04")
    receipt = evidence["step-05"]["value"]
    if verified("step-05", scope) and receipt.get("status") == "accepted" and receipt.get("id") and all(receipt.get(k)==v for k,v in (slot or {}).items()) and time(current["issued_at"]) <= time(receipt["issued_at"]) <= time(slot["start"]):
        completed.append("step-05")
    calendar = evidence["step-06"]["value"]
    if verified("step-06", scope) and calendar == {"receipt_id":receipt["id"],"slot":slot,"status":"verified"}:
        completed.append("step-06")
    return {"completed":completed,"blocked":[s for s in MAP if s not in completed],
            "booking_status":"fixture-confirmed" if "step-06" in completed else "pending",
            "current_access_usable":bool(usable),
            "minutes":int((time(receipt["issued_at"])-time(current["issued_at"])).total_seconds()/60) if "step-06" in completed else None,
            "native_effect":False}


class ReplayTests(unittest.TestCase):
    def test_source_graph(self):
        models = PACK["models"]
        self.assertEqual([m["native_decision"] for m in MAP.values()], ["D01","D02","D03","D04","D05","D06"])
        self.assertEqual(REPLAY["source_exception"]["pattern"], "M38")
        self.assertEqual(REPLAY["source_exception"]["native_before"],"D04")
        for scenario in models[0]["scenarios"]:
            self.assertEqual(scenario["interruption"]["before"],"step-04")
            for step in scenario["steps"]:
                m = MAP[step["id"]]
                self.assertEqual(step["pattern_ref"],"pattern:"+m["pattern"])
                self.assertEqual(step["needs"],m["needs"])
                self.assertEqual(step["role"],m["actor"].lower().replace(" ","-"))

    def test_before_and_after_each_case(self):
        for f in FIXTURES:
            with self.subTest(case=f["scenario"]):
                a, b = inspect(f), inspect(f, recovered=True)
                before, after = f["expected_before_recovery"], f["expected_after_recovery"]
                self.assertEqual(a["completed"],before["retained"])
                self.assertEqual(a["blocked"],before["blocked"])
                self.assertEqual(a["booking_status"],before["booking_status"])
                self.assertFalse(a["current_access_usable"])
                self.assertEqual(b["completed"],after["completed"])
                self.assertEqual(b["blocked"],[])
                self.assertEqual(b["booking_status"],after["booking_status"])
                self.assertEqual(b["minutes"],after["minutes_from_restored_access_notice_to_receipt"])
                self.assertEqual(expected_slot(f["private_booking"],f["access_notices"]["recovery"]),after["slot"])
                self.assertFalse(b["native_effect"])

    def test_refusal_history(self):
        f=next(f for f in FIXTURES if f["scenario"]=="correction")
        refusal=f["refusal_history"]
        self.assertEqual(refusal["status"],"refused")
        self.assertEqual(refusal["scope"],f["scope"])
        self.assertEqual(refusal["case_id"],f["case_id"])
        self.assertEqual(refusal["access_version"],1)
        self.assertNotIn("booking_id",refusal)
        self.assertLess(time(refusal["recorded_at"]),time(f["access_notices"]["recovery"]["issued_at"]))
        self.assertEqual(inspect(f)["booking_status"],"pending")
        self.assertEqual(inspect(f,True)["booking_status"],"fixture-confirmed")

    def test_guard_and_context_rejection(self):
        for f in FIXTURES:
            for sid,m in MAP.items():
                with self.subTest(case=f["scenario"],step=sid):
                    for key,value in [("scope","unrelated-context"),("case_id","unrelated-case"),("version",2),("actor","unqualified-actor"),("fictional",False)] + ([("guard_reviewed",False)] if m["source_guard"] else []):
                        bad=deepcopy(f); bad["evidence"][sid][key]=value
                        self.assertIn(sid,inspect(bad,True)["blocked"])
        self.assertEqual(len({f["scope"] for f in FIXTURES}),3)
        self.assertEqual(len({f["city_scope"] for f in FIXTURES}),3)

    def test_invalid_recovery(self):
        for f in FIXTURES:
            for key,val in [("mode","pedestrian"),("scope","another-city"),("version",2),("status","withdrawn"),("entrance","wrong-gate"),("block","wrong-block"),("issuer","shopkeeper"),("supersedes_version",1),("issued_at","2030-01-01T00:00:00Z")]:
                with self.subTest(case=f["scenario"],key=key):
                    bad=deepcopy(f)
                    bad["access_notices"]["recovery"][key]=val
                    bad["interruption"]["recovery_evidence"]=bad["access_notices"]["recovery"]
                    self.assertEqual(inspect(bad,True)["blocked"],["step-04","step-05","step-06"])
                    self.assertIn("step-03",inspect(bad,True)["completed"])

    def test_full_slot_and_refusal(self):
        for f in FIXTURES:
            for field,val in [("start","2031-01-01T00:00:00Z"),("access_version",1),("end","2031-01-01T00:00:00Z"),("entrance","wrong-gate")]:
                bad=deepcopy(f); bad["evidence"]["step-04"]["value"][field]=val
                self.assertIn("step-04",inspect(bad,True)["blocked"])
            bad=deepcopy(f)
            for window in bad["private_booking"]["staffing_schedule"]: window["staff_count"]=1
            bad["evidence"]["step-03"]["value"]=bad["private_booking"]["staffing_schedule"]
            self.assertEqual(inspect(bad,True)["blocked"],["step-04","step-05","step-06"])
            for field,val in [("status","refused"),("case_id","other-case"),("access_version",1),("entrance","wrong-gate"),("issued_at","2030-01-01T00:00:00Z")]:
                bad=deepcopy(f); bad["evidence"]["step-05"]["value"][field]=val
                self.assertEqual(inspect(bad,True)["blocked"],["step-05","step-06"])
            bad=deepcopy(f); bad["evidence"]["step-06"]["value"]["receipt_id"]="wrong-receipt"
            self.assertEqual(inspect(bad,True)["blocked"],["step-06"])

    def test_city_model_projection(self):
        f=FIXTURES[0]; n=f["access_notices"]["recovery"]; b=f["private_booking"]
        city=PACK["models"][1]
        self.assertEqual(city["id"],"access-notice")
        self.assertEqual(city["scenarios"][0]["id"],REPLAY["city_model_fixture"]["scenario"])
        for case in FIXTURES:
            projected=fixture_projection(case["access_notices"]["recovery"],case["private_booking"],case["city_scope"],3,reviewed=True)
            self.assertEqual(set(projected),set(REPLAY["projection"]["allowed_candidate_fields"]))
            self.assertFalse(set(projected)&set(REPLAY["projection"]["private_fields"]))
            self.assertEqual(fixture_projection(case["access_notices"]["interruption"],case["private_booking"],case["city_scope"],2,reviewed=True),{})
        self.assertEqual(fixture_projection(n,b,f["city_scope"],3),{})
        self.assertEqual(fixture_projection(n,b,"pantry-city",3,reviewed=True),{})
        self.assertEqual(fixture_projection(n,b,f["city_scope"],1,reviewed=True),{})
        self.assertEqual(fixture_projection(n,FIXTURES[1]["private_booking"],f["city_scope"],3,reviewed=True),{})
        # Even if a mislabeled source includes private fields, the fixture never projects them.
        self.assertNotIn("driver_contact",fixture_projection({**n,"driver_contact":"SYNTHETIC-PRIVATE"},b,f["city_scope"],3,reviewed=True))
        self.assertFalse(REPLAY["projection"]["public_release_authorized"])
        self.assertEqual(REPLAY["city_model_fixture"]["before"],["query-gate"])
        self.assertEqual(REPLAY["city_model_fixture"]["after"],["query-gate","review-notice"])


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps({"assignment":"R041","fixture_checks":result.testsRun,"scenarios":3,
                      "city_model_fixture":1,"status":"pass","native_effect":False,
                      "minutes":{f["scenario"]:inspect(f,True)["minutes"] for f in FIXTURES}}))
