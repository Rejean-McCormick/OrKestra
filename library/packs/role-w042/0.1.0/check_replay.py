"""Assertions over fixed W042 fictional records; not an inventory, hold, or workflow runtime."""
from copy import deepcopy
from datetime import datetime
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
MAP = {row["local_step"]: row for row in REPLAY["decision_mapping"]}
FIXTURES = REPLAY["scenarios"]


def t(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def scoped(record, tenant, branch=None):
    return (record.get("fictional") is True and record.get("organization_scope") == tenant
            and (branch is None or record.get("branch_scope") == branch))


def matched(stock, request, branch):
    """Physical verification of both sides, not the locator count."""
    wanted = {k:request["item"][k] for k in ("size","colour","model")}
    return (scoped(stock, request["organization_scope"],branch)
            and stock.get("physical_verified") is True and stock.get("available") is True
            and bool(stock.get("carton_code")) and stock.get("revision",0)>0
            and stock.get("left")==wanted and stock.get("right")==wanted
            and request["item"]["quantity"]==1 and request["item"]["unit"]=="pair")


def hold_matches(hold, stock, request):
    return (scoped(hold,request["organization_scope"],stock["branch_scope"])
            and hold["status"]=="active" and bool(hold["reservation_code"]) and bool(hold["hold_id"])
            and hold["carton_code"]==stock["carton_code"] and hold["stock_revision"]==stock["revision"]
            and hold["request_revision"]==request["revision"] and hold["item"]==request["item"]
            and t(stock["checked_at"])<=t(hold["recorded_at"])<t(hold["expires_at"])
            and t(request["recorded_at"])<=t(hold["recorded_at"])
            and hold["expires_at"]==request["latest_arrival"])


def notice_matches(notice, hold, request):
    return (scoped(notice,request["organization_scope"],hold["branch_scope"])
            and notice["origin_scope"]==request["origin_scope"]
            and all(notice[n]==hold[h] for n,h in (("hold_id","hold_id"),("hold_revision","revision"),("reservation_code","reservation_code"),("item","item"),("expires_at","expires_at")))
            and notice["delivery_status"]=="delivered" and bool(notice["branch_address"])
            and t(hold["recorded_at"])<=t(notice["delivered_at"])<=t(hold["expires_at"])
            and t(notice["desk_hours"][0])<=t(hold["expires_at"])<=t(notice["desk_hours"][1]))


def desk_projection(hold, *, tenant, branch, revision, reviewed=False, collected=False):
    """Simulated allowlist only. No real owner grant or publication."""
    if (not reviewed or collected or not scoped(hold,tenant,branch)
        or hold.get("status")!="active" or hold.get("revision")!=revision):
        return {}
    return {"reservation_code":hold["reservation_code"],"carton_code":hold["carton_code"],
            "item":{key:hold["item"][key] for key in REPLAY["projection"]["allowed_item_fields"]}}


def desk_accepts(hold, presented_code, carton, *, tenant, branch, revision, when, prior_receipts=(), reviewed=False):
    """Check a fixed pickup fixture against a current owner-filtered hold."""
    visible=desk_projection(hold, tenant=tenant, branch=branch, revision=revision, reviewed=reviewed)
    return (bool(visible) and presented_code==visible["reservation_code"] and carton==visible["carton_code"]
            and t(hold["recorded_at"])<=t(when)<=t(hold["expires_at"])
            and not any(r.get("hold_id")==hold["hold_id"] and r.get("status")=="collected" for r in prior_receipts))


def inspect(f, recovered=False):
    """Validate declared scenario evidence and trace. No actions or effects are performed."""
    rows=f["evidence"]; tenant=f["organization_scope"]; origin=f["origin_scope"]; case=f["case_id"]
    req,stock,h1,n1,receipt=[rows[s]["value"] for s in MAP]
    x=f["interruption"]; changed=x["changed_request"]; response=x["branch_response"]
    fresh=x["agreed_request"]; h2=x["current_hold"]; n2=x["current_notice"]; stock2=x["rechecked_stock"]
    done=[]
    def evidence(sid,scope):
        row=rows[sid]; m=MAP[sid]
        return (set(m["needs"])<=set(done) and row.get("fictional") is True
                and row.get("case_id")==case and row.get("organization_scope")==tenant and row.get("scope")==scope
                and row.get("version")==1 and row.get("actor")==m["actor"]
                and (not m["source_guard"] or row.get("guard_reviewed") is True))
    if (evidence("step-01",origin) and req["fictional"] and req["case_id"]==case
        and req["organization_scope"]==tenant and req["origin_scope"]==origin and req["revision"]==1
        and t(req["recorded_at"])<t(req["latest_arrival"]) and req["shopper_contact"].startswith("SYNTHETIC-")):
        done.append("step-01")
    if (evidence("step-02",stock["branch_scope"]) and matched(stock,req,stock["branch_scope"])
        and t(stock["checked_at"])>=t(req["recorded_at"])):
        done.append("step-02")
    if evidence("step-03",origin) and hold_matches(h1,stock,req):
        done.append("step-03")
    if evidence("step-04",origin) and notice_matches(n1,h1,req):
        done.append("step-04")
    ready=False
    released=0
    if recovered and done==list(MAP)[:4]:
        common=(changed.get("fictional") is True and changed["case_id"]==case
            and changed["organization_scope"]==tenant and changed["origin_scope"]==origin
            and changed["item"]==req["item"] and changed["revision"]==2
            and t(n1["delivered_at"])<=t(changed["recorded_at"])<t(h1["expires_at"])
            and t(changed["latest_arrival"])>t(h1["expires_at"])
            and scoped(response,tenant,h1["branch_scope"]) and response["hold_id"]==h1["hold_id"]
            and response["hold_revision"]==h1["revision"] and response["carton_code"]==h1["carton_code"]
            and response["requested_arrival"]==changed["latest_arrival"]
            and t(changed["recorded_at"])<=t(response["responded_at"])<=t(h1["expires_at"]))
        if common and response["decision"]=="granted":
            ready=(x["release"] is None and x["stock_correction"] is None
                and stock2==stock and fresh==changed and matched(stock2,fresh,h1["branch_scope"])
                and h2["hold_id"]==h1["hold_id"] and h2["reservation_code"]==h1["reservation_code"]
                and h2["carton_code"]==h1["carton_code"] and h2["branch_scope"]==h1["branch_scope"]
                and h2["revision"]==h1["revision"]+1 and h2["expires_at"]==response["expiry"]==changed["latest_arrival"]
                and h2["recorded_at"]==response["responded_at"])
        elif common and response["decision"]=="declined":
            rel=x["release"]
            # Refusal is not collection. The old hold must be explicitly released before issuing a fresh one.
            corrected=x["stock_correction"]
            correction_valid=(f["scenario"]!="correction" or (corrected is not None
                and scoped(corrected,tenant,h1["branch_scope"]) and corrected["carton_code"]==h1["carton_code"]
                and corrected["revision"]>stock["revision"] and not matched(corrected,req,h1["branch_scope"])
                and t(changed["recorded_at"])<=t(corrected["checked_at"])<=t(response["responded_at"])
                and stock2["carton_code"]!=h1["carton_code"] and stock2["branch_scope"]!=h1["branch_scope"]))
            ready=(response["expiry"] is None and correction_valid and rel is not None
                and scoped(rel,tenant,h1["branch_scope"]) and rel["hold_id"]==h1["hold_id"]
                and rel["reservation_code"]==h1["reservation_code"] and rel["hold_revision"]==h1["revision"]
                and rel["status"]=="released" and t(response["responded_at"])<=t(rel["released_at"])
                and t(rel["released_at"])<t(stock2["checked_at"])<=t(h2["recorded_at"])
                and stock2["revision"]>stock["revision"] and matched(stock2,fresh,h2["branch_scope"])
                and fresh["revision"]==3 and fresh["item"]==req["item"] and fresh["case_id"]==case
                and fresh["organization_scope"]==tenant and fresh["origin_scope"]==origin
                and t(rel["released_at"])<t(fresh["recorded_at"])<=t(h2["recorded_at"])
                and h2["hold_id"]!=h1["hold_id"] and h2["reservation_code"]!=h1["reservation_code"]
                and h2["revision"]==1)
            if ready: released=1
        assent=x["assent"]
        ready=(ready and hold_matches(h2,stock2,fresh) and notice_matches(n2,h2,fresh)
            and assent.get("fictional") is True and assent["organization_scope"]==tenant
            and assent["origin_scope"]==origin and assent["request_revision"]==fresh["revision"]
            and assent["hold_id"]==h2["hold_id"] and assent["status"]=="agreed"
            and t(h2["recorded_at"])<=t(assent["agreed_at"])<=t(n2["delivered_at"]))
    visits=f["branch_visits"]
    after_first=[v for v in visits if t(v["arrived_at"])>=t(n1["delivered_at"])]
    # Count distinct physical visit records after the first notice, not just successes.
    visit_valid=(len(after_first)==1 and all(scoped(v,tenant,h2["branch_scope"])
        and v["purpose"]=="pickup" and v["notice_revision"]==h2["revision"]
        and v["reservation_code"]==h2["reservation_code"]
        and t(n2["delivered_at"])<=t(v["arrived_at"])<=t(receipt["collected_at"])
        and t(n2["desk_hours"][0])<=t(v["arrived_at"])<=t(n2["desk_hours"][1]) for v in after_first))
    receipts=f["collection_receipts"]
    final=f["final_holds"]
    expected_final=[{"hold_id":h2["hold_id"],"revision":h2["revision"],"status":"collected","collection_receipt_id":receipt["receipt_id"]}]
    if released:expected_final.append({"hold_id":h1["hold_id"],"revision":1,"status":"released"})
    if (ready and evidence("step-05",h2["branch_scope"]) and visit_valid and len(receipts)==1
        and receipts[0]==receipt and scoped(receipt,tenant,h2["branch_scope"])
        and receipt["status"]=="collected" and bool(receipt["receipt_id"])
        and receipt["hold_id"]==h2["hold_id"] and receipt["hold_revision"]==h2["revision"]
        and receipt["item"]==h2["item"] and t(receipt["collected_at"])<=t(n2["desk_hours"][1])
        and desk_accepts(h2,receipt["reservation_code"],receipt["carton_code"],tenant=tenant,
                         branch=h2["branch_scope"],revision=h2["revision"],when=receipt["collected_at"],reviewed=True)
        and not desk_accepts(h2,receipt["reservation_code"],receipt["carton_code"],tenant=tenant,
                         branch=h2["branch_scope"],revision=h2["revision"],when=receipt["collected_at"],prior_receipts=receipts,reviewed=True)
        and final==expected_final):
        done.append("step-05")
    complete="step-05" in done
    return {"completed":done,"blocked":[s for s in MAP if s not in done],
            "travel_authorized":bool(ready),"collection_receipts":1 if complete else 0,
            "active_holds":0 if complete else None, "branch_visits_after_first_notice":len(after_first) if recovered else 0,
            "released_holds":released,"native_effect":False}


class ReplayTests(unittest.TestCase):
    def test_source_graph(self):
        self.assertEqual([m["native_decision"] for m in MAP.values()],["D01","D02","D03","D04","D05"])
        self.assertEqual(REPLAY["source_exception"]["pattern"],"M43")
        self.assertEqual(REPLAY["source_exception"]["native_before"],"D05")
        for s in PACK["models"][0]["scenarios"]:
            self.assertEqual(s["interruption"]["before"],"step-05")
            for step in s["steps"]:
                m=MAP[step["id"]]; self.assertEqual(step["pattern_ref"],"pattern:"+m["pattern"])
                self.assertEqual(step["needs"],m["needs"])
                self.assertEqual(step["role"],m["actor"].lower().replace(" ","-"))

    def test_original_and_variants(self):
        for f in FIXTURES:
            with self.subTest(case=f["scenario"]):
                before=inspect(f);after=inspect(f,True)
                self.assertEqual(before["completed"],f["expect_before"]["retained"])
                self.assertEqual(before["blocked"],["step-05"])
                self.assertFalse(before["travel_authorized"]); self.assertEqual(before["collection_receipts"],0)
                for key,value in f["expect_after"].items():self.assertEqual(after[key],value,key)
                self.assertFalse(after["native_effect"]);self.assertTrue(after["travel_authorized"])

    def test_no_estimate_or_wrong_pair(self):
        for f in FIXTURES:
            for side in ("left","right"):
                for field,value in (("size","incorrect"),("colour","incorrect"),("model","incorrect")):
                    b=deepcopy(f);b["evidence"]["step-02"]["value"][side][field]=value
                    self.assertIn("step-02",inspect(b,True)["blocked"])
            b=deepcopy(f);b["evidence"]["step-02"]["value"]["physical_verified"]=False
            self.assertIn("step-02",inspect(b,True)["blocked"])
            b=deepcopy(f);b["evidence"]["step-02"]["value"]["available"]=False
            self.assertIn("step-02",inspect(b,True)["blocked"])

    def test_scope_actor_and_source_guards(self):
        for f in FIXTURES:
            for sid,m in MAP.items():
                with self.subTest(case=f["scenario"],step=sid):
                    for k,v in [("scope","other-branch"),("case_id","other-case"),("organization_scope","other-tenant"),("actor","other-actor"),("version",2),("fictional",False)]+([("guard_reviewed",False)] if m["source_guard"] else []):
                        bad=deepcopy(f);bad["evidence"][sid][k]=v
                        self.assertIn(sid,inspect(bad,True)["blocked"])
        self.assertEqual(len({f["organization_scope"] for f in FIXTURES}),3)

    def test_interruption_granted_or_refused(self):
        for f in FIXTURES:
            for key,value in (("organization_scope","other-tenant"),("branch_scope","wrong-branch"),("hold_id","wrong-hold"),("hold_revision",999),("carton_code","wrong-carton"),("decision","pending"),("requested_arrival","2030-01-01T00:00:00Z")):
                b=deepcopy(f);b["interruption"]["branch_response"][key]=value
                self.assertEqual(inspect(b,True)["blocked"],["step-05"])
            if f["interruption"]["release"]:
                for key,value in (("status","pending"),("hold_id","wrong-hold"),("released_at","2032-01-01T00:00:00Z"),("organization_scope","other-tenant")):
                    b=deepcopy(f);b["interruption"]["release"][key]=value;self.assertFalse(inspect(b,True)["travel_authorized"])
                for key in ("hold_id","reservation_code"):
                    b=deepcopy(f);b["interruption"]["current_hold"][key]=b["evidence"]["step-03"]["value"][key]
                    self.assertFalse(inspect(b,True)["travel_authorized"])
                b=deepcopy(f);b["interruption"]["rechecked_stock"]["physical_verified"]=False
                self.assertFalse(inspect(b,True)["travel_authorized"])
            else:
                b=deepcopy(f);b["interruption"]["current_hold"]["revision"]=1
                self.assertFalse(inspect(b,True)["travel_authorized"])
        bad=deepcopy(FIXTURES[2]);bad["interruption"]["stock_correction"]=None
        self.assertFalse(inspect(bad,True)["travel_authorized"])

    def test_notice_and_visit(self):
        for f in FIXTURES:
            for key,value in (("delivery_status","pending"),("branch_scope","wrong-branch"),("reservation_code","obsolete"),("hold_revision",999),("expires_at","2030-01-01T00:00:00Z")):
                b=deepcopy(f);b["interruption"]["current_notice"][key]=value
                self.assertFalse(inspect(b,True)["travel_authorized"])
            b=deepcopy(f);b["branch_visits"][0]["arrived_at"]=b["evidence"]["step-04"]["value"]["delivered_at"]
            self.assertIn("step-05",inspect(b,True)["blocked"])
            b=deepcopy(f);b["branch_visits"].append(deepcopy(b["branch_visits"][0]))
            self.assertEqual(inspect(b,True)["branch_visits_after_first_notice"],2)
            self.assertIn("step-05",inspect(b,True)["blocked"])

    def test_single_collection_and_no_active_hold(self):
        for f in FIXTURES:
            b=deepcopy(f);b["collection_receipts"].append(deepcopy(b["collection_receipts"][0]))
            self.assertIn("step-05",inspect(b,True)["blocked"])
            b=deepcopy(f);b["final_holds"][0]["status"]="active"
            self.assertIn("step-05",inspect(b,True)["blocked"])
            for k,v in (("reservation_code","obsolete"),("carton_code","wrong-carton"),("hold_revision",4),("collected_at","2032-01-01T00:00:00Z")):
                b=deepcopy(f);b["evidence"]["step-05"]["value"][k]=v;b["collection_receipts"]=[b["evidence"]["step-05"]["value"]]
                self.assertIn("step-05",inspect(b,True)["blocked"])

    def test_desk_projection_and_replay_rejection(self):
        for f in FIXTURES:
            h=f["interruption"]["current_hold"];r=f["collection_receipts"][0]; tenant=f["organization_scope"];branch=h["branch_scope"]
            args=dict(tenant=tenant,branch=branch,revision=h["revision"],reviewed=True)
            result=desk_projection(h,**args)
            self.assertEqual(set(result),set(REPLAY["projection"]["allowed_candidate_fields"]))
            self.assertEqual(set(result["item"]),set(REPLAY["projection"]["allowed_item_fields"]))
            self.assertEqual(desk_projection(h,**{**args,"tenant":"other-tenant"}),{})
            self.assertEqual(desk_projection(h,**{**args,"branch":"wrong-branch"}),{})
            self.assertEqual(desk_projection(h,**{**args,"revision":999}),{})
            self.assertEqual(desk_projection(h,**{**args,"reviewed":False}),{})
            self.assertEqual(desk_projection(h,**args,collected=True),{})
            injected=deepcopy(h);injected["shopper_contact"]="PRIVATE";injected["item"]["shopper_contact"]="PRIVATE"
            self.assertNotIn("PRIVATE",json.dumps(desk_projection(injected,**args)))
            acceptance=dict(**args,when=r["collected_at"])
            self.assertTrue(desk_accepts(h,h["reservation_code"],h["carton_code"],**acceptance))
            self.assertFalse(desk_accepts(h,h["reservation_code"],h["carton_code"],**acceptance,prior_receipts=[r]))
            if f["interruption"]["release"]:
                self.assertFalse(desk_accepts(h,f["evidence"]["step-03"]["value"]["reservation_code"],h["carton_code"],**acceptance))
        self.assertFalse(REPLAY["projection"]["public_release_authorized"])
        self.assertEqual(PACK["models"][1]["scenarios"][0]["id"],REPLAY["desk_model_fixture"]["scenario"])


if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if not result.wasSuccessful():raise SystemExit(1)
    print(json.dumps({"assignment":"R042","fixture_checks":result.testsRun,"scenarios":3,
                      "desk_model_fixture":1,"status":"pass","native_effect":False,
                      "branch_visits":{f["scenario"]:inspect(f,True)["branch_visits_after_first_notice"] for f in FIXTURES}}))
