"""Inspect static fictional visit coordination evidence; no scheduling, visit or clinical runtime."""
from pathlib import Path
from datetime import datetime
import json
import hashlib

BASE=Path(__file__).resolve().parent
STEPS=[f"step-{i:02}" for i in range(1,7)]
ROLES=["home-support-worker","roster-coordinator","resident","home-support-worker","replacement-worker","home-support-worker"]
PATTERNS=["M40","M11","M07","M25","M22","M59"]
GUARDS=[False,False,True,False,False,True]
NEEDS=[[],*[STEPS[j:j+1] for j in range(5)]]
class Rejected(ValueError):pass
def require(condition,message):
    if not condition:raise Rejected(message)
def read(name):return json.loads((BASE/name).read_text())
def resolve(ref,case,kind):
    require(isinstance(ref,dict) and set(ref)=={"path","sha256"},"exact raw pin required")
    path=(BASE/ref["path"]).resolve()
    require(path.parent==BASE/"fixtures" and path.suffix==".json","outside fixture boundary")
    try:raw=path.read_bytes()
    except OSError as exc:raise Rejected("missing evidence") from exc
    require(hashlib.sha256(raw).hexdigest()==ref["sha256"],"raw digest mismatch")
    ob=json.loads(raw)
    require(ob["classification"]=="fictional_visit_fixture" and ob["scope"]==case["scope"] and ob["case_ref"]==case["case_ref"] and ob["kind"]==kind,"foreign scope, visit or kind")
    return ob
def keys(ob,*fields):require(set(ob)=={"classification","scope","case_ref","kind",*fields},"unexpected/private field")
def refs_ok(ob,**expected):require(all(ob.get(k)==v for k,v in expected.items()),"exact reference/field mismatch")
def stamp(value):
    try:t=datetime.fromisoformat(value.replace("Z","+00:00"))
    except (ValueError,AttributeError) as exc:raise Rejected("invalid fictional timestamp") from exc
    require(t.tzinfo is not None,"missing clock offset")
    return t
def missed_check(missed,case,scheduled):
    keys(scheduled,"visit_code","worker","scheduled_date","status","actual_visit")
    refs_ok(scheduled,visit_code=case["case_ref"],worker=case["initial"]["original_worker"],status="scheduled",actual_visit=False)
    keys(missed,"visit_code","scheduled","reported_by","recorded_by","reported_at","status","replacement_requested","actual_visit")
    refs_ok(missed,visit_code=case["case_ref"],scheduled=case["initial"]["scheduled"],reported_by=case["principals"]["resident"],recorded_by=case["principals"]["home-support-worker"],status="missed",replacement_requested=True,actual_visit=False)
    require(stamp(missed["reported_at"]).date().isoformat()==scheduled["scheduled_date"] and stamp(missed["reported_at"]).weekday()==1,"missed report not fictional Tuesday")
def offer_check(offer,case,missed,refs,require_accept=True):
    keys(offer,"missed","replacement_code","worker","worker_label","arrival_window","coordinator","accepted_fixture","responded_at","actual_assignment")
    refs_ok(offer,missed=refs[0],replacement_code=case["initial"]["replacement_code"],coordinator=case["principals"]["roster-coordinator"],actual_assignment=False)
    require(offer["replacement_code"]!=case["case_ref"] and offer["worker_label"].startswith("MOCK-") and offer["worker"]!=case["initial"]["original_worker"],"not distinct replacement")
    start,end=map(stamp,offer["arrival_window"])
    require(stamp(missed["reported_at"])<=stamp(offer["responded_at"])<start<end and start.weekday()==2,"invalid proposed Wednesday window")
    if require_accept:
        require(offer["accepted_fixture"] is True and offer["worker"]==case["principals"]["replacement-worker"],"worker not accepted/current")
def accept_check(accept,case,offer,refs):
    keys(accept,"missed","offer","replacement_code","worker","worker_label","arrival_window","accepted_by","accepted_fixture","accepted_at")
    refs_ok(accept,missed=refs[0],offer=refs[1],replacement_code=offer["replacement_code"],worker=offer["worker"],worker_label=offer["worker_label"],arrival_window=offer["arrival_window"],
            accepted_by=case["principals"]["resident"],accepted_fixture=True)
    require(stamp(offer["responded_at"])<=stamp(accept["accepted_at"])<stamp(offer["arrival_window"][0]),"resident acceptance is late or predates worker response")
def handoff_check(hand,items,case,offer,refs):
    keys(items,"missed","acceptance","replacement_code","items","confirmed_by","recorded_by","accepted_fixture")
    refs_ok(items,missed=refs[0],acceptance=refs[2],replacement_code=offer["replacement_code"],confirmed_by=case["principals"]["resident"],recorded_by=case["principals"]["home-support-worker"],accepted_fixture=True)
    require(len(items["items"])==2 and len(set(items["items"]))==2 and all(x.startswith("MOCK-ADMIN-ITEM-") for x in items["items"]),"invalid agreed nonclinical items")
    keys(hand,"missed","offer","acceptance","agreed_items","replacement_code","assigned_worker","arrival_window","items","handed_by","accepted_by","accepted_fixture","actual_handoff")
    refs_ok(hand,missed=refs[0],offer=refs[1],acceptance=refs[2],replacement_code=offer["replacement_code"],assigned_worker=offer["worker"],arrival_window=offer["arrival_window"],
            items=items["items"],handed_by=case["principals"]["home-support-worker"],accepted_by=offer["worker"],accepted_fixture=True,actual_handoff=False)
def roster_check(roster,case,offer,hand_ref,revision):
    keys(roster,"handoff","revision","visit_code","assigned_worker","worker_label","arrival_window","status","verified_by","actual_assignment")
    refs_ok(roster,handoff=hand_ref,revision=revision,visit_code=offer["replacement_code"],assigned_worker=offer["worker"],worker_label=offer["worker_label"],
            arrival_window=offer["arrival_window"],status="scheduled",verified_by=case["principals"]["roster-coordinator"],actual_assignment=False)
def refresh_check(refresh,case,refs,stale_ref):
    keys(refresh,"handoff","prior_roster","current_roster","requested_by","corrected_by","actual_assignment")
    refs_ok(refresh,handoff=refs[3],prior_roster=stale_ref,current_roster=case["roster"],requested_by=case["principals"]["replacement-worker"],corrected_by=case["principals"]["roster-coordinator"],actual_assignment=False)
def roster_projection(case,scope,principal,permission,roster):
    if scope!=case["scope"] or principal!=case["principals"]["roster-coordinator"] or permission is not True:return {}
    return {k:roster[k] for k in ["visit_code","worker_label","arrival_window","status"]}
def private_view_check(private,case,hand_ref,roster):
    keys(private,"handoff","roster","assigned_worker","visit_code","entry_details","household_notes")
    refs_ok(private,handoff=hand_ref,roster=case["roster"],assigned_worker=roster["assigned_worker"],visit_code=roster["visit_code"],
            entry_details="FICTIONAL-ENTRY-DETAILS-WITHHELD",household_notes="FICTIONAL-HOUSEHOLD-NOTES-WITHHELD")
def assigned_projection(case,scope,principal,permission,private,roster):
    if scope!=case["scope"] or principal!=roster["assigned_worker"] or principal!=private["assigned_worker"] or permission is not True:return {}
    return {k:private[k] for k in ["visit_code","entry_details","household_notes"]}
def note_check(note,case,refs,hand,roster,refresh_ref,revision,require_complete=True):
    keys(note,"handoff","roster","refresh","replacement_code","recorded_by","revision","prior_note","started_at","ended_at","completed_items","outstanding_items","actual_visit")
    refs_ok(note,handoff=refs[3],roster=case["roster"],refresh=refresh_ref,replacement_code=hand["replacement_code"],recorded_by=roster["assigned_worker"],revision=revision,actual_visit=False)
    start,end=map(stamp,hand["arrival_window"]);require(start<=stamp(note["started_at"])<=stamp(note["ended_at"])<=end,"note outside accepted visit window")
    done=note["completed_items"];pending=note["outstanding_items"]
    require(len(set(done+pending))==len(done)+len(pending) and set(done+pending)==set(hand["items"]),"note adds, omits or duplicates agreed items")
    if require_complete:require(not pending and done==hand["items"],"incomplete agreed items")
def confirmation_check(confirm,case,refs,hand,note,note_ref,require_complete=True):
    keys(confirm,"handoff","note","replacement_code","confirmed_by","completed_items","outstanding_items","visit_confirmed_fixture","completion_confirmed_fixture","confirmed_at","actual_visit")
    refs_ok(confirm,handoff=refs[3],note=note_ref,replacement_code=hand["replacement_code"],confirmed_by=case["principals"]["resident"],completed_items=note["completed_items"],
            outstanding_items=note["outstanding_items"],visit_confirmed_fixture=True,actual_visit=False)
    require(stamp(confirm["confirmed_at"])>=stamp(note["ended_at"]),"resident confirmation predates note")
    if require_complete:require(confirm["completion_confirmed_fixture"] is True and not confirm["outstanding_items"],"resident did not confirm completion")
def review_check(review,case,refs,hand,roster):
    keys(review,"missed","handoff","roster","note","confirmation","replacement_code","recorded_by","actual_visit")
    refs_ok(review,missed=refs[0],handoff=refs[3],roster=case["roster"],replacement_code=hand["replacement_code"],recorded_by=roster["assigned_worker"],actual_visit=False)
def closure_check(closure,case,refs,missed,review):
    keys(closure,"missed","scheduled_original","replacement","missed_code","replacement_code","missed_status","replacement_status","closed_by","actual_close")
    refs_ok(closure,missed=refs[0],scheduled_original=case["initial"]["scheduled"],replacement=refs[4],missed_code=case["case_ref"],replacement_code=review["replacement_code"],
            missed_status="missed",replacement_status="completed",closed_by=case["principals"]["home-support-worker"],actual_close=False)
    require(missed["status"]=="missed" and closure["missed_code"]!=closure["replacement_code"],"original missed record obscured")
def denied(fn,label):
    try:fn()
    except Rejected as exc:return {"check":label,"result":"rejected","reason":str(exc)}
    raise RuntimeError("negative fixture accepted: "+label)
def replay(case,foreign):
    i=case["initial"];p=case["principals"];e=case["evidence"];refs=[x["artifact"] for x in e];intr=case["interruption"];kind=intr["kind"]
    require(len(e)==6 and i["completed"]==[] and i["native_effect"] is False,"initial state")
    for j,x in enumerate(e):
        refs_ok(x,step=STEPS[j],role=ROLES[j],scope=case["scope"],principal=p[ROLES[j]])
        require(x["source_guard"] is GUARDS[j],"source guard")
    scheduled=resolve(i["scheduled"],case,"scheduled-visit");missed=resolve(refs[0],case,"missed-visit");missed_check(missed,case,scheduled);completed={STEPS[0]}
    def add(step):
        require(set(NEEDS[STEPS.index(step)])<=completed,"prerequisite missing")
        completed.add(step)
    offer=resolve(refs[1],case,"worker-response");negatives=[]
    if kind=="worker-declines":
        old=resolve(intr["rejected_artifact"],case,"worker-response");offer_check(old,case,missed,refs,False)
        require(old["accepted_fixture"] is False and old["worker"]!=offer["worker"] and stamp(old["responded_at"])<stamp(offer["responded_at"]),"decline and replacement not evidenced")
        negatives.append(denied(lambda:offer_check(old,case,missed,refs),"worker decline"))
        negatives.append(denied(lambda:add(STEPS[2]),"resident acceptance without worker response"))
        require(set(intr["retained"])==completed and intr["before"]==STEPS[1] and intr["blocked"]==STEPS[1:] and intr["invalidated"]==[] and intr["owner"]=="roster-coordinator" and intr["recovery_artifact"]==refs[1],"decline interruption mismatch")
    offer_check(offer,case,missed,refs);add(STEPS[1])
    accept=resolve(refs[2],case,"resident-acceptance");accept_check(accept,case,offer,refs);add(STEPS[2])
    hours=(stamp(accept["accepted_at"])-stamp(missed["reported_at"])).total_seconds()/3600
    hand=resolve(refs[3],case,"handoff");items=resolve(hand["agreed_items"],case,"agreed-items");handoff_check(hand,items,case,offer,refs);add(STEPS[3])
    roster=resolve(case["roster"],case,"roster-entry");refresh_ref=None
    if kind=="stale-roster":
        stale_ref=intr["rejected_artifact"];stale=resolve(stale_ref,case,"roster-entry")
        require(stale["handoff"]==refs[3] and stale["assigned_worker"]==i["original_worker"] and stale["visit_code"]==offer["replacement_code"] and stale["revision"]==1,"old assignment not evidenced")
        negatives.append(denied(lambda:roster_check(stale,case,offer,refs[3],1),"stale worker assignment"))
        require(set(intr["retained"])==completed and intr["before"]==STEPS[4] and intr["blocked"]==STEPS[4:] and intr["invalidated"]==[] and intr["owner"]=="replacement-worker","stale roster interruption mismatch")
        refresh_ref=intr["recovery_artifact"];refresh=resolve(refresh_ref,case,"roster-refresh");refresh_check(refresh,case,refs,stale_ref)
        negatives.append(denied(lambda:refresh_check({**refresh,"current_roster":stale_ref},case,refs,stale_ref),"roster refresh still stale"))
    roster_check(roster,case,offer,refs[3],2 if refresh_ref else 1)
    private=resolve(case["private_view"],case,"assigned-private-view");private_view_check(private,case,refs[3],roster)
    board=roster_projection(case,case["scope"],p["roster-coordinator"],True,roster)
    view=assigned_projection(case,case["scope"],p["replacement-worker"],True,private,roster)
    require(board==case["expected"]["roster_projection"] and set(board)=={"visit_code","worker_label","arrival_window","status"} and set(view)=={"visit_code","entry_details","household_notes"},"projection field mismatch")
    require(roster_projection(case,foreign["scope"],p["roster-coordinator"],True,roster)=={} and roster_projection(case,case["scope"],p["roster-coordinator"],False,roster)=={}
            and roster_projection(case,case["scope"],p["replacement-worker"],True,roster)=={}
            and roster_projection(case,case["scope"],p["roster-coordinator"],True,{**roster,"entry_details":"PRIVATE","household_notes":"PRIVATE"})==board
            and assigned_projection(case,foreign["scope"],p["replacement-worker"],True,private,roster)=={}
            and assigned_projection(case,case["scope"],i["original_worker"],True,private,roster)=={}
            and assigned_projection(case,case["scope"],p["roster-coordinator"],True,private,roster)=={}
            and assigned_projection(case,case["scope"],p["replacement-worker"],False,private,roster)=={},"roster/private scope leak")
    review=resolve(refs[4],case,"visit-review");review_check(review,case,refs,hand,roster)
    note=resolve(review["note"],case,"visit-note");confirm=resolve(review["confirmation"],case,"resident-confirmation")
    if kind=="incomplete-note":
        oldref=intr["prior_note"];oldnote=resolve(oldref,case,"visit-note");oldconfirm=resolve(intr["rejected_artifact"],case,"resident-confirmation")
        note_check(oldnote,case,refs,hand,roster,refresh_ref,1,False);confirmation_check(oldconfirm,case,refs,hand,oldnote,oldref,False)
        require(oldnote["outstanding_items"] and oldconfirm["completion_confirmed_fixture"] is False and note["prior_note"]==oldref and note["started_at"]==oldnote["started_at"] and stamp(oldnote["ended_at"])<stamp(note["ended_at"]) and set(oldnote["completed_items"])<=set(note["completed_items"]),"partial note or later reviewed evidence not established")
        negatives.append(denied(lambda:note_check(oldnote,case,refs,hand,roster,refresh_ref,1),"partial visit note"))
        negatives.append(denied(lambda:confirmation_check(oldconfirm,case,refs,hand,oldnote,oldref),"completion refused"))
        negatives.append(denied(lambda:add(STEPS[5]),"closure without confirmed completed note"))
        require(set(intr["retained"])==completed and intr["before"]==STEPS[5] and intr["blocked"]==STEPS[5:] and intr["invalidated"]==[STEPS[4]] and intr["owner"]=="home-support-worker" and intr["recovery_artifact"]==refs[4],"partial note interruption mismatch")
    else:require(kind in {"stale-roster","worker-declines"} and note["prior_note"] is None,"unknown interruption or prior note")
    note_check(note,case,refs,hand,roster,refresh_ref,2 if kind=="incomplete-note" else 1)
    confirmation_check(confirm,case,refs,hand,note,review["note"]);add(STEPS[4])
    close=resolve(refs[5],case,"closure");closure_check(close,case,refs,missed,review);add(STEPS[5])
    exp=case["expected"]
    require(completed==set(exp["completed"]) and hours==exp["hours_to_resident_acceptance"] and close["missed_status"]==exp["missed_status"] and close["replacement_status"]==exp["replacement_status"] and exp["native_effect"] is False and exp["public_or_foreign_projection"]=={},"final result mismatch")
    require(resolve(refs[0],case,"missed-visit")==missed and resolve(i["scheduled"],case,"scheduled-visit")==scheduled,"missed history altered")
    negatives.append(denied(lambda:resolve(foreign["initial"]["scheduled"],case,"scheduled-visit"),"foreign visit despite possible same code"))
    negatives.append(denied(lambda:resolve({**refs[2],"sha256":"0"*64},case,"resident-acceptance"),"wrong raw digest"))
    for label,altered in [("original marked completed",{**missed,"status":"completed"}),("wrong missed record",{**missed,"visit_code":offer["replacement_code"]})]:
        negatives.append(denied(lambda:missed_check(altered,case,scheduled),label))
    for label,altered in [("worker declines",{**offer,"accepted_fixture":False}),("wrong worker",{**offer,"worker":i["original_worker"]}),("offer after visit",{**offer,"responded_at":offer["arrival_window"][1]})]:
        negatives.append(denied(lambda:offer_check(altered,case,missed,refs),label))
    for label,altered in [("resident refuses",{**accept,"accepted_fixture":False}),("wrong worker acceptance",{**accept,"worker":i["original_worker"]}),("earlier acceptance",{**accept,"accepted_at":missed["reported_at"]}),("foreign resident",{**accept,"accepted_by":foreign["principals"]["resident"]})]:
        negatives.append(denied(lambda:accept_check(altered,case,offer,refs),label))
    for label,altered in [("unagreed item",{**hand,"items":hand["items"]+["UNAPPROVED"]}),("handoff to original worker",{**hand,"assigned_worker":i["original_worker"]}),("wrong acceptance pin",{**hand,"acceptance":refs[0]})]:
        negatives.append(denied(lambda:handoff_check(altered,items,case,offer,refs),label))
    negatives.append(denied(lambda:roster_check({**roster,"household_notes":"PRIVATE"},case,offer,refs[3],roster["revision"]),"private field on roster"))
    negatives.append(denied(lambda:private_view_check({**private,"assigned_worker":i["original_worker"]},case,refs[3],roster),"private view wrong assignment"))
    for label,altered in [("note wrong worker",{**note,"recorded_by":i["original_worker"]}),("note outside visit window",{**note,"ended_at":"2030-08-07T23:00:00Z"}),("unagreed completed item",{**note,"completed_items":note["completed_items"]+["UNAPPROVED"]}),("actual visit forbidden",{**note,"actual_visit":True})]:
        negatives.append(denied(lambda:note_check(altered,case,refs,hand,roster,refresh_ref,note["revision"]),label))
    for label,altered in [("resident refuses completion",{**confirm,"completion_confirmed_fixture":False}),("wrong note reference",{**confirm,"note":refs[0]}),("foreign confirmation",{**confirm,"confirmed_by":foreign["principals"]["resident"]}),("wrong completed items",{**confirm,"completed_items":[]})]:
        negatives.append(denied(lambda:confirmation_check(altered,case,refs,hand,note,review["note"]),label))
    for label,altered in [("replace missed status",{**close,"missed_status":"completed"}),("close wrong replacement",{**close,"replacement_code":case["case_ref"]}),("real closure forbidden",{**close,"actual_close":True})]:
        negatives.append(denied(lambda:closure_check(altered,case,refs,missed,review),label))
    return {"id":case["id"],"retained_at_interruption":intr["retained"],"invalidated":intr["invalidated"],"blocked":intr["blocked"],"completed":STEPS,"hours_to_resident_acceptance":hours,
            "missed_status":"missed","replacement_status":"completed","roster_projection":board,"public_or_foreign_projection":{},"negative_checks":negatives,"native_effect":False}
def main():
    r=read("replay.json");pack=read("pack.json");mapping=r["decision_mapping"]
    require(len(mapping)==6 and r["native_effect"] is False and r["source_exception"]["pattern"]=="M31","mapping")
    for j,x in enumerate(mapping):
        refs_ok(x,native_decision=f"D{j+1:02}",local_step=STEPS[j],pattern=PATTERNS[j],needs=NEEDS[j])
        require(x["source_guard"] is GUARDS[j],"source guard")
    cases=r["scenarios"];scenarios=pack["models"][0]["scenarios"]
    require(len(cases)==len(scenarios)==3 and len({c["scope"] for c in cases})==3,"scope")
    results=[]
    for n,(c,s) in enumerate(zip(cases,scenarios)):
        require(s["id"]==c["id"] and len(s["steps"])==6 and s["interruption"]["before"]==c["interruption"]["before"],"pack replay mismatch")
        for j,step in enumerate(s["steps"]):refs_ok(step,id=STEPS[j],role=ROLES[j],pattern_ref="pattern:"+PATTERNS[j],needs=NEEDS[j],scope=c["scope"])
        results.append(replay(c,cases[(n+2)%3]))
    print(json.dumps({"result":"passed","positive_scenarios":len(results),"negative_checks":sum(len(c["negative_checks"]) for c in results),"cases":results,"native_qualification":False},indent=2))
if __name__=="__main__":main()
