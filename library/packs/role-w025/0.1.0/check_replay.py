"""Inspect static fictional booking evidence; no scheduling, messaging, policy or clinical runtime."""
from pathlib import Path
from copy import deepcopy
import json
import hashlib

BASE=Path(__file__).resolve().parent
STEPS=[f"step-{i:02}" for i in range(1,7)]
ROLES=["hospital-administrator","room-scheduler","transport-coordinator","hospital-administrator","booking-clerk","hospital-administrator"]
PATTERNS=["M12","M10","M10","M30","M47","M59"]
GUARDS=[False,False,False,True,False,True]
NEEDS=[[],[STEPS[0]],[STEPS[0]],STEPS[1:3],[STEPS[3]],[STEPS[4]]]
class Rejected(ValueError): pass
def require(condition,message):
    if not condition: raise Rejected(message)
def read(name):return json.loads((BASE/name).read_text())
def resolve(ref,case,kind):
    require(isinstance(ref,dict) and set(ref)=={"path","sha256"},"exact raw pin required")
    path=(BASE/ref["path"]).resolve()
    require(path.parent==BASE/"fixtures" and path.suffix==".json","outside fixture boundary")
    try:raw=path.read_bytes()
    except OSError as exc:raise Rejected("missing evidence") from exc
    require(hashlib.sha256(raw).hexdigest()==ref["sha256"],"raw digest mismatch")
    ob=json.loads(raw)
    require(ob["classification"]=="fictional_booking_fixture" and ob["scope"]==case["scope"]
            and ob["batch_ref"]==case["batch_ref"] and ob["kind"]==kind,"foreign scope, batch or kind")
    return ob
def keys(ob,*fields):require(set(ob)=={"classification","scope","batch_ref","kind",*fields},"unexpected/private field")
def refs_ok(ob,**expected):require(all(ob.get(k)==v for k,v in expected.items()),"exact reference/field mismatch")
def code_map(rows,expected,allow_missing=False):
    require(len({x["code"] for x in rows})==len(rows),"duplicate booking code")
    mapping={x["code"]:x for x in rows}
    require(set(mapping)<=set(expected) and (allow_missing or set(mapping)==set(expected)),"missing or extra booking")
    return mapping
def timing_check(timing,case):
    keys(timing,"slots","original_reservation_end","last_regular_departure","reviewed_by")
    i=case["initial"];refs_ok(timing,last_regular_departure=i["last_regular_departure"],reviewed_by=case["principals"]["hospital-administrator"])
    slots=code_map(timing["slots"],i["codes"]);require(len(slots)==6,"six booking codes required")
    for x in slots.values():
        require(set(x)=={"code","start","end","return_deadline"} and timing["original_reservation_end"]<=x["start"]<x["end"]<x["return_deadline"],"invalid timing window")
    return slots
def transport_projection(case,requester_scope,principal,fixture_permission,slots):
    if requester_scope!=case["scope"] or principal!=case["principals"]["transport-coordinator"] or fixture_permission is not True:return []
    return [{"code":x["code"],"time_window":[x["end"],x["return_deadline"]]} for x in slots.values()]
def room_check(room,case,timing_ref,slots,expected_revision,require_current=True):
    keys(room,"timing","revision","calendar_label","permanent_label","door_cross_reference","floor","window","booking_capacity","concurrent_capacity","slots","reserved_by","confirmed_fixture")
    i=case["initial"];refs_ok(room,timing=timing_ref,floor=i["floor"],reserved_by=case["principals"]["room-scheduler"],revision=expected_revision)
    require(room["booking_capacity"]>=len(slots) and room["concurrent_capacity"]>=1,"insufficient room capacity")
    local=code_map(room["slots"],slots)
    for c,x in local.items():
        require(set(x)=={"code","start","end"} and x=={k:slots[c][k] for k in ["code","start","end"]},"slot not exact timing")
        require(room["window"][0]<=x["start"]<x["end"]<=room["window"][1],"slot outside room window")
    for t in [x["start"] for x in local.values()]:
        require(sum(x["start"]<=t<x["end"] for x in local.values())<=room["concurrent_capacity"],"simultaneous occupancy exceeds capacity")
    if require_current:
        refs_ok(room,permanent_label=i["room"],calendar_label=i["room"],confirmed_fixture=True)
        cross=resolve(room["door_cross_reference"],case,"door-cross-reference")
        keys(cross,"timing","temporary_label","permanent_label","floor","confirmed_by","verified_fixture")
        refs_ok(cross,timing=timing_ref,temporary_label=i["alias"],permanent_label=i["room"],floor=i["floor"],confirmed_by=case["principals"]["floor-desk"],verified_fixture=True)
    return local
def ride_check(ride,case,timing_ref,trans_ref,slots,revision,allow_missing=False):
    keys(ride,"timing","transport_request","revision","runs","rides","confirmed_by")
    refs_ok(ride,timing=timing_ref,transport_request=trans_ref,revision=revision,confirmed_by=case["principals"]["transport-coordinator"])
    runmap={x["run"]:x for x in ride["runs"]};require(len(runmap)==len(ride["runs"]),"duplicate run")
    for x in ride["runs"]:
        require(set(x)=={"run","departure","capacity","pickup_point"} and type(x["capacity"]) is int and x["capacity"]>0,"invalid run capacity")
    require(runmap["REGULAR"]["departure"]==case["initial"]["last_regular_departure"],"incorrect last regular departure")
    require(all(x["departure"]>runmap["REGULAR"]["departure"] for k,x in runmap.items() if k!="REGULAR"),"invalid later van")
    bycode=code_map(ride["rides"],slots,allow_missing);seats=set()
    for c,x in bycode.items():
        require(set(x)=={"code","run","seat","pickup_window","confirmed_fixture"} and x["confirmed_fixture"] is True and x["run"] in runmap,"ride not confirmed")
        run=runmap[x["run"]];pair=(x["run"],x["seat"])
        require(type(x["seat"]) is int and 1<=x["seat"]<=run["capacity"] and pair not in seats,"duplicate or over-capacity seat")
        seats.add(pair)
        require(slots[c]["end"]<=x["pickup_window"][0]<=x["pickup_window"][1]<=run["departure"]<=slots[c]["return_deadline"],"room and ride time overlap or deadline missed")
    return bycode,runmap
def missing(codes,rooms,rides):return [c for c in codes if c not in rooms or c not in rides]
def plan_check(plan,case,refs,slots,room,rides,runmap,revision):
    keys(plan,"timing","room","rides","revision","entries","reviewed_by")
    refs_ok(plan,timing=refs[0],room=refs[1],rides=refs[2],revision=revision,reviewed_by=case["principals"]["hospital-administrator"])
    require(not missing(case["initial"]["codes"],room,rides),"booking missing room or ride")
    expected=[]
    for c,x in slots.items():
        z=rides[c];run=runmap[z["run"]]
        expected.append({"code":c,"room":case["initial"]["room"],"start":x["start"],"end":x["end"],"run":z["run"],"seat":z["seat"],"pickup_window":z["pickup_window"],"pickup_point":run["pickup_point"],"departure":run["departure"]})
    require(plan["entries"]==expected,"plan not exact code/room/ride match")
    return code_map(plan["entries"],slots)
def desk_check(private,contacts,case,plan_ref,entries):
    keys(contacts,"audience","rows");refs_ok(contacts,audience="booking-desk-only")
    contactmap=code_map(contacts["rows"],entries)
    for x in contactmap.values():require(set(x)=={"code","contact_token"} and x["contact_token"].startswith("MOCK-DESK-CONTACT-"),"not a fixture contact")
    require(len({x["contact_token"] for x in contactmap.values()})==len(entries),"ambiguous contact")
    keys(private,"plan","contacts","issued_by","actual_send","rows")
    refs_ok(private,plan=plan_ref,issued_by=case["principals"]["booking-clerk"],actual_send=False)
    notices=code_map(private["rows"],entries)
    expected=[]
    for c,x in entries.items():
        row=notices[c]
        require(row=={"code":c,"contact_token":contactmap[c]["contact_token"],"room":x["room"],"start":x["start"],"end":x["end"],
                       "pickup_point":x["pickup_point"],"pickup_window":x["pickup_window"],"delivered_fixture":True,
                       "reply_fixture":"confirmed","reply_plan":plan_ref,"reply_code":c},"incorrect private notice or exact reply")
        expected.append({"code":c,"delivered_fixture":True,"reply_fixture":"confirmed","reply_plan":plan_ref})
    return expected
def notice_check(receipt,case,plan_ref,expected_rows,expected_private):
    keys(receipt,"plan","private_batch","rows","reported_by","actual_send")
    refs_ok(receipt,plan=plan_ref,private_batch=expected_private,reported_by=case["principals"]["booking-clerk"],actual_send=False)
    require(receipt["rows"]==expected_rows,"missing, stale or conflicting minimized individual replies")
def close_check(close,case,refs,entries):
    keys(close,"plan","notice_replies","confirmed_codes","closed_by","actual_close")
    refs_ok(close,plan=refs[3],notice_replies=refs[4],confirmed_codes=list(entries),closed_by=case["principals"]["hospital-administrator"],actual_close=False)
def denied(fn,label):
    try:fn()
    except Rejected as exc:return {"check":label,"result":"rejected","reason":str(exc)}
    raise RuntimeError("negative fixture accepted: "+label)
def replay(case,foreign):
    i=case["initial"];p=case["principals"];e=case["evidence"];refs=[x["artifact"] for x in e];intr=case["interruption"];kind=intr["kind"]
    require(len(e)==6 and i["completed"]==[] and i["native_effect"] is False,"initial state")
    for n,x in enumerate(e):
        refs_ok(x,step=STEPS[n],role=ROLES[n],principal=p[ROLES[n]],scope=case["scope"])
        require(x["source_guard"] is GUARDS[n],"guard mismatch")
    timing=resolve(refs[0],case,"timing-sheet");slots=timing_check(timing,case);completed={STEPS[0]}
    def add(step):
        require(set(NEEDS[STEPS.index(step)])<=completed,"prerequisite not completed")
        completed.add(step)
    trans_ref=case["transport_request"];trans=resolve(trans_ref,case,"transport-request")
    keys(trans,"timing","rows","receiver");refs_ok(trans,timing=refs[0],receiver=p["transport-coordinator"])
    projected=transport_projection(case,case["scope"],p["transport-coordinator"],True,slots)
    require(trans["rows"]==projected==case["expected"]["transport_projection"],"transport contains unauthorized or mismatched fields")
    room=resolve(refs[1],case,"room-reservation");ride=resolve(refs[2],case,"ride-commitments");plan=resolve(refs[3],case,"matched-plan")
    negatives=[];room_rev=2 if kind=="alias" else 1;ride_rev=1 if kind=="alias" else 2;plan_rev=2 if kind=="withdrawn-seat" else 1
    def currentroom():return room_check(room,case,refs[0],slots,room_rev)
    def currentride():return ride_check(ride,case,refs[0],trans_ref,slots,ride_rev)
    if kind=="alias":
        rows,runmap=currentride();add(STEPS[2])
        old=resolve(intr["rejected_artifact"],case,"room-reservation")
        room_check(old,case,refs[0],slots,1,False)
        require(old["calendar_label"]==i["alias"] and old["door_cross_reference"] is None and old["confirmed_fixture"] is False and old["slots"]==room["slots"],"alias absence not evidenced")
        negatives.append(denied(lambda:room_check(old,case,refs[0],slots,1),"unverified room alias"))
        negatives.append(denied(lambda:add(STEPS[3]),"match without room proof"))
        pre=missing(i["codes"],{},rows)
        require(intr["before"]==STEPS[3] and intr["owner"]=="room-scheduler" and intr["blocked"]==STEPS[3:] and intr["recovery_artifact"]==refs[1] and set(intr["retained"])==completed and intr["invalidated"]==[],"room interruption mismatch")
        roomrows=currentroom();add(STEPS[1])
    elif kind=="missing-ride":
        roomrows=currentroom();add(STEPS[1])
        old=resolve(intr["rejected_artifact"],case,"ride-commitments")
        partial,_=ride_check(old,case,refs[0],trans_ref,slots,1,True)
        pre=missing(i["codes"],roomrows,partial)
        require(pre==i["codes"][-1:] and old["rides"]==ride["rides"][:-1],"missing ride or retained commitments not evidenced")
        negatives.append(denied(lambda:ride_check(old,case,refs[0],trans_ref,slots,1),"missing later seat"))
        negatives.append(denied(lambda:add(STEPS[3]),"match without ride proof"))
        require(intr["before"]==STEPS[2] and intr["owner"]=="transport-coordinator" and intr["blocked"]==STEPS[2:] and intr["recovery_artifact"]==refs[2] and set(intr["retained"])==completed and intr["invalidated"]==[],"ride interruption mismatch")
        rows,runmap=currentride();add(STEPS[2])
    else:
        require(kind=="withdrawn-seat","unknown interruption")
        roomrows=currentroom();add(STEPS[1])
        old=resolve(intr["prior_rides"],case,"ride-commitments")
        oldrows,oldruns=ride_check(old,case,refs[0],trans_ref,slots,1);add(STEPS[2])
        stale=resolve(intr["rejected_artifact"],case,"matched-plan")
        plan_check(stale,case,[refs[0],refs[1],intr["prior_rides"]],slots,roomrows,oldrows,oldruns,1);add(STEPS[3])
        wd=resolve(intr["withdrawal"],case,"seat-withdrawal")
        keys(wd,"prior_rides","prior_plan","replacement_rides","code","withdrawn_run","withdrawn_seat","confirmed_by","before_dispatch")
        refs_ok(wd,prior_rides=intr["prior_rides"],prior_plan=intr["rejected_artifact"],replacement_rides=refs[2],code=i["codes"][-1],withdrawn_run=oldrows[i["codes"][-1]]["run"],withdrawn_seat=oldrows[i["codes"][-1]]["seat"],confirmed_by=p["transport-coordinator"],before_dispatch=True)
        preserved={k:v for k,v in oldrows.items() if k!=wd["code"]};pre=missing(i["codes"],roomrows,preserved)
        completed.difference_update(STEPS[2:4])
        negatives.append(denied(lambda:add(STEPS[4]),"notice without current match after withdrawal"))
        require(intr["before"]==STEPS[4] and intr["owner"]=="booking-clerk" and intr["blocked"]==STEPS[4:] and intr["invalidated"]==STEPS[2:4] and set(intr["retained"])==completed and intr["recovery_artifact"]==refs[3],"withdrawal interruption mismatch")
        rows,runmap=currentride()
        require(all(rows[c]==x for c,x in preserved.items()) and (rows[wd["code"]]["run"],rows[wd["code"]]["seat"])!=(wd["withdrawn_run"],wd["withdrawn_seat"]),"unaffected rides changed or withdrawn seat reused")
        negatives.append(denied(lambda:plan_check(stale,case,refs,slots,roomrows,rows,runmap,2),"stale pre-withdrawal plan"))
        add(STEPS[2])
    require(len(pre)==case["expected"]["pre_recovery_missing"],"pre-recovery missing count")
    entries=plan_check(plan,case,refs,slots,roomrows,rows,runmap,plan_rev);add(STEPS[3])
    # Measure at notice eligibility, before inspecting fictional delivery records.
    at_dispatch=missing(i["codes"],roomrows,rows)
    require(not at_dispatch,"notice blocked by unmatched booking")
    notice=resolve(refs[4],case,"minimized-replies")
    private=resolve(notice["private_batch"],case,"desk-private-notices");contacts=resolve(private["contacts"],case,"desk-private-contacts")
    minimized=desk_check(private,contacts,case,refs[3],entries)
    notice_check(notice,case,refs[3],minimized,notice["private_batch"]);add(STEPS[4])
    close=resolve(refs[5],case,"closure");close_check(close,case,refs,entries);add(STEPS[5])
    expected=case["expected"]
    require(completed==set(expected["completed"]) and len(at_dispatch)==expected["missing_at_dispatch"]
            and len(minimized)==expected["confirmed_count"]==expected["notices_sent_fixture"] and expected["native_effect"] is False,"final result mismatch")
    require(transport_projection(case,foreign["scope"],p["transport-coordinator"],True,slots)==expected["public_or_foreign_projection"]==[]
            and transport_projection(case,case["scope"],p["booking-clerk"],True,slots)==[]
            and transport_projection(case,case["scope"],p["transport-coordinator"],False,slots)==[]
            and transport_projection(case,case["scope"],p["transport-coordinator"],True,{k:{**v,"contact_token":"PRIVATE","room":"PRIVATE"} for k,v in slots.items()})==projected
            and all(set(x)=={"code","time_window"} for x in projected),"transport projection leaked")
    negatives.append(denied(lambda:resolve(foreign["evidence"][0]["artifact"],case,"timing-sheet"),"foreign scope even if batch label matches"))
    negatives.append(denied(lambda:resolve({**refs[3],"sha256":"0"*64},case,"matched-plan"),"incorrect raw digest"))
    for label,altered in [("room insufficient capacity",{**room,"booking_capacity":5}),("room concurrent capacity zero",{**room,"concurrent_capacity":0}),("wrong room door",{**room,"permanent_label":"wrong"}),("room outside window",{**room,"window":[slots[i["codes"][0]]["start"]+1,room["window"][1]]}),("wrong cross reference",{**room,"door_cross_reference":refs[0]})]:
        negatives.append(denied(lambda:room_check(altered,case,refs[0],slots,room_rev),label))
    for label,mutate in [("duplicate seat",lambda z:z[1].update(run=z[0]["run"],seat=z[0]["seat"])),("late pickup overlaps room",lambda z:z[-1].update(pickup_window=[0,1])),("ride unconfirmed",lambda z:z[-1].update(confirmed_fixture=False)),("seat exceeds capacity",lambda z:z[-1].update(seat=99))]:
        z=deepcopy(ride["rides"]);mutate(z)
        negatives.append(denied(lambda:ride_check({**ride,"rides":z},case,refs[0],trans_ref,slots,ride_rev),label))
    negatives.append(denied(lambda:ride_check({**ride,"rides":ride["rides"][:-1]},case,refs[0],trans_ref,slots,ride_rev),"missing ride"))
    negatives.append(denied(lambda:plan_check({**plan,"entries":plan["entries"][:-1]},case,refs,slots,roomrows,rows,runmap,plan_rev),"missing matched booking"))
    negatives.append(denied(lambda:plan_check({**plan,"rides":refs[1]},case,refs,slots,roomrows,rows,runmap,plan_rev),"wrong ride pin"))
    for label,mutate in [("wrong pickup point",lambda z:z[0].update(pickup_point="wrong")),("wrong reply revision",lambda z:z[0].update(reply_plan=refs[1])),("refused reply",lambda z:z[0].update(reply_fixture="refused")),("wrong contact token",lambda z:z[0].update(contact_token="wrong")),("wrong reply code",lambda z:z[0].update(reply_code=i["codes"][-1]))]:
        z=deepcopy(private["rows"]);mutate(z)
        negatives.append(denied(lambda:desk_check({**private,"rows":z},contacts,case,refs[3],entries),label))
    negatives.append(denied(lambda:desk_check({**private,"actual_send":True},contacts,case,refs[3],entries),"actual sending forbidden"))
    negatives.append(denied(lambda:notice_check({**notice,"rows":minimized[:-1]},case,refs[3],minimized,notice["private_batch"]),"missing individual reply"))
    negatives.append(denied(lambda:notice_check({**notice,"rows":[{**minimized[0],"contact_token":"PRIVATE"}]+minimized[1:]},case,refs[3],minimized,notice["private_batch"]),"contact in receipt projection"))
    negatives.append(denied(lambda:close_check({**close,"confirmed_codes":list(entries)[:-1]},case,refs,entries),"close with missing confirmation"))
    return {"id":case["id"],"retained_at_interruption":intr["retained"],"invalidated":intr["invalidated"],"blocked":intr["blocked"],
            "pre_recovery_missing_codes":pre,"missing_at_dispatch":len(at_dispatch),"confirmed_replies":len(minimized),"final_completed":STEPS,
            "transport_projection":projected,"public_or_foreign_projection":[],"negative_checks":negatives,"native_effect":False}
def main():
    r=read("replay.json");pack=read("pack.json");mapping=r["decision_mapping"]
    require(len(mapping)==6 and r["native_effect"] is False and r["source_exception"]["pattern"]=="M04","mapping")
    for n,x in enumerate(mapping):
        refs_ok(x,native_decision=f"D{n+1:02}",local_step=STEPS[n],pattern=PATTERNS[n],needs=NEEDS[n])
        require(x["source_guard"] is GUARDS[n],"source guard")
    cases=r["scenarios"];scenarios=pack["models"][0]["scenarios"]
    require(len(cases)==len(scenarios)==3 and len({c["scope"] for c in cases})==3,"scope")
    results=[]
    for n,(c,s) in enumerate(zip(cases,scenarios)):
        require(s["id"]==c["id"] and len(s["steps"])==6 and s["interruption"]["before"]==c["interruption"]["before"],"pack/replay mismatch")
        for j,step in enumerate(s["steps"]):refs_ok(step,id=STEPS[j],role=ROLES[j],pattern_ref="pattern:"+PATTERNS[j],needs=NEEDS[j],scope=c["scope"])
        results.append(replay(c,cases[(n+2)%3]))
    print(json.dumps({"result":"passed","positive_scenarios":len(results),"negative_checks":sum(len(c["negative_checks"]) for c in results),"cases":results,"native_qualification":False},indent=2))
if __name__=="__main__":main()
