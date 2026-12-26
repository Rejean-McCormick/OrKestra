"""R048 fictional evidence verifier. Not a reservation, key, access or accessibility service."""
from copy import deepcopy
import json
from datetime import date
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
SCENARIOS = {s["id"]: s for s in PACK["models"][0]["scenarios"]}
FIXTURES = {f["scenario"]: f for f in REPLAY["scenarios"]}
IDS = [f"step-0{i}" for i in range(1, 6)]
ROLES = ["hotel-front-desk-clerk", "hotel-front-desk-clerk", "housekeeping-lead", "hotel-front-desk-clerk", "hotel-front-desk-clerk"]
AREAS = ["intake", "inventory", "inspection", "intake", "assignment"]
PATTERNS = ["M01", "M06", "M17", "M07", "M49"]
NEEDS = [[], [IDS[0]], [IDS[1]], [IDS[2]], [IDS[3]]]
GUARDS = [False, False, True, True, True]


def scoped(obj, f, area):
    return (isinstance(obj, dict) and obj.get("fictional") is True
            and obj.get("organization_scope") == f["organization_scope"]
            and obj.get("scope") == f["organization_scope"] + "-" + area)


def matches(obj, **expected):
    return all(obj.get(k) == v for k, v in expected.items())


def positive_int(x):
    return type(x) is int and x > 0


def valid_step(f, i):
    s = SCENARIOS[f["scenario"]]["steps"][i]
    e = f["evidence"][IDS[i]]
    return (matches(s, id=IDS[i], role=ROLES[i], pattern_ref="pattern:" + PATTERNS[i],
                    needs=NEEDS[i], scope=f["organization_scope"] + "-" + AREAS[i])
            and scoped(e, f, AREAS[i]) and matches(e, decision=IDS[i], role=ROLES[i],
                    pattern_ref="pattern:" + PATTERNS[i], source_guard=GUARDS[i])
            and bool(e["evidence_ref"]) and (not GUARDS[i] or e.get("reviewed") is True))


def valid_date(value):
    try:
        return date.fromisoformat(value).isoformat() == value
    except (TypeError, ValueError):
        return False


def valid_request(f):
    b, q = f["initial"]["booking"], f["request"]
    return (scoped(b, f, "assignment") and scoped(q, f, "intake")
            and matches(b, booked_status="unavailable") and valid_date(b["arrival_date"]) and b["start_day"] < b["end_day"]
            and matches(q, stay_id=b["stay_id"], guest_id=b["guest_id"], confirmed_by_guest=True)
            and q["requested_side"] in ("left", "right") and positive_int(q["clearance_cm"])
            and isinstance(q["requested_features"], list) and bool(q["requested_features"])
            and all(isinstance(x, str) and x.strip() for x in q["requested_features"])
            and q["minute"] > b["arrival_minute"] and bool(q["request_id"])
            and q == f["retained_independent"]["request"])


def full_stay_available(f, inv):
    q, b = f["request"], f["initial"]["booking"]
    return (scoped(inv, f, "inventory") and matches(inv, stay_id=b["stay_id"],
                    requested_side=q["requested_side"], room_available=True)
            and inv["room_number"] != b["booked_room"] and positive_int(inv["room_number"])
            and inv["available_from_day"] <= b["start_day"] < b["end_day"] <= inv["available_to_day"]
            and set(q["requested_features"]) <= set(inv["layout_features"])
            and positive_int(inv["revision"]) and inv["minute"] > q["minute"])


def measurement_matches(f, measure, inv, *, require_suitable=True):
    q, b = f["request"], f["initial"]["booking"]
    return (scoped(measure, f, "inspection")
            and matches(measure, stay_id=b["stay_id"], room_number=inv["room_number"],
                        measured_side=q["requested_side"], unit="cm", reviewed=True, measured_in_person=True, inspection_date=b["arrival_date"])
            and bool(measure["measurement_id"]) and positive_int(measure["layout_revision"])
            and positive_int(measure["clearance_cm"]) and measure["minute"] > q["minute"]
            and (not require_suitable or (measure["room_ready"] is True
                 and measure["clearance_cm"] >= q["clearance_cm"]
                 and set(q["requested_features"]) <= set(measure["verified_features"]))))


def valid_initial_inspection(f):
    inv, measure = f["initial_candidate"], f["initial_measurement"]
    return (full_stay_available(f, inv) and measurement_matches(f, measure, inv)
            and measure["minute"] > inv["minute"] and measure["rollaway_present"] is False
            and inv == f["retained_independent"]["initial_candidate"]
            and measure == f["retained_independent"]["initial_measurement"])


def valid_offer(f, inv, measure, offer):
    q, b = f["request"], f["initial"]["booking"]
    return (full_stay_available(f, inv) and measurement_matches(f, measure, inv)
            and scoped(offer, f, "intake") and matches(offer, stay_id=b["stay_id"], guest_id=b["guest_id"],
                    room_number=inv["room_number"], layout_revision=measure["layout_revision"],
                    measurement_id=measure["measurement_id"], inventory_revision=inv["revision"],
                    requested_side=q["requested_side"], clearance_cm=measure["clearance_cm"],
                    requested_features=q["requested_features"], viewing_offered=True)
            and offer["minute"] > max(inv["minute"], measure["minute"]))


def valid_decision(f, offer, decision, result):
    b = f["initial"]["booking"]
    return (scoped(decision, f, "intake") and matches(decision, stay_id=b["stay_id"], guest_id=b["guest_id"],
                    room_number=offer["room_number"], layout_revision=offer["layout_revision"],
                    measurement_id=offer["measurement_id"], inventory_revision=offer["inventory_revision"],
                    viewing_completed=True, decision=result, confirmed_by_guest=True)
            and bool(decision["decision_id"]) and decision["minute"] > offer["minute"])


def valid_recovery(f):
    """Review recorded conflict and explicit authority; never remove furnishings or issue keys."""
    it = f["interruption"]
    inv, original = f["initial_candidate"], f["initial_measurement"]
    c, auth = it["layout_change"], it["authorization"]
    q, b = f["request"], f["initial"]["booking"]
    if not (valid_initial_inspection(f) and matches(it, before=IDS[3], pattern_ref="pattern:M42", owner="housekeeping-lead")
            and measurement_matches(f, c, inv, require_suitable=False)
            and matches(c, layout_revision=original["layout_revision"]+1, rollaway_present=True)
            and c["measurement_id"] != original["measurement_id"]
            and c["minute"] > original["minute"] and c["clearance_cm"] < q["clearance_cm"]
            and scoped(auth, f, "inspection") and matches(auth, stay_id=b["stay_id"], room_number=inv["room_number"],
                    layout_revision=c["layout_revision"], authorizing_owner="fictional-property-owner")
            and bool(auth["authorization_ref"]) and auth["minute"] > c["minute"]):
        return False
    removed, measured = it["removal_receipt"], it["remeasurement"]
    if auth["decision"] == "authorized":
        if not (auth["rollaway_unused"] is True and scoped(removed, f, "inspection")
                and matches(removed, stay_id=b["stay_id"], room_number=inv["room_number"],
                    authorization_ref=auth["authorization_ref"], from_layout_revision=c["layout_revision"],
                    to_layout_revision=c["layout_revision"]+1, rollaway_removed=True)
                and removed["minute"] > auth["minute"] and measurement_matches(f, measured, inv)
                and matches(measured, layout_revision=removed["to_layout_revision"], rollaway_present=False)
                and measured["measurement_id"] not in (original["measurement_id"], c["measurement_id"])
                and measured["minute"] > removed["minute"]):
            return False
    elif auth["decision"] == "denied":
        if auth["rollaway_unused"] is not False or removed is not None or measured is not None:
            return False
    else:
        return False
    current_inv, current_measure = it["current_inventory"], it["current_measurement"]
    offer = it["current_offer"]
    if not valid_offer(f, current_inv, current_measure, offer):
        return False
    mode = it["recovery_mode"]
    if mode == "remove-and-remeasure":
        if not (auth["decision"] == "authorized" and current_measure == measured
                and current_inv["room_number"] == inv["room_number"] and current_inv["revision"] > inv["revision"]
                and current_inv["minute"] > measured["minute"]
                and it["refused_decision"] is None and it["refused_offer"] is None):
            return False
    elif mode == "alternative-no-removal":
        partial = it["rejected_partial_inventory"]
        if not (auth["decision"] == "denied" and current_inv["room_number"] != inv["room_number"]
                and current_inv["minute"] > auth["minute"] and current_measure["minute"] > current_inv["minute"]
                and scoped(partial, f, "inventory") and partial["stay_id"] == b["stay_id"]
                and partial["room_number"] not in (inv["room_number"], current_inv["room_number"])
                and partial["available_to_day"] < b["end_day"] and not full_stay_available(f, partial)
                and it["refused_decision"] is None):
            return False
    elif mode == "alternative-after-refusal":
        rejected_inv, rejected_offer, rejected_decision = (it["refused_inventory"], it["refused_offer"], it["refused_decision"])
        if not (auth["decision"] == "authorized" and valid_offer(f, rejected_inv, measured, rejected_offer)
                and valid_decision(f, rejected_offer, rejected_decision, "declined")
                and rejected_inv["room_number"] == inv["room_number"]
                and rejected_inv["revision"] > inv["revision"]
                and current_inv["room_number"] != rejected_inv["room_number"]
                and current_inv["minute"] > rejected_decision["minute"]
                and current_measure["minute"] > current_inv["minute"]):
            return False
    else:
        return False
    return True


def valid_guest_acceptance(f):
    it, decision = f["interruption"], f["guest_decision"]
    return (valid_recovery(f) and valid_decision(f, it["current_offer"], decision, "accepted")
            and (it["refused_decision"] is None or decision["decision_id"] != it["refused_decision"]["decision_id"]))


def valid_assignment(f):
    b, decision = f["initial"]["booking"], f["guest_decision"]
    prior, assignments, receipts = f["initial"]["assignment_list"], f["final_assignments"], f["key_receipts"]
    if not (valid_guest_acceptance(f) and len(prior) == 1
            and scoped(prior[0], f, "assignment") and matches(prior[0], stay_id=b["stay_id"],
                    room_number=b["booked_room"], status="unavailable", active=False)
            and f["initial"]["key_receipts"] == [] and len(assignments) == 2 and assignments[0] == prior[0]
            and len([x for x in assignments if x["active"] is True]) == 1 and len(receipts) == 1):
        return False
    new, receipt = assignments[1], receipts[0]
    return (scoped(new, f, "assignment") and matches(new, stay_id=b["stay_id"], room_number=decision["room_number"],
             status="active", active=True, accepted_decision_id=decision["decision_id"],
             layout_revision=decision["layout_revision"], measurement_id=decision["measurement_id"])
            and new["assignment_id"] != prior[0]["assignment_id"] and new["minute"] > decision["minute"]
            and scoped(receipt, f, "assignment") and matches(receipt, stay_id=b["stay_id"], room_number=new["room_number"],
                assignment_id=new["assignment_id"], accepted_decision_id=decision["decision_id"], active=True,
                receipt_kind="fictional matching receipt only; no key or credential")
            and set(receipt) == {"fictional","organization_scope","scope","stay_id","room_number","assignment_id","receipt_id",
                                "accepted_decision_id","receipt_kind","minute","active"}
            and bool(receipt["receipt_id"]) and receipt["minute"] > new["minute"])


def project_features(f, access, record):
    """Closed requested-features-only fixture view; no actual authorization."""
    q = f["request"]
    if not (valid_request(f) and scoped(access, f, "inspection") and matches(access, role="housekeeping-lead",
                reviewed=True, active=True, purpose="requested-features-only", request_id=q["request_id"])
            and scoped(record, f, "inspection") and matches(record, request_id=q["request_id"],
                guest_id=q["guest_id"], stay_id=q["stay_id"], requested_side=q["requested_side"],
                clearance_cm=q["clearance_cm"], requested_features=q["requested_features"])):
        return None
    return {k: deepcopy(record[k]) for k in REPLAY["projection"]["allowed_candidate_fields"]}


def replay(f, recovered=False):
    checks = [lambda: valid_request(f),
              lambda: full_stay_available(f, f["initial_candidate"]),
              lambda: valid_initial_inspection(f) and project_features(f, f["projection_access"], f["feature_record"]) is not None,
              lambda: recovered and valid_guest_acceptance(f),
              lambda: valid_assignment(f)]
    done = []
    for i, sid in enumerate(IDS):
        if set(NEEDS[i]) <= set(done) and valid_step(f, i) and checks[i]():
            done.append(sid)
    accepted = IDS[3] in done
    issued = IDS[4] in done
    return {"completed":done,"blocked":[x for x in IDS if x not in done],
            "active_assignments":1 if issued else 0,"keys":1 if issued else 0,
            "room_number":f["guest_decision"]["room_number"] if issued else None,
            "minutes_to_acceptance":f["guest_decision"]["minute"]-f["initial"]["booking"]["arrival_minute"] if accepted else None,
            "native_effect":False}


class ReplayTests(unittest.TestCase):
    def test_source_mapping(self):
        self.assertEqual(REPLAY["workflow_ref"], "workflow:W048")
        self.assertEqual(REPLAY["workflow_sha256"], "d0e5efee8b7d4000f41012a2a2acad4c4a7694d1c2254cb67652d1587e04394e")
        for i, m in enumerate(REPLAY["decision_mapping"]):
            self.assertTrue(matches(m, native_decision=f"D0{i+1}", local_step=IDS[i], pattern=PATTERNS[i],
                                    source_guard=GUARDS[i], needs=NEEDS[i]))
        for f in FIXTURES.values():
            for i in range(5):
                self.assertTrue(valid_step(f, i))
        self.assertTrue(matches(REPLAY["source_exception"], native_before="D04", pattern="M42", owner="housekeeping-lead"))

    def test_original_and_variants(self):
        for sid, f in FIXTURES.items():
            with self.subTest(scenario=sid):
                before = replay(f)
                self.assertEqual(before["completed"], f["expected_before"]["retained"])
                for key in ("blocked","active_assignments","keys","minutes_to_acceptance"):
                    self.assertEqual(before[key], f["expected_before"][key])
                after = replay(f, True)
                for key in ("completed","active_assignments","keys","minutes_to_acceptance","room_number"):
                    self.assertEqual(after[key], f["expected_after"][key])
                self.assertFalse(after["native_effect"])

    def test_authorized_only_or_alternative(self):
        f = deepcopy(FIXTURES["original"])
        f["interruption"]["authorization"]["decision"] = "denied"
        self.assertEqual(replay(f, True)["completed"], IDS[:3])
        f = deepcopy(FIXTURES["original"])
        f["interruption"]["authorization"]["rollaway_unused"] = False
        self.assertFalse(valid_recovery(f))
        f = deepcopy(FIXTURES["original"])
        f["interruption"]["removal_receipt"]["authorization_ref"] = "wrong"
        self.assertFalse(valid_recovery(f))
        f = deepcopy(FIXTURES["transfer"])
        f["interruption"]["removal_receipt"] = deepcopy(FIXTURES["original"]["interruption"]["removal_receipt"])
        self.assertFalse(valid_recovery(f))
        self.assertTrue(valid_recovery(FIXTURES["transfer"]))

    def test_measurement_and_stale_layout(self):
        for key, val in (("measured_side","right"),("clearance_cm",1),("layout_revision",1),
                         ("room_ready",False),("measured_in_person",False),("unit","mm"),("minute",8),("inspection_date","2031-05-01"),
                         ("organization_scope","elsewhere"),("measurement_id","old")):
            with self.subTest(key=key):
                f = deepcopy(FIXTURES["original"])
                f["interruption"]["current_measurement"][key] = val
                self.assertIn(IDS[3], replay(f, True)["blocked"])
        f = deepcopy(FIXTURES["original"])
        f["interruption"]["layout_change"]["layout_revision"] = 1
        self.assertFalse(valid_recovery(f))
        f = deepcopy(FIXTURES["original"])
        f["interruption"]["remeasurement"]["layout_revision"] = 1
        self.assertFalse(valid_recovery(f))

    def test_entire_stay_and_requested_feature(self):
        for key,val in (("available_to_day",2),("room_available",False),("layout_features",[]),("requested_side","left")):
            f = deepcopy(FIXTURES["transfer"])
            f["interruption"]["current_inventory"][key] = val
            with self.subTest(key=key):
                self.assertFalse(valid_recovery(f))
                self.assertEqual(replay(f, True)["keys"],0)
        f = FIXTURES["transfer"]
        self.assertFalse(full_stay_available(f,f["interruption"]["rejected_partial_inventory"]))
        self.assertTrue(full_stay_available(f,f["interruption"]["current_inventory"]))
        q = deepcopy(f)
        q["interruption"]["current_measurement"]["verified_features"] = []
        self.assertFalse(valid_recovery(q))

    def test_refusal_and_exact_current_guest_decision(self):
        f = FIXTURES["correction"]
        self.assertEqual(f["interruption"]["refused_decision"]["decision"],"declined")
        self.assertTrue(valid_guest_acceptance(f))
        q = deepcopy(f)
        q["guest_decision"] = deepcopy(q["interruption"]["refused_decision"])
        self.assertIn(IDS[3], replay(q, True)["blocked"])
        for key,val in (("decision","declined"),("confirmed_by_guest",False),("viewing_completed",False),
                        ("room_number",312),("measurement_id","stale"),("layout_revision",99),
                        ("inventory_revision",99),("guest_id","other"),("minute",1)):
            q = deepcopy(f)
            q["guest_decision"][key] = val
            with self.subTest(key=key):
                self.assertEqual(replay(q, True)["keys"],0)
                self.assertIsNone(replay(q, True)["minutes_to_acceptance"])
        q = deepcopy(f)
        q["interruption"]["refused_decision"]["decision"] = "accepted"
        self.assertFalse(valid_recovery(q))

    def test_one_assignment_matching_key_receipt(self):
        for mutation in ("duplicate-assignment","old-room-key","duplicate-key","wrong-assignment","early-key","credential","wrong-scope"):
            f = deepcopy(FIXTURES["original"])
            with self.subTest(mutation=mutation):
                if mutation=="duplicate-assignment":
                    f["final_assignments"][0]["active"]=True
                elif mutation=="old-room-key":
                    f["key_receipts"][0]["room_number"]=f["initial"]["booking"]["booked_room"]
                elif mutation=="duplicate-key":
                    f["key_receipts"].append(deepcopy(f["key_receipts"][0]))
                elif mutation=="wrong-assignment":
                    f["key_receipts"][0]["assignment_id"]="wrong"
                elif mutation=="early-key":
                    f["key_receipts"][0]["minute"]=f["guest_decision"]["minute"]
                elif mutation=="credential":
                    f["key_receipts"][0]["key_code"]="SYNTHETIC-NOT-ALLOWED"
                else:
                    f["key_receipts"][0]["organization_scope"]="other"
                result=replay(f,True)
                self.assertIn(IDS[4],result["blocked"])
                self.assertEqual(result["keys"],0)
                self.assertEqual(result["minutes_to_acceptance"],18)  # acceptance distinct from key receipt

    def test_scope_projection_and_guard(self):
        for f in FIXTURES.values():
            access, record = f["projection_access"], f["feature_record"]
            result=project_features(f,access,record)
            self.assertEqual(result,{k:f["request"][k] for k in REPLAY["projection"]["allowed_candidate_fields"]})
            self.assertFalse(set(result)&set(REPLAY["projection"]["private_fields"]))
            self.assertIsNone(project_features(f,dict(access,active=False),record))
            self.assertIsNone(project_features(f,dict(access,reviewed=False),record))
            self.assertIsNone(project_features(f,dict(access,role="guest"),record))
            self.assertIsNone(project_features(f,dict(access,organization_scope="other"),record))
            self.assertIsNone(project_features(f,access,dict(record,requested_features=["private"])))
        self.assertIsNone(project_features(FIXTURES["original"],FIXTURES["original"]["projection_access"],FIXTURES["transfer"]["feature_record"]))
        self.assertFalse(REPLAY["projection"]["public_release_authorized"])
        for i in (2,3,4):
            f=deepcopy(FIXTURES["original"])
            f["evidence"][IDS[i]]["reviewed"]=False
            self.assertIn(IDS[i],replay(f,True)["blocked"])

    def test_retained_request_and_handoff_subset(self):
        f=FIXTURES["correction"]
        self.assertEqual(replay(f)["completed"], IDS[:3])
        h=REPLAY["handoff_model_fixture"]
        s=PACK["models"][1]["scenarios"][0]
        keys=["inspect-current-layout","review-guest-decision"]
        self.assertEqual(s["id"],h["scenario"])
        self.assertEqual([x["id"] for x in s["steps"]],keys)
        self.assertEqual([x["pattern_ref"] for x in s["steps"]],["pattern:M17","pattern:M07"])
        for recovered in (False,True):
            done=[]
            if recovered and valid_recovery(f):
                done.append(keys[0])
                if valid_guest_acceptance(f):
                    done.append(keys[1])
            self.assertEqual(done,h["expected_after" if recovered else "expected_before"])
        self.assertFalse(h["native_effect"])
        q=deepcopy(f)
        q["request"]["confirmed_by_guest"]=False
        self.assertEqual(replay(q,True)["completed"],[])


if __name__ == "__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps({"assignment":"R048","fixture_tests":result.testsRun,"full_scenarios":len(FIXTURES),
                      "handoff_model_fixture":1,"minutes_to_acceptance":{k:replay(f,True)["minutes_to_acceptance"] for k,f in FIXTURES.items()},
                      "native_effect":False,"status":"pass"}))
