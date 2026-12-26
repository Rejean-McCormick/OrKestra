"""Verify fictional W049 hall turnover records only; no physical work, access or publication."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
SCENARIOS = {s["id"]: s for s in PACK["models"][0]["scenarios"]}
FIXTURES = {f["scenario"]: f for f in REPLAY["scenarios"]}
IDS = [f"step-0{i}" for i in range(1, 7)]
ROLES = ["cleaner", "building-attendant", "cleaner", "cleaner", "choir-organizer", "cleaner"]
AREAS = ["turnover", "custody", "turnover", "turnover", "organizer", "custody"]
PATTERNS = ["M40", "M35", "M15", "M19", "M36", "M59"]
NEEDS = [[], [IDS[0]], [IDS[0]], IDS[1:3], [IDS[3]], [IDS[4]]]
GUARDS = [False, True, False, False, True, True]


def scoped(obj, f, area):
    return (isinstance(obj, dict) and obj.get("fictional") is True
            and obj.get("organization_scope") == f["organization_scope"]
            and obj.get("scope") == f["organization_scope"] + "-" + area)


def matches(obj, **expected):
    return all(obj.get(k) == v for k, v in expected.items())


def booking_matches(obj, f):
    e = f["initial"]["event"]
    return matches(obj, booking_ref=e["booking_ref"], hall_ref=e["hall_ref"])


def valid_step(f, i):
    s = SCENARIOS[f["scenario"]]["steps"][i]
    e = f["evidence"][IDS[i]]
    return (matches(s, id=IDS[i], role=ROLES[i], pattern_ref="pattern:" + PATTERNS[i],
                    needs=NEEDS[i], scope=f["organization_scope"] + "-" + AREAS[i])
            and scoped(e, f, AREAS[i]) and matches(e, decision=IDS[i], role=ROLES[i],
                pattern_ref="pattern:" + PATTERNS[i], source_guard=GUARDS[i])
            and bool(e["evidence_ref"]) and (not GUARDS[i] or e.get("reviewed") is True))


def valid_request(f):
    e, q = f["initial"]["event"], f["access_request"]
    return (scoped(e, f, "calendar") and scoped(q, f, "turnover") and booking_matches(q, f)
            and matches(q, key_hook_status="empty", needed_by_minute=e["event_start_minute"])
            and f["initial"]["key_hook_status"] == "empty" and f["initial"]["key_receipts"] == []
            and bool(q["request_ref"]) and bool(q["cleaner_ref"])
            and 0 <= q["requested_at_minute"] < q["needed_by_minute"])


def valid_issue(f):
    """Verify exact reviewed assignment and attendant issue; no credential or access code."""
    q, a, i = f["access_request"], f["assignment"], f["key_issue"]
    fields = {"fictional","organization_scope","scope","request_ref","assignment_ref","assignment_revision",
              "booking_ref","hall_ref","cleaner_ref","attendant_ref","issuer_role","issue_ref","key_ref",
              "key_kind","reviewed","status","minute"}
    if not (scoped(a, f, "custody") and scoped(i, f, "custody") and booking_matches(a, f) and booking_matches(i, f)
            and matches(a, cleaner_ref=q["cleaner_ref"], valid=True)
            and bool(a["assignment_ref"]) and bool(a["reviewed_by"])
            and type(a["revision"]) is int and a["revision"] > 0
            and matches(i, request_ref=q["request_ref"], assignment_ref=a["assignment_ref"], assignment_revision=a["revision"],
                        cleaner_ref=q["cleaner_ref"], attendant_ref=a["reviewed_by"], issuer_role="building-attendant",
                        key_kind="fictional opaque receipt reference only; not a credential",
                        reviewed=True, status="issued-to-assigned-cleaner")
            and set(i) == fields and bool(i["issue_ref"]) and bool(i["key_ref"])
            and q["requested_at_minute"] < a["minute"] < i["minute"]):
        return False
    refused = f["refused_access"]
    if f["scenario"] == "transfer":
        return (scoped(refused, f, "custody") and matches(refused, booking_ref=q["booking_ref"],
                cleaner_ref=q["cleaner_ref"], decision="denied", reviewed_by=a["reviewed_by"],
                reason="assignment-hall-mismatch")
                and refused["hall_ref"] != q["hall_ref"] and refused["assignment_ref"] != a["assignment_ref"]
                and q["requested_at_minute"] < refused["minute"] < a["minute"])
    return refused is None


def valid_preparation(f):
    """Outside-only preparation has no key-issue prerequisite."""
    e, q, plan, prep = f["initial"]["event"], f["access_request"], f["seating_plan"], f["corridor_prep"]
    rows = plan["chair_rows"]
    return (scoped(plan, f, "turnover") and scoped(prep, f, "turnover")
            and booking_matches(plan, f) and booking_matches(prep, f)
            and matches(plan, plan_revision=e["plan_revision"])
            and isinstance(rows, list) and bool(rows) and all(type(x) is int and x > 0 for x in rows)
            and sum(rows) == plan["chair_count"] and bool(plan["clear_floor_area"])
            and matches(prep, cleaner_ref=q["cleaner_ref"], plan_revision=plan["plan_revision"],
                        cart_ready=True, prepared_outside=True, no_hall_entry=True, chair_rows=rows)
            and q["requested_at_minute"] < plan["minute"] <= prep["minute"]
            and plan == f["retained_independent"]["seating_plan"]
            and prep == f["retained_independent"]["corridor_prep"])


def valid_reset(f):
    plan, reset, prep, i = f["seating_plan"], f["reset"], f["corridor_prep"], f["key_issue"]
    return (valid_issue(f) and valid_preparation(f) and scoped(reset, f, "turnover") and booking_matches(reset, f)
            and matches(reset, cleaner_ref=prep["cleaner_ref"], issue_ref=i["issue_ref"], plan_revision=plan["plan_revision"],
                        completed_items=["prior-event-tables-cleared","room-reset-recorded","requested-chair-rows-recorded"],
                        chair_rows=plan["chair_rows"], chair_count=plan["chair_count"], blocked_area=plan["clear_floor_area"])
            and bool(reset["reset_ref"]) and reset["minute"] > max(i["minute"],prep["minute"])
            and reset == f["retained_independent"]["reset"])


def valid_collection(f, receipt):
    it = f["interruption"]
    found, issue, reset = it["tagged_property"], f["key_issue"], f["reset"]
    return (scoped(found, f, "custody") and booking_matches(found, f)
            and matches(found, reported_by=reset["cleaner_ref"], location=reset["blocked_area"],
                        tagged_for_attendant=True)
            and bool(found["property_tag"]) and found["minute"] > reset["minute"]
            and scoped(receipt, f, "custody") and booking_matches(receipt, f)
            and matches(receipt, property_tag=found["property_tag"], collector_ref=issue["attendant_ref"],
                        collector_role="building-attendant", status="collected-by-attendant")
            and bool(receipt["receipt_ref"]) and receipt["minute"] > found["minute"])


def valid_recovery(f):
    it, e, plan, reset = f["interruption"], f["initial"]["event"], f["seating_plan"], f["reset"]
    found, receipt, recheck = it["tagged_property"], it["collection_receipt"], it["joint_recheck"]
    if not (valid_reset(f) and matches(it, before=IDS[4], owner="cleaner", pattern_ref="pattern:M41")
            and valid_collection(f, receipt)
            and scoped(recheck, f, "organizer") and booking_matches(recheck, f)
            and matches(recheck, organizer_ref=e["organizer_ref"], cleaner_ref=reset["cleaner_ref"],
                        plan_revision=plan["plan_revision"], reset_ref=reset["reset_ref"],
                        property_receipt=receipt["receipt_ref"], property_tag=found["property_tag"],
                        rechecked_area=plan["clear_floor_area"], area_clear=True,
                        chair_rows=plan["chair_rows"], chair_count=plan["chair_count"])
            and bool(recheck["recheck_ref"]) and recheck["minute"] > receipt["minute"]):
        return False
    wrong, declined = it["candidate_wrong_receipt"], it["declined_walkthrough"]
    if f["scenario"] == "correction":
        return (scoped(wrong, f, "custody") and booking_matches(wrong, f)
                and matches(wrong, collector_ref=f["key_issue"]["attendant_ref"], collector_role="building-attendant")
                and wrong["property_tag"] != found["property_tag"] and wrong["receipt_ref"] != receipt["receipt_ref"]
                and not valid_collection(f, wrong)
                and scoped(declined, f, "organizer") and booking_matches(declined, f)
                and matches(declined, organizer_ref=e["organizer_ref"], plan_revision=plan["plan_revision"],
                            reset_ref=reset["reset_ref"], decision="declined",
                            reason="property-receipt-tag-mismatch-and-area-not-rechecked")
                and found["minute"] < wrong["minute"] < declined["minute"] < receipt["minute"])
    return wrong is None and declined is None


def valid_acceptance(f):
    e, plan, reset = f["initial"]["event"], f["seating_plan"], f["reset"]
    recheck, a = f["interruption"]["joint_recheck"], f["organizer_acceptance"]
    return (valid_recovery(f) and scoped(a, f, "organizer") and booking_matches(a, f)
            and matches(a, organizer_ref=e["organizer_ref"], plan_revision=plan["plan_revision"],
                        reset_ref=reset["reset_ref"], recheck_ref=recheck["recheck_ref"],
                        decision="accepted", chair_count=plan["chair_count"], area_clear=True, reviewed=True)
            and bool(a["acceptance_ref"]) and a["minute"] > recheck["minute"])


def valid_return_and_handover(f):
    a, i, reset = f["organizer_acceptance"], f["key_issue"], f["reset"]
    returns, h = f["key_returns"], f["signed_handover"]
    if not (valid_acceptance(f) and len(returns) == 1):
        return False
    r = returns[0]
    fields = {"fictional","organization_scope","scope","booking_ref","hall_ref","cleaner_ref","attendant_ref",
              "issue_ref","key_ref","return_ref","status","acceptance_ref","minute","reviewed"}
    return (scoped(r, f, "custody") and booking_matches(r, f)
            and matches(r, cleaner_ref=i["cleaner_ref"], attendant_ref=i["attendant_ref"],
                        issue_ref=i["issue_ref"], key_ref=i["key_ref"], status="returned-to-attendant",
                        acceptance_ref=a["acceptance_ref"], reviewed=True)
            and set(r) == fields and bool(r["return_ref"]) and r["return_ref"] != i["issue_ref"]
            and r["minute"] > a["minute"]
            and scoped(h, f, "turnover") and booking_matches(h, f)
            and matches(h, acceptance_ref=a["acceptance_ref"], return_ref=r["return_ref"],
                        reset_ref=reset["reset_ref"], signed_in_fixture=True, cleaner_ref=i["cleaner_ref"],
                        organizer_ref=a["organizer_ref"], status="accepted-turnover-key-returned")
            and bool(h["handover_ref"]) and h["minute"] > r["minute"])


def replay(f, *, access_verified=True, recovered=False):
    """Evidence dependency evaluation, not a workflow execution or permission engine."""
    checks = [lambda: valid_request(f), lambda: access_verified and valid_issue(f),
              lambda: valid_preparation(f), lambda: valid_reset(f),
              lambda: recovered and valid_acceptance(f), lambda: valid_return_and_handover(f)]
    done = []
    for idx, sid in enumerate(IDS):
        if set(NEEDS[idx]) <= set(done) and valid_step(f, idx) and checks[idx]():
            done.append(sid)
    handover = IDS[5] in done
    return {"completed": done, "blocked": [x for x in IDS if x not in done],
            "handover": handover, "key_returns": 1 if handover else 0,
            "chair_count": f["reset"]["chair_count"] if IDS[3] in done else None,
            "minutes_to_handover": f["signed_handover"]["minute"]-f["access_request"]["requested_at_minute"] if handover else None,
            "native_effect": False}


def project_calendar(f, access, record):
    """Only four candidate calendar fields. Never release custody or key metadata."""
    e = f["initial"]["event"]
    if not (scoped(access, f, "calendar") and matches(access, booking_ref=e["booking_ref"],
                  role="choir-organizer", reviewed=True, active=True, purpose="event-calendar-only")
            and scoped(record, f, "calendar") and booking_matches(record, f)
            and matches(record, hall_label=e["hall_label"], event_title=e["event_title"],
                        event_start_minute=e["event_start_minute"], turnover_status="ready")
            and replay(f, recovered=True)["handover"]):
        return None
    return {k: deepcopy(record[k]) for k in REPLAY["projection"]["allowed_candidate_fields"]}


class ReplayTests(unittest.TestCase):
    def test_source_mapping(self):
        self.assertEqual(REPLAY["workflow_ref"], "workflow:W049")
        self.assertEqual(REPLAY["workflow_sha256"], "8e61443ff3b70eb635fbe9028d76b118cfa9753ce201b2ce0d302983d524302e")
        for i,m in enumerate(REPLAY["decision_mapping"]):
            self.assertTrue(matches(m,native_decision=f"D0{i+1}",local_step=IDS[i],pattern=PATTERNS[i],
                                    source_guard=GUARDS[i],needs=NEEDS[i]))
        for f in FIXTURES.values():
            for i in range(6):
                self.assertTrue(valid_step(f,i))
        self.assertTrue(matches(REPLAY["source_exception"],native_before="D05",pattern="M41",owner="cleaner"))

    def test_original_and_variants(self):
        for sid,f in FIXTURES.items():
            with self.subTest(scenario=sid):
                before_access=replay(f,access_verified=False)
                self.assertEqual(before_access["completed"],f["expected_before_access"]["retained"])
                self.assertEqual(before_access["blocked"],f["expected_before_access"]["blocked"])
                self.assertFalse(before_access["handover"])
                before=replay(f)
                self.assertEqual(before["completed"],f["expected_before_recovery"]["retained"])
                for key in ("blocked","handover","minutes_to_handover"):
                    self.assertEqual(before[key],f["expected_before_recovery"][key])
                after=replay(f,recovered=True)
                for key in ("completed","chair_count","key_returns","minutes_to_handover","handover"):
                    self.assertEqual(after[key],f["expected_after"][key])
                self.assertFalse(after["native_effect"])

    def test_access_owner_and_independent_corridor(self):
        for key,val in (("issuer_role","cleaner"),("reviewed",False),("assignment_revision",99),
                        ("cleaner_ref","other"),("hall_ref","other"),("organization_scope","other")):
            f=deepcopy(FIXTURES["original"])
            f["key_issue"][key]=val
            with self.subTest(key=key):
                self.assertEqual(replay(f,recovered=True)["completed"],[IDS[0],IDS[2]])
        f=deepcopy(FIXTURES["transfer"])
        f["refused_access"]["decision"]="accepted"
        self.assertEqual(replay(f,recovered=True)["completed"],[IDS[0],IDS[2]])
        f=deepcopy(FIXTURES["transfer"])
        f["assignment"]["hall_ref"]="other"
        self.assertEqual(replay(f,recovered=True)["completed"],[IDS[0],IDS[2]])
        f=deepcopy(FIXTURES["original"])
        f["corridor_prep"]["no_hall_entry"]=False
        self.assertEqual(replay(f,recovered=True)["completed"],IDS[:2])

    def test_current_plan_and_reset_after_access(self):
        for key,val in (("plan_revision",1),("chair_rows",[24]),("chair_count",99),("minute",1),
                        ("completed_items",[]),("issue_ref","stale")):
            f=deepcopy(FIXTURES["original"])
            f["reset"][key]=val
            f["retained_independent"]["reset"]=deepcopy(f["reset"])
            with self.subTest(key=key):
                self.assertIn(IDS[3],replay(f,recovered=True)["blocked"])
        f=deepcopy(FIXTURES["transfer"])
        f["seating_plan"]["plan_revision"]=1
        self.assertIn(IDS[2],replay(f,recovered=True)["blocked"])

    def test_exact_found_property_receipt(self):
        for key,val in (("property_tag","wrong"),("hall_ref","wrong"),("collector_role","cleaner"),
                        ("collector_ref","wrong"),("minute",1),("organization_scope","other"),
                        ("receipt_ref","")):
            f=deepcopy(FIXTURES["original"])
            f["interruption"]["collection_receipt"][key]=val
            with self.subTest(key=key):
                self.assertEqual(replay(f,recovered=True)["completed"],IDS[:4])
        f=deepcopy(FIXTURES["correction"])
        f["interruption"]["collection_receipt"]=deepcopy(f["interruption"]["candidate_wrong_receipt"])
        self.assertFalse(valid_recovery(f))
        f=deepcopy(FIXTURES["correction"])
        f["interruption"]["declined_walkthrough"]["decision"]="accepted"
        self.assertFalse(valid_recovery(f))

    def test_joint_recheck_and_organizer_acceptance(self):
        for key,val in (("area_clear",False),("chair_rows",[24]),("plan_revision",1),
                        ("property_receipt","wrong"),("rechecked_area","other"),("organizer_ref","other"),("minute",1)):
            f=deepcopy(FIXTURES["original"])
            f["interruption"]["joint_recheck"][key]=val
            with self.subTest(key=key):
                self.assertIn(IDS[4],replay(f,recovered=True)["blocked"])
        for key,val in (("decision","declined"),("reviewed",False),("recheck_ref","wrong"),("chair_count",1),("minute",1)):
            f=deepcopy(FIXTURES["original"])
            f["organizer_acceptance"][key]=val
            self.assertIn(IDS[4], replay(f,recovered=True)["blocked"])

    def test_exact_key_return_and_signed_handover(self):
        for key,val in (("key_ref","wrong"),("issue_ref","wrong"),("attendant_ref","wrong"),
                        ("cleaner_ref","wrong"),("acceptance_ref","wrong"),("status","still-issued"),
                        ("minute",1),("reviewed",False),("credential","SYNTHETIC-REJECT")):
            f=deepcopy(FIXTURES["original"])
            f["key_returns"][0][key]=val
            with self.subTest(key=key):
                out=replay(f,recovered=True)
                self.assertEqual(out["completed"],IDS[:5])
                self.assertIsNone(out["minutes_to_handover"])
        f=deepcopy(FIXTURES["original"])
        f["key_returns"].append(deepcopy(f["key_returns"][0]))
        self.assertIn(IDS[5],replay(f,recovered=True)["blocked"])
        f=deepcopy(FIXTURES["original"])
        f["signed_handover"]["signed_in_fixture"]=False
        self.assertIn(IDS[5],replay(f,recovered=True)["blocked"])

    def test_privacy_projection_and_guard(self):
        for f in FIXTURES.values():
            access,record=f["calendar_access"],f["calendar_record"]
            result=project_calendar(f,access,record)
            self.assertEqual(result,{k:record[k] for k in REPLAY["projection"]["allowed_candidate_fields"]})
            self.assertFalse(set(result)&set(REPLAY["projection"]["private_fields"]))
            self.assertIsNone(project_calendar(f,dict(access,active=False),record))
            self.assertIsNone(project_calendar(f,dict(access,role="cleaner"),record))
            self.assertIsNone(project_calendar(f,dict(access,organization_scope="elsewhere"),record))
            self.assertIsNone(project_calendar(f,access,dict(record,event_title="private")))
            q=deepcopy(f)
            q["key_returns"]=[]
            self.assertIsNone(project_calendar(q,access,record))
        self.assertIsNone(project_calendar(FIXTURES["original"],FIXTURES["original"]["calendar_access"],FIXTURES["transfer"]["calendar_record"]))
        self.assertFalse(REPLAY["projection"]["public_release_authorized"])
        for i in (1,4,5):
            f=deepcopy(FIXTURES["original"])
            f["evidence"][IDS[i]]["reviewed"]=False
            self.assertIn(IDS[i],replay(f,recovered=True)["blocked"])

    def test_handoff_subset(self):
        f=FIXTURES["correction"]
        h=REPLAY["handoff_model_fixture"]
        s=PACK["models"][1]["scenarios"][0]
        keys=["review-reset","accept-current-turnover","verify-private-return"]
        self.assertEqual(s["id"],h["scenario"])
        self.assertEqual([x["id"] for x in s["steps"]],keys)
        self.assertEqual([x["pattern_ref"] for x in s["steps"]],["pattern:M19","pattern:M36","pattern:M59"])
        for recovered in (False,True):
            done=[]
            if valid_reset(f):
                done.append(keys[0])
                if recovered and valid_acceptance(f):
                    done.append(keys[1])
                    if valid_return_and_handover(f):
                        done.append(keys[2])
            self.assertEqual(done,h["expected_after" if recovered else "expected_before"])
        self.assertFalse(h["native_effect"])


if __name__ == "__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps({"assignment":"R049","fixture_tests":result.testsRun,"full_scenarios":len(FIXTURES),
                      "handoff_model_fixture":1,"minutes_to_handover":{k:replay(f,recovered=True)["minutes_to_handover"] for k,f in FIXTURES.items()},
                      "native_effect":False,"status":"pass"}))
