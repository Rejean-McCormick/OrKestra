"""P004 adversarial test suite. All examples fictional; no native owner access."""
import copy
import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from jsonschema import Draft202012Validator

HERE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/"tests"))
import module as m
from fixture_ports import CAT, FixturePorts, assembly, base, context, fp, request, reply

def read(p):return json.loads(p.read_text(encoding="utf-8"))
def write(p,obj):p.write_text(json.dumps(obj,indent=2,sort_keys=True,ensure_ascii=False)+"\n",encoding="utf-8")
def compose(a=None):return request("compose",{"assembly":base() if a is None else a})
def mutate_response(ports,key,mutation):
    original=ports[key]
    def wrapped(q):
        r=original(q);mutation(r);return r
    ports[key]=wrapped

class ComposerTests(unittest.TestCase):
    def setUp(self):
        self.fixture=FixturePorts()
        self.q=compose()
    def run_q(self,q=None,fixture=None):
        f=self.fixture if fixture is None else fixture
        result=m.run(self.q if q is None else q,f.ports)
        self.assertIs(result["simulation_only"],True)
        self.assertIs(result["native_effect"],False)
        m.schema("workstream-result",result)
        if result["status"]!="ok":
            self.assertEqual(result["data"],{})
            self.assertTrue(result["issues"])
        return result
    def assert_status(self,status,q=None,code=None):
        result=self.run_q(q)
        self.assertEqual(result["status"],status,result)
        if code:self.assertEqual(result["issues"][0]["code"],code)
        return result
    def test_multi_recipe_and_independent_scope(self):
        r=self.assert_status("ok")["data"]["plan"]
        a,b=r["contexts"]
        self.assertEqual(a["recipe_order"],["personal","civic"])
        self.assertEqual(len(a["model_preview"]["selections"]),2)
        self.assertEqual(len(b["model_preview"]["selections"]),1)
        wa=next(w for w in a["model_preview"]["worlds"] if w["selection"]=="personal")
        wb=b["model_preview"]["worlds"][0]
        self.assertEqual(wa["role_ids"],wb["role_ids"])
        self.assertNotEqual(wa["candidate_world_key"],wb["candidate_world_key"])
        self.assertFalse(r["cross_scope_data_access"])
        self.assertNotEqual(a["model_preview"]["parameters"]["organization"],b["model_preview"]["parameters"]["organization"])
        self.assertNotIn("fictional-beta",json.dumps(a))
        self.assertNotIn("fictional-alpha",json.dumps(b))
        self.assertEqual(r["sha256"],fp({k:v for k,v in r.items() if k!="sha256"}))
    def test_required_unresolved_blocks_handoff(self):
        r=self.assert_status("ok")["data"]["plan"]
        for c in r["contexts"]:
            self.assertEqual(c["handoff_state"],"blocked")
            self.assertFalse(c["native_importable"])
            for p in c["selections"]:
                for b in p["bindings"]:
                    self.assertIsNone(b["native_contract"])
                    self.assertIsNone(b["live_available"])
                    self.assertFalse(b["permission_granted"])
        civic=next(p for p in r["contexts"][0]["selections"] if p["id"]=="civic")
        self.assertEqual(civic["required_recipe_dependencies_unresolved"],["personal"])
        self.assertTrue(civic["optional_unresolved"])
    def test_baseline_parity(self):
        from orkestra.ecosystem import assembly as baseline
        result=self.assert_status("ok")["data"]["plan"]
        source=[]
        for c in result["contexts"]:
            for i,node in enumerate(c["selections"]):
                pin=node["pin"]
                source.append({"scope":c["scope"]+"-"+str(i),"pack_id":pin["pack_id"],"version":pin["version"],
                               "pack_sha256":pin["pack_sha256"],"bindings_sha256":pin["bindings_sha256"],
                               "recipe":pin["recipe_id"],"parameters":c["model_preview"]["parameters"]})
        actual=baseline({"format":"orkestra.assembly-request/1.0","mode":"simulation","ecosystem_sha256":m.ECOSYSTEM,"contexts":source})
        by_scope={c["scope"]:c for c in actual["contexts"]}
        for c in result["contexts"]:
            for i,node in enumerate(c["selections"]):
                native=by_scope[c["scope"]+"-"+str(i)]
                self.assertEqual(node["required_unresolved"],native["required_unresolved"])
                self.assertEqual(node["optional_unresolved"],native["optional_unresolved"])
                self.assertEqual({b["id"]:b["state"] for b in node["bindings"]},
                                 {b["binding_id"]:b["state"] for b in native["bindings"]})
    def test_optional_unavailable_reference_plan_only(self):
        # One explicit fictional sidecar variant in a disposable test-only repository.
        # No installed pack or frozen index changes.
        from orkestra.ecosystem import assembly as baseline
        root=m.ROOT
        cat=copy.deepcopy(CAT)
        side=read(HERE/"fixtures/optional-bindings.json")
        with tempfile.TemporaryDirectory(prefix="p004-fixture-") as d:
            tmp=Path(d)
            for path in ["library/upstream/index.json","library/ecosystem/catalog.json",
                         "library/packs/starter-personal/0.1.0/pack.json"]+[m.CONTRACT["ports"][p]["contract_path"] for p in ("P001","P003","P005")]:
                dest=tmp/path;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(root/path,dest)
            dest=tmp/"library/packs/starter-personal/0.1.0/bindings.json"
            shutil.copyfile(HERE/"fixtures/optional-bindings.json",dest)
            new_hash=hashlib.sha256(dest.read_bytes()).hexdigest()
            a=context("fictional-beta",[("personal","personal-hub")])
            a["selections"][0]["pin"]["bindings_sha256"]=new_hash
            row=next(r for r in cat["scopes"]["fictional-beta"]["recipes"] if r["recipe_id"]=="personal-hub")
            row["bindings_sha256"]=new_hash;row["required_unresolved"]=[]
            next(b for b in row["bindings"] if b["id"]=="policy")["need"]="optional"
            f=FixturePorts(cat)
            with patch.object(m,"ROOT",tmp):
                r=self.run_q(compose(assembly(a)),f)
            self.assertEqual(r["status"],"ok",r)
            c=r["data"]["plan"]["contexts"][0]
            self.assertEqual(c["handoff_state"],"reference_plan_only")
            self.assertEqual(c["selections"][0]["optional_unresolved"],["policy"])
            self.assertFalse(c["native_importable"])
            rq={"format":"orkestra.assembly-request/1.0","mode":"simulation","ecosystem_sha256":m.ECOSYSTEM,
                "contexts":[{"scope":"fictional-beta","pack_id":side["pack_id"],"version":side["version"],"pack_sha256":side["pack_sha256"],
                             "bindings_sha256":new_hash,"recipe":"personal-hub","parameters":c["model_preview"]["parameters"]}]}
            self.assertEqual(baseline(rq,tmp)["contexts"][0]["handoff_state"],"reference_plan_only")
    def test_repeat_reorder_no_state(self):
        r=self.assert_status("ok")
        q=copy.deepcopy(self.q)
        q["payload"]["assembly"]["contexts"].reverse()
        for c in q["payload"]["assembly"]["contexts"]:
            c["selections"].reverse()
            c["edges"].reverse()
        self.assertEqual(r,self.assert_status("ok",q))
        self.assertEqual(r,self.assert_status("ok"))
    def test_overlay_conflict_explanation_no_values(self):
        q=copy.deepcopy(self.q);q["payload"]["assembly"]["contexts"][0]["forms"]["civic"]["values"]["organization"]="Fictional incompatible overlay"
        self.assert_status("rejected",q,"overlay-conflict")
        r=self.assert_status("ok",request("explain_conflict",q["payload"]))["data"]
        self.assertEqual(r["details"]["field"],"organization");self.assertTrue(r["conflict"])
        self.assertNotIn("Fictional incompatible overlay",json.dumps(r))
    def test_explain_no_conflict(self):
        r=self.assert_status("ok",request("explain_conflict",self.q["payload"]))
        self.assertEqual(r["data"],{"conflict":False,"code":"no-local-conflict","details":{}})
    def test_wrong_target_version(self):
        self.q["payload"]["assembly"]["contexts"][0]["edges"][0]["target_pin"]["version"]="9.0.0"
        self.assert_status("rejected",code="graph-contract-conflict")
        r=self.assert_status("ok",request("explain_conflict",self.q["payload"]))
        self.assertEqual(r["data"]["details"]["edges"][0]["code"],"target-pin-mismatch")
    def test_typed_model_edge(self):
        edge=self.q["payload"]["assembly"]["contexts"][0]["edges"][0]
        edge.update(kind="requires_model",model={"model_id":"personal-followup","binding_id":"nav",
            "capability_id":"koa-wormhole.context-navigation","mode":"reference","need":"required"})
        self.assert_status("ok")
        edge["model"]["binding_id"]="fictional-missing"
        self.assert_status("rejected",code="graph-contract-conflict")
    def test_reference_edge_does_not_inherit_blocker(self):
        c=self.q["payload"]["assembly"]["contexts"][0]
        c["edges"][0]["kind"]="references_recipe"
        r=self.assert_status("ok")["data"]["plan"]["contexts"][0]
        self.assertEqual(next(p for p in r["selections"] if p["id"]=="civic")["required_recipe_dependencies_unresolved"],[])
    def test_cycle(self):
        c=self.q["payload"]["assembly"]["contexts"][0]
        c["edges"].append({"source":"personal","target":"civic","kind":"requires_recipe","target_pin":c["selections"][1]["pin"]})
        self.assert_status("rejected",code="cyclic-graph")
        self.assertEqual(self.fixture.calls,[])
    def test_duplicate_edge(self):
        e=self.q["payload"]["assembly"]["contexts"][0]["edges"]
        e.append(copy.deepcopy(e[0]));self.assert_status("rejected",code="duplicate-graph-edge")
    def test_duplicate_node(self):
        c=self.q["payload"]["assembly"]["contexts"][0]
        c["selections"][1]["id"]="personal"
        self.assert_status("rejected",code="duplicate-graph-node")
    def test_duplicate_recipe(self):
        c=self.q["payload"]["assembly"]["contexts"][0]
        c["selections"][1]["pin"]=copy.deepcopy(c["selections"][0]["pin"])
        self.assert_status("rejected",code="duplicate-recipe")
    def test_cross_scope_edge(self):
        c=self.q["payload"]["assembly"]["contexts"][1]
        c["edges"]=[{"source":"personal","target":"civic","kind":"requires_recipe","target_pin":self.q["payload"]["assembly"]["contexts"][0]["selections"][1]["pin"]}]
        self.assert_status("rejected",code="invalid-graph-edge")
    def test_duplicate_scope(self):
        c=self.q["payload"]["assembly"]["contexts"];c.append(copy.deepcopy(c[0]))
        self.assert_status("rejected",code="duplicate-scope")
    def test_default_and_missing_form(self):
        c=self.q["payload"]["assembly"]["contexts"][0]
        c["default_selection"]="missing";self.assert_status("rejected",code="invalid-default")
        c["default_selection"]="personal";del c["forms"]["civic"]
        self.assert_status("rejected",code="missing-form-pin")
    def test_missing_port(self):
        for port in ("fixture-authority","P001","P003","P005"):
            f=FixturePorts();del f.ports[port]
            self.assertEqual(self.run_q(fixture=f)["status"],"blocked")
    def test_scope_denial_before_any_data(self):
        self.fixture.denied.add("fictional-beta")
        r=self.assert_status("blocked",code="policy-unresolved")
        self.assertEqual([x[0] for x in self.fixture.calls],["fixture-authority","fixture-authority"])
        self.assertNotIn("fictional-beta",json.dumps(r))
    def test_revocation_repeated(self):
        self.assert_status("ok");self.fixture.revoked.add("fictional-alpha")
        r=self.assert_status("blocked",code="policy-unresolved")
        self.assertNotIn("starter-personal",json.dumps(r))
    def test_wrong_registry_pin(self):
        self.q["payload"]["assembly"]["contexts"][0]["selections"][0]["pin"]["version"]="9.0.0"
        self.assert_status("blocked")
    def test_wrong_registry_response_scope(self):
        mutate_response(self.fixture.ports,"P001",lambda r:r["data"].update(scope="fictional-beta"))
        self.assert_status("blocked",code="registry-pin-mismatch")
    def test_forged_native_admission(self):
        mutate_response(self.fixture.ports,"P001",lambda r:r["data"].update(owner_admitted=True))
        self.assert_status("blocked")
    def test_bad_parameter_version(self):
        self.q["payload"]["assembly"]["contexts"][0]["forms"]["personal"]["version"]="9.0.0"
        self.assert_status("blocked")
    def test_unresolved_owner_input(self):
        mutate_response(self.fixture.ports,"P005",lambda r:r["data"].update(complete=False,owner_input_required=True))
        self.assert_status("blocked",code="parameter-input-unresolved")
    def test_parameter_extra_field(self):
        mutate_response(self.fixture.ports,"P005",lambda r:r["data"]["values"].update(owner_private="Fictional non-disclosable"))
        r=self.assert_status("blocked",code="unsupported-parameter-projection")
        self.assertNotIn("owner_private",json.dumps(r))
    def test_override_must_not_be_silently_modified(self):
        self.q["payload"]["assembly"]["contexts"][0]["forms"]["personal"]["values"]={"organization":"Fictional explicit choice"}
        mutate_response(self.fixture.ports,"P005",lambda r:r["data"]["values"].update(organization="Fictional changed"))
        self.assert_status("blocked",code="parameter-overlay-mismatch")
    def test_forged_graph_review(self):
        mutate_response(self.fixture.ports,"P003",lambda r:r["data"].update(handoff_blocked_nodes=[]))
        self.assert_status("blocked",code="graph-review-mismatch")
    def test_wrong_correlation(self):
        mutate_response(self.fixture.ports,"P003",lambda r:r.update(request_id="wrong"))
        self.assert_status("blocked")
    def test_port_exception_sanitized(self):
        def fail(q):raise RuntimeError("Fictional private exception")
        self.fixture.ports["P001"]=fail
        self.assertNotIn("private exception",json.dumps(self.assert_status("blocked")))
    def test_wrong_frozen_pin(self):
        self.q["payload"]["assembly"]["ecosystem_sha256"]="0"*64
        self.assert_status("rejected",code="ecosystem-pin-mismatch")
    def test_request_authority_spoof(self):
        self.q["payload"]["assembly"]["contexts"][0]["allowed"]=True
        self.assert_status("rejected",code="invalid-payload")
    def test_malformed_payload(self):
        self.q["payload"]={"assembly":{"contexts":[]}};self.assert_status("rejected",code="invalid-payload")
    def test_oversize(self):
        self.q["payload"]["extra"]="x"*300000
        self.assert_status("rejected",code="request-too-large")
    def test_native_pretense(self):
        self.q["simulation_only"]=False
        self.assert_status("rejected")
    def test_diff(self):
        before=base();after=copy.deepcopy(before)
        after["contexts"][0]["default_selection"]="civic"
        after["contexts"][0]["forms"]["personal"]["values"]["language"]="fr"
        after["contexts"][0]["forms"]["civic"]["values"]["language"]="fr"
        after["contexts"].pop();after["contexts"].append(context("fictional-gamma",[("personal","personal-hub")]))
        r=self.assert_status("ok",request("diff_preview",{"before":before,"after":after}))["data"]
        self.assertEqual(r["added"],["fictional-gamma"]);self.assertEqual(r["removed"],["fictional-beta"])
        self.assertEqual(len(r["changed"]),1);self.assertTrue(r["changed"][0]["default_changed"])
        self.assertTrue(r["changed"][0]["parameters_changed"]);self.assertFalse(r["applied"])
    def test_diff_no_change(self):
        r=self.assert_status("ok",request("diff_preview",{"before":base(),"after":base()}))["data"]
        self.assertEqual(r["changed"],[]);self.assertEqual(r["added"],[]);self.assertEqual(r["removed"],[])
        self.assertEqual(r["before_sha256"],r["after_sha256"])
    def test_diff_denied_before_no_removal_leak(self):
        before=base();after=copy.deepcopy(before);after["contexts"].pop()
        self.fixture.revoked.add("fictional-beta")
        r=self.assert_status("blocked",request("diff_preview",{"before":before,"after":after}))
        self.assertNotIn("fictional-beta",json.dumps(r))
    def test_predecessor_contract_drift(self):
        actual=m.raw_file
        def fake(path,*a,**kw):
            b=actual(path,*a,**kw)
            return b+b" " if path.name=="contract.json" and path.parent.name=="registry" else b
        with patch.object(m,"raw_file",fake):
            self.assert_status("blocked",code="predecessor-contract-drift")
    def test_scope_delimiter_ambiguity(self):
        self.q["payload"]["assembly"]["contexts"][0]["scope"]="fictional--alpha"
        self.assert_status("rejected",code="ambiguous-scope-key")
    def test_changed_subject_not_joined(self):
        before=base();after=copy.deepcopy(before)
        after["contexts"][0]["subject"]="fictional-other-subject"
        self.assert_status("blocked",request("diff_preview",{"before":before,"after":after}),"policy-unresolved")
        # Even an explicitly allowed fictional acknowledgement cannot join two subjects.
        def authority(q):return {**q,"fixture_only":True,"allowed":True,"revoked":False}
        self.fixture.ports["fixture-authority"]=authority
        self.assert_status("rejected",request("diff_preview",{"before":before,"after":after}),"scope-subject-conflict")
    def test_source_artifact_drift(self):
        actual=m.raw_file
        def fake(path,*a,**kw):
            b=actual(path,*a,**kw)
            return b+b" " if path.name=="bindings.json" else b
        with patch.object(m,"raw_file",fake):
            self.assert_status("blocked",code="artifact-pin-mismatch")
    def test_fixture_pairs(self):
        for file in sorted((HERE/"fixtures").glob("request-*.json")):
            suffix=file.name[len("request-"):]
            with self.subTest(file=suffix):
                f=FixturePorts()
                if suffix.startswith("denied"):f.denied.add("fictional-beta")
                if suffix.startswith("missing"):del f.ports["P003"]
                actual=self.run_q(read(file),f)
                self.assertEqual(actual,read(file.with_name("result-"+suffix)))

if __name__=="__main__":unittest.main()
