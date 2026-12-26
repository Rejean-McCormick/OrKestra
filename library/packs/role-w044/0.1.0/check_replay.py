"""Inspect fixed W044 fictional count/move records; not an inventory or workflow runtime."""
from copy import deepcopy
from datetime import datetime
from pathlib import Path
import json
import unittest

ROOT=Path(__file__).parent
PACK=json.loads((ROOT/"pack.json").read_text())
REPLAY=json.loads((ROOT/"replay.json").read_text())
MAP={r["local_step"]:r for r in REPLAY["decision_mapping"]}
FIXTURES=REPLAY["scenarios"]


def t(value):
    return datetime.fromisoformat(value.replace("Z","+00:00"))


def scoped(row,f,scope):
    return (isinstance(row,dict) and row.get("fictional") is True
            and row.get("organization_scope")==f["organization_scope"]
            and row.get("scope")==scope and row.get("case_id")==f["case_id"] and row.get("sku")==f["sku"])


def observed(row,f,scope,location,kind,revision):
    if not scoped(row,f,scope):return False
    refs=row.get("unit_refs",[])
    return (row.get("status")=="observed" and row.get("location")==location and row.get("kind")==kind
            and row.get("revision")==revision and type(row.get("count")) is int and row["count"]>=0
            and len(refs)==len(set(refs))==row["count"] and all(x.startswith("fiction-") for x in refs))


def disjoint(*rows):
    refs=[x for row in rows for x in row["unit_refs"]]
    return len(refs)==len(set(refs))


def location_projection(record, *, tenant,scope,revision,when,reviewed=False):
    """Allowlist for a declared current fixture location record, never a grant/publication."""
    if (not reviewed or not record or record.get("fictional") is not True
        or record.get("organization_scope")!=tenant or record.get("scope")!=scope
        or record.get("revision")!=revision or record.get("status")!="candidate"
        or record.get("change_kind")!="location-only"):
        return {}
    displays=[x for x in record["locations"] if x["kind"]=="temporary-display"]
    if len(displays)!=1 or not t(record["saved_at"])<=t(when)<=t(displays[0]["remove_by"]):return {}
    return {"sku":record["sku"],"home_shelf":record["home_shelf"],"temporary_location":displays[0]["location"],
            "remove_by":displays[0]["remove_by"],"revision":revision}


def inspect(f,recovered=False,withheld=()):
    """Check evidence graph and current observations. No stock transaction or quantity write."""
    e=f["evidence"];sc=f["scopes"];start=f["initial_record"];i=f["interruption"]
    home,move,reserve,pair,updated,lookup=[e[s]["value"] for s in MAP]
    count=pair["count"];recon=pair["reconciliation"];latest=i["latest_move"];old_empty=i["old_display_recount"];new=i["new_display_recount"];rec=i["reconciliation"]
    done=[]
    def verified(sid,scope):
        row=e[sid];m=MAP[sid]
        return (sid not in withheld and set(m["needs"])<=set(done) and row.get("fictional") is True
                and row.get("case_id")==f["case_id"] and row.get("organization_scope")==f["organization_scope"]
                and row.get("scope")==scope and row.get("actor")==m["actor"] and row.get("version")==1
                and (not m["source_guard"] or row.get("guard_reviewed") is True))
    start_ok=(scoped(start,f,sc["record"]) and start["revision"]==1 and bool(start["record_id"])
              and type(start["quantity_on_hand"]) is int and start["quantity_on_hand"]>=0
              and len({x["location"] for x in start["locations"]})==len(start["locations"])
              and sum(x["recorded_count"] for x in start["locations"])==start["quantity_on_hand"]
              and any(x["kind"]=="home" and x["location"]==start["home_shelf"] for x in start["locations"]))
    if (verified("step-01",sc["shelf"]) and start_ok
        and observed(home,f,sc["shelf"],start["home_shelf"],"home",1)
        and home["count"]==0 and t(start["recorded_at"])<=t(home["observed_at"])):
        done.append("step-01")
    if (verified("step-02",sc["display"]) and scoped(move,f,sc["display"])
        and move["status"]=="recorded" and move["revision"]==1 and move["source"]==home["location"]
        and move["source"]!=move["destination"] and type(move["quantity"]) is int
        and 0<move["quantity"]<=start["quantity_on_hand"]
        and move["quantity"]==len(set(move["unit_refs"]))==len(move["unit_refs"])
        and t(move["moved_at"])<=t(home["observed_at"])<=t(move["remove_by"])):
        done.append("step-02")
    known_reserve=[x for x in start["locations"] if x["kind"]=="reserve"]
    if (verified("step-03",sc["reserve"]) and observed(reserve,f,sc["reserve"],f["reserve_check_location"],"reserve",1)
        and reserve["location"]!=home["location"] and reserve["location"]!=move["destination"]
        and t(home["observed_at"])<=t(reserve["observed_at"])
        and (reserve["count"]==0 if not known_reserve else len(known_reserve)==1
             and reserve["location"]==known_reserve[0]["location"] and reserve["count"]==known_reserve[0]["recorded_count"])):
        done.append("step-03")
    if (verified("step-04",sc["shelf"]) and observed(count,f,sc["display"],move["destination"],"display",1)
        and scoped(recon,f,sc["shelf"]) and disjoint(home,reserve,count)
        and set(count["unit_refs"])==set(move["unit_refs"]) and count["count"]==move["quantity"]
        and recon["move_revision"]==move["revision"]
        and (recon["shelf_count"],recon["reserve_count"],recon["display_count"])==(home["count"],reserve["count"],count["count"])
        and recon["observed_total"]==home["count"]+reserve["count"]+count["count"]==recon["recorded_quantity"]==start["quantity_on_hand"]
        and max(t(home["observed_at"]),t(reserve["observed_at"]),t(count["observed_at"]))<=t(recon["reconciled_at"])
        and t(move["moved_at"])<=t(count["observed_at"])<=t(move["remove_by"])):
        done.append("step-04")
    current_ok=False;shortfall=False;review_pending=False;total=None
    if recovered and "step-04" in done:
        current_ok=(scoped(latest,f,sc["display"]) and latest["revision"]==move["revision"]+1
          and latest["supersedes_revision"]==move["revision"] and latest["status"]=="recorded"
          and latest["source"]==move["destination"] and latest["destination"] not in (home["location"],reserve["location"],move["destination"])
          and latest["quantity"]==move["quantity"] and latest["unit_refs"]==move["unit_refs"]
          and t(recon["reconciled_at"])<t(latest["moved_at"])<t(latest["remove_by"])
          and observed(old_empty,f,sc["display"],move["destination"],"display",latest["revision"])
          and old_empty["count"]==0 and observed(new,f,sc["display"],latest["destination"],"display",latest["revision"])
          and t(latest["moved_at"])<=t(old_empty["observed_at"])<=t(new["observed_at"])<=t(latest["remove_by"])
          and set(new["unit_refs"])<=set(latest["unit_refs"]) and disjoint(home,reserve,old_empty,new)
          and scoped(rec,f,sc["shelf"]) and rec["move_revision"]==latest["revision"]
          and (rec["shelf_count"],rec["reserve_count"],rec["display_count"])==(home["count"],reserve["count"],new["count"])
          and rec["observed_total"]==home["count"]+reserve["count"]+old_empty["count"]+new["count"]
          and rec["recorded_quantity"]==start["quantity_on_hand"] and t(new["observed_at"])<=t(rec["reconciled_at"]))
        if current_ok:
            total=rec["observed_total"];shortfall=total<start["quantity_on_hand"]
            req=i["shortfall_review"]
            if shortfall:
                review_pending=(scoped(req,f,sc["review"]) and rec["status"]=="shortfall"
                    and req["recipient"]=="inventory-control" and req["status"]=="pending-owner-review"
                    and bool(req["request_id"]) and req["record_id"]==start["record_id"] and req["record_revision"]==start["revision"]
                    and req["recorded_quantity"]==start["quantity_on_hand"] and req["observed_total"]==total
                    and req["shortfall"]==start["quantity_on_hand"]-total and req["move_revision"]==latest["revision"]
                    and req["latest_count_at"]==new["observed_at"] and t(req["reported_at"])>=t(rec["reconciled_at"])
                    and req["quantity_adjustment_authorized"] is False and req["native_effect"] is False
                    and updated is None and not f["location_updates"])
    wanted=[{"location":home["location"],"kind":"home","observed_count":home["count"]}]
    if reserve["count"]:wanted.append({"location":reserve["location"],"kind":"reserve","observed_count":reserve["count"]})
    wanted.append({"location":latest["destination"],"kind":"temporary-display","observed_count":new["count"],"remove_by":latest["remove_by"]})
    if (verified("step-05",sc["record"]) and current_ok and not shortfall and total==start["quantity_on_hand"]
        and rec["status"]=="matched" and i["shortfall_review"] is None and scoped(updated,f,sc["record"])
        and len(f["location_updates"])==1 and f["location_updates"][0]==updated
        and updated["record_id"]==start["record_id"] and updated["previous_revision"]==1 and updated["revision"]==2
        and updated["home_shelf"]==start["home_shelf"] and updated["quantity_on_hand"]==start["quantity_on_hand"]
        and updated["locations"]==wanted and updated["move_revision"]==latest["revision"]
        and updated["latest_count_at"]==new["observed_at"] and t(rec["reconciled_at"])<=t(updated["saved_at"])<=t(latest["remove_by"])
        and updated["change_kind"]=="location-only" and updated["status"]=="candidate"):
        done.append("step-05")
    if (verified("step-06",sc["reserve"]) and scoped(lookup,f,sc["reserve"])
        and lookup["record_id"]==updated["record_id"] and lookup["record_revision"]==updated["revision"]
        and lookup["lookup_actor"]=="fiction-second-stocker-"+f["scenario"]
        and t(updated["saved_at"])<=t(lookup["opened_at"])<=t(lookup["found_at"])<=t(latest["remove_by"])
        and lookup["found_location"]==latest["destination"] and set(lookup["found_unit_refs"])==set(new["unit_refs"])
        and len(set(lookup["found_unit_refs"]))==len(lookup["found_unit_refs"])==lookup["found_count"]==new["count"]
        and lookup["asked_for_directions"] is False and lookup["status"]=="found"):
        done.append("step-06")
    return {"completed":done,"blocked":[sid for sid in MAP if sid not in done],
            "location_update_count":int("step-05" in done),"recorded_quantity":start["quantity_on_hand"],
            "observed_total":total,"shortfall_review_pending":bool(review_pending),
            "lookup_minutes":int((t(lookup["found_at"])-t(lookup["opened_at"])).total_seconds()//60) if "step-06" in done else None,
            "native_effect":False}


class ReplayTests(unittest.TestCase):
    def test_source_graph(self):
        self.assertEqual([m["native_decision"] for m in MAP.values()],["D01","D02","D03","D04","D05","D06"])
        self.assertEqual(REPLAY["source_exception"]["pattern"],"M31")
        self.assertEqual(REPLAY["source_exception"]["native_before"],"D05")
        for s in PACK["models"][0]["scenarios"]:
            self.assertEqual(s["interruption"]["before"],"step-05")
            for step in s["steps"]:
                m=MAP[step["id"]];self.assertEqual(step["pattern_ref"],"pattern:"+m["pattern"])
                self.assertEqual(step["needs"],m["needs"]);self.assertEqual(step["role"],m["actor"].lower().replace(" ","-"))

    def test_original_and_variants(self):
        for f in FIXTURES:
            with self.subTest(case=f["scenario"]):
                before=inspect(f);after=inspect(f,True)
                self.assertEqual(before["completed"],f["expected_before"]["retained"])
                self.assertEqual(before["blocked"],f["expected_before"]["blocked"])
                self.assertEqual(before["location_update_count"],0)
                for k,v in f["expected_after"].items():self.assertEqual(after[k],v,k)
                self.assertFalse(after["native_effect"])

    def test_independent_reserve_and_move_evidence(self):
        for f in FIXTURES:
            for sid,other in [("step-02","step-03"),("step-03","step-02")]:
                a=inspect(f,True,withheld=(sid,));self.assertIn(other,a["completed"]);self.assertIn("step-04",a["blocked"])
            bad=deepcopy(f);bad["evidence"]["step-03"]["value"]["location"]="wrong-bin"
            self.assertIn("step-03",inspect(bad,True)["blocked"])
            bad=deepcopy(f);bad["evidence"]["step-02"]["value"]["destination"]="wrong"
            self.assertIn("step-04",inspect(bad,True)["blocked"])
            bad=deepcopy(f);bad["evidence"]["step-04"]["value"]["count"]["unit_refs"].append(bad["evidence"]["step-04"]["value"]["count"]["unit_refs"][0]);bad["evidence"]["step-04"]["value"]["count"]["count"]+=1
            self.assertIn("step-04",inspect(bad,True)["blocked"])

    def test_cross_scope_actor_guard(self):
        for f in FIXTURES:
            for sid,m in MAP.items():
                for k,v in [("scope","other-scope"),("case_id","other-case"),("organization_scope","other-store"),("actor","other-actor"),("version",2),("fictional",False)]+([("guard_reviewed",False)] if m["source_guard"] else []):
                    b=deepcopy(f);b["evidence"][sid][k]=v;self.assertIn(sid,inspect(b,True)["blocked"])

    def test_stale_or_mismatched_move_and_recount(self):
        for f in FIXTURES:
            for k,v in [("revision",1),("supersedes_revision",0),("sku","wrong"),("destination","wrong-display"),("source","wrong-source"),("moved_at","2030-01-01T00:00:00Z"),("organization_scope","other"),("quantity",99)]:
                b=deepcopy(f);b["interruption"]["latest_move"][k]=v
                a=inspect(b,True);self.assertEqual(a["blocked"],["step-05","step-06"]);self.assertFalse(a["shortfall_review_pending"])
            for k,v in [("revision",1),("location","wrong"),("sku","other"),("observed_at","2030-01-01T00:00:00Z"),("count",99),("organization_scope","other")]:
                b=deepcopy(f);b["interruption"]["new_display_recount"][k]=v;self.assertEqual(inspect(b,True)["location_update_count"],0)
            b=deepcopy(f);obs=b["interruption"]["old_display_recount"];obs["unit_refs"]=[f["interruption"]["new_display_recount"]["unit_refs"][0]];obs["count"]=1
            self.assertFalse(inspect(b,True)["shortfall_review_pending"]);self.assertEqual(inspect(b,True)["location_update_count"],0)

    def test_location_only_and_lookup(self):
        for f in FIXTURES[:2]:
            for k,v in [("quantity_on_hand",999),("record_id","other"),("home_shelf","wrong"),("revision",3),("move_revision",1),("latest_count_at","2030-01-01T00:00:00Z")]:
                b=deepcopy(f);b["evidence"]["step-05"]["value"][k]=v;b["location_updates"]=[b["evidence"]["step-05"]["value"]]
                self.assertIn("step-05",inspect(b,True)["blocked"])
            b=deepcopy(f);b["location_updates"].append(deepcopy(b["location_updates"][0]))
            self.assertIn("step-05",inspect(b,True)["blocked"])
            b=deepcopy(f);b["evidence"]["step-05"]["value"]["locations"].append(deepcopy(b["evidence"]["step-05"]["value"]["locations"][-1]));b["location_updates"]=[b["evidence"]["step-05"]["value"]]
            self.assertIn("step-05",inspect(b,True)["blocked"])
            for k,v in [("found_location","wrong"),("record_revision",1),("asked_for_directions",True),("found_count",999),("found_at","2032-01-01T00:00:00Z")]:
                b=deepcopy(f);b["evidence"]["step-06"]["value"][k]=v;self.assertEqual(inspect(b,True)["blocked"],["step-06"])

    def test_shortfall_never_adjusted_or_closed(self):
        f=FIXTURES[2];a=inspect(f,True)
        self.assertTrue(a["shortfall_review_pending"]);self.assertEqual(a["recorded_quantity"],6);self.assertEqual(a["observed_total"],5)
        self.assertEqual(a["location_update_count"],0);self.assertIsNone(a["lookup_minutes"])
        for k,v in [("recipient","other"),("status","approved"),("shortfall",0),("quantity_adjustment_authorized",True),("scope","other-review")]:
            b=deepcopy(f);b["interruption"]["shortfall_review"][k]=v
            a=inspect(b,True);self.assertFalse(a["shortfall_review_pending"]);self.assertEqual(a["location_update_count"],0)
        b=deepcopy(f);b["evidence"]["step-05"]["value"]=deepcopy(FIXTURES[0]["evidence"]["step-05"]["value"]);b["location_updates"]=[b["evidence"]["step-05"]["value"]]
        self.assertEqual(inspect(b,True)["location_update_count"],0)
        self.assertEqual(PACK["models"][1]["scenarios"][0]["id"],REPLAY["review_model_fixture"]["scenario"])
        self.assertEqual(inspect(f,True)["shortfall_review_pending"],REPLAY["review_model_fixture"]["expected_pending_review"])

    def test_filtered_location_projection(self):
        for f in FIXTURES[:2]:
            rec=f["evidence"]["step-05"]["value"];args=dict(tenant=f["organization_scope"],scope=f["scopes"]["record"],revision=2,when=f["evidence"]["step-06"]["value"]["opened_at"],reviewed=True)
            result=location_projection(rec,**args);self.assertEqual(set(result),set(REPLAY["projection"]["allowed_candidate_fields"]))
            self.assertFalse(set(result)&set(REPLAY["projection"]["private_fields"]))
            for k,v in [("tenant","other-store"),("scope","other-scope"),("revision",1),("when","2032-01-01T00:00:00Z"),("reviewed",False)]:
                self.assertEqual(location_projection(rec,**{**args,k:v}),{})
            self.assertEqual(location_projection({**rec,"private_supplier_note":"PRIVATE","quantity_on_hand":77},**args),result)
        self.assertFalse(REPLAY["projection"]["public_release_authorized"])


if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if not result.wasSuccessful():raise SystemExit(1)
    print(json.dumps({"assignment":"R044","fixture_checks":result.testsRun,"scenarios":3,"review_model_fixture":1,
                      "status":"pass","native_effect":False,"lookup_minutes":{f["scenario"]:inspect(f,True)["lookup_minutes"] for f in FIXTURES}}))
