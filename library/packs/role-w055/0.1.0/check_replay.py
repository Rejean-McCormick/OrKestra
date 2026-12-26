"""Fixed W055 fictional proof checker; never executes payroll or writes time records."""
import copy
import hashlib
import json
import unittest
from datetime import date
from pathlib import Path

ROOT=Path(__file__).parent
PACK=json.loads((ROOT/"pack.json").read_text())
REPLAY=json.loads((ROOT/"replay.json").read_text())
MAPPING=REPLAY["decision_mapping"]
STEPS=[m["local_step"] for m in MAPPING]


def digest(x):
    """Local deterministic sample-object fingerprint, not an owner signature."""
    return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def minute(x):
    return type(x) is int and 0<=x<1440


def iso_day(s):
    parsed=date.fromisoformat(s)
    if parsed.isoformat()!=s:
        raise ValueError("Noncanonical date")
    return parsed


def envelope(r,scenario,actor,version):
    return (r.get("fictional") is True and r.get("scope")==scenario["scope"]
            and r.get("case_id")==scenario["initial"]["case_id"]
            and r.get("actor")==actor and r.get("version")==version)


def valid_interval(x):
    return (set(x)=={"segment_id","start","end"} and bool(x["segment_id"])
            and minute(x["start"]) and minute(x["end"]) and x["start"]<x["end"])


def valid_split(segments):
    return (len(segments)==2 and all(valid_interval(x) for x in segments)
            and segments[0]["segment_id"]!=segments[1]["segment_id"]
            and segments[0]["end"]<segments[1]["start"])


def matching_request(r,state,require_receipt=True):
    return (r["scope"]==state["scope"] and r["employee_id"]==state["employee_id"]
            and r["shift_id"]==state["shift_id"] and r["shift_date"]==state["shift_date"]
            and r["received_date"]==state["request_date"] and minute(r["received_minute"])
            and bool(r["request_id"]) and bool(r["version"])
            and r["channel"] in ("private-employee-portal","private-clerk-intake")
            and valid_interval(r["interval"])
            and (not require_receipt or r["original_receipt_id"]==state["original_receipt"]["original_receipt_id"]))


def link(request):
    return {"request_id":request["request_id"],"version":request["version"],"request_sha256":digest(request)}


def corrected_draft(state):
    """Verify exactly one final-hour extension, keeping first segment and split gap unchanged."""
    original=state["original_record"]
    log=state["shift_log"]
    missing=state["first_request"]["interval"]
    old=original["segments"]; new=log["segments"]
    if (not valid_split(old) or not valid_split(new)
            or missing["end"]-missing["start"]!=60
            or new[0]!=old[0] or missing["segment_id"]!=old[1]["segment_id"]
            or new[1] != dict(old[1],end=missing["end"])
            or missing["start"]!=old[1]["end"] or new[1]["end"]!=log["handover_minute"]):
        raise ValueError("Not one confirmed missing final interval")
    return {"draft_id":state["scope"]+"-draft","version":"2","scope":state["scope"],
            "employee_id":state["employee_id"],"shift_id":state["shift_id"],"shift_date":state["shift_date"],
            "original_receipt_id":original["receipt_id"],"original_record_sha256":digest(original),
            "shift_log_sha256":digest(log),"segments":new,"added_interval":missing,
            "request_links":[link(state["first_request"])]}


def verify_recovery(scenario,state,draft,recovered,draft_minute):
    intr=scenario["interruption"]
    if not recovered or intr["before"]!="step-05":
        return None
    rec=intr["recovery_evidence"]
    if not envelope(rec,scenario,"Payroll clerk","2"):
        return None
    p=rec["payload"]
    r1=state["first_request"]; r2old=state["second_request_initial"]; r2=p["second_request"]
    missing=draft["added_interval"]
    if (p["reviewed_fixture"] is not True or p["draft_before_sha256"]!=digest(draft)
            or p["single_interval"]!=missing or not minute(p["linked_minute"])
            or not matching_request(r2old,state,require_receipt=False) or not matching_request(r2,state)
            or r2old["request_id"]==r1["request_id"] or r2["request_id"]!=r2old["request_id"]
            or intr["second_request_received_minute"]!=r2old["received_minute"]
            or not draft_minute<=r2old["received_minute"]<=r2["received_minute"]<=p["linked_minute"]
            or r2["interval"]["segment_id"]!=missing["segment_id"]
            or not missing["start"]<=r2["interval"]["start"]<r2["interval"]["end"]<=missing["end"]):
        return None
    kind=intr["kind"]
    if kind=="receipt-correction":
        if (r2old["original_receipt_id"]==state["original_receipt"]["original_receipt_id"]
                or r2old["version"]!="1" or r2["version"]!="2"
                or r2!=dict(r2old,version="2",original_receipt_id=state["original_receipt"]["original_receipt_id"],
                            received_minute=p["linked_minute"])
                or r2["interval"]!=missing
                or p["rejected_initial_request"]!={"request":r2old,"reason":"original-receipt-mismatch",
                          "reviewed_fixture":True,"disposition":"rejected-pairing-retained"}):
            return None
    elif kind in ("exact-duplicate","contained-overlap"):
        if (r2!=r2old or r2["version"]!="1" or p["rejected_initial_request"] is not None
                or (kind=="exact-duplicate" and r2["interval"]!=missing)
                or (kind=="contained-overlap" and r2["interval"]==missing)):
            return None
    else:
        return None
    expected=dict(draft,version="3",request_links=[link(r1),link(r2)])
    if p["draft_after"]!=expected:
        return None
    return expected


def check_fixture(scenario,recovered=False):
    """Verify the six documentary proof gates; no actual approval, register or payroll effect."""
    state=scenario["initial"]; records=scenario["evidence"]
    completed=set();draft=None;final=None
    for m in MAPPING:
        sid=m["local_step"]
        if not set(m["needs"])<=completed:
            continue
        try:
            r=records[sid]
            if not envelope(r,scenario,m["actor"],"1"):
                continue
            p=r["payload"]
            r1=state["first_request"]
            original=state["original_record"]
            log=state["shift_log"]
            valid=False
            if sid=="step-01":
                valid=(state["fictional"] is True and state["scope"]==scenario["scope"]
                       and state["native_effect"] is False and state["pay_calculation"] is False
                       and iso_day(state["shift_date"])<=iso_day(state["request_date"])
                       and p["recorded_privately"] is True and p["request"]==r1
                       and matching_request(r1,state) and r1["version"]=="1"
                       and r1["interval"]["end"]-r1["interval"]["start"]==60)
            elif sid=="step-02":
                valid=(p["guard_reviewed"] is True and p["supervisor_id"]==state["supervisor_id"]
                       and p["shift_log"]==log and log["scope"]==state["scope"]
                       and log["employee_id"]==state["employee_id"] and log["shift_id"]==state["shift_id"]
                       and log["shift_date"]==state["shift_date"] and valid_split(log["segments"])
                       and log["handover_minute"]==log["segments"][1]["end"]==r1["interval"]["end"]
                       and log["segments"][1]["segment_id"]==r1["interval"]["segment_id"]
                       and log["segments"][1]["start"]<=r1["interval"]["start"]
                       and p["confirmed_interval"]==r1["interval"]
                       and p["confirmation_date"]==state["request_date"] and minute(p["minute"])
                       and p["minute"]>=r1["received_minute"])
            elif sid=="step-03":
                expected={"original_receipt_id":original["receipt_id"],"record_version":original["version"],
                          "record_sha256":digest(original)}
                valid=(p["original_record"]==original and p["receipt"]==state["original_receipt"]==expected
                       and original["scope"]==state["scope"] and original["employee_id"]==state["employee_id"]
                       and original["shift_id"]==state["shift_id"] and original["shift_date"]==state["shift_date"]
                       and original["read_only"] is True and original["version"]=="1"
                       and original["receipt_id"]==r1["original_receipt_id"] and valid_split(original["segments"])
                       and minute(p["minute"]) and p["minute"]>=r1["received_minute"])
            elif sid=="step-04":
                expected=corrected_draft(state)
                valid=(p["draft"]==expected and minute(p["minute"])
                       and p["minute"]>=max(records["step-02"]["payload"]["minute"],records["step-03"]["payload"]["minute"]))
                if valid:draft=expected
            elif sid=="step-05":
                final=verify_recovery(scenario,state,draft,recovered,records["step-04"]["payload"]["minute"])
                if final is None:continue
                rec=scenario["interruption"]["recovery_evidence"]["payload"]
                valid=(p["decision"]=="approved-fixture-only" and p["guard_reviewed"] is True
                       and p["supervisor_id"]==state["supervisor_id"] and p["supervisor_id"]!=state["clerk_id"]
                       and p["scope"]==state["scope"] and p["draft_id"]==final["draft_id"]
                       and p["draft_version"]==final["version"] and p["draft_sha256"]==digest(final)
                       and p["reviewed_segments"]==final["segments"]
                       and minute(p["minute"]) and p["minute"]>=rec["linked_minute"])
            elif sid=="step-06":
                receipt=p["employee_private_receipt"];ack=p["employee_acknowledgement"]
                expected={"receipt_id":state["scope"]+"-receipt-corrected","issued_date":state["request_date"],
                          "issued_minute":receipt["issued_minute"],"original_receipt_id":original["receipt_id"],
                          "draft_id":final["draft_id"],"draft_version":final["version"],"draft_sha256":digest(final),
                          "employee_id":state["employee_id"],"scope":state["scope"],"segments":final["segments"]}
                valid=(p["guard_reviewed"] is True and receipt==expected
                       and receipt["receipt_id"]!=original["receipt_id"] and minute(receipt["issued_minute"])
                       and receipt["issued_minute"]>=records["step-05"]["payload"]["minute"]
                       and p["recipient_fixture"]=={"fictional":True,"scope":state["scope"],"employee_id":state["employee_id"],
                           "shift_id":state["shift_id"],"audience":"own-record-only","reviewed":True,"revoked":False}
                       and ack=={"fictional":True,"scope":state["scope"],"employee_id":state["employee_id"],
                           "shift_id":state["shift_id"],"original_receipt_id":original["receipt_id"],
                           "correction_receipt_id":receipt["receipt_id"],"draft_version":final["version"],
                           "draft_sha256":digest(final),"date":state["request_date"],"minute":ack["minute"],"acknowledged":True}
                       and minute(ack["minute"]) and ack["minute"]>=receipt["issued_minute"]
                       and p["original_record_after"]==original
                       and p["time_register_after"]==state["private"]["time_register_snapshot"]
                       and p["pay_processing_after"]==state["private"]["pay_processing"]
                       and p["native_effect"] is False and p["pay_calculation"] is False)
            if valid:
                completed.add(sid)
        except (KeyError,TypeError,ValueError,AttributeError,IndexError):
            continue
    result={"completed":sorted(completed),"blocked":sorted(set(STEPS)-completed),"elapsed_minutes":None,
            "native_effect":False,"pay_calculation":False,"public_release_authorized":False}
    if "step-04" in completed:
        result["draft_interval_count"]=1
    if "step-06" in completed:
        result.update(elapsed_minutes=records["step-06"]["payload"]["employee_acknowledgement"]["minute"]-state["first_request"]["received_minute"],
                      linked_request_count=len(final["request_links"]),employee_acknowledged=True)
    # The raw private employee receipt and individual interval values never appear here.
    return result


class ReplayTests(unittest.TestCase):
    def test_source_mapping(self):
        self.assertEqual([m["native_decision"] for m in MAPPING],["D01","D02","D03","D04","D05","D06"])
        self.assertEqual([m["pattern"] for m in MAPPING],["M01","M38","M04","M42","M35","M52"])
        self.assertEqual([m["source_guard"] for m in MAPPING],[False,True,False,False,True,True])
        self.assertEqual(REPLAY["source_exception"]["pattern"],"M23")
        roles={r["id"]:r["title"] for r in PACK["models"][0]["roles"]}
        self.assertIn("employee",roles)
        for scenario in PACK["models"][0]["scenarios"]:
            for step,m in zip(scenario["steps"],MAPPING,strict=True):
                self.assertEqual((step["id"],step["pattern_ref"],roles[step["role"]],step["needs"]),
                                 (m["local_step"],"pattern:"+m["pattern"],m["actor"],m["needs"]))
            self.assertEqual(scenario["interruption"]["before"],"step-05")

    def test_three_rehearsals(self):
        for f in REPLAY["scenarios"]:
            with self.subTest(scenario=f["scenario"]):
                saved=copy.deepcopy(f)
                for expected,actual in [(f["expected_before_recovery"],check_fixture(f)),
                                        (f["expected_after_recovery"],check_fixture(f,True))]:
                    for k,v in expected.items():self.assertEqual(actual[k],v)
                    self.assertFalse(actual["native_effect"])
                    self.assertFalse(actual["pay_calculation"])
                    self.assertFalse(actual["public_release_authorized"])
                self.assertEqual(f,saved)

    def test_independent_supervisor_and_receipt_branch(self):
        for f in REPLAY["scenarios"]:
            bad=copy.deepcopy(f);bad["evidence"]["step-02"]["payload"]["guard_reviewed"]=False
            self.assertEqual(check_fixture(bad,True)["completed"],["step-01","step-03"])
            bad=copy.deepcopy(f);bad["evidence"]["step-03"]["payload"]["receipt"]["record_sha256"]="wrong"
            self.assertEqual(check_fixture(bad,True)["completed"],["step-01","step-02"])

    def test_scope_version_actor_and_fictional(self):
        cases=REPLAY["scenarios"]
        for i,f in enumerate(cases):
            for sid in STEPS:
                for field,value in [("scope",cases[(i+1)%3]["scope"]),("case_id","wrong"),("actor","wrong"),
                                    ("version","stale"),("fictional",False)]:
                    with self.subTest(scenario=f["scenario"],step=sid,field=field):
                        bad=copy.deepcopy(f);bad["evidence"][sid][field]=value
                        self.assertIn(sid,check_fixture(bad,True)["blocked"])
            bad=copy.deepcopy(f)
            bad["interruption"]["recovery_evidence"]=copy.deepcopy(cases[(i+1)%3]["interruption"]["recovery_evidence"])
            self.assertEqual(check_fixture(bad,True)["completed"],STEPS[:4])

    def test_substantive_rejections(self):
        mutations=[
            ("step-01",lambda f:f["evidence"]["step-01"]["payload"].update(recorded_privately=False)),
            ("step-01",lambda f:f["evidence"]["step-01"]["payload"]["request"].update(original_receipt_id="wrong")),
            ("step-02",lambda f:f["evidence"]["step-02"]["payload"].update(guard_reviewed=False)),
            ("step-02",lambda f:f["evidence"]["step-02"]["payload"]["confirmed_interval"].update(end=999)),
            ("step-03",lambda f:f["evidence"]["step-03"]["payload"]["receipt"].update(record_version="stale")),
            ("step-04",lambda f:f["evidence"]["step-04"]["payload"]["draft"]["segments"][0].update(end=999)),
            ("step-04",lambda f:f["evidence"]["step-04"]["payload"]["draft"]["segments"][1].update(end=1400)),
            ("step-04",lambda f:f["evidence"]["step-04"]["payload"]["draft"].update(original_record_sha256="wrong")),
            ("step-05",lambda f:f["interruption"]["recovery_evidence"]["payload"]["draft_after"]["request_links"].pop()),
            ("step-05",lambda f:f["interruption"]["recovery_evidence"]["payload"]["draft_after"]["segments"][1].update(end=1400)),
            ("step-05",lambda f:f["interruption"]["recovery_evidence"]["payload"]["second_request"].update(employee_id="wrong")),
            ("step-05",lambda f:f["interruption"]["recovery_evidence"]["payload"]["second_request"].update(shift_id="wrong")),
            ("step-05",lambda f:f["interruption"]["recovery_evidence"]["payload"]["second_request"].update(original_receipt_id="wrong")),
            ("step-05",lambda f:f["interruption"]["recovery_evidence"]["payload"]["second_request"]["interval"].update(end=1400)),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"].update(guard_reviewed=False)),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"].update(draft_version="2")),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"].update(draft_sha256="wrong")),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"].update(guard_reviewed=False)),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["recipient_fixture"].update(revoked=True)),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["recipient_fixture"].update(employee_id="wrong")),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["recipient_fixture"].update(audience="public")),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["employee_acknowledgement"].update(acknowledged=False)),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["employee_acknowledgement"].update(correction_receipt_id="wrong")),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["employee_acknowledgement"].update(original_receipt_id="wrong")),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["employee_acknowledgement"].update(minute=0)),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["employee_private_receipt"].update(other_employee_hours="private")),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["original_record_after"].update(version="2")),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["time_register_after"].clear()),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["pay_processing_after"].update(state="calculated")),
        ]
        for f in REPLAY["scenarios"]:
            for i,(sid,mutate) in enumerate(mutations):
                with self.subTest(scenario=f["scenario"],mutation=i):
                    bad=copy.deepcopy(f);mutate(bad);result=check_fixture(bad,True)
                    self.assertIn(sid,result["blocked"])
                    self.assertIsNone(result["elapsed_minutes"])

    def test_corrected_request_and_overlap(self):
        a,b,c=REPLAY["scenarios"]
        bad=copy.deepcopy(b); rec=bad["interruption"]["recovery_evidence"]["payload"];rec["second_request"]["interval"]["start"]-=60
        self.assertEqual(check_fixture(bad,True)["completed"],STEPS[:4])
        for mutate in [
            lambda p:p.update(rejected_initial_request=None),
            lambda p:p["rejected_initial_request"].update(reviewed_fixture=False),
            lambda p:p["second_request"].update(version="1"),
            lambda p:p["second_request"].update(original_receipt_id="wrong"),
        ]:
            bad=copy.deepcopy(c);mutate(bad["interruption"]["recovery_evidence"]["payload"])
            self.assertEqual(check_fixture(bad,True)["completed"],STEPS[:4])
        for f in (a,b,c):
            draft=f["evidence"]["step-04"]["payload"]["draft"]
            revised=f["interruption"]["recovery_evidence"]["payload"]["draft_after"]
            self.assertEqual(draft["draft_id"],revised["draft_id"])
            self.assertEqual(draft["segments"],revised["segments"])
            self.assertEqual(draft["added_interval"],revised["added_interval"])
            self.assertEqual(len(revised["request_links"]),2)

    def test_measure_and_privacy(self):
        for f in REPLAY["scenarios"]:
            result=check_fixture(f,True)
            self.assertEqual(set(result),{"completed","blocked","elapsed_minutes","native_effect","pay_calculation",
                                          "public_release_authorized","draft_interval_count","linked_request_count","employee_acknowledged"})
            self.assertNotIn(f["initial"]["employee_id"],json.dumps(result))
            self.assertNotIn(f["initial"]["original_receipt"]["original_receipt_id"],json.dumps(result))
            self.assertNotIn(f["initial"]["private"]["employee_contact"],json.dumps(result))
            self.assertEqual(result["elapsed_minutes"],
                f["evidence"]["step-06"]["payload"]["employee_acknowledgement"]["minute"]-f["initial"]["first_request"]["received_minute"])


if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if result.wasSuccessful():
        print(json.dumps({"assignment":"R055","scenarios":len(REPLAY["scenarios"]),"test_methods":result.testsRun,"status":"pass",
                          "native_effect":False,"pay_calculation":False,
                          "measurements":[{"scenario":f["scenario"],"before":check_fixture(f)["elapsed_minutes"],
                                           "after":check_fixture(f,True)["elapsed_minutes"],"intervals":check_fixture(f,True)["draft_interval_count"],
                                           "requests":check_fixture(f,True)["linked_request_count"]} for f in REPLAY["scenarios"]]}))
    raise SystemExit(not result.wasSuccessful())
