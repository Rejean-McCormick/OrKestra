"""Exact fixture registry tests; no sibling execution or real owner service."""
import copy,json,sys,unittest
from pathlib import Path
from unittest.mock import patch
HERE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(HERE))
from module import run,C,digest
F=HERE/"fixtures"
def load(n):return json.loads((F/n).read_text(encoding="utf-8"))
DB=load("registry.json");CASES=load("cases.json")
def ports(variant="normal"):
    def callback(name):
        def observe(q):
            data=next((copy.deepcopy(x["data"]) for x in DB["rows"] if x["port"]==name and x["lookup"]==q["lookup"] and q["binding"]["subject"]==DB["subject"]),{})
            l=q["lookup"]
            if variant=="selective-denial" and name=="P009" and l.get("ref",{}).get("id")=="fictional-publication":data["allowed"]=False
            if variant=="wrong-return" and name=="fixture-route" and l.get("ref",{}).get("id")=="fictional-publication":data["return_scope"]="fictional-beta"
            if variant=="deny-first" and name in ("P009","fixture-policy") and l.get("phase")=="before":data["allowed"]=False
            if variant=="revoke-after" and name in ("P009","fixture-policy") and l.get("phase")=="after":data["revoked"]=True
            if variant=="missing-data" and name not in ("P009","fixture-policy"):data={}
            if name=="fixture-custody" and variant=="rights-denied":data["rights"]="denied"
            if name=="fixture-custody" and variant=="stale":data["observed_on"]="2026-11-01"
            if name=="fixture-mapping" and variant=="confirmed":data["state"]="owner-confirmed-fixture"
            if name=="fixture-mapping" and variant=="ambiguous":data["state"]="ambiguous"
            if name=="fixture-mapping" and variant=="unsupported":data["state"]="unsupported"
            if name=="fixture-claim":
                if variant=="normative":data["kind"]="normative"
                if variant=="unsupported":data["kind"]="unsupported"
                if l.get("ref",{}).get("id")=="fictional-other-claim":
                    if variant=="complementary":data["measure"]="duration"
                    if variant=="consistent":data["value"]=10
                    if variant=="different-population":data["population"]="fictional-other"
            if name=="P016" and variant=="undecided":data["relation"]="undecided"
            if name=="P017" and variant=="review-unresolved":data["state"]="unresolved"
            if name=="P001" and variant=="bad-recipe":data["design"]["label"]="Tampered"
            result={"request":copy.deepcopy(q),"fixture_only":variant!="non-fixture","data":data}
            if variant=="forged-correlation":result["request"]["binding"]["request_id"]="fictional-forged"
            return result
        return observe
    return {n:callback(n) for n in C["ports"]}

def assert_behavior(t,name,result):
    t.assertFalse(result["native_effect"]);t.assertTrue(result["simulation_only"])
    if result["status"]!="ok":t.assertEqual(result["data"],{});return
    d=result["data"];slug=C["slug"]
    if slug=="personal-view":
        t.assertFalse(d["route_executed"])
        if name in ("denied","revoked","missing","wrong-version","non-fixture-reply"):t.assertEqual(d["groups"],[])
        elif name=="build":
            t.assertEqual([g["scope"] for g in d["groups"]],["fictional-alpha","fictional-beta"])
            t.assertEqual(sum(len(g["destinations"]) for g in d["groups"]),4)
            t.assertIsNone(d["groups"][1]["destinations"][0]["draft_ref"])
            t.assertTrue(any(x["draft_ref"] for x in d["groups"][0]["destinations"]))
        elif name in ("selective-denial","wrong-return"):
            t.assertEqual(sum(len(g["destinations"]) for g in d["groups"]),3)
            t.assertNotIn("fictional-publication",json.dumps(d))
        elif name=="filter":
            t.assertEqual(len(d["groups"]),1);t.assertEqual(d["groups"][0]["scope"],"fictional-beta")
            t.assertIsNone(d["groups"][0]["destinations"][0]["draft_ref"])
        elif name=="explain":t.assertEqual(len(d["groups"][0]["destinations"]),1)
    elif slug=="source-refresh":
        t.assertFalse(d["acquisition"])
        if name=="register":t.assertEqual(d["rights"],"review-permitted")
        else:t.assertFalse(d["canonical_replaced"]);t.assertEqual(d["change"],"unchanged" if name=="same" else "revision-changed")
    elif slug=="semantic-alignment":
        t.assertFalse(d["native_confirmed"]);t.assertFalse(d["truth_asserted"])
        t.assertEqual(d["resolution"],"fixture-confirmed-reference" if name=="resolve" else "same-exact-reference" if name=="same" else "undecided")
        if name not in ("resolve","same"):t.assertIsNone(d["canonical_ref"])
    elif slug=="reconciliation":
        t.assertFalse(d["truth_asserted"]);t.assertFalse(d["canonical_mutation"])
        expect={"compare":"direct-conflict","classify":"direct-conflict","review":"direct-conflict","normative":"normative-disagreement","complementary":"complementary","consistent":"consistent","revision":"revision"}
        t.assertEqual(d["relation"],expect.get(name,"NOT_ASSESSED"))
        t.assertEqual(len(d["claims"]),2 if name in expect else 0)
        if name in ("compare","classify","review"):t.assertEqual([x["value"] for x in d["claims"]],[10,15])
    elif slug=="fork-sync":
        t.assertTrue(d["opt_in_required"]);t.assertFalse(d["applied"]);t.assertFalse(d["native_effect"])
        if name in ("diff","merge","review-unresolved"):
            t.assertEqual(d["review_state"],"conflict-review-required")
            t.assertEqual(d["conflicts"][0]["path"],"/parameters/param-size")
            t.assertEqual(d["conflicts"][0]["local"]["value"],4)
            t.assertEqual(d["conflicts"][0]["upstream"]["value"],3)
        if name=="nonconflict":t.assertEqual(d["conflicts"],[])
class TestCandidate(unittest.TestCase):
    def test_repeat_deterministic(self):
        q=next(iter(CASES.values()))["request"]
        self.assertEqual(run(q,ports()),run(q,ports()))
    def test_pin_drift(self):
        q=next(iter(CASES.values()))["request"]
        with patch.dict(C["pins"],{"library/upstream/index.json":"0"*64}):
            d=run(q,ports());self.assertEqual(d["status"],"blocked");self.assertEqual(d["data"],{})
    def test_wrong_correlation(self):
        q=next(iter(CASES.values()))["request"];d=run(q,ports("forged-correlation"))
        if C["slug"] in ("personal-view","reconciliation"):
            self.assertTrue(d["data"]=={} or d["data"].get("groups")==[] or d["data"].get("claims")==[])
        else:self.assertEqual(d["status"],"blocked")
    def test_native_mode(self):
        q=copy.deepcopy(next(iter(CASES.values()))["request"]);q["simulation_only"]=False
        self.assertEqual(run(q,ports())["status"],"rejected")
def make_test(name):
    def test(self):
        x=CASES[name];q=x["request"];result=run(q,ports(x["variant"]))
        self.assertEqual(result["status"],x["status"],result)
        self.assertEqual(result["request_id"],q["request_id"])
        self.assertEqual(result,load("result-"+name+".json"))
        assert_behavior(self,name,result)
    return test
for name in CASES:setattr(TestCandidate,"test_case_"+name.replace("-","_"),make_test(name))
if __name__=="__main__":unittest.main()
