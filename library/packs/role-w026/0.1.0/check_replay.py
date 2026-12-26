"""Inspect static fictional booking evidence, not a calendar, identity or owner execution engine."""
from pathlib import Path
from datetime import date,time
from copy import deepcopy
import json
import hashlib

BASE=Path(__file__).resolve().parent
STEPS=[f"step-{i:02}" for i in range(1,7)]
ROLES=["medical-receptionist","medical-receptionist","scheduling-clerk","caller","medical-receptionist","scheduling-clerk"]
PATTERNS=["M01","M04","M10","M07","M42","M32"]
GUARDS=[False,True,False,True,False,True]
NEEDS=[[],*[STEPS[j:j+1] for j in range(5)]]
class Rejected(ValueError):pass
def require(condition,message):
    if not condition:raise Rejected(message)
def read(name):return json.loads((BASE/name).read_text())
def resolve(ref,case,kind):
    require(isinstance(ref,dict) and set(ref)=={"path","sha256"},"exact raw pin required")
    path=(BASE/ref["path"]).resolve()
    require(path.parent==BASE/"fixtures" and path.suffix==".json","outside fixture scope")
    try:raw=path.read_bytes()
    except OSError as exc:raise Rejected("missing evidence") from exc
    require(hashlib.sha256(raw).hexdigest()==ref["sha256"],"raw digest mismatch")
    ob=json.loads(raw)
    require(ob["classification"]=="fictional_booking_change_fixture" and ob["scope"]==case["scope"] and ob["case_ref"]==case["case_ref"] and ob["kind"]==kind,"foreign scope, case or kind")
    return ob
def keys(ob,*fields):require(set(ob)=={"classification","scope","case_ref","kind",*fields},"unexpected/private fields")
def refs_ok(ob,**expected):require(all(ob.get(k)==v for k,v in expected.items()),"exact reference/field mismatch")
def minute_of_day(value):
    try:t=time.fromisoformat(value)
    except (ValueError,TypeError) as exc:raise Rejected("invalid time") from exc
    return t.hour*60+t.minute
def entry_check(entry):
    keys(entry,"booking_code","surname_token","date","time","site","revision","status")
    try:date.fromisoformat(entry["date"])
    except (ValueError,TypeError) as exc:raise Rejected("invalid invented date") from exc
    minute_of_day(entry["time"])
    require(entry["status"]=="reserved" and entry["surname_token"]=="MOCK-SAME-SURNAME" and entry["site"].startswith("MOCK-"),"not fictional reserved entry")
def request_check(req,case,original):
    keys(req,"booking_code","original_date","requested_site","preferred_time_window","requested_by","recorded_by","minute")
    refs_ok(req,booking_code=case["case_ref"],original_date=original["date"],requested_site=original["site"],
            requested_by=case["principals"]["caller"],recorded_by=case["principals"]["medical-receptionist"])
    require(req["preferred_time_window"]==["12:00","17:00"] and req["minute"]>=0,"not preferred afternoon")
def selection_check(select,case,request,request_ref,original,neighbor):
    keys(select,"request","selected","booking_code","original_date","original_time","original_site","matching_count","verified_by","minute")
    hits=[x for x in [original,neighbor] if x["booking_code"]==request["booking_code"] and x["date"]==request["original_date"]]
    require(len(hits)==1 and hits[0]==original,"selection not unique target")
    refs_ok(select,request=request_ref,selected=case["initial"]["target"],booking_code=original["booking_code"],original_date=original["date"],
            original_time=original["time"],original_site=original["site"],matching_count=1,verified_by=case["principals"]["medical-receptionist"])
    require(select["minute"]>=request["minute"],"selection predates request")
def hold_check(hold,case,refs,select,req,revision,correct_site=True):
    keys(hold,"request","selection","original","booking_code","revision","site","date","time","held_by","held_minute","expires_minute","original_reserved")
    refs_ok(hold,request=refs[0],selection=refs[1],original=case["initial"]["target"],booking_code=case["case_ref"],
            revision=revision,date=req["original_date"],held_by=case["principals"]["scheduling-clerk"],original_reserved=True)
    require(select["minute"]<=hold["held_minute"]<hold["expires_minute"],"invalid hold lifetime")
    require(minute_of_day(req["preferred_time_window"][0])<=minute_of_day(hold["time"])<=minute_of_day(req["preferred_time_window"][1]),"outside requested window")
    if correct_site:require(hold["site"]==req["requested_site"],"wrong-site hold")
def reply_check(reply,case,refs,hold_ref,hold,require_accept=True):
    keys(reply,"request","selection","hold","booking_code","date","site","time","responded_by","accepted_fixture","minute")
    refs_ok(reply,request=refs[0],selection=refs[1],hold=hold_ref,booking_code=case["case_ref"],date=hold["date"],site=hold["site"],
            time=hold["time"],responded_by=case["principals"]["caller"])
    require(hold["held_minute"]<=reply["minute"]<hold["expires_minute"],"reply outside current hold lifetime")
    if require_accept:require(reply["accepted_fixture"] is True,"caller did not accept")
def release_check(release,case,refs,old,old_ref,reply_ref,kind):
    keys(release,"request","selection","original","retired_hold","reason","response","released_by","minute","original_still_reserved","actual_release")
    refs_ok(release,request=refs[0],selection=refs[1],original=case["initial"]["target"],retired_hold=old_ref,reason=kind,response=reply_ref,
            released_by=case["principals"]["scheduling-clerk"],original_still_reserved=True,actual_release=False)
    require(release["minute"]>=old["held_minute"],"release predates hold")
    if kind=="expiry":require(release["minute"]>=old["expires_minute"],"expiry not established")
def move_check(move,case,refs,hold,reply,release_ref,release,original,revised):
    keys(move,"request","selection","original","hold","acceptance","released_hold","revised","booking_code","site","date","time","former_slot_released","applied_by","minute","actual_move")
    refs_ok(move,request=refs[0],selection=refs[1],original=case["initial"]["target"],hold=refs[2],acceptance=refs[3],released_hold=release_ref,
            booking_code=case["case_ref"],site=hold["site"],date=hold["date"],time=hold["time"],former_slot_released=True,
            applied_by=case["principals"]["medical-receptionist"],actual_move=False)
    require(reply["accepted_fixture"] is True and max(reply["minute"],release["minute"],hold["held_minute"])<=move["minute"]<hold["expires_minute"],"move lacks current acceptance or hold expired")
    entry_check(revised)
    require(revised=={**original,"time":hold["time"],"revision":original["revision"]+1} and revised["time"]!=original["time"],"non-target or non-time field changed")
def verify_check(verify,case,refs,move,neighbor,neighbor_after):
    keys(verify,"request","selection","move","original_target","revised_target","neighbor_before","neighbor_after","only_changed_code","receipt_matches","verified_by","minute")
    refs_ok(verify,request=refs[0],selection=refs[1],move=refs[4],original_target=case["initial"]["target"],revised_target=move["revised"],
            neighbor_before=case["initial"]["neighbor"],neighbor_after=case["initial"]["neighbor"],only_changed_code=case["case_ref"],receipt_matches=True,
            verified_by=case["principals"]["scheduling-clerk"])
    require(neighbor_after==neighbor and verify["minute"]>=move["minute"],"neighbor changed or review predates move")
def caller_view(case,scope,principal,permission,move):
    if scope!=case["scope"] or principal!=case["principals"]["caller"] or permission is not True:return {}
    return {"booking_code":move["booking_code"],"date":move["date"],"site":move["site"],"time":move["time"],"status":"confirmed"}
def view_count(events,selection):
    count=0;identified=False
    for event in events:
        if event["event"]=="identified":
            require(not identified and event["selection"]==selection,"re-identification or wrong selection")
            identified=True
        elif event["event"]=="full-list" and identified:count+=1
    require(identified,"no identification in trace")
    return count
def trace_check(trace,case,refs,intr):
    keys(trace,"selection","events","synthetic_trace");refs_ok(trace,selection=refs[1],synthetic_trace=True)
    events=trace["events"];p=case["principals"];scope=case["scope"];code=case["case_ref"]
    require(all(e["scope"]==scope for e in events) and [e["minute"] for e in events]==sorted(e["minute"] for e in events),"foreign or unordered trace")
    count=view_count(events,refs[1])
    require(count==0,"returned to full appointment list after selection")
    expected=[{"event":"full-list","minute":1,"scope":scope,"actor":p["medical-receptionist"]},
        {"event":"identified","minute":2,"scope":scope,"actor":p["medical-receptionist"],"selection":refs[1]}]
    rest=[("hold-reviewed",4,"scheduling-clerk",intr["prior_hold"])]
    if intr["kind"]!="wrong-site":rest.append(("prior-response",6,"caller",intr["rejected_artifact"]))
    rest += [("hold-retired",9,"scheduling-clerk",intr["release"]),("target-hold",10,"scheduling-clerk",refs[2]),("caller-accepted",12,"caller",refs[3]),("target-move",14,"medical-receptionist",refs[4]),("scoped-pair-review",15,"scheduling-clerk",refs[5])]
    expected += [{"event":e,"minute":m,"scope":scope,"actor":p[a],"reference":ref,"booking_code":code} for e,m,a,ref in rest]
    require(events==expected,"trace does not record exact targeted evidence sequence")
    return count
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
    original=resolve(i["target"],case,"booking-entry");neighbor=resolve(i["neighbor"],case,"booking-entry")
    entry_check(original);entry_check(neighbor)
    require(original["booking_code"]==case["case_ref"] and neighbor["booking_code"]!=case["case_ref"] and original["date"]==neighbor["date"]==i["original_date"] and original["site"]==neighbor["site"]==i["requested_site"] and original["surname_token"]==neighbor["surname_token"] and minute_of_day(neighbor["time"])-minute_of_day(original["time"])==10,"initial same-surname adjacent scenario mismatch")
    completed=set()
    def add(step):
        require(set(NEEDS[STEPS.index(step)])<=completed,"prerequisite missing")
        completed.add(step)
    req=resolve(refs[0],case,"change-request");request_check(req,case,original);add(STEPS[0])
    select=resolve(refs[1],case,"exact-selection");selection_check(select,case,req,refs[0],original,neighbor);add(STEPS[1])
    old_ref=intr["prior_hold"];old=resolve(old_ref,case,"temporary-hold")
    hold_check(old,case,refs,select,req,1,correct_site=False)
    negatives=[];prior_reply_ref=None
    if kind=="wrong-site":
        require(old["site"]!=req["requested_site"] and intr["rejected_artifact"]==old_ref and intr["before"]==STEPS[2] and intr["owner"]=="scheduling-clerk" and intr["invalidated"]==[],"wrong-site interruption mismatch")
        negatives.append(denied(lambda:hold_check(old,case,refs,select,req,1),"wrong-site hold"))
        negatives.append(denied(lambda:add(STEPS[3]),"accept without correct hold"))
    else:
        hold_check(old,case,refs,select,req,1);add(STEPS[2])
        prior_reply_ref=intr["rejected_artifact"];prior=resolve(prior_reply_ref,case,"caller-response")
        if kind=="declined-offer":
            reply_check(prior,case,refs,old_ref,old,False)
            require(prior["accepted_fixture"] is False and intr["before"]==STEPS[3] and intr["owner"]=="caller" and intr["invalidated"]==[STEPS[2]],"declined response mismatch")
            negatives.append(denied(lambda:reply_check(prior,case,refs,old_ref,old),"explicit refusal"))
            negatives.append(denied(lambda:add(STEPS[4]),"move without acceptance"))
            completed.remove(STEPS[2])
        else:
            require(kind=="expiry","unknown interruption")
            reply_check(prior,case,refs,old_ref,old);add(STEPS[3])
            require(intr["before"]==STEPS[4] and intr["owner"]=="medical-receptionist" and intr["invalidated"]==STEPS[2:4],"expiry interruption mismatch")
            # An otherwise exact prior response must not validate beyond the hold lifetime.
            negatives.append(denied(lambda:require(old["expires_minute"]>9,"accepted hold expired before application"),"expired accepted hold"))
            completed.difference_update(STEPS[2:4])
            negatives.append(denied(lambda:add(STEPS[4]),"move without current hold/acceptance"))
    require(completed==set(intr["retained"]) and intr["blocked"]==STEPS[STEPS.index(intr["before"]):] and intr["recovery_artifact"]==refs[2],"retained/blocked/recovery mismatch")
    release=resolve(intr["release"],case,"hold-release");release_check(release,case,refs,old,old_ref,prior_reply_ref,kind)
    if prior_reply_ref:require(release["minute"]>=prior["minute"],"retirement predates reply")
    hold=resolve(refs[2],case,"temporary-hold");hold_check(hold,case,refs,select,req,2)
    require(hold["held_minute"]>=release["minute"] and hold["time"]!=old["time"],"replacement precedes release or unchanged offer");add(STEPS[2])
    reply=resolve(refs[3],case,"caller-response");reply_check(reply,case,refs,refs[2],hold);add(STEPS[3])
    move=resolve(refs[4],case,"change-receipt");revised=resolve(move["revised"],case,"booking-entry")
    move_check(move,case,refs,hold,reply,intr["release"],release,original,revised);add(STEPS[4])
    verify=resolve(refs[5],case,"adjacent-check");neighbor_after=resolve(verify["neighbor_after"],case,"booking-entry")
    verify_check(verify,case,refs,move,neighbor,neighbor_after);add(STEPS[5])
    trace=resolve(case["view_trace"],case,"view-trace");count=trace_check(trace,case,refs,intr)
    expected=case["expected"];view=caller_view(case,case["scope"],p["caller"],True,move)
    require(completed==set(expected["completed"]) and count==expected["full_list_returns_after_identification"] and view==expected["caller_view"]
            and expected["neighbor_unchanged"] and expected["original_slot_released_only_after_acceptance"] and expected["native_effect"] is False,"final result mismatch")
    require(caller_view(case,foreign["scope"],p["caller"],True,move)==expected["foreign_or_public_view"]=={}
            and caller_view(case,case["scope"],foreign["principals"]["caller"],True,move)=={}
            and caller_view(case,case["scope"],p["caller"],False,move)=={}
            and caller_view(case,case["scope"],p["caller"],True,{**move,"neighbor_name":"PRIVATE","neighbor_time":"PRIVATE"})==view
            and set(view)=={"booking_code","date","site","time","status"} and neighbor["time"]!=view["time"],"caller projection leak")
    negatives.append(denied(lambda:resolve(foreign["initial"]["target"],case,"booking-entry"),"foreign booking even if code matches"))
    negatives.append(denied(lambda:resolve({**refs[1],"sha256":"0"*64},case,"exact-selection"),"wrong raw digest"))
    for label,altered in [("wrong code",{**req,"booking_code":neighbor["booking_code"]}),("wrong original date",{**req,"original_date":"2031-01-01"}),("foreign caller",{**req,"requested_by":foreign["principals"]["caller"]})]:
        negatives.append(denied(lambda:request_check(altered,case,original),label))
    for label,altered in [("neighbor selected",{**select,"selected":i["neighbor"]}),("nonunique selection",{**select,"matching_count":2}),("wrong original time",{**select,"original_time":neighbor["time"]})]:
        negatives.append(denied(lambda:selection_check(altered,case,req,refs[0],original,neighbor),label))
    for label,altered in [("incorrect hold site",{**hold,"site":"MOCK-WRONG"}),("original slot released early",{**hold,"original_reserved":False}),("wrong hold target",{**hold,"original":i["neighbor"]}),("morning hold",{**hold,"time":"09:00"})]:
        negatives.append(denied(lambda:hold_check(altered,case,refs,select,req,2),label))
    for label,altered in [("wrong offer pin",{**reply,"hold":old_ref}),("wrong offered time",{**reply,"time":old["time"]}),("caller declines",{**reply,"accepted_fixture":False}),("expired reply",{**reply,"minute":hold["expires_minute"]})]:
        negatives.append(denied(lambda:reply_check(altered,case,refs,refs[2],hold),label))
    for label,altered in [("retire original booking",{**release,"retired_hold":i["target"]}),("retirement releases original",{**release,"original_still_reserved":False})]:
        negatives.append(denied(lambda:release_check(altered,case,refs,old,old_ref,prior_reply_ref,kind),label))
    for label,altered in [("move neighbor",{**move,"booking_code":neighbor["booking_code"]}),("move expired hold",{**move,"minute":hold["expires_minute"]}),("move before acceptance",{**move,"minute":reply["minute"]-1}),("actual move forbidden",{**move,"actual_move":True})]:
        negatives.append(denied(lambda:move_check(altered,case,refs,hold,reply,intr["release"],release,original,revised),label))
    negatives.append(denied(lambda:move_check(move,case,refs,hold,reply,intr["release"],release,original,{**revised,"site":"MOCK-WRONG"}),"non-time field changed"))
    negatives.append(denied(lambda:verify_check({**verify,"neighbor_after":move["revised"]},case,refs,move,neighbor,revised),"neighbor bytes changed"))
    negatives.append(denied(lambda:verify_check({**verify,"receipt_matches":False},case,refs,move,neighbor,neighbor_after),"receipt mismatch"))
    injected=deepcopy(trace);injected["events"].insert(2,{"event":"full-list","minute":3,"scope":case["scope"],"actor":p["medical-receptionist"]})
    require(view_count(injected["events"],refs[1])==1,"counter did not detect return")
    negatives.append(denied(lambda:trace_check(injected,case,refs,intr),"full-list return after exact selection"))
    return {"id":case["id"],"retained_at_interruption":intr["retained"],"invalidated":intr["invalidated"],"blocked":intr["blocked"],"completed":STEPS,
            "full_list_returns_after_identification":count,"neighbor_unchanged":True,"caller_view":view,"foreign_or_public_view":{},"negative_checks":negatives,"native_effect":False}
def main():
    r=read("replay.json");pack=read("pack.json");mapping=r["decision_mapping"]
    require(len(mapping)==6 and r["native_effect"] is False and r["source_exception"]["pattern"]=="M13","mapping")
    for j,x in enumerate(mapping):
        refs_ok(x,native_decision=f"D{j+1:02}",local_step=STEPS[j],pattern=PATTERNS[j],needs=NEEDS[j])
        require(x["source_guard"] is GUARDS[j],"guard")
    cases=r["scenarios"];scenarios=pack["models"][0]["scenarios"]
    require(len(cases)==len(scenarios)==3 and len({c["scope"] for c in cases})==3,"scope")
    results=[]
    for n,(c,s) in enumerate(zip(cases,scenarios)):
        require(s["id"]==c["id"] and len(s["steps"])==6 and s["interruption"]["before"]==c["interruption"]["before"],"pack replay mismatch")
        for j,step in enumerate(s["steps"]):refs_ok(step,id=STEPS[j],role=ROLES[j],pattern_ref="pattern:"+PATTERNS[j],scope=c["scope"],needs=NEEDS[j])
        results.append(replay(c,cases[(n+2)%3]))
    print(json.dumps({"result":"passed","positive_scenarios":len(results),"negative_checks":sum(len(c["negative_checks"]) for c in results),"cases":results,"native_qualification":False},indent=2))
if __name__=="__main__":main()
