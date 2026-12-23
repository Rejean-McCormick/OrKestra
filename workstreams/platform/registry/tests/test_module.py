"""Fictional acceptance replay. Run from repository root."""
import unittest, json, importlib.util, pathlib
from orkestra.core import schema
DIR=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("workstream_under_test",DIR/"module.py")
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

import copy
class FixturePorts:
    def __init__(self,n):
        self.n=n
        self.store={}
        self.revoked=False
    def get(self):
        ns=self.n
        def fixture(q):
            out={"fixture_only":True,**q}
            if "operation" in q:
                out.update(allowed=not self.revoked,revoked=self.revoked,visible_ids=["m1"],allowed_fields=["title"],expires=200,ambiguous=False,mappings=[{"scope":"school","role":"editor","native_role":"local-editor","visible":True}])
                return out
            if ns==1:
                a=q["action"]; r=q["record"]
                k=(r["pack_id"],r.get("version"))
                if a=="atomic-admit":
                    state="existing" if k in self.store else "inserted"
                    self.store.setdefault(k,r)
                    return dict(out,state=state,record=self.store[k])
                if a=="resolve_revision": return dict(out,record=self.store.get(k))
                return dict(out,records=list(self.store.values()))
            if ns==5: return dict(out,fields=[{"id":"count","kind":"integer","required":True,"sensitive":False,"default":None}])
            if ns==6: return dict(out,worlds=[{"key":"one","model":"demo"}],profile="fixture-candidate/1")
            if ns==7: return dict(out,valid=True,revoked=self.revoked,expires=200)
            if ns==10:
                r=q["record"]; k=(r["scope"],r["ref"],r["version"]); a=q["action"]
                if a=="revoke_projection":
                    self.revoked=True
                    return dict(out,revoked=True)
                if a=="register_reference":
                    state="existing" if k in self.store else "inserted"
                    prior=r.get("supersedes")
                    lineage=prior is None or (r["scope"],r["ref"],prior) in self.store
                    if lineage: self.store.setdefault(k,r)
                    return dict(out,record=self.store.get(k),state=state,lineage_valid=lineage,revoked=self.revoked)
                return dict(out,record=self.store.get(k),revoked=self.revoked)
            if ns==11:
                return dict(out,revisions=[{"scope":"one","topic":"notice","version":"0.2.0","digest":"b"*64,"visible":True,"withdrawn":self.revoked}])
            return out
        return {f"P{i:03d}":fixture for i in range(1,25)}

class Tests(unittest.TestCase):
    def setUp(self): self.f=FixturePorts(1)
    def example(self,op): return json.loads((DIR/"fixtures"/("request-"+op+".json")).read_text())["payload"]
    def call(self,op,p=None,ports=None):
        req=json.loads((DIR/"fixtures"/("request-"+op+".json")).read_text())
        if p is not None: req["payload"]=p
        r=mod.run(req,self.f.get() if ports is None else ports)
        schema("workstream-result",r)
        self.assertEqual(r["request_id"],req["request_id"]); self.assertFalse(r["native_effect"])
        return r
    def test_acceptance(self):
        self.assertEqual(self.call("admit_candidate")["status"],"ok")
        self.assertTrue(self.call("admit_candidate")["data"]["idempotent"])
        self.assertEqual(self.call("resolve_revision")["status"],"ok")
        self.assertEqual(len(self.call("list_revisions")["data"]["revisions"]),1)
        q=self.example("admit_candidate")
        q["bindings_json"]=""
        self.assertEqual(self.call("admit_candidate",q)["status"],"blocked")
        q=self.example("admit_candidate"); q["namespace"]="wrong"
        self.assertEqual(self.call("admit_candidate",q)["status"],"rejected")
        q=self.example("admit_candidate"); q["bindings_json"]+=" "
        self.assertEqual(self.call("admit_candidate",q)["status"],"rejected")
    def test_malformed(self):
        for op in mod.CONTRACT["operations"]:
            with self.subTest(operation=op):
                self.assertEqual(self.call(op,{"unexpected":"value"})["status"],"rejected")
    def test_all_operations(self):
        for op in mod.CONTRACT["operations"]:
            with self.subTest(operation=op):
                result=self.call(op)
                self.assertNotEqual(result["status"],"error")
                self.assertNotEqual(result["status"],"rejected")
    def test_unavailable_ports(self):
        for op in mod.CONTRACT["operations"]:
            with self.subTest(operation=op):
                result=self.call(op,ports={})
                self.assertIn(result["status"],["ok","blocked"])
    def test_wrong_envelope(self):
        req=json.loads(next((DIR/"fixtures").glob("request-*.json")).read_text())
        req["simulation_only"]=False
        self.assertEqual(mod.run(req,self.f.get())["status"],"rejected")
if __name__=="__main__": unittest.main()
