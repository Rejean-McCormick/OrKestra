"""Check the fixed fictional W052 proof route; no owner operations or grants."""
import copy
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
MAPPING = REPLAY["decision_mapping"]
STEPS = [m["local_step"] for m in MAPPING]
RECEIPT_FIELDS = {"receipt_id", "date", "received_minute", "received_count", "returned_count", "status"}


def valid_minute(value):
    return type(value) is int and 0 <= value < 1440


def envelope(record, scenario, actor, version):
    initial = scenario["initial"]
    return (record.get("fictional") is True and record.get("scope") == scenario["scope"]
            and record.get("appointment_id") == initial["appointment_id"]
            and record.get("visit_id") == initial["visit_id"]
            and record.get("actor") == actor and record.get("version") == version)


def fixture_permission(policy, state, person, minute):
    """An evidence consistency check, never a real permission evaluator."""
    return (policy.get("fictional") is True and policy.get("scope") == state["scope"]
            and policy.get("appointment_id") == state["appointment_id"]
            and policy.get("exhibition") == state["expected_exhibition"]
            and policy.get("principal") == person and policy.get("action") == "receive-prints"
            and policy.get("state") == "permitted" and policy.get("reviewed") is True
            and type(policy.get("revision")) is str and bool(policy["revision"])
            and valid_minute(policy.get("valid_from")) and valid_minute(policy.get("valid_until"))
            and valid_minute(minute) and policy["valid_from"] <= minute < policy["valid_until"])


def by_package(items):
    if not isinstance(items, list) or not items:
        raise ValueError("Nonempty inventory required")
    result = {}
    for item in items:
        if set(item) != {"id", "kind", "exhibition"} or type(item["id"]) is not str or not item["id"]:
            raise ValueError("Invalid package")
        if type(item["kind"]) is not str or not item["kind"] or item["id"] in result:
            raise ValueError("Duplicate or invalid package")
        if item["exhibition"] is not None and (type(item["exhibition"]) is not str or not item["exhibition"]):
            raise ValueError("Invalid exhibition")
        result[item["id"]] = item
    return result


def verify_recovery(scenario, state, count_proof, first_acceptance, recovered):
    """Check original recovery or one of the two documented analogies."""
    intr = scenario["interruption"]
    if not recovered or intr["before"] != "step-04":
        return None
    rec = intr["recovery_evidence"]
    if not envelope(rec, scenario, "Collections assistant", "2"):
        return None
    p = rec["payload"]
    initial = by_package(count_proof["inventory"])
    corrected = by_package(p["corrected_inventory"])
    target = state["expected_exhibition"]
    matching = {i for i, v in initial.items() if v["exhibition"] == target}
    wrong = {i for i, v in initial.items() if v["exhibition"] is not None and v["exhibition"] != target}
    unknown = {i for i, v in initial.items() if v["exhibition"] is None}
    returned = p["returned_package_ids"]
    original_person = first_acceptance["receiver"]
    if (p["reviewed"] is not True or p["visitor_confirmed"] is not True
            or p["previous_inventory_version"] != count_proof["inventory_version"]
            or p["corrected_inventory_version"] != "2"
            or not valid_minute(intr["hold_minute"]) or not valid_minute(p["minute"])
            or not count_proof["minute"] <= intr["hold_minute"] <= p["minute"]
            or len(corrected) != state["expected_count"] or len(returned) != len(set(returned))
            or set(corrected) & set(returned)
            or set(corrected) | set(returned) != set(initial)
            or any(v["exhibition"] != target or v["kind"] != initial[i]["kind"] for i,v in corrected.items())
            or not fixture_permission(p["policy"], state, p["receiver"], p["minute"])):
        return None
    kind = intr["kind"]
    if kind == "wrong-exhibition":
        sep = p["separate_appointment"]
        if (not wrong or unknown or set(returned) != wrong or set(corrected) != matching
                or any(corrected[i] != initial[i] for i in corrected)
                or p["return_acknowledged"] is not True
                or sep["scope"] != state["scope"] or not sep["appointment_id"]
                or sep["appointment_id"] == state["appointment_id"]
                or sep["agreed_by_visitor"] is not True or sep["package_ids"] != returned
                or {initial[i]["exhibition"] for i in returned} != {sep["exhibition"]}
                or sep["date"] <= state["date"] or p["label_evidence"] is not None
                or p["receiver"] != original_person or p["policy"] != first_acceptance["policy"]
                or p["replacement_acceptance"] is not None):
            return None
    elif kind == "unreadable-label":
        label = p["label_evidence"]
        if (wrong or len(unknown) != 1 or returned or p["return_acknowledged"] is not False
                or p["separate_appointment"] is not None or label["package_id"] not in unknown
                or label["previous_exhibition"] is not None or label["confirmed_exhibition"] != target
                or not state["expected_donor_reference"] or label["donor_reference"] != state["expected_donor_reference"]
                or label["visitor_confirmed"] is not True
                or any(corrected[i] != initial[i] for i in matching)
                or p["receiver"] != original_person or p["policy"] != first_acceptance["policy"]
                or p["replacement_acceptance"] is not None):
            return None
    elif kind == "alternate-withdrawn":
        w = intr["withdrawal"]
        backup = p["replacement_acceptance"]
        if (wrong or unknown or returned or corrected != initial
                or p["return_acknowledged"] is not False or p["separate_appointment"] is not None
                or p["label_evidence"] is not None
                or w != {"scope":state["scope"],"appointment_id":state["appointment_id"],
                         "principal":original_person,"withdrawn_at":intr["hold_minute"],
                         "revision":first_acceptance["policy"]["revision"],"reviewed":True}
                or p["receiver"] != state["designated_backup"] or p["receiver"] == original_person
                or p["policy"]["revision"] == first_acceptance["policy"]["revision"]
                or backup != {"prior_receiver":original_person,"prior_revoked":True,
                              "new_receiver":p["receiver"],"designated_by_owner_fixture":True,
                              "accepted":True,"minute":p["minute"]}):
            return None
    else:
        return None
    return p


def minimal_receipt(custody, recovery, state):
    # No appointment ID, people, storage location, internal custody ref, or package list.
    return {"receipt_id":state["scope"]+"-receipt","date":custody["date"],
            "received_minute":custody["received_minute"],"received_count":custody["count"],
            "returned_count":len(recovery["returned_package_ids"]),"status":"received"}


def check_fixture(scenario, recovered=False):
    """Review evidence without mutating any record. Hold dependent proofs on failure."""
    state = scenario["initial"]
    records = scenario["evidence"]
    complete = set()
    recovery = custody = receipt = None
    for mapping in MAPPING:
        step = mapping["local_step"]
        if not set(mapping["needs"]) <= complete:
            continue
        try:
            r = records[step]
            if not envelope(r, scenario, mapping["actor"], "1"):
                continue
            p = r["payload"]
            valid = False
            if step == "step-01":
                valid = (state["fictional"] is True and state["native_effect"] is False
                         and state["scope"] == scenario["scope"] and p["appointment_id"] == state["appointment_id"]
                         and p["visitor_id"] == state["visitor_id"]
                         and p["expected_exhibition"] == state["expected_exhibition"]
                         and type(state["expected_count"]) is int and state["expected_count"] > 0
                         and p["expected_count"] == state["expected_count"]
                         and p["match_private"] is True and p["guard_reviewed"] is True
                         and valid_minute(state["arrival_minute"]) and valid_minute(p["minute"])
                         and p["minute"] >= state["arrival_minute"])
            elif step == "step-02":
                valid = (p["receiver"] == state["designated_alternate"] and p["accepted"] is True
                         and fixture_permission(p["policy"], state, p["receiver"], p["minute"])
                         and p["minute"] >= records["step-01"]["payload"]["minute"])
            elif step == "step-03":
                inventory = by_package(p["inventory"])
                valid = (p["inventory_version"] == "1" and p["visitor_confirmed"] is True
                         and inventory == by_package(state["presented_inventory"])
                         and type(p["count"]) is int and p["count"] == len(inventory)
                         and valid_minute(p["minute"]) and p["minute"] >= records["step-02"]["payload"]["minute"])
            elif step == "step-04":
                candidate = verify_recovery(scenario, state, records["step-03"]["payload"],
                                            records["step-02"]["payload"], recovered)
                if candidate is None:
                    continue
                c = p["custody"]
                expected_ids = [x["id"] for x in candidate["corrected_inventory"]]
                valid = (p["guard_reviewed"] is True and p["visitor_count_confirmed"] is True
                         and p["inventory_version"] == candidate["corrected_inventory_version"]
                         and c["scope"] == state["scope"] and c["visit_id"] == state["visit_id"]
                         and c["appointment_id"] == state["appointment_id"] and c["exhibition"] == state["expected_exhibition"]
                         and c["package_ids"] == expected_ids and type(c["count"]) is int and c["count"] == len(expected_ids)
                         and c["receiver"] == candidate["receiver"] and c["date"] == state["date"]
                         and c["received_minute"] >= candidate["minute"]
                         and fixture_permission(candidate["policy"], state, c["receiver"], c["received_minute"])
                         and c["signed_fixture"] is True and bool(c["ref"]) and bool(c["storage_location"])
                         and c["storage_location"] == state["private"]["storage_location"])
                if valid:
                    custody, recovery = c, candidate
            elif step == "step-05":
                expected = minimal_receipt(custody,recovery,state)
                notice = p["internal_notice"]
                valid = (p["guard_reviewed"] is True and p["visitor_copy_issued"] is True
                         and valid_minute(p["minute"]) and p["minute"] >= custody["received_minute"]
                         and p["visitor_receipt"] == expected and set(p["visitor_receipt"]) == RECEIPT_FIELDS
                         and p["visitor_recipient"] == {"scope":state["scope"],"visit_id":state["visit_id"],
                               "visitor_id":state["visitor_id"],"reviewed":True,"revoked":False,"fictional":True}
                         and notice == {"scope":state["scope"],"recipient":state["expected_host"],
                                        "appointment_id":state["appointment_id"],"custody_ref":custody["ref"],
                                        "received_count":custody["count"],"delivered_fixture":True}
                         and p["curator_resolution_fixture"] == {"scope":state["scope"],"viewer":state["expected_host"],
                              "custody_ref":custody["ref"],"exact_package_ids":custody["package_ids"],
                              "reviewed":True,"revoked":False,"fictional":True})
                if valid:
                    receipt = expected
            if valid:
                complete.add(step)
        except (KeyError, TypeError, ValueError, AttributeError):
            # Missing, malformed, withdrawn or mismatched evidence is not acceptance.
            continue
    result = {"completed":sorted(complete),"blocked":sorted(set(STEPS)-complete),
              "native_effect":False,"public_release_authorized":False,"wait_minutes":None}
    if "step-04" in complete:
        result.update(wait_minutes=custody["received_minute"]-state["arrival_minute"],
                      accepted_count=custody["count"],returned_count=len(recovery["returned_package_ids"]))
    elif "step-03" in complete:
        hold = scenario["interruption"].get("hold_minute")
        if valid_minute(hold) and hold >= state["arrival_minute"]:
            result["elapsed_until_hold"] = hold-state["arrival_minute"]
    if "step-05" in complete:
        result.update(visitor_receipt=receipt,host_reference_resolved=True)
    return result


class ReplayTests(unittest.TestCase):
    def test_source_mapping_and_roles(self):
        self.assertEqual([m["native_decision"] for m in MAPPING], ["D01","D02","D03","D04","D05"])
        self.assertEqual([m["pattern"] for m in MAPPING], ["M04","M11","M37","M36","M53"])
        self.assertEqual([m["source_guard"] for m in MAPPING], [True,False,False,True,True])
        self.assertEqual(REPLAY["source_exception"]["pattern"], "M02")
        roles = {r["id"]:r["title"] for r in PACK["models"][0]["roles"]}
        self.assertEqual(set(roles),{"office-receptionist","collections-assistant","visitor","curator"})
        for scenario in PACK["models"][0]["scenarios"]:
            for step,m in zip(scenario["steps"],MAPPING,strict=True):
                self.assertEqual((step["id"],step["pattern_ref"],roles[step["role"]],step["needs"]),
                                 (m["local_step"],"pattern:"+m["pattern"],m["actor"],m["needs"]))
            self.assertEqual(scenario["interruption"]["before"],"step-04")

    def test_held_and_recovered(self):
        for f in REPLAY["scenarios"]:
            with self.subTest(scenario=f["scenario"]):
                original = copy.deepcopy(f)
                for expected,actual in [(f["expected_before_recovery"],check_fixture(f)),
                                        (f["expected_after_recovery"],check_fixture(f,True))]:
                    for k,v in expected.items(): self.assertEqual(actual[k],v)
                    self.assertFalse(actual["native_effect"])
                    self.assertFalse(actual["public_release_authorized"])
                self.assertNotIn("visitor_receipt",check_fixture(f))
                self.assertEqual(f,original)

    def test_scope_version_actor_and_fictional(self):
        cases = REPLAY["scenarios"]
        for idx,f in enumerate(cases):
            for step in STEPS:
                for field,value in [("scope",cases[(idx+1)%len(cases)]["scope"]),("appointment_id","wrong"),
                                    ("visit_id","wrong"),("version","stale"),("actor","wrong"),("fictional",False)]:
                    with self.subTest(scenario=f["scenario"],step=step,field=field):
                        bad=copy.deepcopy(f);bad["evidence"][step][field]=value
                        self.assertIn(step,check_fixture(bad,True)["blocked"])
            bad=copy.deepcopy(f)
            bad["interruption"]["recovery_evidence"]=copy.deepcopy(cases[(idx+1)%len(cases)]["interruption"]["recovery_evidence"])
            self.assertEqual(check_fixture(bad,True)["completed"],STEPS[:3])

    def test_common_substantive_rejections(self):
        mutations=[
            ("step-01",lambda f:f["evidence"]["step-01"]["payload"].update(match_private=False)),
            ("step-01",lambda f:f["evidence"]["step-01"]["payload"].update(guard_reviewed=False)),
            ("step-02",lambda f:f["evidence"]["step-02"]["payload"].update(accepted=False)),
            ("step-02",lambda f:f["evidence"]["step-02"]["payload"]["policy"].update(scope="unrelated")),
            ("step-02",lambda f:f["evidence"]["step-02"]["payload"]["policy"].update(state="withdrawn")),
            ("step-03",lambda f:f["evidence"]["step-03"]["payload"].update(count=999)),
            ("step-03",lambda f:f["evidence"]["step-03"]["payload"].update(visitor_confirmed=False)),
            ("step-03",lambda f:f["evidence"]["step-03"]["payload"]["inventory"].append(f["evidence"]["step-03"]["payload"]["inventory"][0])),
            ("step-04",lambda f:f["interruption"]["recovery_evidence"]["payload"].update(reviewed=False)),
            ("step-04",lambda f:f["interruption"]["recovery_evidence"]["payload"]["corrected_inventory"].pop()),
            ("step-04",lambda f:f["evidence"]["step-04"]["payload"].update(guard_reviewed=False)),
            ("step-04",lambda f:f["evidence"]["step-04"]["payload"]["custody"].update(signed_fixture=False)),
            ("step-04",lambda f:f["evidence"]["step-04"]["payload"]["custody"]["package_ids"].pop()),
            ("step-04",lambda f:f["evidence"]["step-04"]["payload"]["custody"].update(received_minute=1300)),
            ("step-04",lambda f:f["evidence"]["step-04"]["payload"]["custody"].update(receiver="unauthorized")),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"].update(guard_reviewed=False)),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["visitor_recipient"].update(revoked=True)),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["visitor_recipient"].update(scope="wrong")),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["visitor_receipt"].update(storage_location="private")),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["visitor_receipt"].update(absence_reason="private")),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["visitor_receipt"].update(staff_schedule="private")),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["visitor_receipt"].update(received_count=99)),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["internal_notice"].update(recipient="wrong")),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["internal_notice"].update(custody_ref="wrong")),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["internal_notice"].update(delivered_fixture=False)),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["curator_resolution_fixture"].update(revoked=True)),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["curator_resolution_fixture"]["exact_package_ids"].pop()),
        ]
        for f in REPLAY["scenarios"]:
            for idx,(step,mutate) in enumerate(mutations):
                with self.subTest(scenario=f["scenario"],mutation=idx):
                    bad=copy.deepcopy(f);mutate(bad); result=check_fixture(bad,True)
                    self.assertIn(step,result["blocked"])
                    self.assertNotIn("visitor_receipt",result)

    def test_variant_specific_rejections(self):
        a,b,c=REPLAY["scenarios"]
        cases=[
            (a,lambda p:p.update(return_acknowledged=False)),
            (a,lambda p:p["separate_appointment"].update(agreed_by_visitor=False)),
            (a,lambda p:p["separate_appointment"].update(appointment_id=a["initial"]["appointment_id"])),
            (b,lambda p:p["label_evidence"].update(donor_reference="unverified")),
            (b,lambda p:p["label_evidence"].update(visitor_confirmed=False)),
            (c,lambda p:p["replacement_acceptance"].update(designated_by_owner_fixture=False)),
            (c,lambda p:p["replacement_acceptance"].update(accepted=False)),
            (c,lambda p:p.update(receiver=c["initial"]["designated_alternate"])),
            (c,lambda p:p["policy"].update(revision="1")),
        ]
        for f,mutate in cases:
            with self.subTest(scenario=f["scenario"]):
                bad=copy.deepcopy(f);mutate(bad["interruption"]["recovery_evidence"]["payload"])
                self.assertEqual(check_fixture(bad,True)["completed"],STEPS[:3])
        bad=copy.deepcopy(c);bad["interruption"]["withdrawal"]["principal"]="wrong"
        self.assertEqual(check_fixture(bad,True)["completed"],STEPS[:3])

    def test_receipt_privacy_and_wait(self):
        for f in REPLAY["scenarios"]:
            with self.subTest(scenario=f["scenario"]):
                result=check_fixture(f,True)
                view=result["visitor_receipt"]
                self.assertEqual(set(view), RECEIPT_FIELDS)
                for value in f["initial"]["private"].values():
                    self.assertNotIn(value,json.dumps(view))
                self.assertNotIn(f["evidence"]["step-04"]["payload"]["custody"]["ref"],json.dumps(result))
                self.assertEqual(result["wait_minutes"],f["evidence"]["step-04"]["payload"]["custody"]["received_minute"]-f["initial"]["arrival_minute"])
                self.assertIsNone(check_fixture(f)["wait_minutes"])


if __name__ == "__main__":
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    if result.wasSuccessful():
        print(json.dumps({"assignment":"R052","scenarios":len(REPLAY["scenarios"]),"test_methods":result.testsRun,
                          "status":"pass","native_effect":False,
                          "measurements":[{"scenario":f["scenario"],"before":check_fixture(f)["wait_minutes"],
                                           "after":check_fixture(f,True)["wait_minutes"],
                                           "accepted":check_fixture(f,True)["accepted_count"],"returned":check_fixture(f,True)["returned_count"]}
                                          for f in REPLAY["scenarios"]]}))
    raise SystemExit(not result.wasSuccessful())
