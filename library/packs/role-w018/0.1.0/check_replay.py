"""Offline checks for fixed fictional W018 documents. No facility, booking or delivery runtime."""
import copy
import hashlib
import json
import unittest
from datetime import date
from pathlib import Path

ROOT=Path(__file__).resolve().parent
FIXTURE=json.loads((ROOT/"replay.json").read_text())
PACK=json.loads((ROOT/"pack.json").read_text())
SOURCE=json.loads((ROOT/"source-verification.json").read_text())
CLASSES={"class-a","class-b"}


def require(ok,message):
    if not ok:
        raise ValueError(message)


def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def scope(record,case):
    require(record["context"]==case["context"] and record["classification"]=="fictional_simulation","wrong context or non-fictional record")


def interval(slot):
    require(isinstance(slot,list) and len(slot)==2 and all(type(x) is int for x in slot)
            and 0<=slot[0]<slot[1]<=10,"invalid fictional slot")
    return tuple(slot)


def overlap(a,b):
    return a["room"]==b["room"] and a["day"]==b["day"] and max(interval(a["slot"])[0],interval(b["slot"])[0])<min(interval(a["slot"])[1],interval(b["slot"])[1])


def by_class(records,case):
    require(len(records)==2 and {r["class_id"] for r in records}==CLASSES,"two distinct class records required")
    for r in records:scope(r,case)
    return {r["class_id"]:r for r in records}


def recover(case):
    initial=case["initial_state"]
    require(initial["completed"]==[],"wrong initial state")
    day=initial["day"];date.fromisoformat(day);interval(initial["slot"])
    requests=by_class(initial["requests"],case)
    for cid,r in requests.items():
        require(r["request_id"]=="request-"+cid and r["day"]==day and r["slot"]==initial["slot"]
                and type(r["size"]) is int and r["size"]>0 and r["requirement"]=="step-free-observation-required",
                "wrong class request or shared slot")
    routes=case["route_checks"]
    by_room={r["room"]:r for r in routes}
    require(len(routes)==len(by_room) and len(routes)>=3,"duplicate/missing route records")
    for r in routes:
        scope(r,case)
        require(type(r["capacity"]) is int and r["capacity"]>0 and r["route_ref"]=="fictional-route-"+r["room"]
                and r["origin"]=="fictional-entry-reference" and r["reviewer"]=="facilities-coordinator"
                and r["confirmation"]=="fictional_access_review" and r["observation_revision"]==1,
                "wrong fictional route observation")
        date.fromisoformat(r["checked_on"]);date.fromisoformat(r["valid_day"])
    before=by_class(case["holds_before"],case);after=by_class(case["holds_after"],case)
    other=case["other_holds"]
    require(len({x["hold_id"] for x in other})==len(other),"duplicate independent hold")
    for rec in other:
        scope(rec,case);interval(rec["slot"]);date.fromisoformat(rec["day"])
        require(rec["owner"]=="timetable-clerk" and rec["confirmation"]=="fictional_hold_record","wrong other hold confirmation")
    def validate_hold(hold,req):
        cid=req["class_id"]
        require(hold["hold_id"]=="hold-"+cid and hold["day"]==day and hold["slot"]==req["slot"]
                and hold["owner"]=="timetable-clerk" and hold["confirmation"]=="fictional_hold_record",
                "wrong hold or slot")
        route=by_room.get(hold["room"])
        require(route is not None and hold["capacity"]==route["capacity"] and hold["capacity"]>=req["size"],
                "missing room evidence or insufficient capacity")
        return route
    for cid in sorted(CLASSES):
        validate_hold(before[cid],requests[cid]);route=validate_hold(after[cid],requests[cid])
        require(route["checked_on"]==route["valid_day"]==day and route["status"]=="fixture-observed"
                and route["step_free"] is True,"unavailable, stale, withdrawn or unsuitable access observation")
    require(before["class-a"]["revision"]==1 and after["class-a"]["revision"]==2
            and before["class-a"]["room"]!=after["class-a"]["room"],"affected hold not renewed")
    require(before["class-b"]==after["class-b"] and before["class-b"]["revision"]==1,"independent hold changed")
    require(before["class-a"]["room"]!=before["class-b"]["room"] and after["class-a"]["room"]!=after["class-b"]["room"],"classes share one room")
    require(any(overlap(before["class-a"],x) for x in other),"actual booking conflict absent")
    require(not any(overlap(before["class-b"],x) for x in other),"unaffected hold conflicts")
    require(not any(overlap(x,y) for x in after.values() for y in other) and not overlap(after["class-a"],after["class-b"]),
            "renewed hold still conflicts")
    proof=case["recovery"];scope(proof,case)
    require(proof["affected_class"]=="class-a" and proof["confirmation"]=="fictional_principal_conflict_review","missing scoped review")
    for key,record in [("old_hold_digest",before["class-a"]),("replacement_hold_digest",after["class-a"]),
                       ("retained_class_b_hold_digest",before["class-b"]),("retained_route_list_digest",routes),
                       ("retained_other_holds_digest",other)]:
        require(proof[key]==digest(record),"recovery/independent evidence digest mismatch")
    refused=case["refused_candidate"];scope(refused,case)
    rejected=by_room.get(refused["room"])
    require(rejected is not None and refused["route_digest"]==digest(rejected) and refused["decision"]=="fixture_refused","refusal evidence absent")
    if refused["reason"]=="insufficient-capacity":
        require(rejected["capacity"]<requests["class-a"]["size"],"refused room has adequate capacity")
    elif refused["reason"]=="withdrawn-route":
        require(rejected["status"]=="withdrawn","refusal not tied to withdrawn observation")
    else:raise ValueError("unknown refusal reason")
    require(refused["room"]!=after["class-a"]["room"],"refused room assigned")
    return requests,after,by_room


def check_assignments(case,requests,holds,routes):
    assigned=by_class(case["assignments"],case)
    for cid,a in assigned.items():
        hold=holds[cid];route=routes[hold["room"]];req=requests[cid]
        require(a["assignment_id"]=="assignment-"+cid and a["revision"]==hold["revision"]
                and a["day"]==req["day"] and a["slot"]==req["slot"] and a["room"]==hold["room"]
                and a["route_ref"]==route["route_ref"] and a["request_digest"]==digest(req)
                and a["hold_digest"]==digest(hold) and a["route_digest"]==digest(route)
                and a["confirmation"]=="fictional_principal_match_review","assignment not matched to current evidence")
    return assigned


def check_acks(case,assignments):
    acks=by_class(case["acknowledgements"],case)
    for cid,ack in acks.items():
        a=assignments[cid]
        require(ack["ack_id"]=="ack-"+cid and ack["teacher"]=="fictional-teacher-"+cid
                and ack["assignment_digest"]==digest(a) and ack["room"]==a["room"]
                and ack["route_ref"]==a["route_ref"] and ack["confirmation"]=="fictional_teacher_acknowledgement",
                "teacher acknowledgement mismatched or unconfirmed")
    return acks


def projection(candidate,assignment):
    expected={k:assignment[k] for k in ("class_id","room","route_ref")}
    require(candidate==expected,"private fields, wrong class, stale room or route in notice")
    return copy.deepcopy(candidate)


def check_notices(case,assignments,acks):
    notes=by_class(case["notices"],case);receipts=by_class(case["fixture_receipts"],case)
    for cid,n in notes.items():
        a=assignments[cid];ack=acks[cid];rc=receipts[cid]
        require(n["notice_id"]=="notice-"+cid and n["revision"]==a["revision"]
                and n["audience"]=="fictional-list-"+cid and n["assignment_digest"]==digest(a)
                and n["ack_digest"]==digest(ack) and n["confirmation"]=="fictional_notice_candidate",
                "wrong notice recipient/revision or missing confirmation")
        projection(n["payload"],a)
        require(rc["receipt_id"]=="fixture-receipt-"+cid and rc["audience"]==n["audience"]
                and rc["notice_digest"]==digest(n) and rc["status"]=="fictional_delivery_evidence"
                and rc["native_effect"] is False,"missing or wrong fictional delivery evidence")
    stale=case["refused_stale_notice"]
    if stale is not None:
        scope(stale,case)
        require(stale["class_id"]=="class-a" and stale["revision"]<notes["class-a"]["revision"],"not a stale notice")
        try:projection(stale["payload"],assignments["class-a"])
        except ValueError:pass
        else:raise ValueError("stale notice must be rejected")
    return notes


def count_events(case,assigned):
    """Count unique authored event records; not predictions or observed real arrivals."""
    events=case["events"];seen=set();wrong=0;directions=0
    for e in events:
        scope(e,case);cid=e["class_id"]
        require(cid in assigned and e["day"]==case["initial_state"]["day"] and
                isinstance(e["event_id"],str) and bool(e["event_id"]) and e["event_id"] not in seen,
                "wrong or duplicate event")
        seen.add(e["event_id"])
        if e["event_type"]=="arrival":
            require(set(e)=={"context","classification","event_id","class_id","day","event_type","room"},"unsupported arrival fields")
            require(isinstance(e["room"],str) and bool(e["room"]),"missing observed room")
            wrong+=e["room"]!=assigned[cid]["room"]
        elif e["event_type"]=="new-directions-request":
            require(set(e)=={"context","classification","event_id","class_id","day","event_type"},"unsupported request fields")
            directions+=1
        else:raise ValueError("unknown event type")
    require(any(e["event_type"]=="arrival" and e["class_id"]=="class-a" for e in events)
            and any(e["event_type"]=="arrival" and e["class_id"]=="class-b" for e in events),
            "missing authored arrival evidence")
    return wrong,directions


def fixture_view(case,context,viewer,target):
    """Explicit fictional intended-audience checks, not actual authentication or access grants."""
    require(context==case["context"] and viewer=="fictional-list-"+target and target in CLASSES,"wrong audience or context")
    req,holds,routes=recover(case);assignments=check_assignments(case,req,holds,routes)
    acks=check_acks(case,assignments);notes=check_notices(case,assignments,acks)
    return projection(notes[target]["payload"],assignments[target])


def training_view(case,scope_key,learner,target):
    t=case["training_rehearsal"]
    require(t["classification"]=="fictional_simulation" and t["scope"]==case["context"]+"-training"==scope_key
            and learner==target,"wrong trainee scope")
    matches=[a for a in t["attempts"] if a["learner"]==learner]
    require(len(matches)==1 and matches[0]["classification"]=="fictional_simulation","unknown trainee")
    return {"reflection":matches[0]["reflection"],"feedback":matches[0]["feedback"]}


def replay(case):
    req,holds,routes=recover(case);assigned=check_assignments(case,req,holds,routes)
    acks=check_acks(case,assigned);notes=check_notices(case,assigned,acks)
    wrong,directions=count_events(case,assigned)
    return {"pre_interruption":{"completed":["step-01","step-02","step-03"],"available":["step-04"]},
            "before_hold":{"completed":["step-01","step-03"],"blocked":["step-02","step-04","step-05","step-06"]},
            "after_recovery":{"completed":["step-01","step-02","step-03"],"available":["step-04"],"blocked":["step-05","step-06"]},
            "final":{"completed":["step-01","step-02","step-03","step-04","step-05","step-06"],
                     "wrong_room_arrivals":wrong,"new_direction_requests":directions,"total_observations":wrong+directions,
                     "follow_up_required":bool(wrong+directions)},
            "access_projection":[projection(notes[c]["payload"],assigned[c]) for c in sorted(CLASSES)]}


class RehearsalTests(unittest.TestCase):
    def setUp(self):
        self.cases=copy.deepcopy(FIXTURE["cases"])
        self.original,self.transfer,self.correction=self.cases
    def rejects(self,fn,*args):
        with self.assertRaises(ValueError):fn(*args)

    def test_01_source_mapping(self):
        src=SOURCE["decision_mapping"]
        self.assertEqual([m["source_id"] for m in src],["D01","D02","D03","D04","D05","D06"])
        self.assertEqual([m["pattern"] for m in src],["M03","M10","M17","M30","M26","M47"])
        self.assertEqual([m["guard"] for m in src],[False,False,True,True,True,True])
        roles={r["id"]:r for r in PACK["models"][0]["roles"]}
        self.assertEqual(roles["family-recipient"]["workflow_refs"],["workflow:W018","workflow:W002"])
        for c,sc in zip(self.cases,PACK["models"][0]["scenarios"]):
            self.assertEqual(c["id"],sc["id"])
            for step,local,m in zip(sc["steps"],c["checkpoints"],src):
                self.assertEqual(local["local_step"],step["id"])
                self.assertEqual(local["role"],step["role"])
                self.assertEqual(roles[step["role"]]["title"],m["actor"])
                self.assertEqual(local["pattern"],"pattern:"+m["pattern"])
                self.assertEqual(local["needs"],["step-"+x[1:] for x in m["needs"]])
                self.assertEqual(local["needs"],step["needs"])
                self.assertEqual(local["guard"],m["guard"])
                self.assertEqual(local["scope"],step["scope"])
            self.assertEqual(c["interruption"]["before"],sc["interruption"]["before"])
            self.assertEqual(c["interruption"]["pattern"],"pattern:M34")
    def test_02_source_measure(self):
        self.assertEqual(FIXTURE["source_measure"],"Count wrong-room arrivals and requests for new directions on the morning of the move.")
    def test_03_all_expected(self):
        for c in self.cases:
            with self.subTest(case=c["id"]):self.assertEqual(replay(c),c["expected"])
    def test_04_original_choir_overlap(self):
        self.assertEqual(self.original["holds_before"][0]["room"],"12")
        self.assertTrue(overlap(self.original["holds_before"][0],self.original["other_holds"][0]))
    def test_05_replacement_no_overlap(self):
        self.assertFalse(overlap(self.original["holds_after"][0],self.original["other_holds"][0]))
        self.assertEqual(self.original["holds_after"][0]["room"],"14")
    def test_06_adjacent_booking_not_conflict(self):
        self.assertFalse(overlap(self.original["holds_after"][0],self.original["other_holds"][1]))
    def test_07_independent_work_retained(self):
        for c in self.cases:
            self.assertEqual(c["holds_before"][1],c["holds_after"][1])
            self.assertEqual(digest(c["route_checks"]),c["recovery"]["retained_route_list_digest"])
            self.assertEqual(replay(c)["before_hold"]["completed"],["step-01","step-03"])
    def test_08_transfer_capacity_refusal(self):
        self.assertEqual(self.transfer["refused_candidate"]["reason"],"insufficient-capacity")
        recover(self.transfer)
    def test_09_correction_withdrawn_route_refusal(self):
        self.assertEqual(self.correction["refused_candidate"]["reason"],"withdrawn-route")
        recover(self.correction)
    def test_10_invalid_slot(self):
        for s in ([3,3],[4,2],[False,3],[0,11]):self.rejects(interval,s)
    def test_11_duplicate_request(self):
        self.original["initial_state"]["requests"][1]=self.original["initial_state"]["requests"][0]
        self.rejects(recover,self.original)
    def test_12_request_wrong_slot(self):
        self.original["initial_state"]["requests"][0]["slot"]=[1,2]
        self.rejects(recover,self.original)
    def test_13_request_wrong_context(self):
        self.original["initial_state"]["requests"][0]["context"]="school-other"
        self.rejects(recover,self.original)
    def test_14_insufficient_capacity(self):
        self.original["initial_state"]["requests"][0]["size"]=99
        self.rejects(recover,self.original)
    def test_15_unavailable_route(self):
        self.original["route_checks"]=[r for r in self.original["route_checks"] if r["room"]!="14"]
        self.rejects(recover,self.original)
    def test_16_stale_route(self):
        self.original["route_checks"][2]["valid_day"]="2030-05-02"
        self.original["recovery"]["retained_route_list_digest"]=digest(self.original["route_checks"])
        self.rejects(recover,self.original)
    def test_17_withdrawn_route(self):
        self.original["route_checks"][2]["status"]="withdrawn"
        self.original["recovery"]["retained_route_list_digest"]=digest(self.original["route_checks"])
        self.rejects(recover,self.original)
    def test_18_step_free_not_observed(self):
        self.original["route_checks"][2]["step_free"]=False
        self.original["recovery"]["retained_route_list_digest"]=digest(self.original["route_checks"])
        self.rejects(recover,self.original)
    def test_19_route_review_guard_missing(self):
        self.original["route_checks"][2]["confirmation"]=None
        self.rejects(recover,self.original)
    def test_20_route_wrong_context(self):
        self.original["route_checks"][2]["context"]="school-other"
        self.rejects(recover,self.original)
    def test_21_holds_same_room(self):
        self.original["holds_after"][0]["room"]="16";self.original["holds_after"][0]["capacity"]=28
        self.rejects(recover,self.original)
    def test_22_renewed_hold_still_conflicts(self):
        self.original["other_holds"][1]["slot"]=[2,3]
        self.original["recovery"]["retained_other_holds_digest"]=digest(self.original["other_holds"])
        self.rejects(recover,self.original)
    def test_23_independent_hold_changed(self):
        self.original["holds_after"][1]["revision"]=2
        self.rejects(recover,self.original)
    def test_24_stale_hold_revision(self):
        self.original["holds_after"][0]["revision"]=1
        self.rejects(recover,self.original)
    def test_25_absent_original_conflict(self):
        self.original["other_holds"][0]["slot"]=[4,5]
        self.rejects(recover,self.original)
    def test_26_replacement_digest_mismatch(self):
        self.original["recovery"]["replacement_hold_digest"]="0"*64
        self.rejects(recover,self.original)
    def test_27_principal_review_missing(self):
        self.original["recovery"]["confirmation"]=None
        self.rejects(recover,self.original)
    def test_28_refused_room_accepted(self):
        self.correction["refused_candidate"]["decision"]="fixture_accepted"
        self.rejects(recover,self.correction)
    def test_29_assignment_wrong_room(self):
        self.original["assignments"][0]["room"]="12"
        self.rejects(replay,self.original)
    def test_30_assignment_stale_route(self):
        self.original["assignments"][0]["route_digest"]=digest(self.original["route_checks"][0])
        self.rejects(replay,self.original)
    def test_31_assignment_guard_missing(self):
        self.original["assignments"][0]["confirmation"]=None
        self.rejects(replay,self.original)
    def test_32_assignment_wrong_scope(self):
        self.original["assignments"][0]["context"]=self.transfer["context"]
        self.rejects(replay,self.original)
    def test_33_teacher_ack_missing(self):
        self.original["acknowledgements"].pop()
        self.rejects(replay,self.original)
    def test_34_teacher_ack_wrong_assignment(self):
        self.original["acknowledgements"][0]["assignment_digest"]=digest(self.original["assignments"][1])
        self.rejects(replay,self.original)
    def test_35_teacher_ack_wrong_route(self):
        self.original["acknowledgements"][0]["route_ref"]="fictional-route-12"
        self.rejects(replay,self.original)
    def test_36_teacher_ack_guard_missing(self):
        self.original["acknowledgements"][0]["confirmation"]=None
        self.rejects(replay,self.original)
    def test_37_notice_wrong_audience(self):
        self.original["notices"][0]["audience"]="fictional-list-class-b"
        self.rejects(replay,self.original)
    def test_38_notice_stale_revision(self):
        self.original["notices"][0]["revision"]=1
        self.rejects(replay,self.original)
    def test_39_notice_wrong_room(self):
        self.original["notices"][0]["payload"]["room"]="12"
        self.rejects(replay,self.original)
    def test_40_notice_private_reason(self):
        self.original["notices"][0]["payload"]["private_reason"]="fixture"
        self.rejects(replay,self.original)
    def test_41_receipt_wrong_notice(self):
        self.original["fixture_receipts"][0]["notice_digest"]=digest(self.original["notices"][1])
        self.rejects(replay,self.original)
    def test_42_receipt_claims_real_effect(self):
        self.original["fixture_receipts"][0]["native_effect"]=True
        self.rejects(replay,self.original)
    def test_43_receipt_missing(self):
        self.original["fixture_receipts"].pop()
        self.rejects(replay,self.original)
    def test_44_event_count_distinct_categories(self):
        f=replay(self.correction)["final"]
        self.assertEqual((f["wrong_room_arrivals"],f["new_direction_requests"],f["total_observations"]),(1,2,3))
        self.assertTrue(f["follow_up_required"])
    def test_45_duplicate_event_denied(self):
        self.correction["events"].append(copy.deepcopy(self.correction["events"][0]))
        self.rejects(replay,self.correction)
    def test_46_event_wrong_day_denied(self):
        self.original["events"][0]["day"]="2030-05-04"
        self.rejects(replay,self.original)
    def test_47_no_authored_arrivals_denied(self):
        self.original["events"]=[]
        self.rejects(replay,self.original)
    def test_48_class_view_allowlist(self):
        p=fixture_view(self.original,self.original["context"],"fictional-list-class-a","class-a")
        self.assertEqual(set(p),{"class_id","room","route_ref"})
        self.assertEqual(p["room"],"14")
    def test_49_other_class_denied(self):
        self.rejects(fixture_view,self.original,self.original["context"],"fictional-list-class-a","class-b")
    def test_50_cross_context_denied(self):
        self.rejects(fixture_view,self.original,self.transfer["context"],"fictional-list-class-a","class-a")
    def test_51_contaminated_projection_rejected(self):
        self.rejects(projection,FIXTURE["notice_review"]["rejected_candidate"],self.correction["assignments"][0])
        self.rejects(projection,self.correction["refused_stale_notice"]["payload"],self.correction["assignments"][0])
    def test_52_notice_review_clean(self):
        v=FIXTURE["notice_review"];self.assertEqual(projection(v["clean_candidate"],self.correction["assignments"][0]),v["expected_projection"])
        sc=PACK["models"][1]["scenarios"][0]
        for local,step in zip(v["checkpoints"],sc["steps"]):
            self.assertEqual(local["local_step"],step["id"])
            for k,m in [("pattern","pattern_ref"),("role","role"),("needs","needs"),("scope","scope")]:self.assertEqual(local[k],step[m])
        self.assertEqual(v["expected_status"]["before_recovery"]["blocked"],["notice-check","notice-read"])
        self.assertEqual(v["expected_status"]["after_recovery"]["completed"],[s["id"] for s in sc["steps"]])
    def test_53_training_scope_isolation(self):
        c=self.original;v=training_view(c,c["context"]+"-training","fictional-adult-trainee-a","fictional-adult-trainee-a")
        self.assertEqual(set(v),{"reflection","feedback"})
        self.rejects(training_view,c,c["context"]+"-training","fictional-adult-trainee-a","fictional-adult-trainee-b")
        self.rejects(training_view,c,c["context"],"fictional-adult-trainee-a","fictional-adult-trainee-a")
        self.rejects(fixture_view,c,c["context"],"fictional-adult-trainee-a","class-a")
    def test_54_design_only(self):
        self.assertEqual(PACK["status"],"candidate_design_only")
        self.assertEqual(PACK["recipes"][1]["relations"][0]["type"],"references")
        self.assertEqual(PACK["recipes"][1]["worlds"][1]["model"],"class-notice-review")


if __name__=="__main__":unittest.main(verbosity=2)
