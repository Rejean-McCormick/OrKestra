"""W004 case-specific fictional evidence check; not an operational repair engine."""
import copy
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
SCENARIOS = {s["id"]: s for s in PACK["models"][0]["scenarios"]}
MAPPING = {s["local_step"]: s for s in REPLAY["decision_mapping"]}


def inspect(f, recovered=False):
    """Return fixture-only historical checkpoint and closure state.

    A completed D04 denotes the observation was submitted, not that its item
    matched or that repair is accepted. There is no real access or closure.
    """
    s = SCENARIOS[f["scenario"]]
    ev = f["evidence"]
    scope, case, unit = f["scope"], f["case_ref"], f["unit_ref"]
    item, rev, movement = f["expected_item"], f["expected_ticket_version"], f["expected_movement"]
    ref = lambda name: f"{case}:{name}"
    recovery = f["interruption"]["recovery_evidence"]
    done = set()
    log = []
    visit_index = {}
    visits_ok = True
    sequences = set()

    def scoped(e):
        return e.get("fictional") is True and (e.get("scope"), e.get("case_ref"), e.get("unit_ref")) == (scope, case, unit)

    def envelope(e, name, actor, version, guard):
        return (scoped(e) and e.get("ref") == ref(name) and e.get("version") == version
                and e.get("actor") == actor and (not guard or e.get("guard_reviewed") is True)
                and isinstance(e.get("payload"), dict))

    # A visit is an attended encounter, not a booking, cancellation or log revision.
    for e in f["visits"]:
        vref, seq = e.get("ref"), e.get("sequence")
        if (not scoped(e) or not isinstance(vref, str) or not vref.startswith(case + ":visit-")
                or vref in visit_index or type(seq) is not int or seq in sequences
                or seq < f["expected_first_sequence"] or e.get("booking_ref") != ref("booking")
                or e.get("state") not in {"attended", "cancelled"}):
            visits_ok = False
            break
        visit_index[vref] = e
        sequences.add(seq)

    def attended(vref):
        return visits_ok and vref in visit_index and visit_index[vref]["state"] == "attended"

    def common_ticket(p):
        return p.get("ticket_ref") == ref("ticket") and p.get("ticket_version") == rev

    def payload(n):
        return ev[n]["payload"]

    def note_view(note, state):
        # Only allowed fields; do not copy case, unit, ticket, private meeting or access fields.
        return {"item_ref": note["item_ref"], "record_revision": note["record_revision"],
                "movement_checked": note["movement_checked"], "result": note["result"],
                "work_summary": note["work_summary"], "record_state": state}

    def valid_recovery():
        if not recovered or not envelope(recovery, "recovery", "repair-worker", 2, True):
            return False
        r = recovery["payload"]
        n = r.get("corrected_note", {})
        old = payload("step-04")
        if not (r.get("fixture_scope_review") == "allow_this_fixture_only"
                and r.get("joint_revisit_with_tenant") is True
                and r.get("matching_ticket_item") == item and r.get("matching_ticket_version") == rev
                and common_ticket(n) and n.get("item_ref") == item and n.get("record_revision") == 2
                and n.get("supersedes") == ref("step-04") and n.get("movement_checked") == movement
                and n.get("result") == "moves-freely" and n.get("work_summary") == "Fictional joint revisit observation"
                and attended(n.get("visit_ref")) and attended(old.get("visit_ref"))
                and visit_index[n["visit_ref"]]["sequence"] > visit_index[old["visit_ref"]]["sequence"]):
            return False
        if f["scenario"] == "correction":
            refusal = f["interruption"].get("refusal", {})
            if not (scoped(refusal) and refusal.get("actor") == "tenant" and refusal.get("closure_accepted") is False
                    and refusal.get("reason") == "stale-ticket-revision" and attended(refusal.get("visit_ref"))
                    and visit_index[old["visit_ref"]]["sequence"] < visit_index[refusal["visit_ref"]]["sequence"]
                    < visit_index[n["visit_ref"]]["sequence"]):
                return False
        return True

    for t in s["steps"]:
        name = t["id"]
        e = ev.get(name, {})
        if not set(t["needs"]) <= done or not envelope(e, name, t["role"], 1, MAPPING[name]["source_guard"]):
            continue
        p = e["payload"]
        ok = False
        if name == "step-01":
            ok = (common_ticket(p) and p.get("item_ref") == item
                  and bool(p.get("item_label")) and bool(p.get("symptom")) and bool(p.get("visit_window"))
                  and bool(p.get("meeting_point")))
        elif name == "step-02":
            ok = (common_ticket(p) and p.get("booking_ref") == ref("booking")
                  and p.get("visit_window") == payload("step-01")["visit_window"]
                  and p.get("assigned_worker") == "FICTIONAL-ASSIGNED-WORKER"
                  and p.get("first_appointment_sequence") == f["expected_first_sequence"])
        elif name == "step-03":
            ok = (common_ticket(p) and p.get("booking_ref") == ref("booking")
                  and p.get("acknowledged") is True and p.get("meeting_point") == payload("step-01")["meeting_point"])
        elif name == "step-04":
            # Original work note is retained as an identified contradiction, never accepted evidence.
            ok = (p.get("ticket_ref") == ref("ticket") and type(p.get("ticket_version")) is int
                  and p.get("item_ref") == f["expected_disputed_item"]
                  and p.get("ticket_version") == f["expected_disputed_ticket_version"]
                  and (p["item_ref"] != item or p["ticket_version"] != rev)
                  and p.get("record_revision") == 1 and attended(p.get("visit_ref"))
                  and p.get("movement_checked") == movement and p.get("result") == "moves-freely"
                  and p.get("work_summary") == "Fictional work observation submitted")
            if ok:
                log.append(note_view(p, "disputed-historical"))
        elif name == "step-05":
            if valid_recovery():
                n = recovery["payload"]["corrected_note"]
                log.append(note_view(n, "corrected-candidate"))
                ok = (common_ticket(p) and p.get("item_ref") == item and p.get("note_ref") == ref("recovery")
                      and p.get("normal_condition") == f["expected_normal_condition"] and p.get("movement_checked") == movement
                      and p.get("result") == "moves-freely" and p.get("tenant_confirmed") is True
                      and type(p.get("check_sequence")) is int and p["check_sequence"] >= visit_index[n["visit_ref"]]["sequence"])
        if ok:
            done.add(name)

    count = None
    if "step-05" in done:
        count = sum(e["state"] == "attended" and f["expected_first_sequence"] <= e["sequence"] <= payload("step-05")["check_sequence"] for e in visit_index.values())
    return {"completed": sorted(done), "blocked": sorted(set(MAPPING) - done),
            "repair_log_candidate": log, "final_visit_count": count,
            "fixture_tenant_confirmed": "step-05" in done,
            "native_release_authorized": False, "native_effect": False}


class ReplayTests(unittest.TestCase):
    def test_source_mapping(self):
        self.assertEqual(set(SCENARIOS), {f["scenario"] for f in REPLAY["scenarios"]})
        for s in SCENARIOS.values():
            self.assertEqual([t["id"] for t in s["steps"]], list(MAPPING))
            roles = {r["id"]: r["title"] for r in PACK["models"][0]["roles"]}
            for t in s["steps"]:
                m = MAPPING[t["id"]]
                self.assertEqual((t["pattern_ref"], roles[t["role"]], t["needs"]), ("pattern:" + m["pattern"], m["actor"], m["needs"]))
            self.assertEqual(s["interruption"]["before"], "step-05")
            self.assertEqual(s["interruption"]["owner"], "repair-worker")

    def test_recovery_and_visit_measure(self):
        for f in REPLAY["scenarios"]:
            before, after = inspect(f), inspect(f, True)
            for k,v in f["expected_before_recovery"].items():
                self.assertEqual(before[k],v)
            for k,v in f["expected_after_recovery"].items():
                self.assertEqual(after[k],v)
            self.assertIsNone(before["final_visit_count"])
            self.assertFalse(before["fixture_tenant_confirmed"])
            self.assertEqual(after["final_visit_count"],f["expected_visit_count"])
            self.assertTrue(after["fixture_tenant_confirmed"])
            self.assertEqual(after["repair_log_candidate"][0],before["repair_log_candidate"][0])
            self.assertEqual(after["repair_log_candidate"][1]["item_ref"],f["expected_item"])
            self.assertFalse(after["native_release_authorized"])

    def test_scope_actor_version_guard(self):
        for f in REPLAY["scenarios"]:
            for name,m in MAPPING.items():
                for key,value in [("scope","wrong"),("case_ref","wrong"),("unit_ref","wrong"),("ref","wrong"),("actor","wrong"),("version",0),("fictional",False)]:
                    with self.subTest(scenario=f["scenario"],step=name,key=key):
                        bad=copy.deepcopy(f);bad["evidence"][name][key]=value
                        self.assertIn(name,inspect(bad,True)["blocked"])
                if m["source_guard"]:
                    bad=copy.deepcopy(f);bad["evidence"][name]["guard_reviewed"]=False
                    self.assertIn(name,inspect(bad,True)["blocked"])

    def test_recovery_rejects_wrong_item_ticket_visit_and_scope(self):
        for f in REPLAY["scenarios"]:
            for key,value in [("item_ref","wrong"),("ticket_ref","wrong"),("ticket_version",0),("record_revision",1),("supersedes","wrong"),("visit_ref",f["evidence"]["step-04"]["payload"]["visit_ref"]),("result","still-sticks")]:
                bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"]["payload"]["corrected_note"][key]=value
                self.assertEqual(inspect(bad,True)["blocked"],["step-05"])
            for key,value in [("scope","wrong"),("version",1),("guard_reviewed",False)]:
                bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"][key]=value
                self.assertEqual(inspect(bad,True)["blocked"],["step-05"])
            for key,value in [("joint_revisit_with_tenant",False),("fixture_scope_review","denied"),("matching_ticket_item","wrong")]:
                bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"]["payload"][key]=value
                self.assertEqual(inspect(bad,True)["blocked"],["step-05"])

    def test_acceptance_must_match_original_ticket_and_full_motion(self):
        for f in REPLAY["scenarios"]:
            for key,value in [("ticket_ref","wrong"),("item_ref","wrong"),("normal_condition","tray removed"),("result","still-sticks"),("tenant_confirmed",False),("note_ref","old"),("check_sequence",0)]:
                bad=copy.deepcopy(f);bad["evidence"]["step-05"]["payload"][key]=value
                self.assertIn("step-05",inspect(bad,True)["blocked"])
                self.assertIsNone(inspect(bad,True)["final_visit_count"])

    def test_missing_work_note_retains_confirmed_appointment(self):
        for f in REPLAY["scenarios"]:
            bad=copy.deepcopy(f);del bad["evidence"]["step-04"]
            self.assertEqual(inspect(bad,True)["completed"],["step-01","step-02","step-03"])

    def test_visit_count_not_booking_count_or_future_visits(self):
        for f in REPLAY["scenarios"]:
            bad=copy.deepcopy(f)
            future=copy.deepcopy(bad["visits"][-1]);future.update(ref=bad["case_ref"]+":visit-future",sequence=100)
            bad["visits"].append(future)
            self.assertEqual(inspect(bad,True)["final_visit_count"],f["expected_visit_count"])
            bad=copy.deepcopy(f);bad["visits"].append(copy.deepcopy(bad["visits"][0]))
            self.assertIsNone(inspect(bad,True)["final_visit_count"])
            bad=copy.deepcopy(f);bad["visits"][-1]["state"]="cancelled"
            self.assertIn("step-05",inspect(bad,True)["blocked"])

    def test_privacy_repair_log_allowlist(self):
        for f in REPLAY["scenarios"]:
            bad=copy.deepcopy(f)
            for p in (bad["evidence"]["step-01"]["payload"],bad["evidence"]["step-04"]["payload"],bad["interruption"]["recovery_evidence"]["payload"]["corrected_note"]):
                p.update(door_code="PRIVATE-SENTINEL",entry_instructions="PRIVATE-SENTINEL",meeting_point="PRIVATE-SENTINEL")
            # Keep private acknowledged meeting consistent.
            bad["evidence"]["step-03"]["payload"]["meeting_point"]="PRIVATE-SENTINEL"
            result=inspect(bad,True)
            self.assertTrue(result["fixture_tenant_confirmed"])
            for entry in result["repair_log_candidate"]:
                self.assertEqual(set(entry),set(REPLAY["projection"]["repair_log_allowed_fields"]))
            self.assertNotIn("PRIVATE-SENTINEL",json.dumps(result))
            bad["evidence"]["step-04"]["payload"]["item_ref"]="PRIVATE-SENTINEL"
            denied=inspect(bad,True)
            self.assertEqual(denied["repair_log_candidate"],[])
            self.assertIn("step-04",denied["blocked"])

    def test_foreign_context_and_refusal(self):
        a,b,c=REPLAY["scenarios"]
        bad=copy.deepcopy(a);bad["interruption"]["recovery_evidence"]=copy.deepcopy(b["interruption"]["recovery_evidence"])
        self.assertEqual(inspect(bad,True)["blocked"],["step-05"])
        bad=copy.deepcopy(a);bad["visits"]=copy.deepcopy(b["visits"])
        self.assertIn("step-04",inspect(bad,True)["blocked"])
        bad=copy.deepcopy(c);bad["interruption"]["refusal"]["closure_accepted"]=True
        self.assertEqual(inspect(bad,True)["blocked"],["step-05"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
