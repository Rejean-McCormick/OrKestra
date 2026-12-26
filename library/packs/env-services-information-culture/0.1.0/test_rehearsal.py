"""E039 offline fixture checks; no native owner operations or publication."""
import copy
import hashlib
import json
import unittest
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = json.loads((HERE / "rehearsal.json").read_text())
PACK = json.loads((HERE / "pack.json").read_text())
X = F["count_correction"]
SCOPE = X["scope"]


def digest(value):
    """Local fixture digest, not JCS, a signature or an owner receipt."""
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


def accept_custody(bundle, receipt, scope):
    return (bundle["scope"] == scope and bundle["revision"] == 2
            and receipt["scope"] == scope and receipt["revision"] == bundle["revision"]
            and receipt["owner"] == "fictional-source-custodian"
            and receipt["recipient"] == "research-reviewer"
            and receipt["purpose"] == "reconcile-admissions"
            and receipt["fixture_permission"] is True and receipt["accepted"] is True
            and receipt["bundle_digest"] == digest(bundle))


def count_review(bundle, log, receipt, scope):
    if not accept_custody(bundle, receipt, scope):
        return None
    if log != bundle["test_log"] or log["scope"] != scope or log["revision"] != 2 or not log["owner_confirmed"]:
        return None
    rows = bundle["raw_export"]["rows"]
    if bundle["raw_export"]["scope"] != scope or bundle["raw_export"]["unit"] != "gate scans":
        return None
    if len(rows) != 18 or len({r["row"] for r in rows}) != len(rows):
        return None
    exclusions = log["test_rows"]
    if len(exclusions) != len(set(exclusions)) or not set(exclusions) <= {r["row"] for r in rows}:
        return None
    # Status must be documented by both producer export and separately accepted log.
    if set(exclusions) != {r["row"] for r in rows if r["kind"] == "test"}:
        return None
    if any(r["kind"] not in {"test","admission"} or not r["ticket"] for r in rows):
        return None
    valid = [r for r in rows if r["row"] not in exclusions]
    review_counts = Counter(r["ticket"] for r in rows if r["kind"] == "admission")
    if len(valid) != sum(review_counts.values()) or len({r["ticket"] for r in valid}) != len(review_counts):
        return None
    return {"event": "festival-039", "revision": 2, "unit": "admissions",
            "admissions": len(valid), "distinct_tickets": len(review_counts),
            "excluded_test_scans": len(exclusions), "headcount": None,
            "evidence_ref": receipt["id"], "source_bundle_digest": digest(bundle)}


def editorial_candidate(aggregate, research_receipt, historical, witness, scope):
    if not aggregate or not (research_receipt["scope"] == scope == historical["scope"]
        and research_receipt["revision"] == aggregate["revision"] == 2
        and research_receipt["owner"] == "fictional-independent-reviewer"
        and research_receipt["recipient"] == "editorial-reviewer"
        and research_receipt["purpose"] == "review-count-correction"
        and research_receipt["accepted"] and research_receipt["fixture_permission"]
        and research_receipt["aggregate_digest"] == digest(aggregate)
        and research_receipt["bundle_digest"] == aggregate["source_bundle_digest"]
        and historical["revision"] == 1 and historical["status"] == "authorized_history"
        and historical["history_permission"] and historical["history_audience"] == "authorized-reviewer"
        and historical["claim"]["unit"] == "admissions"
        and historical["claim"]["reported_count"] == aggregate["admissions"] + aggregate["excluded_test_scans"]
        and historical["claim_digest"] == digest(historical["claim"])
        and witness["quote_permission"] is False):
        return None
    return {"event": aggregate["event"], "revision": 2, "supersedes": historical["id"],
            "unit": aggregate["unit"], "admissions": aggregate["admissions"],
            "distinct_tickets": aggregate["distinct_tickets"],
            "excluded_test_scans": aggregate["excluded_test_scans"], "headcount": None,
            "evidence_ref": research_receipt["id"],
            "correction_note": "The earlier report included two test scans. The reviewed count is 16 admissions on 12 distinct tickets; unique people are unknown.",
            "quotations": []}


def verified_channels(candidate, approval, page, mail, history):
    if not candidate or not (approval["scope"] == SCOPE and approval["revision"] == 2
        and approval["owner"] == "fictional-copy-editor"
        and approval["fictional_acceptance"] and approval["fixture_permission"]
        and approval["draft_digest"] == digest(candidate)
        and page["scope"] == SCOPE and mail["scope"] == SCOPE
        and page["owner"] == "fictional-web-owner" and mail["owner"] == "fictional-mail-owner"
        and page["revision"] == mail["revision"] == 2
        and page["fixture_acceptance"] and mail["fixture_acceptance"]
        and page["draft_digest"] == mail["draft_digest"] == digest(candidate)
        and page["page"] == page["listing"] == candidate
        and mail["correction"] == candidate and mail["separate_issue"] != history["claim"]["issue"]
        and mail["supersedes_issue"] == history["claim"]["issue"]
        and mail["original_issue_digest"] == history["claim_digest"]
        and mail["page_receipt"] == page["id"]
        and page["checked_at"] <= mail["checked_at"] <= X["last_verified_at"]
        and not mail["actual_send"] and not page["actual_publish"]):
        return False
    return True


def edge_count(positions):
    used=set(); shared=[]
    for a,b in positions:
        if (a,b) in used:
            raise ValueError("duplicate placement")
        shared.append(sum((a+da,b+db) in used for da,db in [(1,0),(-1,0),(0,1),(0,-1)]))
        used.add((a,b))
    return 4*len(used)-2*sum(shared), shared


def clinic_slots(tables, offers):
    pairs=[]
    for i in range(4):
        desks=sorted(t for t,v in tables.items() if i in v)
        people=sorted(set("V1" if r=="V1-duplicate" else r for r,v in offers.items() if i in v))
        pairs.extend((i,d,r) for d,r in zip(desks,people))
    return pairs


class E039Replay(unittest.TestCase):
    def setUp(self):
        self.x=copy.deepcopy(X)

    def counted(self):
        return count_review(self.x["source_bundle"], self.x["source_bundle"]["test_log"], self.x["custody_receipt"], SCOPE)

    def candidate(self):
        return editorial_candidate(self.counted(), self.x["research_receipt"], self.x["history"], self.x["witness"], SCOPE)

    def test_count_exact(self):
        self.assertEqual(self.counted(), self.x["expected_aggregate"])
        self.assertEqual(self.counted()["admissions"]+self.counted()["excluded_test_scans"],18)
        self.assertEqual(self.counted()["distinct_tickets"],12)
        self.assertIsNone(self.counted()["headcount"])

    def test_old_alias_holds_then_recovery(self):
        b=self.x["source_bundle"]; old=self.x["old_test_log"]
        self.assertIsNone(count_review(b,old,self.x["custody_receipt"],SCOPE))
        altered=copy.deepcopy(b);altered["test_log"]=dict(old,revision=2)
        rec=dict(self.x["custody_receipt"],bundle_digest=digest(altered))
        self.assertIsNone(count_review(altered,altered["test_log"],rec,SCOPE))
        self.assertIsNotNone(self.counted())

    def test_custody_negatives(self):
        b=self.x["source_bundle"]; r=self.x["custody_receipt"]
        for delta in [{"scope":"south/claim-039"},{"revision":1},{"accepted":False},{"fixture_permission":False},{"owner":"unknown"},{"recipient":"public-reader"},{"purpose":"publish-raw"},{"bundle_digest":"0"*64}]:
            with self.subTest(delta=delta):
                self.assertIsNone(count_review(b,b["test_log"],dict(r,**delta),SCOPE))
        b["raw_export"]["rows"][0]["ticket"]="tampered"
        self.assertIsNone(self.counted())

    def test_source_integrity_and_coverage(self):
        b=self.x["source_bundle"]
        for update in [{"test_rows":["s17","s99"]},{"test_rows":["s17"]},{"test_rows":["s17","s17"]},{"owner_confirmed":False}]:
            altered=copy.deepcopy(b); altered["test_log"].update(update)
            rec=dict(self.x["custody_receipt"],bundle_digest=digest(altered))
            self.assertIsNone(count_review(altered,altered["test_log"],rec,SCOPE))
        altered=copy.deepcopy(b);altered["raw_export"]["rows"][1]["row"]="s01"
        self.assertIsNone(count_review(altered,altered["test_log"],dict(self.x["custody_receipt"],bundle_digest=digest(altered)),SCOPE))

    def test_editorial_projection_and_history(self):
        original=copy.deepcopy(self.x["history"])
        c=self.candidate()
        self.assertEqual(c,self.x["expected_public"])
        self.assertEqual(c["quotations"],[])
        self.assertEqual(self.x["history"],original)
        self.assertEqual(original["claim"]["reported_count"],18)
        self.assertEqual(original["status"],"authorized_history")
        self.assertEqual(original["claim_digest"],digest(original["claim"]))
        self.assertTrue(set(c).isdisjoint({"raw_export","rows","ticket","contact","witness_note","test_rows","history_permission"}))
        self.assertNotIn("fictional-private",json.dumps(c))

    def test_editorial_denials(self):
        agg=self.counted();h=self.x["history"];w=self.x["witness"];r=self.x["research_receipt"]
        for update in [{"scope":"south/claim-039"},{"revision":1},{"accepted":False},{"fixture_permission":False},{"aggregate_digest":"0"*64},{"bundle_digest":"0"*64},{"recipient":"public-reader"},{"purpose":"publish-raw"}]:
            self.assertIsNone(editorial_candidate(agg,dict(r,**update),h,w,SCOPE))
        for update in [{"history_permission":False},{"history_audience":"public"},{"status":"current"},{"claim_digest":"0"*64},{"scope":"south/claim-039"}]:
            self.assertIsNone(editorial_candidate(agg,r,dict(h,**update),w,SCOPE))
        self.assertIsNone(editorial_candidate(agg,r,h,dict(w,quote_permission=True),SCOPE))
        self.assertIsNone(editorial_candidate(dict(agg,admissions=18),r,h,w,SCOPE))

    def test_republication_sequence(self):
        c=self.candidate();a=self.x["editorial_approval"];page=self.x["page"];mail=self.x["mail"]
        self.assertTrue(verified_channels(c,a,page,mail,self.x["history"]))
        self.assertEqual((datetime.strptime(self.x["last_verified_at"],"%H:%M")-datetime.strptime(self.x["confirmed_at"],"%H:%M")).seconds//60,14)
        self.assertFalse(F["native_effect"])

    def test_republication_denials(self):
        c=self.candidate();a=self.x["editorial_approval"];page=self.x["page"];mail=self.x["mail"];h=self.x["history"]
        for update in [{"scope":"south/claim-039"},{"draft_digest":"0"*64},{"fictional_acceptance":False},{"fixture_permission":False}]:
            self.assertFalse(verified_channels(c,dict(a,**update),page,mail,h))
        for update in [{"scope":"south/claim-039"},{"revision":1},{"page_receipt":"wrong"},{"separate_issue":"issue-01"},{"original_issue_digest":"0"*64},{"checked_at":"09:01"},{"actual_send":True},{"fixture_acceptance":False}]:
            self.assertFalse(verified_channels(c,a,page,dict(mail,**update),h))
        self.assertFalse(verified_channels(c,a,dict(page,listing=dict(c,revision=1)),mail,h))

    def test_private_witness(self):
        w=F["witness_correction"]; matches=[s for s in w["stop_register"] if s["stop"]==w["selected_stop"] and s["direction"]==w["selected_direction"]]
        self.assertEqual(len(matches),1)
        self.assertEqual(matches[0],w["expected_public"])
        self.assertEqual(w["contact_disclosures"],1)
        self.assertFalse(w["quote_permission"])

    def test_geometry(self):
        g=F["geometry"]; self.assertFalse(g["packet_before"]["axes_confirmed"])
        p=g["packet_after"]; self.assertTrue(p["axes_confirmed"])
        self.assertNotIn("expected_counts",p)
        self.assertEqual(edge_count(p["stair"]), (10,[0,1,1,1]))
        self.assertEqual(edge_count(p["square"]), (8,[0,1,1,2]))
        self.assertNotEqual(p["credits"][0],p["credits"][1])

    def test_library_views(self):
        d=F["document_views"]
        self.assertIn("draft-comment-r1",d["reader_before"])
        self.assertEqual(d["reader_after"],["aggregate-r2"])
        self.assertIn("claim-r1",d["reviewer_after"])
        self.assertIn("draft-comment-r1",d["reviewer_after"])
        self.assertNotIn("raw-export-r1",d["reader_after"])

    def test_clinic(self):
        d=F["clinic"]
        self.assertEqual(len(clinic_slots(d["desks"],d["offers_before"])),4)
        s=clinic_slots(d["desks"],d["offers_after"])
        self.assertEqual(len(s),6)
        self.assertEqual(len(set((i,t) for i,t,r in s)),len(s))
        self.assertEqual(len(set((i,r) for i,t,r in s)),len(s))

    def test_cultural_rights_and_notice(self):
        c=F["culture"];r=c["room"];p=c["performer"]
        self.assertTrue(r["capacity"]>=c["need"]["visitors"] and r["accessible_places"]>=c["need"]["accessible_places"])
        self.assertEqual((r["venue"],r["revision"],r["time"]),(p["venue"],p["revision"],p["time"]))
        self.assertNotEqual(c["notices_before"]["poster"],c["notices_before"]["page"])
        self.assertEqual(set(c["notices_after"].values()),{"Room B/east/r2"})
        e=c["excerpt"]
        self.assertEqual(e["cut"]["end"]-e["cut"]["start"],12)
        self.assertEqual(e["cut"]["revision"],e["consent"]["revision"])
        self.assertEqual(e["consent"]["scope"],"foyer-only")
        self.assertFalse(e["cut"]["autoplay"])
        self.assertFalse(e["consent"]["web_permission"])

    def test_scope_dags(self):
        for model in PACK["models"]:
            for s in model["scenarios"]:
                steps={x["id"]:x for x in s["steps"]}; hold=s["interruption"]["before"]
                def reach(block):
                    done=set()
                    while True:
                        new={k for k,t in steps.items() if k!=block and set(t["needs"])<=done}
                        if new<=done:return done
                        done|=new
                with self.subTest(s=s["id"]):
                    before=reach(hold)
                    self.assertNotIn(hold,before)
                    self.assertTrue(set(steps[hold]["needs"])<=before)
                    self.assertTrue(len(before)>1)
                    self.assertEqual(reach(None),set(steps))
                    self.assertTrue(all(t["scope"]=="context-local/"+model["id"] for t in steps.values()))

if __name__=="__main__":
    unittest.main(verbosity=2)
