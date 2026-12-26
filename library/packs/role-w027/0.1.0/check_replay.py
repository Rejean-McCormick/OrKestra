"""Inspect static fictional notification evidence, never a delivery or clinical runtime."""
from pathlib import Path
from datetime import datetime
from copy import deepcopy
import json
import hashlib

BASE=Path(__file__).resolve().parent
STEPS=[f"step-{i:02}" for i in range(1,7)]
ROLES=["pharmacist","counter-clerk","notification-coordinator","pharmacist","pharmacist","customer"]
PATTERNS=["M01","M38","M23","M41","M52","M26"]
GUARDS=[False,False,False,True,False,True]
NEEDS=[[],[STEPS[0]],[STEPS[0]],STEPS[1:3],[STEPS[3]],[STEPS[4]]]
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
    require(ob["classification"]=="fictional_notification_fixture" and ob["scope"]==case["scope"] and ob["case_ref"]==case["case_ref"] and ob["kind"]==kind,"foreign scope, collection or kind")
    return ob
def keys(ob,*fields):require(set(ob)=={"classification","scope","case_ref","kind",*fields},"unexpected/private field")
def refs_ok(ob,**expected):require(all(ob.get(k)==v for k,v in expected.items()),"exact reference/field mismatch")
def receipt_check(receipt,expected):
    keys(receipt,"receipt_ref","event_ref","completed_fixture","dated_collection","minute","actual_collection")
    refs_ok(receipt,receipt_ref=expected,completed_fixture=True,actual_collection=False)
    try:t=datetime.fromisoformat(receipt["dated_collection"].replace("Z","+00:00"))
    except (ValueError,AttributeError) as exc:raise Rejected("undated collection") from exc
    require(t.tzinfo is not None and t.minute==receipt["minute"] and receipt["event_ref"],"invalid dated collection")
def ticket_check(ticket,case):
    keys(ticket,"receipt_ref","alert_ids","opened_by","minute")
    refs_ok(ticket,receipt_ref=case["case_ref"],alert_ids=case["initial"]["alert_ids"],opened_by=case["principals"]["pharmacist"])
    require(len(set(ticket["alert_ids"]))==2,"two distinct alert references required")
def counter_check(counter,case,ticket_ref,receipt):
    keys(counter,"ticket","receipt","receipt_ref","event_ref","dated_collection","verified_by","completed_fixture")
    refs_ok(counter,ticket=ticket_ref,receipt=case["initial"]["receipt"],receipt_ref=receipt["receipt_ref"],event_ref=receipt["event_ref"],
            dated_collection=receipt["dated_collection"],verified_by=case["principals"]["counter-clerk"],completed_fixture=True)
def queue_check(queue,case,expected_refs):
    keys(queue,"revision","entries","minute")
    require(queue["entries"]==expected_refs and queue["revision"]>=1,"unexpected queue selection/revision")
    entries=[]
    for ref in queue["entries"]:
        entry=resolve(ref,case,"alert-entry")
        keys(entry,"alert_id","event_ref","receipt_ref","batch_ref","revision","status","minute")
        require(entry["minute"]<=queue["minute"] and entry["revision"]>=1,"queue predates entry")
        entries.append(entry)
    require(len({e["alert_id"] for e in entries})==len(entries)==3,"duplicate/absent queue entry")
    return entries
def alert_correlation(entries,case,receipt,other_receipt):
    first,repeat,other=entries;i=case["initial"]
    refs_ok(first,alert_id=i["alert_ids"][0],event_ref=receipt["event_ref"],receipt_ref=receipt["receipt_ref"],status="delivered")
    refs_ok(repeat,alert_id=i["alert_ids"][1],event_ref=receipt["event_ref"],receipt_ref=receipt["receipt_ref"],status="retry-queued")
    refs_ok(other,event_ref=other_receipt["event_ref"],receipt_ref=other_receipt["receipt_ref"],status="queued")
    require(other["alert_id"] not in i["alert_ids"] and other["event_ref"]!=receipt["event_ref"] and repeat["batch_ref"]==other["batch_ref"],"unrelated same-batch record missing")
def match_check(match,case,ticket_ref,queue_ref,queue,entries):
    keys(match,"ticket","queue","links","verified_by")
    refs_ok(match,ticket=ticket_ref,queue=queue_ref,verified_by=case["principals"]["notification-coordinator"])
    expected=[{"alert_id":entry["alert_id"],"entry":ref,"event_ref":entry["event_ref"]} for entry,ref in zip(entries[:2],queue["entries"][:2])]
    require(match["links"]==expected and len(expected)==2 and expected[0]["event_ref"]==expected[1]["event_ref"],"incomplete or contradictory event correlation")
def preview_check(preview,case,ticket_ref,queue_ref,match_ref,repeat_ref):
    keys(preview,"ticket","queue","match","selection_mode","selected_entries","previewed_by","actual_effect")
    refs_ok(preview,ticket=ticket_ref,queue=queue_ref,match=match_ref,selection_mode="individual",selected_entries=[repeat_ref],
            previewed_by=case["principals"]["notification-coordinator"],actual_effect=False)
def correction_check(correction,case,refs,queue,entries,receipt,match,preview,after,after_entries,preview_ref):
    keys(correction,"ticket","counter","match","preview","before_queue","after_queue","receipt","other_receipt","repeat_before","repeat_after","selected_alert_id","suppressed_by","minute","actual_effect")
    i=case["initial"];refs_ok(correction,ticket=refs[0],counter=refs[1],match=refs[2],preview=preview_ref,before_queue=i["current_queue"],
            receipt=i["receipt"],other_receipt=i["other_receipt"],repeat_before=i["repeat_alert"],repeat_after=after["entries"][1],
            selected_alert_id=i["alert_ids"][1],suppressed_by=case["principals"]["pharmacist"],actual_effect=False)
    require(correction["minute"]>=queue["minute"] and after["minute"]==correction["minute"] and after["revision"]==queue["revision"]+1,"queue revision/timing mismatch")
    require(match["links"][0]["event_ref"]==receipt["event_ref"] and match["links"][1]["event_ref"]==receipt["event_ref"],"receipt and alert event disagree")
    require(preview["selected_entries"]==[i["repeat_alert"]] and after["entries"][0]==queue["entries"][0] and after["entries"][2]==queue["entries"][2],"original or unrelated alert changed")
    require(after_entries[0]==entries[0] and after_entries[2]==entries[2] and after_entries[1]=={**entries[1],"revision":entries[1]["revision"]+1,"status":"suppressed","minute":correction["minute"]},"suppression changed non-repeat fields")
def clarify_check(clarification,case,refs,correction):
    keys(clarification,"ticket","suppression","receipt","receipt_ref","content","recipient","sent_by","minute","actual_send")
    refs_ok(clarification,ticket=refs[0],suppression=refs[3],receipt=case["initial"]["receipt"],receipt_ref=case["case_ref"],
            recipient=case["principals"]["customer"],sent_by=case["principals"]["pharmacist"],actual_send=False,
            content="Fictional clarification: the two alert references match one completed collection event. The repeated reminder record was marked suppressed in the exercise. The original collection receipt is retained. Does this resolve the notification concern?")
    require(clarification["minute"]>=correction["minute"],"clarification predates correction")
def count_deliveries(log,receipt_ref):
    return sum(e["receipt_ref"]==receipt_ref and log["corrected_minute"]<e["minute"]<=log["observed_through_minute"] for e in log["events"])
def observation_check(log,case,correction,queue_entries):
    keys(log,"queue_before","queue_after","corrected_minute","observed_through_minute","events","actual_delivery")
    refs_ok(log,queue_before=correction["before_queue"],queue_after=correction["after_queue"],corrected_minute=correction["minute"],actual_delivery=False)
    require(log["observed_through_minute"]>log["corrected_minute"],"no observation window")
    ids={x["alert_id"]:x for x in queue_entries}
    require(len({e["delivery_ref"] for e in log["events"]})==len(log["events"]),"duplicate delivery event identity")
    require([e["minute"] for e in log["events"]]==sorted(e["minute"] for e in log["events"]),"unordered delivery evidence")
    for e in log["events"]:
        require(set(e)=={"delivery_ref","alert_id","event_ref","receipt_ref","minute"} and e["alert_id"] in ids,"unknown alert or private field in delivery log")
        refs_ok(e,event_ref=ids[e["alert_id"]]["event_ref"],receipt_ref=ids[e["alert_id"]]["receipt_ref"])
        require(e["minute"]<=log["observed_through_minute"],"event outside observed window")
    before=[e["alert_id"] for e in log["events"] if e["minute"]<=log["corrected_minute"]]
    require(before==case["initial"]["alert_ids"],"missing two original alert deliveries")
    same=count_deliveries(log,case["case_ref"]);other=count_deliveries(log,case["initial"]["other_receipt_ref"])
    require(same==0,"additional same-collection alert after correction")
    require(other==1,"unrelated alert observation missing or altered")
    return same,other
def ack_check(ack,case,refs,clarification,log,log_ref):
    keys(ack,"clarification","receipt","receipt_ref","observation","acknowledged_by","resolved_fixture","further_repeat_reported","minute","actual_ack")
    refs_ok(ack,clarification=refs[4],receipt=case["initial"]["receipt"],receipt_ref=case["case_ref"],observation=log_ref,
            acknowledged_by=case["principals"]["customer"],resolved_fixture=True,further_repeat_reported=False,actual_ack=False)
    require(ack["minute"]>=clarification["minute"] and ack["minute"]==log["observed_through_minute"],"ack does not cover observation window")
def customer_projection(case,scope,principal,permission,ack):
    if scope!=case["scope"] or principal!=case["principals"]["customer"] or permission is not True:return {}
    return {"receipt_ref":ack["receipt_ref"],"status":"clarification-acknowledged"}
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
    receipt=resolve(i["receipt"],case,"collection-receipt");other_receipt=resolve(i["other_receipt"],case,"collection-receipt")
    receipt_check(receipt,case["case_ref"]);receipt_check(other_receipt,i["other_receipt_ref"])
    require(receipt["event_ref"]!=other_receipt["event_ref"],"distinct collection events required")
    ticket=resolve(refs[0],case,"review-ticket");ticket_check(ticket,case);completed={STEPS[0]}
    def add(step):
        require(set(NEEDS[STEPS.index(step)])<=completed,"prerequisite missing")
        completed.add(step)
    counter=resolve(refs[1],case,"counter-trace");counter_check(counter,case,refs[0],receipt);add(STEPS[1])
    queue=resolve(i["current_queue"],case,"queue-snapshot");entries=queue_check(queue,case,[i["first_alert"],i["repeat_alert"],i["other_alert"]]);alert_correlation(entries,case,receipt,other_receipt)
    match=resolve(refs[2],case,"queue-match")
    correction=resolve(refs[3],case,"suppression-receipt");good=resolve(correction["preview"],case,"hold-preview")
    negatives=[]
    if kind=="batch":
        match_check(match,case,refs[0],i["current_queue"],queue,entries);add(STEPS[2])
        bad=resolve(intr["rejected_artifact"],case,"hold-preview")
        require(bad["selection_mode"]=="batch" and bad["selected_entries"]==[i["repeat_alert"],i["other_alert"]] and bad["queue"]==i["current_queue"] and bad["match"]==refs[2] and bad["actual_effect"] is False,"batch selection not evidenced")
        negatives.append(denied(lambda:preview_check(bad,case,refs[0],i["current_queue"],refs[2],i["repeat_alert"]),"overbroad same-batch hold"))
        require(intr["before"]==STEPS[3] and intr["invalidated"]==[] and intr["recovery_artifact"]==correction["preview"],"batch interruption mismatch")
    elif kind=="missing-link":
        old=resolve(intr["rejected_artifact"],case,"queue-match")
        require(old["links"]==match["links"][:1] and old["queue"]==i["current_queue"] and old["ticket"]==refs[0],"missing link not evidenced")
        negatives.append(denied(lambda:match_check(old,case,refs[0],i["current_queue"],queue,entries),"missing second event link"))
        negatives.append(denied(lambda:add(STEPS[3]),"suppression without queue proof"))
        require(intr["before"]==STEPS[2] and intr["invalidated"]==[] and intr["recovery_artifact"]==refs[2],"missing link interruption mismatch")
    else:
        require(kind=="stale-queue","unknown interruption")
        prior_queue=resolve(intr["prior_queue"],case,"queue-snapshot")
        prior_entries=queue_check(prior_queue,case,[i["first_alert"],prior_queue["entries"][1],i["other_alert"]])
        alert_correlation(prior_entries,case,receipt,other_receipt)
        old=resolve(intr["prior_match"],case,"queue-match")
        match_check(old,case,refs[0],intr["prior_queue"],prior_queue,prior_entries);add(STEPS[2])
        require(queue["revision"]==prior_queue["revision"]+1 and queue["minute"]>prior_queue["minute"] and entries[1]=={**prior_entries[1],"revision":prior_entries[1]["revision"]+1,"minute":entries[1]["minute"]},"no current repeat revision")
        bad=resolve(intr["rejected_artifact"],case,"hold-preview")
        preview_check(bad,case,refs[0],intr["prior_queue"],intr["prior_match"],prior_queue["entries"][1])
        completed.remove(STEPS[2])
        negatives.append(denied(lambda:match_check(old,case,refs[0],i["current_queue"],queue,entries),"stale queue match"))
        negatives.append(denied(lambda:preview_check(bad,case,refs[0],i["current_queue"],refs[2],i["repeat_alert"]),"stale individual preview"))
        negatives.append(denied(lambda:add(STEPS[3]),"suppression without current match"))
        require(intr["before"]==STEPS[3] and intr["invalidated"]==[STEPS[2]] and intr["recovery_artifact"]==correction["preview"],"revision interruption mismatch")
    require(set(intr["retained"])==completed and intr["blocked"]==STEPS[STEPS.index(intr["before"]):] and intr["owner"]=="notification-coordinator","retained/blocked mismatch")
    if STEPS[2] not in completed:match_check(match,case,refs[0],i["current_queue"],queue,entries);add(STEPS[2])
    preview_check(good,case,refs[0],i["current_queue"],refs[2],i["repeat_alert"])
    after=resolve(correction["after_queue"],case,"queue-snapshot")
    after_entries=queue_check(after,case,[i["first_alert"],correction["repeat_after"],i["other_alert"]])
    correction_check(correction,case,refs,queue,entries,receipt,match,good,after,after_entries,correction["preview"]);add(STEPS[3])
    clarification=resolve(refs[4],case,"private-clarification");clarify_check(clarification,case,refs,correction);add(STEPS[4])
    ack=resolve(refs[5],case,"customer-ack");log=resolve(ack["observation"],case,"delivery-observation")
    same,other=observation_check(log,case,correction,entries);ack_check(ack,case,refs,clarification,log,ack["observation"]);add(STEPS[5])
    exp=case["expected"];view=customer_projection(case,case["scope"],p["customer"],True,ack)
    require(completed==set(exp["completed"]) and same==exp["additional_alerts_after_correction"] and other==exp["unrelated_deliveries_after_correction"]
            and exp["clarifications"]==1 and exp["original_receipt_unchanged"] and exp["other_receipt_unchanged"] and exp["other_alert_unchanged"] and exp["native_effect"] is False and view==exp["customer_projection"],"final result mismatch")
    require(resolve(i["receipt"],case,"collection-receipt")==receipt and resolve(i["other_receipt"],case,"collection-receipt")==other_receipt,"receipt changed")
    require(customer_projection(case,foreign["scope"],p["customer"],True,ack)==exp["public_or_foreign_projection"]=={}
            and customer_projection(case,case["scope"],foreign["principals"]["customer"],True,ack)=={}
            and customer_projection(case,case["scope"],p["customer"],False,ack)=={}
            and customer_projection(case,case["scope"],p["customer"],True,{**ack,"other_receipt":"PRIVATE","product":"PRIVATE"})==view
            and set(view)=={"receipt_ref","status"},"customer projection leak")
    negatives.append(denied(lambda:resolve(foreign["initial"]["receipt"],case,"collection-receipt"),"foreign receipt even if label matches"))
    negatives.append(denied(lambda:resolve({**refs[2],"sha256":"0"*64},case,"queue-match"),"wrong raw digest"))
    for label,altered in [("counter for other receipt",{**counter,"receipt":i["other_receipt"]}),("counter wrong event",{**counter,"event_ref":other_receipt["event_ref"]}),("collection not completed",{**counter,"completed_fixture":False})]:
        negatives.append(denied(lambda:counter_check(altered,case,refs[0],receipt),label))
    for label,altered in [("match missing link",{**match,"links":match["links"][:1]}),("different event",{**match,"links":[match["links"][0],{**match["links"][1],"event_ref":other_receipt["event_ref"]}]}),("match contains private field",{**match,"customer_name":"PRIVATE"})]:
        negatives.append(denied(lambda:match_check(altered,case,refs[0],i["current_queue"],queue,entries),label))
    for label,altered in [("select batch",{**good,"selection_mode":"batch","selected_entries":[i["repeat_alert"],i["other_alert"]]}),("suppress original alert",{**good,"selected_entries":[i["first_alert"]]}),("suppress unrelated alert",{**good,"selected_entries":[i["other_alert"]]}),("live effect forbidden",{**good,"actual_effect":True})]:
        negatives.append(denied(lambda:preview_check(altered,case,refs[0],i["current_queue"],refs[2],i["repeat_alert"]),label))
    for label,altered in [("wrong repeated ID",{**correction,"selected_alert_id":entries[2]["alert_id"]}),("replace original receipt",{**correction,"receipt":i["other_receipt"]}),("actual suppression",{**correction,"actual_effect":True})]:
        negatives.append(denied(lambda:correction_check(altered,case,refs,queue,entries,receipt,match,good,after,after_entries,correction["preview"]),label))
    negatives.append(denied(lambda:correction_check(correction,case,refs,queue,entries,receipt,match,good,{**after,"entries":[after["entries"][0],after["entries"][1],after["entries"][1]]},after_entries,correction["preview"]),"unrelated alert overwritten"))
    negatives.append(denied(lambda:correction_check(correction,case,refs,queue,entries,receipt,match,good,after,[after_entries[0],{**after_entries[1],"status":"retry-queued"},after_entries[2]],correction["preview"]),"repeat not suppressed"))
    for label,altered in [("wrong clarification recipient",{**clarification,"recipient":foreign["principals"]["customer"]}),("wrong clarification receipt",{**clarification,"receipt":i["other_receipt"]}),("real sending forbidden",{**clarification,"actual_send":True})]:
        negatives.append(denied(lambda:clarify_check(altered,case,refs,correction),label))
    extra=deepcopy(log);extra["events"].append({"delivery_ref":"DEL-EXTRA","alert_id":entries[1]["alert_id"],"event_ref":receipt["event_ref"],"receipt_ref":case["case_ref"],"minute":25})
    require(count_deliveries(extra,case["case_ref"])==1,"same-collection repeat counter broken")
    negatives.append(denied(lambda:observation_check(extra,case,correction,entries),"additional repeat after correction"))
    extra2=deepcopy(log);extra2["events"].append({"delivery_ref":"DEL-NEW-ID","alert_id":"UNEXPECTED-NEW-ID","event_ref":"NEW-EVENT","receipt_ref":case["case_ref"],"minute":26})
    require(count_deliveries(extra2,case["case_ref"])==1,"counter missed different alert ID for same collection")
    negatives.append(denied(lambda:observation_check(extra2,case,correction,entries),"additional new ID same collection"))
    negatives.append(denied(lambda:observation_check({**log,"events":log["events"][:-1]},case,correction,entries),"unrelated alert suppressed or observation absent"))
    priv=deepcopy(log);priv["events"][0]["product_name"]="PRIVATE"
    negatives.append(denied(lambda:observation_check(priv,case,correction,entries),"private field in reminder log"))
    for label,altered in [("customer reports repeat",{**ack,"further_repeat_reported":True}),("no resolution",{**ack,"resolved_fixture":False}),("wrong clarification",{**ack,"clarification":refs[0]}),("foreign customer",{**ack,"acknowledged_by":foreign["principals"]["customer"]})]:
        negatives.append(denied(lambda:ack_check(altered,case,refs,clarification,log,ack["observation"]),label))
    return {"id":case["id"],"retained_at_interruption":intr["retained"],"invalidated":intr["invalidated"],"blocked":intr["blocked"],"completed":STEPS,
            "additional_alerts_after_correction":same,"unrelated_deliveries_after_correction":other,"observation_window":[log["corrected_minute"],log["observed_through_minute"]],
            "one_private_clarification":True,"original_receipt_unchanged":True,"other_receipt_and_alert_unchanged":True,"customer_projection":view,"public_or_foreign_projection":{},"negative_checks":negatives,"native_effect":False}
def main():
    r=read("replay.json");pack=read("pack.json");mapping=r["decision_mapping"]
    require(len(mapping)==6 and r["native_effect"] is False and r["source_exception"]["pattern"]=="M14","mapping")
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
