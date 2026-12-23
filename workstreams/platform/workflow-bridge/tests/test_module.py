import unittest, json, copy, importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("candidate",ROOT/"module.py")
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
def read(path): return json.loads(path.read_text())
def grant(r): return {"scope":r["scope"],"version":"0.1.0","allowed":True,"simulation_only":True,"payload_digest":r.get("payload_digest"),"graph_digest":read(ROOT/"fixtures/source-graph-lock.json")["graph_digest"],"mapping":"undecided","fixture_profile":r.get("profile"),"adopted_for_fixture":True}
class ModuleTests(unittest.TestCase):
    def test_fixtures(self):
        for path in sorted((ROOT/"fixtures").glob("request-*.json")):
            with self.subTest(path=path.name):
                r=read(path);op=r["operation"]; ports={n:grant for n in mod.C["ports"]}
                expected=read(ROOT/f"fixtures/result-{op}.json")
                self.assertEqual(mod.run(r,ports),expected)
                self.assertEqual(mod.run(r,ports),expected)
                self.assertEqual(mod.run(r,{}),read(ROOT/f"fixtures/result-{op}-blocked.json"))
                self.assertFalse(expected["native_effect"])
                self.assertEqual(mod.run({**r,"simulation_only":False},ports)["status"],"rejected")
                malformed=copy.deepcopy(r);malformed["payload"]["unexpected"]=True
                self.assertEqual(mod.run(malformed,ports)["status"],"rejected")
                denied={**ports,"fixture-authority":lambda q:{**grant(q),"allowed":False}}
                self.assertEqual(mod.run(r,denied)["data"],{})
                wrong={**ports,"fixture-authority":lambda q:{**grant(q),"version":"wrong"}}
                self.assertEqual(mod.run(r,wrong)["status"],"blocked")
                cross={**ports,"fixture-authority":lambda q:{**grant(q),"scope":"other"}}
                self.assertEqual(mod.run(r,cross)["data"],{})
    def test_domain_adversary(self):
        q=read(ROOT/'fixtures/request-replay_fixture.json')
        ports={n:grant for n in mod.C["ports"]}
        q['payload']['completed']=['D04']
        out=mod.run(q,ports)
        self.assertEqual(out['status'],'rejected')
        self.assertEqual(out['data'],{})
        self.assertFalse(out['native_effect'])
if __name__=="__main__":unittest.main()
