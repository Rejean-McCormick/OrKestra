"""P019 fictional isolated contract replay. No sibling executable import."""
from copy import deepcopy
from pathlib import Path
import hashlib
import importlib.util
import json
import unittest
from jsonschema import Draft202012Validator
from orkestra.core import schema

DIR = Path(__file__).resolve().parents[1]
ROOT = DIR.parents[2]
spec = importlib.util.spec_from_file_location("p019_candidate", DIR/"module.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FIX = DIR/"fixtures"
LOCK = json.loads((FIX/"source-graph-lock.json").read_text(encoding="utf-8"))
SCOPE = "fictional-rehearsal"
SUBJECT = "fictional-reader"
def read(name):
    return json.loads((FIX/name).read_text(encoding="utf-8"))

def test_payload(workflow="W001", *, frame=False, abi=False):
    w = LOCK["workflows"][workflow]
    packid = "role-" + workflow.lower()
    path = ROOT/"library/packs"/packid/"0.1.0"
    sel = {"pack_id":packid, "version":"0.1.0", "pack_sha256":hashlib.sha256((path/"pack.json").read_bytes()).hexdigest(),
           "bindings_sha256":hashlib.sha256((path/"bindings.json").read_bytes()).hexdigest(),
           "recipe_id":"focused","model_id":"capability","scenario_id":"original"}
    f = None
    if frame:
        f={"id":{"W001":"carte-incomplete","W015":"repas-partage"}[workflow],
           "version":LOCK["frames"]["version"],"catalogue_sha256":LOCK["frames"]["sha256"]}
    return {"scope":SCOPE,"subject":SUBJECT,"workflow":{k:w[k] for k in ("id","version","sha256")},
            "selection":sel,"frame":f,"mapping":[{"decision_id":d["id"],"step_id":f"step-{i+1:02d}"}
                  for i,d in enumerate(w["decisions"])],
            "abi":{"version":"2.0","sha256":mod.ABI_DIGEST} if abi else None}

def request(op, p=None, rid=None):
    payload=deepcopy(p if p is not None else test_payload())
    if op=="resolve_workflow":
        payload.pop("mapping",None);payload.pop("abi",None)
    return {"format":"orkestra.workstream-request/1.0","workstream":"workflow-bridge","operation":op,
            "request_id":rid or "fictional-p019-"+op,"simulation_only":True,"payload":payload}

def dep_result(q,data):
    return {"format":"orkestra.workstream-result/1.0","workstream":q["workstream"],"operation":q["operation"],
        "request_id":q["request_id"],"simulation_only":True,"native_effect":False,"status":"ok","issues":[],"data":data}


class FixturePorts:
    """Independently configured fictional authorizations; not native services."""
    def __init__(self):
        self.calls=[];self.deny_before=False;self.deny_after=False;self.mode={};self.approved_trace=None
        self.allowed_scopes={SCOPE,"fictional-independent"}
        self.frames={"role-w001":"carte-incomplete","role-w015":"repas-partage"}

    def fixture(self,name,q):
        self.calls.append((name,deepcopy(q)))
        allowed=q["scope"] in self.allowed_scopes and q["subject"]==SUBJECT
        if name=="fixture-authority":allowed=allowed and not (self.deny_before if q["phase"]=="before" else self.deny_after)
        if name=="frame-review":allowed=allowed and self.frames.get(q["selection"]["pack_id"])==q["frame"]["id"]
        if name=="replay-evidence":allowed=allowed and self.approved_trace==q["trace_sha256"]
        states={"fixture-authority":"fixture_policy","frame-review":"reference_reviewed_fixture",
                "konductor-fixture":"fixture_review_only","replay-evidence":"fictional_trace_verified"}
        r={"fixture_only":True,"echo":deepcopy(q),"allowed":allowed,"revoked":False,
           "state":states[name],"native_effect":False}
        mode=self.mode.get(name)
        if mode=="revoked":r["revoked"]=True
        if mode=="wrong-scope":r["echo"]["scope"]="fictional-other"
        if mode=="wrong-pin":r["echo"]["payload_sha256"]="f"*64
        if mode=="effect":r["native_effect"]=True
        if mode=="deny":r["allowed"]=False
        if mode=="exception":raise RuntimeError("private fixture error must not leak")
        return r

    def predecessor(self,name,q):
        self.calls.append((name,deepcopy(q)))
        p=q["payload"]
        if name=="P001":
            body={**p,"upstream_sha256":mod.UP,"ecosystem_sha256":mod.ECO,"status":"candidate_design_only",
                  "owner_admitted":False,"deployed":False}
            data={**body,"review_receipt":{"format":"orkestra.registry-local-review/1.0",
                 "evidence_level":"local_schema_and_reference_checks_only","sha256":mod.fingerprint(body),"native_qualified":False}}
        elif name=="P015":
            data={"reference":p["reference"],"evidence_level":"pinned-catalogue-member-reference-only"}
        else:
            # Fictional graph test double checks exact artifact hashes, pin and selected recipe locally.
            a=p["artifacts"][0];pin=p["nodes"][0]["pin"]
            assert hashlib.sha256(a["pack_json"].encode()).hexdigest()==a["pack_sha256"]
            assert hashlib.sha256(a["bindings_json"].encode()).hexdigest()==a["bindings_sha256"]
            assert all(pin[k]==a[k] for k in ("pack_id","version","pack_sha256","bindings_sha256"))
            pack=json.loads(a["pack_json"]);recipe=next(r for r in pack["recipes"] if r["id"]==pin["recipe_id"])
            selected={w["model"] for w in recipe["worlds"]}
            bindings=json.loads(a["bindings_json"])["bindings"]
            blocked=any(b["model"] in selected and b["mode"]=="handoff_proposal" and b["need"]=="required" for b in bindings)
            data={"scope":p["scope"],"evidence_level":"local-candidate-design-only","native_qualified":False,
                  "permission_granted":False,"compatible":True,"conflicts":[],"handoff_blocked_nodes":["rehearsal"] if blocked else []}
        r=dep_result(q,data)
        mode=self.mode.get(name)
        if mode=="wrong-correlation":r["request_id"]="fictional-other"
        if mode=="wrong-scope":
            if name=="P015":r["data"]["reference"]["scope"]="fictional-other"
            else:r["data"]["scope"]="fictional-other"
        if mode=="blocked":r.update(status="blocked",data={},issues=[{"code":"unresolved","message":"Fixture unavailable"}])
        if mode=="effect":r["native_effect"]=True
        if mode=="wrong-pin":
            if name=="P001":r["data"]["pack_sha256"]="f"*64
            elif name=="P015":r["data"]["reference"]["digest"]="f"*64
            else:r["data"]["compatible"]=False
        if mode=="exception":raise ValueError("private fixture error")
        return r

    def ports(self, omit=()):
        return {name:(lambda q,n=name:self.predecessor(n,q) if n.startswith("P") else self.fixture(n,q))
                for name in ("P001","P015","P003","fixture-authority","frame-review","konductor-fixture","replay-evidence")
                if name not in omit}

    def prepare_replay(self, p, ids, interrupted=None, guard_override=None):
        r=mod.run(request("compile_rehearsal",p),self.ports())
        assert r["status"]=="ok",r
        plan=r["data"]["plan"];pin=r["data"]["plan_sha256"]
        ds={d["id"]:d for d in plan["decisions"]}
        events=[]
        for k in ids:
            event={"decision_id":k,"evidence_id":"fictional-proof-"+k.lower(),
                   "guard_state":guard_override if guard_override and ds[k]["guard"] else ("fixture_pass" if ds[k]["guard"] else "not_required")}
            event["evidence_sha256"]=mod.event_pin(pin,event)
            events.append(event)
        p=deepcopy(p)
        p.update(expected_plan_sha256=pin,completed=events,interrupt_before=interrupted)
        self.approved_trace=mod.fingerprint({"completed":events,"interrupt_before":interrupted})
        return p


class Tests(unittest.TestCase):
    def setUp(self):self.f=FixturePorts()
    def call(self, q, ports=None):
        result=mod.run(q,self.f.ports() if ports is None else ports)
        schema("workstream-result",result)
        self.assertEqual(result["request_id"],q["request_id"])
        self.assertEqual(result["operation"],q["operation"])
        self.assertFalse(result["native_effect"])
        self.assertTrue(result["simulation_only"])
        if result["status"]=="ok":
            Draft202012Validator(mod.C["operations"][q["operation"]]["result_schema"]).validate(result["data"])
            self.assertEqual(result["data"]["native_qualification"],"blocked")
            self.assertFalse(result["data"]["native_run"])
        else:self.assertEqual(result["data"],{})
        return result

    def compile(self,p=None):
        return self.call(request("compile_rehearsal",p))

    def replay(self,ids,interrupted=None,p=None,guard_override=None):
        p=self.f.prepare_replay(p or test_payload(),ids,interrupted,guard_override)
        return self.call(request("replay_fixture",p))

    def test_resolve_exact_workflow_patterns_versions(self):
        r=self.call(request("resolve_workflow",test_payload(frame=True)))
        self.assertEqual(r["status"],"ok")
        self.assertEqual(r["data"]["workflow"],LOCK["workflows"]["W001"])
        self.assertEqual(r["data"]["frame"]["id"],"carte-incomplete")
        self.assertEqual({p["id"] for p in r["data"]["patterns"]},{d["pattern"] for d in LOCK["workflows"]["W001"]["decisions"]}|{LOCK["workflows"]["W001"]["interruption"]["pattern"]})

    def test_compile_preserves_source_guards_and_interruptions(self):
        r=self.compile()
        self.assertEqual(r["status"],"ok")
        p=r["data"]["plan"]
        self.assertEqual([d["guard"] for d in p["decisions"]],[False,True,False,False,True,True])
        self.assertEqual(p["interruption"]["before"],"D04")
        self.assertEqual(p["interruption"]["local_before"],"step-04")
        self.assertEqual(p["interruption"]["pattern"],"M04")
        self.assertEqual(p["interruption"]["recovery_sha256"],LOCK["workflows"]["W001"]["interruption"]["recovery_sha256"])
        self.assertEqual(r["data"]["plan_sha256"],mod.fingerprint(p))
        self.assertEqual(p["graph_state"],"blocked")

    def test_parallel_decisions_both_orders_and_repeated(self):
        a=self.replay(["D01","D02","D03"],"D04")
        b=self.replay(["D01","D03","D02"],"D04")
        self.assertEqual(a["status"],b["status"])
        self.assertEqual(a["data"]["remaining"],b["data"]["remaining"])
        self.assertEqual(a["data"]["eligible_if_reviewed"],[])
        self.assertEqual(b["data"]["trace_state"],"paused_fixture")
        p=self.f.prepare_replay(test_payload(),["D01","D03","D02"],"D04")
        q=request("replay_fixture",p)
        self.assertEqual(self.call(q),self.call(q))

    def test_completed_trace_and_partial(self):
        a=self.replay(["D01"])
        self.assertEqual(a["data"]["trace_state"],"partial_fixture")
        self.assertEqual(a["data"]["eligible_if_reviewed"],["D02","D03"])
        b=self.replay(["D01","D02","D03","D04","D05","D06"])
        self.assertEqual(b["data"]["trace_state"],"completed_fixture")
        self.assertEqual(b["data"]["remaining"],[])

    def test_second_workflow_and_scope_independent(self):
        p=test_payload("W015",frame=True)
        p["scope"]="fictional-independent"
        r=self.replay(["D01","D03","D02"],"D04",p)
        self.assertEqual(r["status"],"ok")
        self.assertEqual(r["data"]["interruption"]["pattern"],"M37")
        self.assertNotEqual(r["data"]["plan_sha256"],self.compile()["data"]["plan_sha256"])

    def test_fixture_abi_reference_only(self):
        r=self.compile(test_payload(abi=True))
        self.assertEqual(r["status"],"ok")
        self.assertEqual(r["data"]["abi_state"],"fixture-review-only")
        self.assertFalse(r["data"]["plan"]["native_run"])
        call=next(q for name,q in self.f.calls if name=="konductor-fixture")
        self.assertEqual(call["abi"]["sha256"],mod.ABI_DIGEST)

    def test_unknown_abi_blocks_without_konductor_call(self):
        for k,v in (("version","9.9"),("sha256","f"*64)):
            p=test_payload(abi=True);p["abi"][k]=v
            self.f.calls.clear()
            self.assertEqual(self.compile(p)["status"],"blocked")
            self.assertNotIn("konductor-fixture",[name for name,_ in self.f.calls])

    def test_missing_abi_port_and_revoked(self):
        q=request("compile_rehearsal",test_payload(abi=True))
        self.assertEqual(self.call(q,self.f.ports(omit=("konductor-fixture",)))["status"],"blocked")
        self.f.mode["konductor-fixture"]="effect"
        self.assertEqual(self.call(q)["status"],"blocked")

    def test_missing_predecessors(self):
        for n in ("P001","P003","P015","fixture-authority"):
            with self.subTest(n=n):
                self.assertEqual(self.call(request("resolve_workflow"),self.f.ports(omit=(n,)))["status"],"blocked")

    def test_wrong_predecessor_response(self):
        for n in ("P001","P003","P015"):
            for mode in ("wrong-correlation","wrong-scope","wrong-pin","blocked","effect","exception"):
                with self.subTest(n=n,mode=mode):
                    self.f.mode={n:mode}
                    r=self.call(request("resolve_workflow"))
                    self.assertEqual(r["status"],"blocked")
                    self.assertNotIn("private fixture error",json.dumps(r))

    def test_policy_denial_before_source_lookup(self):
        self.f.deny_before=True
        r=self.call(request("resolve_workflow",test_payload(frame=True)))
        self.assertEqual(r["status"],"blocked")
        self.assertEqual([n for n,_ in self.f.calls],["fixture-authority"])

    def test_policy_revocation_after_lookup(self):
        self.f.deny_after=True
        r=self.compile()
        self.assertEqual(r["status"],"blocked")
        self.assertEqual(self.f.calls[-1][1]["phase"],"after")

    def test_wrong_scope_and_subject(self):
        for key in ("scope","subject"):
            p=test_payload();p[key]="fictional-other"
            r=self.call(request("resolve_workflow",p))
            self.assertEqual(r["status"],"blocked")

    def test_policy_spoofed_receipt(self):
        for mode in ("wrong-pin","wrong-scope","revoked","effect","exception"):
            self.f.mode={"fixture-authority":mode}
            self.assertEqual(self.compile()["status"],"blocked")

    def test_wrong_workflow_version_and_digest(self):
        for k,v in (("version","unknown"),("sha256","f"*64),("id","W999")):
            p=test_payload();p["workflow"][k]=v
            self.assertEqual(self.call(request("resolve_workflow",p))["status"],"blocked")

    def test_wrong_pack_pin_or_recipe(self):
        for k,v in (("pack_sha256","f"*64),("bindings_sha256","f"*64),("recipe_id","unknown"),("model_id","unknown"),("scenario_id","unknown")):
            p=test_payload();p["selection"][k]=v
            self.assertEqual(self.compile(p)["status"],"blocked")

    def test_workflow_not_selected(self):
        p=test_payload();p["workflow"]={k:LOCK["workflows"]["W015"][k] for k in ("id","version","sha256")}
        self.assertEqual(self.compile(p)["status"],"blocked")

    def test_frame_wrong_id_version_and_review(self):
        for k,v in (("id","nonexistent"),("version","99"),("catalogue_sha256","f"*64),("id","repas-partage")):
            p=test_payload(frame=True);p["frame"][k]=v
            self.assertEqual(self.compile(p)["status"],"blocked")
        self.assertEqual(self.call(request("compile_rehearsal",test_payload(frame=True)),self.f.ports(omit=("frame-review",)))["status"],"blocked")

    def test_coverage_missing_and_duplicate(self):
        p=test_payload();p["mapping"].pop()
        self.assertEqual(self.compile(p)["status"],"blocked")
        p=test_payload();p["mapping"][1]["step_id"]=p["mapping"][0]["step_id"]
        self.assertEqual(self.compile(p)["status"],"blocked")

    def test_wrong_mapping_and_unsupported_actor(self):
        p=test_payload();p["mapping"][1]["step_id"],p["mapping"][2]["step_id"]=p["mapping"][2]["step_id"],p["mapping"][1]["step_id"]
        self.assertEqual(self.compile(p)["status"],"blocked")
        # W015 has two independent same-pattern steps, so actor check distinguishes the mapping.
        p=test_payload("W015");p["mapping"][1]["step_id"],p["mapping"][2]["step_id"]=p["mapping"][2]["step_id"],p["mapping"][1]["step_id"]
        r=self.compile(p)
        self.assertEqual(r["issues"][0]["code"],"actor-mapping-unresolved")

    def test_replay_guard_denied(self):
        r=self.replay(["D01","D02"],guard_override="fixture_denied")
        self.assertEqual(r["issues"][0]["code"],"guard-unresolved")

    def test_replay_wrong_order_and_duplicate(self):
        p=self.f.prepare_replay(test_payload(),["D01","D02"])
        p["completed"].reverse()
        self.assertEqual(self.call(request("replay_fixture",p))["status"],"rejected")
        p=self.f.prepare_replay(test_payload(),["D01","D02"])
        p["completed"].append(deepcopy(p["completed"][0]))
        self.assertEqual(self.call(request("replay_fixture",p))["status"],"rejected")

    def test_interruption_not_ready_or_wrong_point(self):
        for ids,stop in ((["D01"],"D04"),(["D01","D02","D03"],"D05"),(["D01","D02","D03","D04"],"D04")):
            with self.subTest(ids=ids,stop=stop):self.assertEqual(self.replay(ids,stop)["status"],"blocked")

    def test_stale_plan_and_evidence_pin(self):
        p=self.f.prepare_replay(test_payload(),["D01"])
        p["expected_plan_sha256"]="f"*64
        self.assertEqual(self.call(request("replay_fixture",p))["issues"][0]["code"],"plan-pin-mismatch")
        p=self.f.prepare_replay(test_payload(),["D01"])
        p["completed"][0]["evidence_sha256"]="f"*64
        self.assertEqual(self.call(request("replay_fixture",p))["issues"][0]["code"],"fixture-evidence-pin-mismatch")

    def test_unapproved_trace_denied_and_missing_port(self):
        p=self.f.prepare_replay(test_payload(),["D01"])
        q=request("replay_fixture",p)
        self.assertEqual(self.call(q,self.f.ports(omit=("replay-evidence",)))["status"],"blocked")
        self.f.approved_trace=None
        self.assertEqual(self.call(q)["status"],"blocked")

    def test_invalid_envelope_and_request_authority(self):
        q=request("compile_rehearsal");q["simulation_only"]=False
        self.assertEqual(self.call(q)["status"],"rejected")
        p=test_payload();p["authorized"]=True
        self.assertEqual(self.compile(p)["status"],"rejected")
        p=test_payload();p["workflow"]["decisions"]=[]
        self.assertEqual(self.compile(p)["status"],"rejected")

    def test_unknown_operation_and_bounds(self):
        q=request("compile_rehearsal");q["operation"]="launch"
        self.assertEqual(self.call(q)["status"],"rejected")
        p=test_payload();p["subject"]="x"*129
        self.assertEqual(self.compile(p)["status"],"rejected")

    def test_full_lock_and_pattern_coverage(self):
        self.assertEqual(len(LOCK["workflows"]),100)
        self.assertEqual(len(LOCK["patterns"]),60)
        self.assertEqual(sum(len(w["decisions"]) for w in LOCK["workflows"].values()),595)
        self.assertEqual(len(LOCK["frames"]["ids"]),60)
        up=json.loads((ROOT/"library/upstream/index.json").read_text(encoding="utf-8"))["entries"]
        for w in LOCK["workflows"].values():
            self.assertEqual(w["sha256"],up["workflow:"+w["id"]]["sha256"])
            self.assertIn(w["interruption"]["pattern"],LOCK["patterns"])
            p={"workflow":{k:w[k] for k in ("id","version","sha256")}}
            self.assertEqual(mod.read_workflow(p,up,LOCK)[0],w)

    def test_frozen_projection_pin_mismatch(self):
        old=mod.LOCK
        try:
            mod.LOCK="f"*64
            self.assertEqual(self.call(request("resolve_workflow"))["status"],"blocked")
        finally:
            mod.LOCK=old

    def test_predecessor_contract_pin_mismatch(self):
        old=mod.PREDECESSORS["P003"]
        try:
            mod.PREDECESSORS["P003"]=(old[0],"f"*64)
            r=self.compile()
            self.assertEqual(r["status"],"blocked")
            self.assertNotIn("P003",[n for n,_ in self.f.calls])
        finally:
            mod.PREDECESSORS["P003"]=old

    def test_plan_not_reusable_across_scope(self):
        p=self.f.prepare_replay(test_payload(),["D01"])
        p["scope"]="fictional-independent"
        r=self.call(request("replay_fixture",p))
        self.assertEqual(r["issues"][0]["code"],"plan-pin-mismatch")

    def test_optional_unrequested_ports_not_called(self):
        r=self.call(request("compile_rehearsal"),self.f.ports(omit=("frame-review","konductor-fixture","replay-evidence")))
        self.assertEqual(r["status"],"ok")
        self.assertFalse(any(n in ("frame-review","konductor-fixture","replay-evidence") for n,_ in self.f.calls))

    def test_fixture_pairs_replay(self):
        for name,case in read("scenarios.json")["pairs"].items():
            with self.subTest(name=name):
                q=read("request-"+name+".json")
                f=FixturePorts()
                if "mode" in case:f.mode=case["mode"]
                f.approved_trace=case.get("approved_trace")
                self.assertEqual(self.call(q,f.ports(omit=case.get("omit",[]))),read("result-"+name+".json"))


if __name__=="__main__":unittest.main()
