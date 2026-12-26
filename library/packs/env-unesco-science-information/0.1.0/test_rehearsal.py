"""Offline E027 fixture assertions. No native source access, truth engine, or canon."""
import copy
import hashlib
import json
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = json.loads((HERE / "rehearsal.json").read_text())
PACK = json.loads((HERE / "pack.json").read_text())
X = F["comparison"]
SCOPE = X["scope"]
FIELDS = ("report", "revision", "original_term", "unit", "population", "geography", "period",
          "method", "numerator", "denominator", "source_language")
DIMENSIONS = ("original_term", "unit", "population", "geography", "period", "method")


def digest(value):
    """Deterministic local fixture hash; not an owner signature or Kristal JCS."""
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def accepted_report(report, receipt, expected_id, expected_revision):
    if not (report["scope"] == receipt["scope"] == SCOPE
            and report["report"] == receipt["report"] == expected_id
            and report["revision"] == receipt["revision"] == expected_revision
            and report["source_owner"] == receipt["owner"] == X["expected_owners"][expected_id]
            and receipt["recipient"] == "comparison-reviewer"
            and receipt["purpose"] == "compare-source-context"
            and receipt["permission_for_projection"] is True and receipt["accepted"] is True
            and receipt["expires_on"] >= X["as_of"]
            and receipt["report_digest"] == digest(report)
            and report["status"] == "current_for_fixture"):
        return False
    if not all(report.get(k) is not None and report.get(k) != "" for k in FIELDS):
        return False
    return (type(report["numerator"]) is int and type(report["denominator"]) is int
            and 0 <= report["numerator"] <= report["denominator"] and report["denominator"] > 0)


def replicate(packet):
    if packet["revision"] != 2 or not packet["axes_confirmed"] or packet["practice_point"] != [1,2]:
        return None
    visits=packet["visits"]
    if len({v["visit"] for v in visits})!=len(visits):
        return None
    sites={v["site"] for v in visits}
    positive_sites={v["site"] for v in visits if v["positive"]}
    return {"positive_visits":sum(v["positive"] for v in visits),"visits":len(visits),
            "positive_sites":len(positive_sites),"sites":len(sites)}


def compare(a,ar,b,br,method,method_receipt):
    if not accepted_report(a,ar,"A",1) or not accepted_report(b,br,"B",2):
        return {"status":"context_review_required","equivalence":None,"merged_metric":None,"trend":None,
                "context_request":"Provide authorized original version, population, unit, geography, period and method."}
    if not (method_receipt["scope"] == SCOPE and method_receipt["revision"] == 2
            and method_receipt["owner"] == "fictional-independent-lab"
            and method_receipt["recipient"] == "comparison-reviewer"
            and method_receipt["purpose"] == "review-counting-units"
            and method_receipt["permission_for_projection"] and method_receipt["accepted"]
            and method_receipt["packet_digest"] == digest(method)
            and replicate(method) == F["scientific"]["expected_counts"]):
        return {"status":"method_review_required","equivalence":None,"merged_metric":None,"trend":None}
    differences=[k for k in DIMENSIONS if a[k]!=b[k]]
    # Even identical metadata is only a review candidate, not a proof of equivalence.
    status="not_comparable_as_reported" if differences else "comparability_review_required"
    claims=[{**{k:r[k] for k in FIELDS},"receipt_ref":rec["id"]} for r,rec in [(a,ar),(b,br)]]
    return {"status":status,"claims":claims,"differences":differences,
            "equivalence":None,"merged_metric":None,"trend":None,
            "context_request":"Obtain a common sampling frame, harmonized unit, period and validated method; seek independent owner review."}


def reviewed_note(comparison, receipt):
    if not (comparison.get("status")=="not_comparable_as_reported" and
        receipt["scope"] == SCOPE and receipt["revision"] == 2
        and receipt["owner"] == "fictional-comparison-reviewer"
        and receipt["recipient"] == "information-reviewer"
        and receipt["purpose"] == "explain-comparison-limits"
        and receipt["permission_for_projection"] and receipt["accepted"]
        and receipt["comparison_digest"] == digest(comparison)):
        return None
    return {"revision":2,"supersedes":"headline-r1",
            "source_statements":[{"report":c["report"],"revision":c["revision"],"term":c["original_term"],
             "numerator":c["numerator"],"denominator":c["denominator"],"unit":c["unit"],
             "period":c["period"],"geography":c["geography"],"evidence_ref":c["receipt_ref"]} for c in comparison["claims"]],
            "comparison_status":comparison["status"],"note":"The two reports count different populations, units, areas and periods. No trend, identity or pooled estimate is supported.",
            "equivalence":None,"merged_metric":None,"trend":None,"quotations":[]}


def verify_channels(note, review, channels, history):
    return (note is not None and review["scope"]==SCOPE and review["revision"]==2
            and review["owner"]=="fictional-editor" and review["accepted"] and review["permission_for_projection"]
            and review["draft_digest"]==digest(note)
            and all(channels[k]==note for k in ("page","listing","preview","follow_up"))
            and channels["follow_up_issue"]!=history["issue"] and channels["original_issue_digest"]==digest(history)
            and channels["page_checked_at"]<=channels["follow_up_checked_at"]
            and history["status"]=="historical" and channels["native_publish"] is False)


class E027Replay(unittest.TestCase):
    def setUp(self):
        self.x=copy.deepcopy(X)
        self.method=copy.deepcopy(F["scientific"]["packet_after"])
    def result(self):
        return compare(self.x["report_a"],self.x["receipt_a"],self.x["report_b"],self.x["receipt_b"],self.method,self.x["method_receipt"])

    def test_method_reproduction(self):
        self.assertIsNone(replicate(F["scientific"]["packet_before"]))
        self.assertEqual(replicate(self.method),F["scientific"]["expected_counts"])
        self.assertNotIn("expected_counts",self.method)
        self.assertNotEqual(self.method["credits"][0],self.method["credits"][1])

    def test_initial_hold_and_recovery(self):
        old=self.x["report_b_before"]
        r=dict(self.x["receipt_b"],revision=1,report_digest=digest(old))
        hold=compare(self.x["report_a"],self.x["receipt_a"],old,r,self.method,self.x["method_receipt"])
        self.assertEqual(hold["status"],"context_review_required")
        self.assertIsNone(hold["equivalence"])
        self.assertEqual(self.result(),self.x["expected_comparison"])

    def test_two_different_populations(self):
        c=self.result()
        self.assertEqual(c["status"],"not_comparable_as_reported")
        self.assertEqual([(x["numerator"],x["denominator"],x["unit"]) for x in c["claims"]],[(72,120,"monitoring visits"),(20,40,"distinct sites")])
        self.assertEqual(set(c["differences"]),set(DIMENSIONS))
        self.assertIsNone(c["equivalence"]);self.assertIsNone(c["merged_metric"]);self.assertIsNone(c["trend"])
        self.assertNotIn("fictional-private",json.dumps(c))

    def test_identical_labels_not_identity(self):
        a=self.x["report_a"];b=self.x["report_b"]
        b["original_term"]=a["original_term"]
        self.x["receipt_b"]["report_digest"]=digest(b)
        self.assertEqual(self.result()["status"],"not_comparable_as_reported")
        for k in DIMENSIONS:b[k]=a[k]
        self.x["receipt_b"]["report_digest"]=digest(b)
        r=self.result()
        self.assertEqual(r["status"],"comparability_review_required")
        self.assertIsNone(r["equivalence"]);self.assertIsNone(r["trend"])

    def test_receipt_permission_and_context_negatives(self):
        a=self.x["report_a"];ar=self.x["receipt_a"];b=self.x["report_b"];br=self.x["receipt_b"]
        for delta in [{"scope":"south/comparison-027"},{"revision":1},{"owner":"unknown"},{"recipient":"public-reader"},
                      {"purpose":"rewrite-canon"},{"permission_for_projection":False},{"accepted":False},{"report_digest":"0"*64},
                      {"expires_on":"2026-12-22"}]:
            with self.subTest(delta=delta):
                r=compare(a,ar,b,dict(br,**delta),self.method,self.x["method_receipt"])
                self.assertEqual(r["status"],"context_review_required")
        b["denominator"]=80
        self.assertEqual(self.result()["status"],"context_review_required")

    def test_missing_metadata_and_invalid_counts(self):
        for delta in [{"population":None},{"method":""},{"period":None},{"denominator":0},{"numerator":41},{"status":"historical"}]:
            b=dict(self.x["report_b"],**delta);r=dict(self.x["receipt_b"],report_digest=digest(b))
            self.assertEqual(compare(self.x["report_a"],self.x["receipt_a"],b,r,self.method,self.x["method_receipt"])["status"],"context_review_required")

    def test_independent_method_acceptance(self):
        a=self.x["report_a"];ar=self.x["receipt_a"];b=self.x["report_b"];br=self.x["receipt_b"]
        for delta in [{"scope":"south/comparison-027"},{"accepted":False},{"permission_for_projection":False},{"packet_digest":"0"*64},{"recipient":"unknown"}]:
            self.assertEqual(compare(a,ar,b,br,self.method,dict(self.x["method_receipt"],**delta))["status"],"method_review_required")

    def test_history_and_editorial_projection(self):
        h=copy.deepcopy(self.x["history"])
        note=reviewed_note(self.result(),self.x["comparison_receipt"])
        self.assertEqual(note,self.x["expected_note"])
        self.assertEqual(self.x["history"],h)
        self.assertEqual(note["quotations"],[])
        self.assertNotIn("fictional-private",json.dumps(note))
        self.assertIsNone(note["trend"])
        self.assertTrue(verify_channels(note,self.x["editorial_review"],self.x["channels_after"],h))

    def test_stale_notice_blocks_without_mutation(self):
        h=self.x["history"];review=self.x["editorial_review"];before=copy.deepcopy(self.x["channels_before"])
        n=reviewed_note(self.result(),self.x["comparison_receipt"])
        self.assertFalse(verify_channels(n,review,before,h))
        self.assertEqual(before["follow_up"],self.x["channels_after"]["follow_up"])
        self.assertTrue(verify_channels(n,review,self.x["channels_after"],h))
        self.assertEqual(before["preview"],h)

    def test_review_permission_and_correction_negatives(self):
        c=self.result();r=self.x["comparison_receipt"]
        for delta in [{"scope":"south/comparison-027"},{"revision":1},{"accepted":False},{"permission_for_projection":False},{"comparison_digest":"0"*64},{"purpose":"rewrite-canon"},{"recipient":"unknown"}]:
            self.assertIsNone(reviewed_note(c,dict(r,**delta)))
        n=reviewed_note(c,r);channels=self.x["channels_after"];h=self.x["history"]
        for delta in [{"draft_digest":"0"*64},{"permission_for_projection":False},{"scope":"south/comparison-027"}]:
            self.assertFalse(verify_channels(n,dict(self.x["editorial_review"],**delta),channels,h))
        self.assertFalse(verify_channels(n,self.x["editorial_review"],dict(channels,follow_up_checked_at="08:01"),h))

    def test_private_feedback(self):
        w=F["private_feedback"]
        match=[r for r in w["labels"] if r["indicator"]==w["requested_indicator"] and r["report_revision"]==w["requested_revision"]]
        self.assertEqual(match,[w["expected_public_label"]])
        self.assertEqual(w["contact_disclosures"],1)
        self.assertFalse(w["quote_permission"])
        self.assertNotIn("fictional-private",json.dumps(match))

    def test_glossary_scope(self):
        g=F["glossary"]
        self.assertNotEqual(g["old"]["revision"],g["reviewed"]["revision"])
        self.assertEqual(g["reviewed"]["terms"],[self.x["report_a"]["original_term"],self.x["report_b"]["original_term"]])
        self.assertFalse(g["reviewed"]["equivalence_claimed"])
        self.assertEqual(g["reviewed"]["source_revisions"],["A/r1","B/r2"])
        self.assertFalse(g["reviewed"]["translation_authority"])

    def test_scoped_dags(self):
        for model in PACK["models"]:
            for s in model["scenarios"]:
                steps={x["id"]:x for x in s["steps"]};hold=s["interruption"]["before"]
                def reach(block):
                    done=set()
                    while True:
                        new={k for k,t in steps.items() if k!=block and set(t["needs"])<=done}
                        if new<=done:return done
                        done|=new
                with self.subTest(s=s["id"]):
                    before=reach(hold);self.assertNotIn(hold,before)
                    self.assertTrue(set(steps[hold]["needs"])<=before)
                    self.assertTrue(len(before)>1);self.assertEqual(reach(None),set(steps))
                    self.assertTrue(all(t["scope"]=="context-local/"+model["id"] for t in steps.values()))

if __name__=="__main__":
    unittest.main(verbosity=2)
