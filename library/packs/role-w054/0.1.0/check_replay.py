"""Read-only, W054-specific synthetic proof verification. No reporting/accounting effects."""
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
    """Deterministic fingerprint of a local fixture object, not a native signature."""
    return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def envelope(r,scenario,actor,version):
    return (r.get("fictional") is True and r.get("scope")==scenario["scope"]
            and r.get("case_id")==scenario["initial"]["case_id"]
            and r.get("actor")==actor and r.get("version")==version)


def iso_day(s):
    parsed=date.fromisoformat(s)
    if parsed.isoformat()!=s:
        raise ValueError("Noncanonical date")
    return parsed


def valid_reports(state,p):
    reports=state["reports"]
    if len(reports)!=2 or len({x["body"]["report_id"] for x in reports})!=2 or p["saved_reports"]!=reports:
        return False
    metadata=[]
    for i,r in enumerate(reports):
        b=r["body"]
        heads=["Row","Carton","Depot","Carrier reference",["Packed on","Collected on"][i]]
        if (r["fixture_sha256"]!=digest(b) or b["scope"]!=state["scope"] or b["period"]!=state["months"][i]
                or b["read_only"] is not True or b["headings"]!=heads or type(b["row_count"]) is not int
                or b["row_count"]!=len(b["rows"]) or len({row["Row"] for row in b["rows"]})!=len(b["rows"])
                or iso_day(b["run_date"]).isoformat()[:7]<b["period"]
                or any(set(row)!=set(heads) or iso_day(row[heads[-1]]).isoformat()[:7]!=b["period"] for row in b["rows"])):
            return False
        metadata.append({"report_id":b["report_id"],"run_date":b["run_date"],"row_count":b["row_count"],
                         "headings":b["headings"],"fixture_sha256":r["fixture_sha256"]})
    return p["recorded_totals"]==metadata


def valid_definitions(state,p):
    if p["guard_reviewed"] is not True or p["definitions"]!=state["dated_definitions"] or len(p["definitions"])!=2:
        return False
    for i,(d,r) in enumerate(zip(p["definitions"],state["reports"],strict=True)):
        b=r["body"]
        if (d["scope"]!=state["scope"] or d["reviewed_fixture"] is not True
                or d["report_id"]!=b["report_id"] or d["report_version"]!=b["report_version"]
                or d["report_sha256"]!=r["fixture_sha256"]
                or d["date_column"]!=["Packed on","Collected on"][i]
                or d["date_rule"]!=["packed_date","pickup_date"][i]
                or iso_day(d["dated_definition"])>iso_day(b["run_date"])):
            return False
    return True


def log_key(x):
    return x["carton_number"],x["depot"],x["carrier_ref"]


def report_key(row):
    return row["Carton"],row["Depot"],row["Carrier reference"]


def valid_log(state,p):
    log=state["dispatch_log"]
    months=state["months"]
    if (p["dispatch_log"]!=log or p["log_sha256"]!=state["dispatch_log_sha256"]
            or digest(log)!=state["dispatch_log_sha256"] or len({x["shipment_id"] for x in log})!=len(log)
            or len({log_key(x) for x in log})!=len(log)
            or any(x["scope"]!=state["scope"] or not all(log_key(x)) or not x["shipment_id"]
                   or iso_day(x["packed_date"])>iso_day(x["pickup_date"]) for x in log)):
        return False
    return p["april_to_may"]==[x["shipment_id"] for x in log if x["packed_date"][:7]==months[0] and x["pickup_date"][:7]==months[1]]


def verify_pairing(scenario,state,recovered):
    intr=scenario["interruption"]
    if not recovered or intr["before"]!="step-04":
        return None
    rec=intr["recovery_evidence"]
    if not envelope(rec,scenario,"Dispatch clerk","2"):
        return None
    p=rec["payload"]
    log=state["dispatch_log"]
    pairs=p["pairs"]
    if (p["reviewed_fixture"] is not True or p["mapping_revision"]!="2"
            or p["carrier_records"]!=state["carrier_records"]
            or len(pairs)!=len(log) or len({log_key(x) for x in pairs})!=len(pairs)
            or len({x["shipment_id"] for x in pairs})!=len(pairs)):
        return None
    # Require a one-to-one mapping, not carton-number equality.
    by_key={log_key(x):x for x in log}
    carrier_by_id={c["shipment_id"]:c for c in state["carrier_records"]}
    if len(carrier_by_id)!=len(log):
        return None
    for pair in pairs:
        item=by_key[log_key(pair)]
        c=carrier_by_id[pair["shipment_id"]]
        if (pair["scope"]!=state["scope"] or pair["shipment_id"]!=item["shipment_id"]
                or c!={"scope":state["scope"],"shipment_id":item["shipment_id"],"depot":item["depot"],
                       "carrier_ref":item["carrier_ref"],"record_revision":pair["carrier_record_revision"],
                       "reviewed_fixture":True,"withdrawn":False}):
            return None
    reused=[q for q in pairs if q["carton_number"]==p["reused_carton"]]
    if (len(reused)!=2 or len({x["shipment_id"] for x in reused})!=2
            or p["distinct_shipment_refs"]!=[x["shipment_id"] for x in reused]):
        return None
    if intr["kind"]=="withdrawn-pairing":
        stale=p["withdrawn_pairing"]
        if (stale!=state["withdrawn_pairing"] or stale["scope"]!=state["scope"]
                or stale["withdrawn"] is not True or stale["mapping_revision"]!="1"
                or stale["carton_number"]!=p["reused_carton"]
                or stale["incorrect_shipment_id"]!=reused[0]["shipment_id"]
                or (stale["depot"],stale["carrier_ref"])!=(reused[1]["depot"],reused[1]["carrier_ref"])
                or reused[1]["carrier_record_revision"]!="2"):
            return None
    elif intr["kind"] not in ("reused-number","two-boundaries") or p["withdrawn_pairing"] is not None:
        return None
    return pairs


def comparison_from_sources(state,pairs):
    """Verify original report-row coverage and recompute both period/date-rule counts.

    Two filtered exports alone cannot show the other period/rule combinations;
    the explicit pinned complete synthetic dispatch log supplies this evidence.
    """
    log=state["dispatch_log"]
    by_key={log_key(x):x for x in log}
    pair_by_key={log_key(x):x["shipment_id"] for x in pairs}
    for report,d in zip(state["reports"],state["dated_definitions"],strict=True):
        body=report["body"]
        rule=d["date_rule"]; column=d["date_column"]; period=body["period"]
        # Reconcile report row identity AND event date; reject missing/extra/double rows.
        observed=[]
        for row in body["rows"]:
            key=report_key(row); item=by_key[key]
            if pair_by_key[key]!=item["shipment_id"] or row[column]!=item[rule]:
                raise ValueError("Unmatched report row")
            observed.append(item["shipment_id"])
        expected=[x["shipment_id"] for x in log if x[rule][:7]==period]
        if len(observed)!=len(set(observed)) or set(observed)!=set(expected):
            raise ValueError("Report row coverage mismatch")
    m1,m2=state["months"]
    totals={m:{rule:sum(x[rule][:7]==m for x in log) for rule in ("packed_date","pickup_date")} for m in (m1,m2)}
    moves=[{"shipment_id":x["shipment_id"],"packed_period":x["packed_date"][:7],"pickup_period":x["pickup_date"][:7]}
           for x in log if x["packed_date"][:7]!=x["pickup_date"][:7] and ({x["packed_date"][:7],x["pickup_date"][:7]}&{m1,m2})]
    gap=state["reports"][1]["body"]["row_count"]-state["reports"][0]["body"]["row_count"]
    delta=totals[m2]["pickup_date"]-totals[m2]["packed_date"]
    # The May boundary difference must be independently accounted for by actual inflows/outflows.
    in_count=sum(x["pickup_period"]==m2 and x["packed_period"]!=m2 for x in moves)
    out_count=sum(x["packed_period"]==m2 and x["pickup_period"]!=m2 for x in moves)
    if delta!=in_count-out_count:
        raise ValueError("Date-rule balance mismatch")
    baseline=totals[m2]["packed_date"]-totals[m1]["packed_date"]
    if gap!=baseline+delta:
        raise ValueError("Observed gap cannot be reconciled")
    return {"totals":totals,"movements":moves,"observed_gap":gap,"may_date_rule_delta":delta,
            "packing_baseline_delta":baseline,"remaining_unexplained":abs(gap-delta)}


def check_fixture(scenario,recovered=False):
    state=scenario["initial"]
    records=scenario["evidence"]
    completed=set()
    pairs=None
    comp=None
    gap=None
    for m in MAPPING:
        sid=m["local_step"]
        if not set(m["needs"])<=completed:
            continue
        try:
            r=records[sid]
            if not envelope(r,scenario,m["actor"],"1"):
                continue
            p=r["payload"]
            valid=False
            if sid=="step-01":
                valid=(state["fictional"] is True and state["scope"]==scenario["scope"]
                       and state["native_effect"] is False and state["adjustment_effect"] is False
                       and valid_reports(state,p))
                if valid:
                    gap=state["reports"][1]["body"]["row_count"]-state["reports"][0]["body"]["row_count"]
            elif sid=="step-02":
                valid=valid_definitions(state,p)
            elif sid=="step-03":
                valid=valid_log(state,p)
            elif sid=="step-04":
                pairs=verify_pairing(scenario,state,recovered)
                if pairs is None:
                    continue
                calculated=comparison_from_sources(state,pairs)
                valid=(p["guard_reviewed"] is True and p["pairing_digest"]==digest(pairs)
                       and p["comparison"]==calculated)
                if valid:
                    comp=calculated
            elif sid=="step-05":
                example=p["worked_example"]
                item=next(x for x in state["dispatch_log"] if x["shipment_id"]==example["shipment_id"])
                refs=[row["Row"] for report in state["reports"] for row in report["body"]["rows"]
                      if report_key(row)==log_key(item)]
                valid=(item["packed_date"][:7]==state["months"][0] and item["pickup_date"][:7]==state["months"][1]
                       and len(refs)==2 and example["report_row_refs"]==refs
                       and example["packed_period"]==state["months"][0] and example["pickup_period"]==state["months"][1]
                       and example["full_comparison_digest"]==digest(comp))
            elif sid=="step-06":
                # Recompute from exact source objects, rather than trust the accountant's totals.
                repeated=comparison_from_sources(state,pairs)
                reviewer=state["analyst_id"]
                valid=(p["guard_reviewed"] is True and reviewer!=state["accountant_id"]
                       and p["reviewer_fixture"]=={"fictional":True,"scope":state["scope"],"case_id":state["case_id"],
                            "reviewer":reviewer,"role":"reporting-analyst","reviewed":True,"revoked":False}
                       and p["original_report_sha256s"]==[r["fixture_sha256"] for r in state["reports"]]
                       and p["dispatch_log_sha256"]==state["dispatch_log_sha256"]
                       and p["reproduced_comparison"]==repeated==comp and repeated["remaining_unexplained"]==0
                       and p["reports_after"]==state["reports"]
                       and p["formal_adjustment_after"]==state["private"]["formal_adjustment"]
                       and p["accounting_entries_after"]==state["private"]["accounting_entries"]
                       and p["native_effect"] is False and p["adjustment_effect"] is False)
            if valid:
                completed.add(sid)
        except (KeyError,ValueError,TypeError,AttributeError,IndexError,StopIteration):
            continue
    result={"completed":sorted(completed),"blocked":sorted(set(STEPS)-completed),"observed_gap":gap,
            "unexplained_count":abs(gap) if gap is not None else None,
            "native_effect":False,"adjustment_effect":False,"public_release_authorized":False}
    if "step-06" in completed:
        result.update(unexplained_count=comp["remaining_unexplained"],totals=comp["totals"],movement_count=len(comp["movements"]))
    return result


class ReplayTests(unittest.TestCase):
    def test_source_mapping(self):
        self.assertEqual([m["native_decision"] for m in MAPPING],["D01","D02","D03","D04","D05","D06"])
        self.assertEqual([m["pattern"] for m in MAPPING],["M16","M38","M17","M23","M56","M33"])
        self.assertEqual([m["source_guard"] for m in MAPPING],[False,True,False,True,False,True])
        self.assertEqual(REPLAY["source_exception"]["pattern"],"M04")
        roles={r["id"]:r["title"] for r in PACK["models"][0]["roles"]}
        for s in PACK["models"][0]["scenarios"]:
            for step,m in zip(s["steps"],MAPPING,strict=True):
                self.assertEqual((step["id"],step["pattern_ref"],roles[step["role"]],step["needs"]),
                                 (m["local_step"],"pattern:"+m["pattern"],m["actor"],m["needs"]))
            self.assertEqual(s["interruption"]["before"],"step-04")

    def test_original_transfer_correction(self):
        for f in REPLAY["scenarios"]:
            with self.subTest(scenario=f["scenario"]):
                saved=copy.deepcopy(f)
                for expected,actual in [(f["expected_before_recovery"],check_fixture(f)),
                                        (f["expected_after_recovery"],check_fixture(f,True))]:
                    for k,v in expected.items():self.assertEqual(actual[k],v)
                    self.assertFalse(actual["native_effect"])
                    self.assertFalse(actual["adjustment_effect"])
                    self.assertFalse(actual["public_release_authorized"])
                self.assertEqual(f,saved)
        transfer=REPLAY["scenarios"][1]
        self.assertEqual(check_fixture(transfer,True)["movement_count"],3)
        self.assertEqual(check_fixture(transfer,True)["observed_gap"],1)

    def test_independent_definition_and_dispatch_branches(self):
        for f in REPLAY["scenarios"]:
            bad=copy.deepcopy(f);bad["evidence"]["step-02"]["payload"]["guard_reviewed"]=False
            self.assertEqual(check_fixture(bad,True)["completed"],["step-01","step-03"])
            bad=copy.deepcopy(f);bad["evidence"]["step-03"]["payload"]["april_to_may"].pop()
            self.assertEqual(check_fixture(bad,True)["completed"],["step-01","step-02"])

    def test_scope_version_actor_fictional(self):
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
            self.assertEqual(check_fixture(bad,True)["completed"],STEPS[:3])

    def test_semantic_rejections(self):
        mutations=[
            ("step-01",lambda f:f["evidence"]["step-01"]["payload"]["recorded_totals"][0].update(row_count=99)),
            ("step-01",lambda f:f["initial"]["reports"][0]["body"]["rows"].pop()),
            ("step-02",lambda f:f["evidence"]["step-02"]["payload"]["definitions"][0].update(date_rule="pickup_date")),
            ("step-02",lambda f:f["evidence"]["step-02"]["payload"]["definitions"][0].update(report_sha256="wrong")),
            ("step-03",lambda f:f["evidence"]["step-03"]["payload"]["dispatch_log"].pop()),
            ("step-04",lambda f:f["interruption"]["recovery_evidence"]["payload"]["pairs"][3].update(shipment_id=f["initial"]["dispatch_log"][0]["shipment_id"])),
            ("step-04",lambda f:f["interruption"]["recovery_evidence"]["payload"]["pairs"][3].update(carrier_ref="wrong")),
            ("step-04",lambda f:f["interruption"]["recovery_evidence"]["payload"]["distinct_shipment_refs"].pop()),
            ("step-04",lambda f:f["interruption"]["recovery_evidence"]["payload"]["carrier_records"][0].update(withdrawn=True)),
            ("step-04",lambda f:f["evidence"]["step-04"]["payload"].update(guard_reviewed=False)),
            ("step-04",lambda f:f["evidence"]["step-04"]["payload"]["comparison"]["movements"].pop()),
            ("step-04",lambda f:f["evidence"]["step-04"]["payload"]["comparison"].update(observed_gap=99)),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["worked_example"]["report_row_refs"].pop()),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["worked_example"].update(full_comparison_digest="wrong")),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["reproduced_comparison"].update(remaining_unexplained=99)),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"].update(guard_reviewed=False)),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["reviewer_fixture"].update(revoked=True)),
            ("step-06",lambda f:f["initial"].update(analyst_id=f["initial"]["accountant_id"])),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["reports_after"].pop()),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["formal_adjustment_after"].update(state="changed")),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["accounting_entries_after"].clear()),
        ]
        for f in REPLAY["scenarios"]:
            for i,(sid,mutate) in enumerate(mutations):
                with self.subTest(scenario=f["scenario"],mutation=i):
                    bad=copy.deepcopy(f);mutate(bad);result=check_fixture(bad,True)
                    self.assertIn(sid,result["blocked"])
                    self.assertNotIn("totals",result)

    def test_coverage_and_revision_specific(self):
        f=REPLAY["scenarios"][2]
        for mutate in [lambda p:p["withdrawn_pairing"].update(withdrawn=False),
                       lambda p:p["pairs"][3].update(carrier_record_revision="1"),
                       lambda p:p["withdrawn_pairing"].update(incorrect_shipment_id="wrong")]:
            bad=copy.deepcopy(f);mutate(bad["interruption"]["recovery_evidence"]["payload"])
            self.assertEqual(check_fixture(bad,True)["completed"],STEPS[:3])
        # Even if report metadata is repinned, coverage mismatch cannot be hidden.
        original=copy.deepcopy(REPLAY["scenarios"][0])
        state=original["initial"]
        state["reports"][0]["body"]["rows"].pop()
        state["reports"][0]["body"]["row_count"]-=1
        state["reports"][0]["fixture_sha256"]=digest(state["reports"][0]["body"])
        pairs=original["interruption"]["recovery_evidence"]["payload"]["pairs"]
        with self.assertRaises(ValueError):
            comparison_from_sources(state,pairs)

    def test_real_volume_change_not_mislabeled_as_date_rule(self):
        # A separate fictional extra May shipment adds one unit to the observed gap
        # but is not a date-boundary movement. Do not attribute it to the date rule.
        f=copy.deepcopy(REPLAY["scenarios"][0])
        state=f["initial"]
        extra=dict(state["dispatch_log"][-1],shipment_id="fiction-a-extra-shipment",
                   carton_number="C-99",carrier_ref="fiction-a-extra-carrier")
        state["dispatch_log"].append(extra)
        report=state["reports"][1]["body"]
        report["rows"].append({"Row":"fiction-a-extra-report-row","Carton":extra["carton_number"],
                               "Depot":extra["depot"],"Carrier reference":extra["carrier_ref"],
                               "Collected on":extra["pickup_date"]})
        report["row_count"]+=1
        pairs=f["interruption"]["recovery_evidence"]["payload"]["pairs"]+[{
            "carton_number":extra["carton_number"],"depot":extra["depot"],"carrier_ref":extra["carrier_ref"],
            "shipment_id":extra["shipment_id"],"carrier_record_revision":"1","scope":extra["scope"]}]
        compared=comparison_from_sources(state,pairs)
        self.assertEqual(compared["observed_gap"],3)
        self.assertEqual(compared["may_date_rule_delta"],2)
        self.assertEqual(compared["packing_baseline_delta"],1)
        self.assertEqual(compared["remaining_unexplained"],1)

    def test_aggregate_privacy(self):
        for f in REPLAY["scenarios"]:
            result=check_fixture(f,True)
            self.assertEqual(set(result),{"completed","blocked","observed_gap","unexplained_count","native_effect",
                                          "adjustment_effect","public_release_authorized","totals","movement_count"})
            self.assertNotIn(f["initial"]["dispatch_log"][0]["carrier_ref"],json.dumps(result))
            self.assertNotIn(f["initial"]["dispatch_log"][0]["shipment_id"],json.dumps(result))
            self.assertNotIn(f["initial"]["private"]["carrier_contacts"],json.dumps(result))


if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if result.wasSuccessful():
        print(json.dumps({"assignment":"R054","scenarios":len(REPLAY["scenarios"]),"test_methods":result.testsRun,
                          "status":"pass","native_effect":False,"adjustment_effect":False,
                          "measurements":[{"scenario":f["scenario"],"before":check_fixture(f)["unexplained_count"],
                                           "after":check_fixture(f,True)["unexplained_count"],"movements":check_fixture(f,True)["movement_count"]}
                                          for f in REPLAY["scenarios"]]}))
    raise SystemExit(not result.wasSuccessful())
