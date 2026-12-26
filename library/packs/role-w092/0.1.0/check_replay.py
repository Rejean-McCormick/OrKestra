"""Offline review of fictional W092 records. Never controls equipment or release."""
from copy import deepcopy
from datetime import date
from pathlib import Path
import hashlib
import json
import unittest

DATA=json.loads(Path(__file__).with_name("replay.json").read_text())
PACK=json.loads(Path(__file__).with_name("pack.json").read_text())
CASES=DATA["scenarios"]
STEPS=[f"step-{n:02}" for n in range(1,8)]


def require(condition,message):
    if not condition:
        raise ValueError(message)


def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def distinct(xs):
    return len(xs)==len(set(xs))


def record(r,case,actor):
    require(r["scope"]==case["scope"] and r["fictional"] is True and r["actor"]==actor
            and r["id"].startswith(case["scope"]+"-") and r["date"]==case["initial"]["date"]
            and type(r["minute"]) is int and 0<=r["minute"]<1440,"scope/actor/date mismatch")
    require(r.get("release_recorded",False) is False and r.get("release_authorized",False) is False
            and r.get("hold_state","active")=="active","release or nonactive hold is outside this exercise")


def evaluate(c,assigned=True,scope_revised=True,document_revised=True,current_assignment=True):
    """Verify local steps and stop dependent steps only; no native effect."""
    scope=c["scope"];i=c["initial"];ev=c["evidence"];cart=i["cart"];loc=i["location"]
    report,hold,obs=(ev[k] for k in STEPS[:3])
    order,example=ev["step-04"]["issued_order"],ev["step-04"]["label_example"]
    packet,ack,handoff=(ev[k] for k in STEPS[4:])
    exc=c["interruption"];request=exc["assignment_request"];roster=exc["duty_roster"]
    assignment=exc["current_assignment"];confirmation=exc["duty_confirmation"]
    done=[];reasons={}

    def check(step,fn):
        try:
            fn();done.append(step)
        except (ValueError,TypeError,KeyError,IndexError) as e: reasons[step]=str(e)

    def mismatch():
        record(report,c,"food-processing-worker")
        require(date.fromisoformat(i["date"]) and 0<=i["first_mismatch_minute"]<=report["minute"]
                and report["first_mismatch_minute"]==i["first_mismatch_minute"]
                and report["cart"]==cart and report["station"]==loc
                and report["order_ref"]==i["expected_issued_order_ref"]
                and report["order_run"]==i["expected_order_run"] and report["alerted_role"]=="shift-lead",
                "reported cart/order/time not exact")
        cartons=i["cartons"];matches=[v for v in cartons if v["carton"]==report["observed_carton"]]
        require(cartons and distinct([v["carton"] for v in cartons])
                and all(v["cart"]==cart and v["location"]==loc for v in cartons)
                and len(matches)==1 and matches[0]["visible_run"]==report["observed_run"]
                and report["observed_run"]!=report["order_run"],"mismatch not attributable to cart label")

    def hold_review():
        record(hold,c,"shift-lead")
        require(hold["cart"]==cart and hold["mismatch_id"]==report["id"] and hold["state"]=="active"
                and hold["release_recorded"] is False and hold["minute"]>=report["minute"]
                and hold["review_scope"]=="cart-and-related-transfer-entries"
                and hold["cart_record"]=={"cart":cart,"hold_ref":hold["id"],"state":"active"},
                "active hold not recorded on cart")
        transfers=i["transfer_entries"]
        require(len(transfers)==len(i["cartons"]) and distinct([x["entry"] for x in transfers])
                and distinct([x["carton"] for x in transfers]) and
                set(x["carton"] for x in transfers)==set(x["carton"] for x in i["cartons"]) and
                all(x["cart"]==cart for x in transfers),"transfer register mismatch")
        expected=[{**x,"hold_ref":hold["id"],"state":"active"} for x in transfers]
        prior=c["scope_revision"]["prior_incomplete_draft"]
        if prior is not None:
            record(prior,c,"shift-lead")
            require(prior["cart"]==cart and prior["mismatch_id"]==report["id"]
                    and prior["status"]=="incomplete-draft" and prior["minute"]<=hold["minute"]
                    and prior["proposed_transfer_records"]==expected[:-1]
                    and prior["release_recorded"] is False and hold["supersedes_draft"]==prior["id"],
                    "incomplete draft not preserved/matched")
            require(scope_revised,"incomplete transfer scope draft; revised hold record required")
        require(hold["transfer_records"]==expected,"related transfer missing, duplicate or not held")
        require(hold["unrelated_record"]==i["private_register"]["unrelated_record"]
                and hold["unrelated_record"]["cart"]!=cart,"unrelated record changed")

    def observation_review():
        record(obs,c,"food-processing-worker")
        require(obs["minute"]>=hold["minute"] and obs["hold_ref"]==hold["id"] and
                obs["cart"]==cart and obs["location"]==loc and obs["carton_count"]==len(i["cartons"])
                and obs["carton_labels"]==i["cartons"],"visible label/count/location changed")

    def issued_review():
        record(order,c,"order-clerk");record(example,c,"order-clerk")
        require(order["minute"]>=hold["minute"] and example["minute"]>=order["minute"]
                and order["id"]==i["expected_issued_order_ref"] and order["issued_ref"]==order["id"]
                and order["cart"]==cart and order["run"]==i["expected_order_run"]
                and order["source_status"]=="issued" and type(order["revision"]) is int,
                "issued order not current/scoped")
        prior=c["document_revision"]["prior_superseded_example"]
        if prior is not None:
            record(prior,c,"order-clerk")
            require(prior["source_status"]=="superseded" and prior["order_ref"]==order["id"]
                    and prior["run"]!=order["run"] and prior["order_revision"]<order["revision"]
                    and prior["revision"]<example["revision"] and prior["minute"]<=example["minute"]
                    and example["supersedes"]==prior["id"],"superseded label history not retained")
            require(document_revised,"superseded mismatching example; issued replacement required")
        require(example["source_status"]=="issued" and example["order_ref"]==order["id"]
                and example["order_revision"]==order["revision"] and example["run"]==order["run"]
                and example["example_text"]=="FICTIONAL LABEL RUN "+order["run"],
                "issued label example run/version mismatch")

    def packet_review():
        record(packet,c,"food-processing-worker")
        require(packet["minute"]>=max(obs["minute"],order["minute"],example["minute"]) and
                packet["hold_ref"]==hold["id"] and packet["cart"]==cart
                and packet["observation_id"]==obs["id"] and packet["order_id"]==order["id"]
                and packet["label_example_id"]==example["id"]
                and packet["observation_sha256"]==digest(obs) and packet["order_sha256"]==digest(order)
                and packet["label_example_sha256"]==digest(example)
                and packet["observed_carton_refs"]==[{"carton":x["carton"],"visible_run":x["visible_run"]} for x in obs["carton_labels"]]
                and packet["issued_order_run"]==order["run"]==packet["issued_example_run"]
                and report["observed_run"]!=packet["issued_order_run"]
                and packet["state"]=="review-requested" and packet["release_recorded"] is False,
                "packet altered source refs/evidence, mismatch or hold boundary")

    def review_acceptance():
        require(exc["before"]=="step-06" and exc["owner"]=="shift-lead" and exc["pattern"]=="M44",
                "wrong interruption boundary")
        require(exc["queue_before"]=={"hold_ref":hold["id"],"packet_id":packet["id"],
                                     "assignee":None,"hold_state":"active","release_recorded":False},
                "unassigned queue history missing")
        require(assigned,"M44: quality queue unassigned; keep hold active")
        record(request,c,"shift-lead");record(roster,c,"site-lead")
        require(request["minute"]>=packet["minute"] and request["hold_ref"]==hold["id"]
                and request["packet_id"]==packet["id"] and request["to_role"]=="site-lead"
                and request["duty_role"]=="duty-contact" and roster["minute"]<=assignment["minute"],
                "assignment request/roster invalid")
        record(assignment,c,"site-lead")
        require(assignment["minute"]>=request["minute"] and assignment["hold_ref"]==hold["id"]
                and assignment["packet_id"]==packet["id"] and assignment["request_id"]==request["id"]
                and assignment["roster_id"]==roster["id"] and assignment["status"]=="assigned",
                "site lead assignment not matched")
        available=roster["available_reviewers"]
        require(distinct([x["id"] for x in available]),"ambiguous roster")
        chosen=[x for x in available if x["id"]==assignment["reviewer_id"]]
        require(len(chosen)==1 and chosen[0]["name"]==assignment["reviewer_name"] and
                chosen[0]["name"].startswith("Fictional Reviewer ") and chosen[0]["role"]=="quality-reviewer"
                and chosen[0]["status"]=="available","named reviewer not currently listed")
        prior=exc["prior_declined_assignment"]
        if prior is not None:
            record(prior,c,"site-lead")
            old=[x for x in available if x["id"]==prior["reviewer_id"]]
            require(prior["status"]=="declined" and prior["hold_ref"]==hold["id"]
                    and prior["packet_id"]==packet["id"] and prior["request_id"]==request["id"]
                    and prior["roster_id"]==roster["id"] and request["minute"]<=prior["minute"]<assignment["minute"]
                    and len(old)==1 and old[0]["status"]=="unavailable" and old[0]["name"]==prior["reviewer_name"]
                    and prior["declined_by"]==prior["reviewer_id"] and prior["decline_ref"]==prior["id"]+"-fictional-decline"
                    and assignment["reviewer_id"]!=prior["reviewer_id"] and assignment["supersedes"]==prior["id"],
                    "declined assignment history not matched")
            require(current_assignment,"prior reviewer declined; current assignment still required")
        record(confirmation,c,"duty-contact")
        require(confirmation["minute"]>=assignment["minute"] and
                confirmation["contact_id"]==roster["designated_contact"]
                and confirmation["assignment_id"]==assignment["id"] and confirmation["hold_ref"]==hold["id"]
                and confirmation["packet_id"]==packet["id"]
                and confirmation["reviewer_id"]==assignment["reviewer_id"]
                and confirmation["reviewer_name"]==assignment["reviewer_name"]
                and confirmation["confirmation"]=="will-receive","duty contact has not confirmed exact receiver")
        record(ack,c,"quality-reviewer")
        require(ack["minute"]>=confirmation["minute"] and ack["hold_ref"]==hold["id"]
                and ack["packet_id"]==packet["id"] and ack["packet_sha256"]==digest(packet)
                and ack["assignment_id"]==assignment["id"] and ack["confirmation_id"]==confirmation["id"]
                and ack["reviewer_id"]==assignment["reviewer_id"] and ack["reviewer_name"]==assignment["reviewer_name"]
                and ack["follow_up_contact"].startswith(scope+"-fictional-") and
                ack["acknowledgment"]=="accepted-for-review" and ack["hold_state"]=="active"
                and ack["release_recorded"] is False and ack["disposition"]=="not-decided",
                "acknowledgment not from confirmed reviewer or hold/release changed")

    def shift_review():
        record(handoff,c,"food-processing-worker")
        require(handoff["minute"]>=ack["minute"] and handoff["cart"]==cart
                and handoff["hold_ref"]==hold["id"] and handoff["packet_id"]==packet["id"]
                and handoff["review_ack_id"]==ack["id"] and handoff["review_owner"]==ack["reviewer_name"]
                and handoff["hold_state"]=="active" and handoff["release_recorded"] is False
                and handoff["recipient"]==scope+"-incoming-lead" and handoff["confirmed_by"]==handoff["recipient"]
                and handoff["confirmed_by_role"]=="incoming-lead"
                and handoff["confirmation_ref"].startswith(scope+"-") and handoff["visible"] is True,
                "incoming shift has not confirmed same active hold and reviewer")

    check(STEPS[0],mismatch)
    if STEPS[0] not in done:return done,reasons
    check(STEPS[1],hold_review)
    if STEPS[1] not in done:return done,reasons
    check(STEPS[2],observation_review);check(STEPS[3],issued_review)
    if not all(x in done for x in STEPS[:4]):return done,reasons
    check(STEPS[4],packet_review)
    if STEPS[4] not in done:return done,reasons
    check(STEPS[5],review_acceptance)
    if STEPS[5] not in done:return done,reasons
    check(STEPS[6],shift_review)
    return done,reasons


def projection(c,scope,recipient,reviewed=False):
    """Restricted incoming shift candidate; no real access or status mutation."""
    require(reviewed is True and scope==c["scope"] and recipient==scope+"-incoming-lead",
            "recipient/scope review required")
    require("step-06" in evaluate(c)[0],"current named quality acceptance required")
    h=c["evidence"]["step-02"];ack=c["evidence"]["step-06"]
    return {"cart_ref":h["cart"],"hold_ref":h["id"],"hold_status":"active",
            "review_owner":ack["reviewer_name"],"review_packet_ref":ack["packet_id"],"review_ack_ref":ack["id"]}


def review_handoff(f,scope,recipient,reviewed=False):
    """Review only separately prepared fictional candidate; no private record lookup."""
    require(scope==f["scope"] and scope!=f["source_scope"] and recipient==f["recipient"],
            "wrong review scope or recipient")
    c=f["candidate"]
    require(set(c)==set(DATA["projection"]["allowed_candidate_fields"]) and
            all(isinstance(v,str) and v for v in c.values()) and c["hold_status"]=="active",
            "unexpected field or nonactive hold")
    if not reviewed:return {"completed":["review-ack"],"blocked":["review-visibility"]}
    require(reviewed is True and c==f["expected_reviewed_projection"],"changed candidate")
    return {"completed":["review-ack","review-visibility"],"blocked":[]}


class ReplayTests(unittest.TestCase):
    def test_source_mapping(self):
        refs=DATA["decision_mapping"]
        self.assertEqual([(r["native_decision"],r["pattern"],r["source_guard"],r["needs"]) for r in refs],[
            ("D01","M40",False,[]),("D02","M39",True,["step-01"]),
            ("D03","M17",False,["step-02"]),("D04","M38",True,["step-02"]),
            ("D05","M09",False,["step-03","step-04"]),("D06","M26",True,["step-05"]),
            ("D07","M25",True,["step-06"])])
        self.assertEqual(DATA["source_exception"]["native_before"],"D06")
        self.assertEqual(DATA["source_exception"]["pattern"],"M44")
        for sc in PACK["models"][0]["scenarios"]:
            self.assertEqual([(v["id"],v["pattern_ref"],v["needs"]) for v in sc["steps"]],
                             [(r["local_step"],"pattern:"+r["pattern"],r["needs"]) for r in refs])

    def test_replay_and_measure(self):
        for c in CASES:
            ex=c["expected"];done,why=evaluate(c,assigned=False)
            self.assertEqual(done,ex["before_recovery_completed"])
            self.assertEqual([s for s in STEPS if s not in done],ex["before_recovery_blocked"])
            self.assertIn("M44",why["step-06"])
            self.assertEqual(evaluate(c),(ex["after_recovery_completed"],{}))
            h=c["evidence"]["step-02"];a=c["evidence"]["step-06"];s=c["evidence"]["step-07"]
            self.assertEqual(len(h["transfer_records"]),ex["held_carton_count"])
            self.assertEqual(a["minute"]-c["initial"]["first_mismatch_minute"],ex["elapsed_minutes"])
            self.assertEqual(h["state"],ex["hold_state"]);self.assertFalse(h["release_recorded"])
            self.assertFalse(a["release_recorded"]);self.assertFalse(s["release_recorded"])
            self.assertFalse(ex["native_effect"])
            print(c["scenario"],"D01-D05 retained before M44; named reviewer",a["reviewer_name"],
                  "acknowledgment after",ex["elapsed_minutes"],"fictional minutes; active hold, no release")

    def test_original_mismatch(self):
        c=CASES[0];e=c["evidence"]
        self.assertEqual(e["step-01"]["observed_run"],"P8");self.assertEqual(e["step-01"]["order_run"],"P9")
        self.assertIn("P8",[x["visible_run"] for x in e["step-05"]["observed_carton_refs"]])
        self.assertEqual(e["step-05"]["issued_order_run"],"P9")

    def test_independent_branches(self):
        c=deepcopy(CASES[0]);c["evidence"]["step-03"]["carton_count"]=99
        self.assertEqual(evaluate(c)[0],["step-01","step-02","step-04"])
        c=deepcopy(CASES[0]);c["evidence"]["step-04"]["label_example"]["run"]="wrong"
        self.assertEqual(evaluate(c)[0],["step-01","step-02","step-03"])

    def test_transfer_scope_correction(self):
        c=CASES[1];done,why=evaluate(c,scope_revised=False)
        self.assertEqual([s for s in STEPS if s not in done],c["expected"]["scope_revision_blocked"])
        self.assertIn("incomplete transfer scope",why["step-02"])
        bad=deepcopy(c);bad["evidence"]["step-02"]["transfer_records"].pop()
        self.assertEqual(evaluate(bad)[0],STEPS[:1])
        bad=deepcopy(c);bad["evidence"]["step-02"]["unrelated_record"]["status"]="changed"
        self.assertEqual(evaluate(bad)[0],STEPS[:1])
        bad=deepcopy(c);bad["evidence"]["step-02"]["transfer_records"][0]["state"]="released"
        self.assertEqual(evaluate(bad)[0],STEPS[:1])

    def test_document_correction(self):
        c=CASES[2];done,why=evaluate(c,document_revised=False)
        self.assertEqual(done,c["expected"]["document_revision_completed"])
        self.assertIn("superseded",why["step-04"])
        bad=deepcopy(c);bad["evidence"]["step-04"]["label_example"]["supersedes"]="wrong"
        self.assertEqual(evaluate(bad)[0],STEPS[:3])
        bad=deepcopy(c);bad["evidence"]["step-04"]["label_example"]["order_revision"]=1
        self.assertEqual(evaluate(bad)[0],STEPS[:3])

    def test_report_hold_and_packet_mutations(self):
        for step,key,val,expected in [
            ("step-01","observed_run","P9",[]),("step-01","cart","wrong",[]),
            ("step-02","release_recorded",True,STEPS[:1]),("step-02","scope","wrong",STEPS[:1]),
            ("step-05","observation_sha256","0"*64,STEPS[:4]),
            ("step-05","issued_order_run","P8",STEPS[:4]),
            ("step-05","observed_carton_refs",[],STEPS[:4]),
            ("step-05","release_recorded",True,STEPS[:4])]:
            c=deepcopy(CASES[0]);c["evidence"][step][key]=val
            self.assertEqual(evaluate(c)[0],expected)

    def test_named_reviewer_and_reassignment(self):
        c=CASES[2];done,why=evaluate(c,current_assignment=False)
        self.assertEqual(done,STEPS[:5]);self.assertIn("declined",why["step-06"])
        for target,key,val in [
            ("assignment_request","to_role","worker"),("current_assignment","reviewer_id","wrong"),
            ("current_assignment","status","unassigned"),("current_assignment","hold_state","released"),
            ("duty_confirmation","reviewer_name","wrong"),("duty_confirmation","contact_id","wrong"),
            ("duty_confirmation","confirmation","declined"),("duty_confirmation","minute",1)]:
            c=deepcopy(CASES[0]);c["interruption"][target][key]=val
            self.assertEqual(evaluate(c)[0],STEPS[:5])
        bad=deepcopy(CASES[2]);bad["interruption"]["current_assignment"]["supersedes"]="wrong"
        self.assertEqual(evaluate(bad)[0],STEPS[:5])

    def test_acknowledgment_never_release(self):
        for k,v in [("reviewer_id","wrong"),("reviewer_name","wrong"),("packet_sha256","0"*64),
                    ("confirmation_id","wrong"),("acknowledgment","released"),("release_recorded",True),
                    ("disposition","released"),("hold_state","inactive"),("minute",0)]:
            c=deepcopy(CASES[0]);c["evidence"]["step-06"][k]=v
            self.assertEqual(evaluate(c)[0],STEPS[:5])

    def test_incoming_confirmation(self):
        for k,v in [("cart","wrong"),("hold_ref","wrong"),("review_owner","wrong"),("visible",False),
                    ("release_recorded",True),("recipient","other"),("confirmed_by","other"),("confirmed_by_role","worker"),("minute",0)]:
            c=deepcopy(CASES[0]);c["evidence"]["step-07"][k]=v
            self.assertEqual(evaluate(c)[0],STEPS[:6])

    def test_projection(self):
        self.assertFalse(DATA["projection"]["public_release_authorized"])
        self.assertFalse(DATA["projection"]["release_authorized"])
        for c in CASES:
            s=c["scope"];x=projection(c,s,s+"-incoming-lead",True)
            self.assertEqual(set(x),set(DATA["projection"]["allowed_candidate_fields"]))
            self.assertEqual(x["hold_status"],"active")
            self.assertNotIn("PRIVATE",json.dumps(x))
            for scope,recipient,review in [("other",s+"-incoming-lead",True),(s,"other",True),(s,s+"-incoming-lead",False)]:
                with self.assertRaises(ValueError):projection(c,scope,recipient,review)
            bad=deepcopy(c);bad["evidence"]["step-06"]["release_recorded"]=True
            with self.assertRaises(ValueError):projection(bad,s,s+"-incoming-lead",True)
        f=DATA["handoff_review"];c=CASES[0]
        self.assertEqual(projection(c,c["scope"],f["recipient"],True),f["candidate"])
        self.assertEqual(review_handoff(f,f["scope"],f["recipient"]),f["expected_before_review"])
        self.assertEqual(review_handoff(f,f["scope"],f["recipient"],True),f["expected_after_review"])
        for scope,recipient in [(c["scope"],f["recipient"]),(f["scope"],"other")]:
            with self.assertRaises(ValueError):review_handoff(f,scope,recipient,True)
        for key,value in [("follow_up_contact","PRIVATE"),("hold_status","released"),("review_owner","wrong")]:
            bad=deepcopy(f);bad["candidate"][key]=value
            with self.assertRaises(ValueError):review_handoff(bad,f["scope"],f["recipient"],True)
        self.assertFalse(f["native_effect"]);self.assertFalse(f["public_release_authorized"])
        self.assertFalse(f["release_authorized"])


if __name__=="__main__":
    unittest.main(verbosity=2)
