"""Fictional replay only. No sibling code execution or owner imports."""
import unittest, json, importlib.util
from pathlib import Path
from copy import deepcopy
from orkestra.core import schema

DIR=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("p006",DIR/"module.py")
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
def load(name):return json.loads((DIR/"fixtures"/name).read_text(encoding="utf-8"))

class FixturePorts:
    def __init__(self):
        self.data=load("port-fixtures.json")
        self.q=load("request-compile_candidate.json")["payload"]
        self.calls=[]
        self.revoked=False
        self.revoke_on_second=False
        self.policy_calls=0
        self.mutate={}
    def policy(self,request):
        self.calls.append("policy-fixture")
        self.policy_calls+=1
        revoked=self.revoked or (self.revoke_on_second and self.policy_calls>1)
        return {**request,"fixture_only":True,"allowed":not revoked,"revoked":revoked}
    def response(self,name,request):
        self.calls.append(name)
        p=request["payload"]
        if name=="P015":
            data={"reference":p["reference"],"evidence_level":"pinned-catalogue-member-reference-only"}
        else:
            data=deepcopy(self.data[name])
        r={"format":"orkestra.workstream-result/1.0","operation":request["operation"],
           "request_id":request["request_id"],"workstream":request["workstream"],"status":"ok",
           "data":data,"simulation_only":True,"native_effect":False,"issues":[]}
        if name in self.mutate:self.mutate[name](r)
        return r
    def ports(self):
        return {"policy-fixture":self.policy,**{name:(lambda q,n=name:self.response(n,q)) for name in ("P004","P015","P019")}}

class Tests(unittest.TestCase):
    def setUp(self):
        self.f=FixturePorts()
        self.q=load("request-compile_candidate.json")
    def run_case(self,status="ok",code=None,ports=None):
        old=deepcopy(self.q)
        r=mod.run(self.q,self.f.ports() if ports is None else ports)
        self.assertEqual(self.q,old)
        schema("workstream-result",r)
        self.assertEqual(r["request_id"],self.q["request_id"])
        self.assertEqual(r["operation"],self.q["operation"])
        self.assertIs(r["native_effect"],False)
        self.assertIs(r["simulation_only"],True)
        self.assertEqual(r["status"],status,r)
        if code:self.assertEqual(r["issues"][0]["code"],code,r)
        return r
    def blocked(self,code,ports=None):
        self.assertEqual(self.run_case("blocked",code,ports)["data"],{})
    def test_compile(self):
        r=self.run_case();d=r["data"];c=d["candidate"]
        self.assertEqual(d["sha256"],mod.digest(c))
        self.assertEqual(c["classification"],"fictional")
        self.assertIs(c["native_importable"],False)
        self.assertEqual(c["universe_fields"]["visibility"],"private")
        self.assertEqual(c["worlds"][0]["world_fields"]["world_contract"],"kx-world-pack/v1")
        self.assertIsNone(c["worlds"][0]["native_seed_version"])
        self.assertIsNone(c["worlds"][0]["native_scenario_schema"])
        self.assertTrue(any(s["status"]=="fixture_reference_only" for s in c["worlds"][0]["scenario_references"]))
        self.assertTrue(any(s["status"]=="unconverted" for s in c["worlds"][0]["scenario_references"]))
        self.assertNotIn("scenario.json",json.dumps(c))
        self.assertEqual(set(self.f.calls),{"policy-fixture","P004","P015","P019"})
    def test_repeat(self):self.assertEqual(self.run_case(),self.run_case())
    def test_preflight(self):
        self.q=load("request-native_preflight_report.json")
        r=self.run_case("blocked","owner-native-contract-unresolved")
        self.assertEqual(r["data"]["preflight"]["native_handoff"],"blocked")
        self.assertIs(r["data"]["preflight"]["import_performed"],False)
        self.assertNotIn("candidate",r["data"])
    def test_missing_ports(self):
        for name in self.f.ports():
            with self.subTest(port=name):
                p=self.f.ports();p.pop(name);self.blocked("port-unavailable",p)
    def test_denied(self):
        self.f.revoked=True;self.blocked("policy-unresolved")
        self.assertEqual(self.f.calls,["policy-fixture"])
    def test_revocation_during_review(self):
        self.f.revoke_on_second=True
        self.blocked("policy-unresolved")
    def test_wrong_target_version(self):
        self.q["payload"]["target"]["world_contract"]="kx-world-pack/v2"
        self.blocked("owner-format-version-unresolved")
        self.assertEqual(self.f.calls,[])
    def test_wrong_target_digest(self):
        self.q["payload"]["target"]["world_parser_sha256"]="0"*64
        self.blocked("owner-format-version-unresolved")
    def test_unsupported_fields(self):
        for k,v in [("native_importable",True),("visibility","public"),("scenario_yaml","untrusted")]:
            with self.subTest(field=k):
                self.q["payload"][k]=v
                self.run_case("rejected","invalid-payload")
                del self.q["payload"][k]
    def test_wrong_plan_digest(self):
        self.q["payload"]["expected_plan_sha256"]="0"*64
        self.blocked("composition-pin-mismatch")
    def test_changed_plan_content(self):
        self.f.mutate["P004"]=lambda r:r["data"]["plan"]["contexts"][0].update(handoff_state="reference_plan_only")
        self.blocked("composition-pin-mismatch")
    def test_foreign_scope(self):
        self.q["payload"]["composition"]["assembly"]["contexts"][0]["scope"]="fictional-other"
        self.blocked("composition-scope-mismatch")
    def test_multiple_scopes(self):
        a=self.q["payload"]["composition"]["assembly"]["contexts"]
        a.append({**a[0],"scope":"fictional-other"})
        self.run_case("rejected","single-scope-required")
    def test_wrong_pack_pin(self):
        self.q["payload"]["composition"]["assembly"]["contexts"][0]["selections"][0]["pin"]["version"]="9.0.0"
        self.blocked("composition-selection-mismatch")
    def test_wrong_owner_source(self):
        self.f.mutate["P015"]=lambda r:r["data"]["reference"].update(version="2026-12-22")
        self.blocked("source-reference-unresolved")
    def test_missing_owner_result(self):
        self.f.mutate["P015"]=lambda r:r.update(status="blocked",data={})
        self.blocked("dependency-unresolved")
    def test_native_effect_forgery(self):
        self.f.mutate["P019"]=lambda r:r.update(native_effect=True)
        self.blocked("invalid-port-response")
    def test_receipt_forgery(self):
        self.f.mutate["P019"]=lambda r:r["data"].update(owner_receipt="fake")
        self.blocked("invalid-dependency-result")
    def test_rehearsal_scope_mismatch(self):
        self.q["payload"]["rehearsals"][0]["request"]["scope"]="fictional-other"
        self.blocked("rehearsal-scope-or-source-mismatch")
    def test_rehearsal_subject_mismatch(self):
        self.q["payload"]["rehearsals"][0]["request"]["subject"]="fictional-other"
        self.blocked("rehearsal-scope-or-source-mismatch")
    def test_wrong_rehearsal_version(self):
        self.q["payload"]["rehearsals"][0]["request"]["workflow"]["version"]="0.0.0"
        self.blocked("rehearsal-pin-mismatch")
    def test_rehearsal_digest_mismatch(self):
        self.q["payload"]["rehearsals"][0]["expected_plan_sha256"]="0"*64
        self.blocked("rehearsal-pin-mismatch")
    def test_rehearsal_scenario_not_selected(self):
        self.q["payload"]["rehearsals"][0]["request"]["selection"]["scenario_id"]="not-selected"
        self.blocked("rehearsal-scope-or-source-mismatch")
    def test_duplicate_rehearsals(self):
        self.q["payload"]["rehearsals"]*=2
        self.run_case("rejected","duplicate-rehearsal")
    def test_malformed(self):
        self.q["payload"]={}
        self.run_case("rejected","invalid-payload")
    def test_wrong_request_correlation(self):
        self.f.mutate["P004"]=lambda r:r.update(request_id="other")
        self.blocked("dependency-unresolved")
    def test_bad_port_exception(self):
        def f(_):raise ValueError("fictional secret")
        p=self.f.ports();p["P004"]=f
        self.blocked("port-unavailable",p)
    def test_wrong_envelope(self):
        self.q["simulation_only"]=False
        self.run_case("rejected","invalid-input")
    def test_input_bound(self):
        self.q["payload"]["oversize"]="x"*524289
        self.run_case("rejected","invalid-input")
    def test_all_fixture_replays(self):
        for path in sorted((DIR/"fixtures").glob("result-*.json")):
            with self.subTest(path=path.name):
                name=path.stem.removeprefix("result-")
                q=load("request-"+name+".json")
                f=FixturePorts();ports=f.ports()
                if name=="policy-denied": f.revoked=True
                elif name=="revoked-mid-review": f.revoke_on_second=True
                elif name=="missing-dependency": ports.pop("P019")
                elif name=="owner-source-unresolved":
                    f.mutate["P015"]=lambda r:r.update(status="blocked",data={})
                self.assertEqual(mod.run(q,ports),load(path.name))
    def test_contract_drift(self):
        spec=mod.CONTRACT["ports"]["P004"]
        old=spec["contract_sha256"]
        try:
            spec["contract_sha256"]="0"*64
            self.blocked("predecessor-contract-drift")
        finally: spec["contract_sha256"]=old
    def test_preflight_and_compile_same_digest(self):
        c=self.run_case()["data"]
        self.q=load("request-native_preflight_report.json")
        p=self.run_case("blocked","owner-native-contract-unresolved")["data"]
        self.assertEqual(p["preflight"]["candidate_sha256"],c["sha256"])
    def test_no_owner_load(self):
        ports=self.f.ports()
        def forbidden(_): raise AssertionError("No owner load or activation may be called")
        for name in ("owner-loader","import","activate","deploy","publish"):
            ports[name]=forbidden
        r=self.run_case(ports=ports)
        self.assertIs(r["data"]["candidate"]["import_performed"],False)
    def test_result_schema_fixture(self):
        for p in sorted((DIR/"fixtures").glob("result-*.json")):
            with self.subTest(path=p.name):
                r=load(p.name);q=load(p.name.replace("result-","request-"))
                self.assertEqual(r["request_id"],q["request_id"])
                schema("workstream-result",r)
                if r["data"]:
                    self.assertTrue(mod.shape(mod.CONTRACT["operations"][r["operation"]]["result"],r["data"]))
if __name__=="__main__":unittest.main()
