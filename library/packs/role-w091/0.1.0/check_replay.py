"""Evidence checks for fictional W091 rehearsals; not a native executor."""
from copy import deepcopy
from pathlib import Path
from datetime import date
import json
import random
import unittest

DATA=json.loads(Path(__file__).with_name("replay.json").read_text())
PACK=json.loads(Path(__file__).with_name("pack.json").read_text())
CASES=DATA["scenarios"]
STEPS=[f"step-{i:02}" for i in range(1,7)]


def require(test,message):
    if not test:
        raise ValueError(message)


def record(r,scope,actor):
    require(r["scope"]==scope and r["fictional"] is True and r["actor"]==actor
            and r["id"].startswith(scope+"-"),"wrong record scope or actor")


def distinct(items):
    return len(items)==len(set(items))


def projection(case,scope,recipient,reviewed=False):
    """Prepare a closed fictional candidate from the current farm plan.
    No public release, actual communication or grant.
    """
    require(reviewed is True and scope==case["scope"],"scope/review missing")
    # D01 only; buyer needs list and timing to reply (D02).
    done,_,_=evaluate(case,recovered=False)
    require(STEPS[0] in done,"plan not verified")
    own=[a for a in case["evidence"]["step-01"]["load_plan"]["allocations"] if a["buyer"]==recipient]
    require(len(own)==1,"recipient is not exact buyer")
    a=own[0]
    return {"crate_numbers":list(a["crates"]),
            "timing":{k:a["timing"][k] for k in ("date","pickup_minute","receive_start","receive_end")}}


def review_handoff(f,scope,recipient,reviewed=False):
    """Independent prepared fixture; never accesses the private register."""
    require(scope==f["scope"] and scope!=f["source_scope"] and recipient==f["recipient"],
            "wrong review scope/recipient")
    c=f["candidate"]
    require(set(c)=={"crate_numbers","timing"} and
            set(c["timing"])=={"date","pickup_minute","receive_start","receive_end"} and
            all(isinstance(n,str) for n in c["crate_numbers"]) and distinct(c["crate_numbers"]),
            "unexpected field or duplicated crate")
    if not reviewed:return {"completed":["review-list"],"blocked":["review-reply"]}
    require(reviewed is True and c==f["expected_reviewed_projection"],"unreviewed altered candidate")
    return {"completed":["review-list","review-reply"],"blocked":[]}


def evaluate(c,recovered=True,receipt_corrected=True,timing_revised=True):
    """Return locally verified steps, block reasons, individually valid receipts.
    Preserve independent D02/D03 and receipt branches.
    """
    scope=c["scope"];i=c["initial"];h=i["harvest"];nums=i["crate_numbers"];ev=c["evidence"]
    notice,plan=ev["step-01"]["carrier_notice"],ev["step-01"]["load_plan"]
    alloc=plan["allocations"];replies=ev["step-02"];packing=ev["step-03"]
    entries=packing["packing_entries"];labels=packing["initial_labels"]
    exc=c["interruption"];manifests=ev["step-04"];receipts=ev["step-05"]
    done=[];reasons={};valid_receipts=[]

    def check(step,fn):
        try:
            fn();done.append(step)
        except (ValueError,KeyError,TypeError,IndexError) as e:
            reasons[step]=str(e)

    def load_plan():
        record(notice,scope,"carrier-dispatcher");record(plan,scope,"farmer")
        require(date.fromisoformat(notice["date"]).weekday()==4 and notice["status"]=="current"
                and notice["prior_pickup_minute"]==i["original_pickup_minute"]!=notice["pickup_minute"]
                and 0<=notice["prior_pickup_minute"]<1440 and 0<=notice["pickup_minute"]<1440
                and plan["carrier_notice_id"]==notice["id"] and plan["revision"]==notice["revision"]
                and plan["harvest"]==h,"invalid pickup notice/plan")
        require(nums and distinct(nums) and all(isinstance(n,str) for n in nums)
                and len(alloc)==2 and distinct([a["buyer"] for a in alloc])
                and distinct([a["order"] for a in alloc]),"invalid or duplicate allocations")
        all_crates=[]
        for j,a in enumerate(alloc):
            side="ab"[j];t=a["timing"]
            require(a["buyer"]==scope+"-buyer-"+side and a["order"]==scope+"-order-"+side
                    and type(a["timing_revision"]) is int and a["timing_revision"]>0
                    and a["crates"] and distinct(a["crates"]) and set(t)=={"date","pickup_minute","receive_start","receive_end"}
                    and t["date"]==notice["date"] and t["pickup_minute"]==notice["pickup_minute"]
                    and t["pickup_minute"]<=t["receive_start"]<=t["receive_end"]<1440,"wrong buyer, order or timing")
            all_crates+=a["crates"]
        require(distinct(all_crates) and sorted(all_crates)==sorted(nums),"allocation overlap/gap")

    def buyer_replies():
        require(len(replies)==2 and distinct([r["id"] for r in replies]),"two unique replies required")
        for j,(r,a) in enumerate(zip(replies,alloc)):
            record(r,scope,"buyer-"+"ab"[j])
            require(r["buyer"]==a["buyer"] and r["order"]==a["order"] and
                    r["plan_revision"]==plan["revision"] and r["crates"]==a["crates"]
                    and r["timing"]==a["timing"] and r["response"]=="accepted","missing/current buyer acceptance")
        rev=c["buyer_timing_revision"];prior=rev["prior_refused"]
        if prior:
            record(prior,scope,"buyer-b")
            a=alloc[1];r=replies[1]
            require(prior["response"]=="refused" and prior["buyer"]==a["buyer"]
                    and prior["order"]==a["order"] and prior["crates"]==a["crates"]
                    and prior["plan_revision"]==plan["revision"] and prior["timing"]!=a["timing"]
                    and prior["timing"]["pickup_minute"]==a["timing"]["pickup_minute"]
                    and prior["timing"]["date"]==a["timing"]["date"]
                    and prior["timing_revision"]<r["timing_revision"] and prior["id"]!=r["id"]
                    and rev["unaffected_reply"]==replies[0]["id"],"wrong buyer timing refusal history")
            require(timing_revised and r["supersedes"]==prior["id"],"member point timing not accepted")

    def packing_review():
        require(len(entries)==len(labels)==len(nums) and distinct([e["id"] for e in entries])
                and distinct([e["second_tag"] for e in entries]) and distinct([l["id"] for l in labels])
                and distinct([e["crate"] for e in entries]) and distinct([l["crate"] for l in labels])
                and sorted(e["crate"] for e in entries)==sorted(nums)
                and sorted(l["crate"] for l in labels)==sorted(nums),"duplicate or incomplete packing evidence")
        by_num={e["crate"]:e for e in entries}
        orders={n:a["order"] for a in alloc for n in a["crates"]}
        for e in entries:
            record(e,scope,"packing-lead")
            require(e["harvest"]==h and e["order"]==orders[e["crate"]] and bool(e["second_tag"]),
                    "packing entry harvest/order mismatch")
        for l in labels:
            record(l,scope,"packing-lead");e=by_num[l["crate"]]
            require(l["harvest"]==h and l["order"]==l["group"]==e["order"]
                    and l["second_tag"]==e["second_tag"] and l["packing_entry_id"]==e["id"]
                    and l["legible"] is True,"initial label mismatch")

    def recover_label():
        require(exc["before"]=="step-04" and exc["pattern"]=="M41" and exc["owner"]=="packing-lead",
                "wrong interruption boundary")
        hold=exc["hold"];record(hold,scope,"packing-lead")
        require(hold["status"]=="held-apart" and hold["readable_crate"] is None,
                "smudged crate must be held and unreadable")
        matches=[e for e in entries if e["second_tag"]==hold["second_tag"]]
        require(len(matches)==1,"secondary tag not unique")
        e=matches[0]
        old=next(l for l in labels if l["crate"]==e["crate"])
        require(hold["label_id"]==old["id"] and hold["group"]==old["group"]==e["order"],
                "held physical tag/group mismatch")
        require(recovered,"M41: held crate, original packing entry and replacement required")
        v=exc["verification"];record(v,scope,"farmer")
        require(v["hold_id"]==hold["id"] and v["packing_entry_id"]==e["id"] and
                v["second_tag"]==e["second_tag"] and v["harvest"]==h and
                v["crate"]==e["crate"] and v["order"]==e["order"],"farmer verification does not identify one crate")
        r=exc["replacement"];record(r,scope,"farmer")
        require(r["id"] not in {l["id"] for l in labels} and r["supersedes"]==old["id"]
                and r["verification_id"]==v["id"] and r["packing_entry_id"]==e["id"]
                and r["second_tag"]==e["second_tag"] and r["harvest"]==h
                and r["crate"]==e["crate"] and r["order"]==r["group"]==e["order"]
                and r["legible"] is True,"replacement tag not exact/legible")
        rel=exc["release"];record(rel,scope,"packing-lead")
        require(rel["hold_id"]==hold["id"] and rel["replacement_id"]==r["id"]
                and rel["status"]=="rejoined-verified-group","held crate not released with reviewed tag")
        expected=[r if l["id"]==old["id"] else l for l in labels]
        require(exc["recovered_labels"]==expected,"unaffected labels changed or replacement not applied")
        return expected

    def manifest_review():
        current=recover_label()
        require(len(manifests)==2 and distinct([m["id"] for m in manifests]) and
                distinct([m["acceptance_ref"] for m in manifests]),"two accepted manifests required")
        all_crates=[]
        for m,a,r in zip(manifests,alloc,replies):
            record(m,scope,"farmer")
            physical=[l["crate"] for l in current if l["group"]==a["order"]]
            require(m["harvest"]==h and m["plan_id"]==plan["id"] and m["reply_id"]==r["id"]
                    and m["buyer"]==a["buyer"] and m["order"]==a["order"] and
                    m["crates"]==a["crates"]==physical and m["timing"]==a["timing"]
                    and m["accepted_by"]=="driver" and m["acceptance_ref"].startswith(scope+"-"),
                    "manifest/acceptance/physical group mismatch")
            all_crates+=m["crates"]
        require(distinct(all_crates) and sorted(all_crates)==sorted(nums),"manifest overlap/gap")

    def receipt_review():
        require(len(receipts)==2 and distinct([r["id"] for r in receipts]),"distinct receipts required")
        rev=c["receipt_revision"];prior=rev["prior_disputed"]
        per_buyer_errors=[]
        for j,(r,a,m) in enumerate(zip(receipts,alloc,manifests)):
            try:
                side="ab"[j]
                if j==1 and prior is not None:
                    record(prior,scope,"driver")
                    require(prior["status"]=="disputed" and prior["issuer"]==a["buyer"] and
                            prior["issuer_role"]=="buyer-b" and prior["order"]==a["order"]
                            and prior["manifest_id"]==m["id"] and prior["harvest"]==h
                            and prior["crates"]!=m["crates"] and prior["id"]!=r["id"],
                            "prior disputed receipt not attributable/mismatched")
                    require(receipt_corrected,"disputed second receipt; correction required")
                    q=rev["correction_request"];record(q,scope,"farmer")
                    require(q["recipient"]==a["buyer"] and q["disputed_receipt_id"]==prior["id"]
                            and q["status"]=="requested" and r["correction_request_id"]==q["id"]
                            and r["supersedes"]==prior["id"] and r["revision"]>prior["revision"]
                            and rev["unaffected_receipt"]==receipts[0]["id"],
                            "receipt correction does not supersede exact dispute")
                record(r,scope,"driver")
                require(r["issuer"]==a["buyer"] and r["issuer_role"]=="buyer-"+side and
                        r["order"]==a["order"] and r["harvest"]==h and r["manifest_id"]==m["id"]
                        and r["crates"]==m["crates"] and distinct(r["crates"])
                        and r["date"]==a["timing"]["date"]
                        and a["timing"]["receive_start"]<=r["received_minute"]<=a["timing"]["receive_end"]
                        and r["status"]=="accepted","receipt wrong crate, issuer, date, window or status")
                valid_receipts.append(r["id"])
            except (ValueError,KeyError,TypeError) as e:per_buyer_errors.append(str(e))
        require(not per_buyer_errors,"; ".join(per_buyer_errors))
        received=[n for r in receipts for n in r["crates"]]
        require(distinct(received) and sorted(received)==sorted(nums),"receipt coverage incomplete/overlapping")

    def close_review():
        closure=ev["step-06"];record(closure,scope,"farmer")
        expected={n:{"harvest":h,"order":a["order"],"buyer":a["buyer"],"receipt":r["id"]}
                  for a,r in zip(alloc,receipts) for n in a["crates"]}
        require(closure["plan_id"]==plan["id"] and closure["harvest"]==h
                and closure["closed_orders"]==[a["order"] for a in alloc]
                and closure["trace"]==expected and set(expected)==set(nums),"trace not exact or orders not both reconciled")
        q=c["trace_query"];record(q,scope,"farmer")
        require(type(q["seed"]) is int and q["selected_crate"]==random.Random(q["seed"]).choice(sorted(nums))
                and q["match"]==expected[q["selected_crate"]]
                and max(r["received_minute"] for r in receipts)<=q["started_minute"]<=q["identified_minute"]<1440,
                "random trace query does not resolve correct crate/buyer/receipt or chronology")

    check(STEPS[0],load_plan)
    if STEPS[0] not in done:return done,reasons,valid_receipts
    check(STEPS[1],buyer_replies);check(STEPS[2],packing_review)
    if not all(k in done for k in STEPS[:3]):return done,reasons,valid_receipts
    check(STEPS[3],manifest_review)
    if STEPS[3] not in done:return done,reasons,valid_receipts
    check(STEPS[4],receipt_review)
    if STEPS[4] not in done:return done,reasons,valid_receipts
    check(STEPS[5],close_review)
    return done,reasons,valid_receipts


class ReplayTests(unittest.TestCase):
    def test_source_mapping(self):
        refs=DATA["decision_mapping"]
        self.assertEqual([(x["native_decision"],x["pattern"],x["source_guard"],x["needs"]) for x in refs],[
            ("D01","M12",False,[]),("D02","M47",True,["step-01"]),("D03","M21",False,["step-01"]),
            ("D04","M23",True,["step-02","step-03"]),("D05","M53",True,["step-04"]),("D06","M59",True,["step-05"])])
        self.assertEqual(DATA["source_exception"]["native_before"],"D04")
        self.assertEqual(DATA["source_exception"]["pattern"],"M41")
        for c in PACK["models"][0]["scenarios"]:
            self.assertEqual([(s["id"],s["pattern_ref"],s["needs"]) for s in c["steps"]],
                             [(x["local_step"],"pattern:"+x["pattern"],x["needs"]) for x in refs])

    def test_original_exact_allocation(self):
        c=CASES[0];p=c["evidence"]["step-01"]["load_plan"]
        self.assertEqual(p["harvest"],"H7")
        self.assertEqual(p["allocations"][0]["crates"],[f"{i:02}" for i in range(1,13)])
        self.assertEqual(p["allocations"][1]["crates"],[f"{i:02}" for i in range(13,21)])
        self.assertEqual(c["evidence"]["step-01"]["carrier_notice"]["pickup_minute"],720)

    def test_replays_and_measurement(self):
        for c in CASES:
            with self.subTest(c["scenario"]):
                ex=c["expected"];done,why,rs=evaluate(c,False)
                self.assertEqual(done,ex["before_recovery_completed"])
                self.assertEqual([s for s in STEPS if s not in done],ex["before_recovery_blocked"])
                self.assertIn("M41",why["step-04"])
                self.assertEqual(rs,[])
                done,why,rs=evaluate(c)
                self.assertEqual((done,why),(ex["after_recovery_completed"],{}))
                self.assertEqual(len(rs),2)
                cl=c["evidence"]["step-06"];q=c["trace_query"]
                self.assertEqual(len(cl["closed_orders"]),ex["closed_order_count"])
                self.assertEqual(len(cl["trace"]),ex["trace_count"])
                self.assertEqual(q["identified_minute"]-q["started_minute"],ex["lookup_minutes"])
                self.assertFalse(ex["native_effect"])
                print(c["scenario"],"held before D04; traced",len(cl["trace"]),"crates;",
                      "seeded crate",q["selected_crate"],"identified in",ex["lookup_minutes"],"fictional minutes")

    def test_independent_branches(self):
        c=deepcopy(CASES[0]);c["evidence"]["step-02"][1]["response"]="refused"
        self.assertEqual(evaluate(c)[0],["step-01","step-03"])
        c=deepcopy(CASES[0]);c["evidence"]["step-03"]["initial_labels"][0]["legible"]=False
        self.assertEqual(evaluate(c)[0],["step-01","step-02"])

    def test_transfer_timing_refusal(self):
        c=CASES[1];done,why,_=evaluate(c,timing_revised=False)
        self.assertEqual(done,c["expected"]["timing_refusal_completed"])
        self.assertIn("timing not accepted",why["step-02"])
        self.assertEqual(c["buyer_timing_revision"]["unaffected_reply"],c["evidence"]["step-02"][0]["id"])
        bad=deepcopy(c);bad["evidence"]["step-02"][1]["supersedes"]="wrong"
        self.assertEqual(evaluate(bad)[0],["step-01","step-03"])

    def test_allocation_and_acceptance(self):
        c=deepcopy(CASES[0]);a=c["evidence"]["step-01"]["load_plan"]["allocations"]
        a[1]["crates"][0]=a[0]["crates"][0]
        self.assertEqual(evaluate(c)[0],[])
        for k,v in [("scope","other"),("plan_revision",1),("response","refused"),("crates",["99"])]:
            c=deepcopy(CASES[0]);c["evidence"]["step-02"][0][k]=v
            self.assertEqual(evaluate(c)[0],["step-01","step-03"])

    def test_scoped_hold_recovery(self):
        for key,field,value in [
            ("hold","second_tag","unknown"),("hold","status","released"),("hold","readable_crate","07"),
            ("verification","packing_entry_id","unknown"),("verification","crate","08"),
            ("verification","order","other"),("verification","scope","other"),
            ("replacement","legible",False),("replacement","harvest","wrong"),
            ("replacement","supersedes","wrong"),("release","status","held"),
            ("release","replacement_id","wrong")]:
            c=deepcopy(CASES[0]);c["interruption"][key][field]=value
            self.assertEqual(evaluate(c)[0],STEPS[:3])
        c=deepcopy(CASES[0]);c["interruption"]["recovered_labels"][0]["order"]="wrong"
        self.assertEqual(evaluate(c)[0],STEPS[:3])
        c=deepcopy(CASES[0]);entries=c["evidence"]["step-03"]["packing_entries"]
        entries[0]["second_tag"]=entries[1]["second_tag"]
        self.assertEqual(evaluate(c)[0],STEPS[:2])

    def test_manifest_gate(self):
        for field,val in [("crates",["99"]),("accepted_by","other"),("reply_id","wrong"),("harvest","wrong"),("scope","wrong")]:
            c=deepcopy(CASES[0]);c["evidence"]["step-04"][1][field]=val
            self.assertEqual(evaluate(c)[0],STEPS[:3])

    def test_receipt_revision_and_preserved_independent_receipt(self):
        c=CASES[2];done,why,valid=evaluate(c,receipt_corrected=False)
        self.assertEqual(done,STEPS[:4])
        self.assertEqual([s for s in STEPS if s not in done],c["expected"]["receipt_correction_blocked"])
        self.assertEqual(valid,[c["receipt_revision"]["unaffected_receipt"]])
        self.assertIn("disputed",why["step-05"])
        for k,v in [("supersedes","wrong"),("revision",1),("correction_request_id","wrong"),("issuer","other")]:
            c=deepcopy(CASES[2]);c["evidence"]["step-05"][1][k]=v
            done,_,valid=evaluate(c)
            self.assertEqual(done,STEPS[:4])
            self.assertEqual(valid,[c["receipt_revision"]["unaffected_receipt"]])

    def test_receipt_and_trace_gate(self):
        for k,v in [("crates",["99"]),("issuer","other"),("received_minute",0),("date","2031-06-07"),("manifest_id","wrong")]:
            c=deepcopy(CASES[0]);c["evidence"]["step-05"][1][k]=v
            self.assertEqual(evaluate(c)[0],STEPS[:4])
        c=deepcopy(CASES[0]);c["evidence"]["step-06"]["trace"]["01"]["receipt"]="wrong"
        self.assertEqual(evaluate(c)[0],STEPS[:5])
        c=deepcopy(CASES[0]);c["trace_query"]["match"]["buyer"]="wrong"
        self.assertEqual(evaluate(c)[0],STEPS[:5])
        c=deepcopy(CASES[0]);c["trace_query"]["selected_crate"]="99"
        self.assertEqual(evaluate(c)[0],STEPS[:5])

    def test_closed_buyer_projection(self):
        self.assertFalse(DATA["projection"]["public_release_authorized"])
        for c in CASES:
            scope=c["scope"];a,b=c["evidence"]["step-01"]["load_plan"]["allocations"]
            one=projection(c,scope,a["buyer"],True);two=projection(c,scope,b["buyer"],True)
            self.assertEqual(set(one),{"crate_numbers","timing"})
            self.assertEqual(set(one["timing"]),{"date","pickup_minute","receive_start","receive_end"})
            self.assertTrue(set(one["crate_numbers"]).isdisjoint(two["crate_numbers"]))
            self.assertEqual(one["crate_numbers"],a["crates"])
            self.assertEqual(two["crate_numbers"],b["crates"])
            self.assertNotIn("PRIVATE",json.dumps([one,two]))
            for s,r,v in [("other",a["buyer"],True),(scope,"other-buyer",True),(scope,a["buyer"],False)]:
                with self.assertRaises(ValueError):projection(c,s,r,v)
        f=DATA["handoff_review"];c=CASES[0]
        self.assertEqual(projection(c,c["scope"],f["recipient"],True),f["candidate"])
        self.assertEqual(review_handoff(f,f["scope"],f["recipient"]),f["expected_before_review"])
        self.assertEqual(review_handoff(f,f["scope"],f["recipient"],True),f["expected_after_review"])
        for scope,recipient in [(c["scope"],f["recipient"]),(f["scope"],c["scope"]+"-buyer-b")]:
            with self.assertRaises(ValueError):review_handoff(f,scope,recipient,True)
        bad=deepcopy(f);bad["candidate"]["timing"]["contact"]="PRIVATE"
        with self.assertRaises(ValueError):review_handoff(bad,f["scope"],f["recipient"],True)
        bad=deepcopy(f);bad["candidate"]["crate_numbers"]+=c["evidence"]["step-01"]["load_plan"]["allocations"][1]["crates"]
        with self.assertRaises(ValueError):review_handoff(bad,f["scope"],f["recipient"],True)
        self.assertFalse(f["native_effect"]);self.assertFalse(f["public_release_authorized"])


if __name__=="__main__":
    unittest.main(verbosity=2)
