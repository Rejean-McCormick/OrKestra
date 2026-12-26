"""Offline W050 evidence assertions. No application runtime or native calls."""
from copy import deepcopy
from datetime import date, timedelta
from pathlib import Path
import json
import unittest

DATA = json.loads(Path(__file__).with_name("replay.json").read_text())
PACK = json.loads(Path(__file__).with_name("pack.json").read_text())
CASES = DATA["scenarios"]
STEPS = [f"step-{i:02}" for i in range(1, 7)]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def record(r, scope, actor):
    require(r["scope"] == scope and r["fictional"] is True and
            r["actor"] == actor and r["id"].startswith(scope + "-"), "scope/actor/evidence")


def written(r, issuer):
    require(r["written"] is True and r["written_by"] == issuer and
            r["written_ref"] == r["id"] + "-written", "missing attributable written counterpart response")


def terms(r, c):
    require(r["spec"] == c["spec"] and r["quantity"] == c["quantity"] and
            r["latest_minute"] == c["latest_minute"], "terms mismatch")


def coverage(dates, records, observed=False):
    """Count each uncovered Friday and each extra qualifying delivery/commitment.
    For observations use actual on-time receiving events, not future commitments.
    """
    counts = {day: 0 for day in dates}
    for r in records:
        if r["date"] in counts and (not observed or
                (r["status"] == "received" and r["arrival_minute"] <= r["latest_minute"])):
            counts[r["date"]] += 1
    return sum(abs(n - 1) for n in counts.values())


def evaluate(case, recovery=True):
    """Return verified local steps and reason at first blocked checkpoint.
    D02 and D03 are independently reviewed; only their join depends on both.
    """
    done, reasons = [], {}
    s = case["scope"]
    dates = case["required_fridays"]
    ev = case["evidence"]
    i = case["interruption"]
    c, old, offer, trial = (ev[k] for k in STEPS[:4])
    old_id, new_id = s + "-old", s + "-new"

    def check(step, fn):
        try:
            fn()
            done.append(step)
        except (ValueError, KeyError, TypeError) as exc:
            reasons[step] = str(exc)

    def criteria():
        record(c, s, "small-business-owner")
        require(len(dates) >= 4 and all(date.fromisoformat(d).weekday() == 4 for d in dates)
                and all(date.fromisoformat(b)-date.fromisoformat(a) == timedelta(days=7)
                        for a,b in zip(dates, dates[1:])), "nonconsecutive Fridays")
        require(set(c["spec"]) == {"sheet_size","finish","stock_code"} and
                all(isinstance(v,str) and v for v in c["spec"].values()) and
                type(c["quantity"]) is int and c["quantity"] > 0 and
                0 <= c["latest_minute"] < c["sample_minute"] < c["run_minute"] < 1440
                and c["artwork_ref"].startswith(s + "-"), "invalid criteria")

    def old_notice():
        record(old,s,"office-coordinator"); terms(old,c); written(old,old_id)
        require(old["supplier"] == old_id and old["date"] == dates[0] and
                old["written"] is True and old["status"] == "confirmed" and
                old == case["initial"]["old_notice"], "old notice absent")
        receipt_check(case["initial"]["old_delivery"],old)

    def new_offer():
        record(offer,s,"new-supplier"); terms(offer,c); written(offer,new_id)
        require(offer["supplier"] == new_id and offer["date"] == dates[-2] and
                offer["written"] is True and offer["status"] == "current" and
                type(offer["revision"]) is int and offer["revision"] > 0, "current offer absent")
        prior = i["prior_offer"]
        if prior is not None:
            record(prior,s,"new-supplier"); terms(prior,c); written(prior,new_id)
            require(prior["status"] == "superseded" and prior["supplier"] == new_id and
                    prior["revision"] < offer["revision"] and prior["date"] < offer["date"] and
                    prior["id"] != offer["id"], "offer revision not established")

    def receipt_check(r,o):
        record(r,s,"press-operator");terms(r,c)
        require(r["order_id"] == o["id"] and r["supplier"] == o["supplier"] and
                r["date"] == o["date"] and r["status"] == "received" and
                0 <= r["arrival_minute"] <= c["latest_minute"] and bool(r["lot"]),
                "receiving event does not match order")

    check(STEPS[0],criteria)
    if STEPS[0] not in done:
        return done, reasons
    check(STEPS[1],old_notice)
    check(STEPS[2],new_offer)
    if not all(k in done for k in STEPS[:3]):
        return done,reasons

    def trial_review():
        require(recovery, "M44: uncovered Fridays; written extra confirmation required")
        require(i["before"] == "step-04" and i["owner"] == "small-business-owner" and
                i["pattern"] == "M44" and i["uncovered_fridays"] == dates[1:-2],
                "interruption scope/date mismatch")
        extras=i["extra_confirmations"]
        requests=i["extra_requests"]
        require(len(requests)==len(extras) and len({q["id"] for q in requests})==len(requests),
                "missing or duplicate extra request")
        for q,x in zip(requests, extras):
            record(q,s,"small-business-owner"); terms(q,c)
            require(q["recipient"]==old_id and q["date"]==x["date"] and x["request_id"]==q["id"],
                    "confirmation does not answer scoped request")
        for x in extras:
            record(x,s,"office-coordinator");terms(x,c);written(x,old_id)
            require(x["supplier"] == old_id and x["written"] is True and
                    x["status"] == "confirmed", "unconfirmed extra")
        declined=i["declined_extra"]
        if declined is not None:
            record(declined,s,"office-coordinator");written(declined,old_id)
            require(declined["status"] == "declined" and declined["quantity"] < c["quantity"]
                    and declined["supplier"] == old_id and declined["date"] in dates[1:-2]
                    and declined["id"] not in {x["id"] for x in extras}, "partial offer not isolated")
        require([x["date"] for x in extras] == dates[1:-2] and
                len({x["id"] for x in [old,*extras]}) == len(extras)+1, "gap/duplicate written coverage")
        final=i["revised_final_notice"]
        record(final,s,"office-coordinator")
        require(final["supplier"] == old_id and final["written"] is True and
                final["date"] == dates[-3] and final["confirmation_id"] == extras[-1]["id"],
                "final date not backed by last extra")
        record(trial,s,"small-business-owner");terms(trial,c)
        require(trial["status"] == "trial" and trial["supplier"] == new_id and
                trial["offer_id"] == offer["id"] and trial["offer_revision"] == offer["revision"]
                and trial["date"] == offer["date"] == dates[-2] and
                trial["final_old_notice"] == final["id"] and trial["sample_minute"] == c["sample_minute"]
                and date.fromisoformat(trial["date"])-date.fromisoformat(final["date"]) == timedelta(days=7),
                "trial not aligned with current offer and revised final date")
        require(coverage(dates[:-1],[old,*extras,trial]) == 0,"gap or overlap in trial plan")

    check(STEPS[3],trial_review)
    if STEPS[3] not in done: return done,reasons

    def sample_review():
        r, sample = ev["step-05"]["receipt"],ev["step-05"]["sample"]
        orders = [old,*i["extra_confirmations"],trial]
        observed = case["receiving_receipts"]
        require(len(observed)==len(orders) and len({x["id"] for x in observed}) == len(observed)
                and len({x["lot"] for x in observed})==len(observed), "missing or duplicate receipt")
        for actual,order in zip(observed,orders): receipt_check(actual,order)
        require(observed[0] == case["initial"]["old_delivery"] and observed[-1] == r
                and coverage(dates[:-1],observed,True)==0, "delivery history/coverage mismatch")
        record(sample,s,"press-operator")
        require(sample["receipt_id"] == r["id"] and sample["lot"] == r["lot"]
                and sample["artwork_ref"] == c["artwork_ref"] and sample["result"] == "accepted"
                and sample["date"] == trial["date"] and r["arrival_minute"] <= sample["minute"] ==
                c["sample_minute"] < c["run_minute"], "sample acceptance missing or stale")

    check(STEPS[4],sample_review)
    if STEPS[4] not in done: return done,reasons

    def series_review():
        series=ev["step-06"]; record(series,s,"small-business-owner"); written(series,new_id)
        sample=ev["step-05"]["sample"]
        nxt=case["next_friday"]
        require(len(nxt["after"]) == 1, "not exactly one next-Friday order")
        o=nxt["after"][0]; record(o,s,"small-business-owner");terms(o,c)
        require(o["supplier"] == new_id and o["date"] == dates[-1] and o["status"] == "active"
                and series["supplier"] == new_id and series["sample_id"] == sample["id"]
                and series["next_order_id"] == o["id"] and series["written"] is True
                and series["receipt_ref"].startswith(s + "-"), "series receipt/order mismatch")
        before=nxt["before"]; cancel=nxt["cancellation"]
        if before:
            require(len(before)==1 and cancel is not None, "old standing order not cleared")
            stale=before[0];record(stale,s,"office-coordinator");terms(stale,c)
            record(cancel,s,"office-coordinator");written(cancel,old_id)
            require(stale["supplier"]==old_id and stale["date"]==dates[-1] and stale["status"]=="active"
                    and cancel["order_id"]==stale["id"] and cancel["supplier"]==old_id
                    and cancel["status"]=="cancelled" and cancel["written"] is True,
                    "cancellation not matched")
        else: require(cancel is None, "orphan cancellation")
        require(coverage(dates,[old,*i["extra_confirmations"],trial,o])==0,"weekly plan overlap or miss")

    check(STEPS[5],series_review)
    return done,reasons


def supplier_projection(case, scope, recipient, reviewed=False):
    """Closed local candidate; no publication, actual grants or transmission."""
    require(reviewed is True and scope == case["scope"] and
            recipient in {scope+"-old",scope+"-new"}, "recipient/scope not reviewed")
    require(evaluate(case)[0]==STEPS, "private evidence incomplete")
    c=case["evidence"]["step-01"]
    orders=[case["evidence"]["step-02"],*case["interruption"]["extra_confirmations"],
            case["evidence"]["step-04"],*case["next_friday"]["after"]]
    own=[o["date"] for o in orders if o["supplier"]==recipient]
    return {"paper_specification":{key:c["spec"][key] for key in ("sheet_size","finish","stock_code")},
            "delivery_terms":{"weekly_quantity":c["quantity"],"latest_minute":c["latest_minute"],
                              "recipient_dates":own}}


def review_handoff(fixture, review_scope, recipient, reviewed=False):
    """Separate review fixture: inspect only the prepared candidate, no source access."""
    require(review_scope == fixture["scope"] and recipient == fixture["recipient"]
            and review_scope != fixture["source_scope"], "review scope/recipient mismatch")
    candidate=fixture["candidate"]
    require(set(candidate)=={"paper_specification","delivery_terms"} and
            set(candidate["paper_specification"])=={"sheet_size","finish","stock_code"} and
            set(candidate["delivery_terms"])=={"weekly_quantity","latest_minute","recipient_dates"} and
            all(isinstance(v,str) for v in candidate["paper_specification"].values()),
            "unexpected fields in candidate")
    if not reviewed:
        return {"completed":["review-intake"],"blocked":["review-offer"]}
    require(reviewed is True and candidate==fixture["expected_reviewed_projection"],
            "candidate differs from fixture review")
    return {"completed":["review-intake","review-offer"],"blocked":[]}


class ReplayTests(unittest.TestCase):
    def test_source_graph(self):
        refs=DATA["decision_mapping"]
        self.assertEqual([(r["native_decision"],r["pattern"],r["source_guard"],r["needs"])
                          for r in refs],[
            ("D01","M08",False,[]),("D02","M38",False,["step-01"]),
            ("D03","M13",True,["step-01"]),("D04","M12",False,["step-02","step-03"]),
            ("D05","M32",True,["step-04"]),("D06","M29",True,["step-05"])])
        self.assertEqual(DATA["source_exception"]["pattern"],"M44")
        self.assertEqual(DATA["source_exception"]["native_before"],"D04")
        for sc in PACK["models"][0]["scenarios"]:
            self.assertEqual([(r["id"],r["pattern_ref"],r["needs"]) for r in sc["steps"]],
                             [(r["local_step"],"pattern:"+r["pattern"],r["needs"]) for r in refs])

    def test_full_replays(self):
        for case in CASES:
            with self.subTest(case=case["scenario"]):
                exp=case["expected"]
                before,reason=evaluate(case,False)
                self.assertEqual(before,exp["before_recovery_completed"])
                self.assertEqual([s for s in STEPS if s not in before],exp["before_recovery_blocked"])
                self.assertIn("M44",reason["step-04"])
                self.assertEqual(evaluate(case),(exp["after_recovery_completed"],{}))
                self.assertEqual(coverage(case["required_fridays"][:-1],case["receiving_receipts"],True),
                                 exp["observed_missed_or_overlapping_deliveries"])
                self.assertEqual(case["next_friday"]["after"][0]["supplier"],exp["active_next_supplier"])
                self.assertEqual(len(case["next_friday"]["after"]),exp["active_next_order_count"])
                orders=[case["evidence"]["step-02"],*case["interruption"]["extra_confirmations"],
                        case["evidence"]["step-04"],*case["next_friday"]["after"]]
                self.assertEqual(coverage(case["required_fridays"],orders),
                                 exp["planned_missed_or_overlapping_deliveries"])
                self.assertFalse(exp["native_effect"])
                print(case["scenario"],"completed",before,"before M44; all six after; observed misses/overlaps=0")

    def test_independent_notices(self):
        for key, surviving in [("step-02","step-03"),("step-03","step-02")]:
            c=deepcopy(CASES[0]);c["evidence"][key]["written"]=False
            self.assertEqual(evaluate(c)[0],["step-01",surviving])

    def test_missing_partial_wrong_scope_extra(self):
        for change in ("missing","short","unwritten","scope","duplicate","wrong-issuer","wrong-request"):
            c=deepcopy(CASES[1]); extras=c["interruption"]["extra_confirmations"]
            if change=="missing": extras.clear()
            elif change=="short": extras[0]["quantity"]-=1
            elif change=="unwritten": extras[0]["written"]=False
            elif change=="scope": extras[0]["scope"]="willow-print"
            elif change=="wrong-issuer": extras[0]["written_by"]=c["scope"]+"-new"
            elif change=="wrong-request": extras[0]["request_id"]="wrong"
            else: extras.append(deepcopy(extras[0]))
            self.assertEqual(evaluate(c)[0],STEPS[:3])

    def test_revision_and_trial(self):
        for k,v in [("offer_revision",1),("date","2031-05-16"),("final_old_notice","wrong"),("sample_minute",0)]:
            c=deepcopy(CASES[2]);c["evidence"]["step-04"][k]=v
            self.assertEqual(evaluate(c)[0],STEPS[:3])
        c=deepcopy(CASES[2]);c["evidence"]["step-03"]=c["interruption"]["prior_offer"]
        self.assertEqual(evaluate(c)[0],STEPS[:2])

    def test_receiving_and_sample(self):
        for k,v in [("quantity",1),("lot","wrong"),("arrival_minute",999),("scope","other")]:
            c=deepcopy(CASES[0]);c["receiving_receipts"][-1][k]=v
            self.assertEqual(evaluate(c)[0],STEPS[:4])
        for k,v in [("result","rejected"),("artwork_ref","stale"),("receipt_id","other"),("minute",0)]:
            c=deepcopy(CASES[0]);c["evidence"]["step-05"]["sample"][k]=v
            self.assertEqual(evaluate(c)[0],STEPS[:4])
        c=deepcopy(CASES[0]);c["receiving_receipts"].append(c["receiving_receipts"][-1])
        self.assertEqual(evaluate(c)[0],STEPS[:4])

    def test_next_order_and_cancellation(self):
        c=deepcopy(CASES[2]);c["next_friday"]["after"]+=c["next_friday"]["before"]
        self.assertEqual(evaluate(c)[0],STEPS[:5])
        for field,val in [("order_id","wrong"),("status","active"),("written",False)]:
            c=deepcopy(CASES[2]);c["next_friday"]["cancellation"][field]=val
            self.assertEqual(evaluate(c)[0],STEPS[:5])
        c=deepcopy(CASES[0]);c["evidence"]["step-06"]["sample_id"]="stale"
        self.assertEqual(evaluate(c)[0],STEPS[:5])

    def test_metric_not_future_receipt(self):
        c=CASES[0];dates=c["required_fridays"][:-1];r=c["receiving_receipts"]
        self.assertEqual(coverage(dates,r[:-1],True),1)
        self.assertEqual(coverage(dates,r+[r[-1]],True),1)
        self.assertEqual(coverage(c["required_fridays"],r,True),1) # future is not observed
        late=deepcopy(r);late[-1]["arrival_minute"]=999
        self.assertEqual(coverage(dates,late,True),1)

    def test_separate_handoff_review(self):
        f=DATA["handoff_review"]; c=CASES[0]
        # Demonstrate explicit fixture preparation, not native or shared-record access.
        self.assertEqual(supplier_projection(c,c["scope"],f["recipient"],True),f["candidate"])
        self.assertEqual(review_handoff(f,f["scope"],f["recipient"]),f["expected_before_review"])
        self.assertEqual(review_handoff(f,f["scope"],f["recipient"],True),f["expected_after_review"])
        for scope,recipient in [(c["scope"],f["recipient"]),(f["scope"],c["scope"]+"-old")]:
            with self.assertRaises(ValueError): review_handoff(f,scope,recipient,True)
        for key in ("customer_artwork","other_supplier_correspondence"):
            bad=deepcopy(f);bad["candidate"]["delivery_terms"][key]="PRIVATE"
            with self.assertRaises(ValueError): review_handoff(bad,f["scope"],f["recipient"],True)
        bad=deepcopy(f);bad["candidate"]["delivery_terms"]["recipient_dates"]=[c["required_fridays"][0]]
        with self.assertRaises(ValueError): review_handoff(bad,f["scope"],f["recipient"],True)
        self.assertFalse(f["native_effect"]); self.assertFalse(f["public_release_authorized"])

    def test_projection(self):
        self.assertFalse(DATA["projection"]["public_release_authorized"])
        for c in CASES:
            scope=c["scope"]
            old=supplier_projection(c,scope,scope+"-old",True)
            new=supplier_projection(c,scope,scope+"-new",True)
            self.assertEqual(set(old),{"paper_specification","delivery_terms"})
            self.assertEqual(set(new["delivery_terms"]),{"weekly_quantity","latest_minute","recipient_dates"})
            self.assertTrue(set(old["delivery_terms"]["recipient_dates"]).isdisjoint(new["delivery_terms"]["recipient_dates"]))
            self.assertEqual(old["delivery_terms"]["recipient_dates"],c["required_fridays"][:-2])
            self.assertEqual(new["delivery_terms"]["recipient_dates"],c["required_fridays"][-2:])
            self.assertNotIn("PRIVATE",json.dumps([old,new]))
            for given,recipient,review in [("other",scope+"-old",True),(scope,"other-new",True),(scope,scope+"-new",False)]:
                with self.assertRaises(ValueError): supplier_projection(c,given,recipient,review)
            self.assertFalse(c["privacy"]["public_release_authorized"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
