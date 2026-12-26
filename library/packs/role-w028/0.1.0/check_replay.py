"""Inspect static fictional consent, slot and receipt evidence; not a grant or owner executor."""
from pathlib import Path
from datetime import date,time
from copy import deepcopy
import json
import hashlib

BASE=Path(__file__).resolve().parent
STEPS=[f"step-{i:02}" for i in range(1,7)]
ROLES=["social-worker","resident","intake-coordinator","social-worker","intake-coordinator","social-worker"]
PATTERNS=["M01","M07","M10","M25","M26","M37"]
GUARDS=[False,True,False,True,False,True]
NEEDS=[[],[STEPS[0]],[STEPS[0]],STEPS[1:3],[STEPS[3]],[STEPS[4]]]
BASE_FIELDS={"appointment_type","callback_window","preferred_contact_token","contact_method","no_voicemail"}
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
    require(ob["classification"]=="fictional_intake_fixture" and ob["scope"]==case["scope"] and ob["referral_ref"]==case["referral_ref"] and ob["kind"]==kind,"foreign scope, referral or kind")
    return ob
def keys(ob,*fields):require(set(ob)=={"classification","scope","referral_ref","kind",*fields},"unexpected or private field")
def refs_ok(ob,**expected):require(all(ob.get(k)==v for k,v in expected.items()),"exact reference/field mismatch")
def day(value):
    try:return date.fromisoformat(value)
    except (ValueError,TypeError) as exc:raise Rejected("invalid fictional date") from exc
def minute(value):
    try:t=time.fromisoformat(value)
    except (ValueError,TypeError) as exc:raise Rejected("invalid fictional time") from exc
    return t.hour*60+t.minute
def fields_check(fields,case):
    require(BASE_FIELDS<=set(fields)<=BASE_FIELDS|{"alternate_callback_token"},"unapproved, missing or restricted fields")
    require(fields["callback_window"]==case["initial"]["window"] and minute(fields["callback_window"][0])<minute(fields["callback_window"][1])
            and fields["no_voicemail"] is True and fields["contact_method"] in {"private-call","private-message"}
            and fields["preferred_contact_token"].startswith("MOCK-"),"invalid private contact constraints")
    if "alternate_callback_token" in fields:
        require(fields["alternate_callback_token"].startswith("MOCK-") and fields["alternate_callback_token"]!=fields["preferred_contact_token"],"invalid synthetic alternative")
def request_check(req,case,history):
    keys(req,"enquiry_code","named_desk","private_fields","restricted_file","recorded_by","date")
    i=case["initial"];p=case["principals"];refs_ok(req,enquiry_code=i["enquiry_code"],named_desk=i["named_desk"],restricted_file=i["restricted_file"],recorded_by=p["social-worker"])
    require(req["enquiry_code"].startswith("ANON-"),"non-anonymous enquiry")
    fields_check(req["private_fields"],case);day(req["date"])
    keys(history,"audience","history_marker")
    refs_ok(history,audience="social-worker-restricted-only",history_marker="FICTIONAL-RESTRICTED-HISTORY-PLACEHOLDER-NO-DETAILS")
def preview_check(preview,case,req_ref,values,rev):
    keys(preview,"request","revision","named_desk","purpose","fields","allow_slot_reference","prepared_by")
    refs_ok(preview,request=req_ref,revision=rev,named_desk=case["initial"]["named_desk"],purpose="this-intake-referral-only",fields=values,allow_slot_reference=True,prepared_by=case["principals"]["social-worker"])
    fields_check(preview["fields"],case)
def permission_check(perm,case,req,req_ref,preview_ref,preview,rev,as_of):
    keys(perm,"request","preview","revision","named_desk","purpose","approved_fields","allow_slot_reference","approved_by","date","expires_on","approved_fixture")
    refs_ok(perm,request=req_ref,preview=preview_ref,revision=rev,named_desk=case["initial"]["named_desk"],purpose="this-intake-referral-only",
            approved_fields=preview["fields"],allow_slot_reference=True,approved_by=case["principals"]["resident"],approved_fixture=True)
    fields_check(perm["approved_fields"],case)
    require(day(req["date"])<=day(perm["date"])<=day(as_of)<=day(perm["expires_on"]),"permission absent, future or expired")
def anonymous_projection(case,scope,principal,fixture_permission,req):
    if scope!=case["scope"] or principal!=case["principals"]["intake-coordinator"] or fixture_permission is not True:return {}
    return {"enquiry_code":req["enquiry_code"],"named_desk":req["named_desk"],"window":req["private_fields"]["callback_window"]}
def slot_check(slot,case,anon,rev,as_of):
    # Internal fixture wrapper carries correlation; payload has only anonymous code/window, not request/permission/contact/history.
    keys(slot,"enquiry_code","named_desk","window","slot_ref","revision","appointment_date","appointment_time","held_on","hold_valid_until","held_by","held_fixture","actual_hold")
    refs_ok(slot,**anon,revision=rev,held_by=case["principals"]["intake-coordinator"],held_fixture=True,actual_hold=False)
    require(slot["slot_ref"].startswith("MOCK-SLOT-") and minute(anon["window"][0])<=minute(slot["appointment_time"])<minute(anon["window"][1]),"slot outside agreed window")
    require(day(slot["held_on"])<=day(as_of)<=day(slot["hold_valid_until"]) and day(as_of)<=day(slot["appointment_date"]),"hold expired or appointment already past")
def revision_check(revision,case,refs,old,old_ref,oldpreview,current,currentpreview,kind):
    keys(revision,"request","prior_permission","prior_preview","new_preview","new_permission","reason","removed_fields","withdrawn_by","date","no_prior_transfer")
    refs_ok(revision,request=refs[0],prior_permission=old_ref,prior_preview=old["preview"],new_preview=current["preview"],new_permission=refs[1],
            reason=kind,withdrawn_by=case["principals"]["resident"],no_prior_transfer=True)
    require(day(old["date"])<day(revision["date"])<day(current["date"]) and current["revision"]==old["revision"]+1,"consent revision order")
    if kind=="narrowed":
        require(revision["removed_fields"]==["alternate_callback_token"] and "alternate_callback_token" in oldpreview["fields"]
                and currentpreview["fields"]=={k:v for k,v in oldpreview["fields"].items() if k!="alternate_callback_token"},"not exact smaller set without alternate callback")
    else:
        require(kind=="withdrawn-contact" and revision["removed_fields"]==["preferred_contact_token","contact_method"]
                and currentpreview["fields"]=={**oldpreview["fields"],"preferred_contact_token":current["approved_fields"]["preferred_contact_token"],"contact_method":current["approved_fields"]["contact_method"]}
                and current["approved_fields"]["preferred_contact_token"]!=old["approved_fields"]["preferred_contact_token"]
                and current["approved_fields"]["contact_method"]!=old["approved_fields"]["contact_method"],"withdrawn route reused or other fields changed")
def transfer_check(trans,case,refs,req,perm,preview,slot,slot_rev):
    keys(trans,"request_ref","enquiry_code","named_desk","purpose","permission","preview","slot","shared_fields","contact_limits","proposed_by","date","actual_transfer")
    fields=perm["approved_fields"]
    refs_ok(trans,request_ref=case["referral_ref"],enquiry_code=req["enquiry_code"],named_desk=perm["named_desk"],purpose=perm["purpose"],permission=refs[1],preview=perm["preview"],
            slot=refs[2],shared_fields=fields,contact_limits={"callback_window":fields["callback_window"],"contact_method":fields["contact_method"],"no_voicemail":True},
            proposed_by=case["principals"]["social-worker"],actual_transfer=False)
    require(trans["shared_fields"]==preview["fields"],"transfer exceeds exact approved preview")
    permission_check(perm,case,req,refs[0],trans["preview"],preview,perm["revision"],trans["date"])
    slot_check(slot,case,anonymous_projection(case,case["scope"],case["principals"]["intake-coordinator"],True,req),slot_rev,trans["date"])
def receipt_check(receipt,case,refs,trans,perm,slot):
    keys(receipt,"transfer","permission","slot","named_desk","appointment_date","appointment_time","contact_method","preferred_contact_token","callback_window","no_voicemail","desk_contact","accepted_by","accepted_fixture","date","actual_contact")
    fields=perm["approved_fields"]
    refs_ok(receipt,transfer=refs[3],permission=refs[1],slot=refs[2],named_desk=trans["named_desk"],appointment_date=slot["appointment_date"],appointment_time=slot["appointment_time"],
            contact_method=fields["contact_method"],preferred_contact_token=fields["preferred_contact_token"],callback_window=fields["callback_window"],no_voicemail=True,
            accepted_by=case["principals"]["intake-coordinator"],accepted_fixture=True,actual_contact=False)
    require(receipt["desk_contact"].startswith("MOCK-DESK-ROUTE-") and day(trans["date"])<=day(receipt["date"])<=day(perm["expires_on"]) and day(receipt["date"])<=day(slot["appointment_date"]),"invalid scoped intake receipt")
def confirm_check(confirm,case,refs,receipt,perm):
    keys(confirm,"receipt","permission","named_desk","appointment_date","appointment_time","contact_method","desk_contact","confirmed_by","recorded_by","confirmed_fixture","date","actual_contact")
    refs_ok(confirm,receipt=refs[4],permission=refs[1],named_desk=receipt["named_desk"],appointment_date=receipt["appointment_date"],appointment_time=receipt["appointment_time"],
            contact_method=receipt["contact_method"],desk_contact=receipt["desk_contact"],confirmed_by=case["principals"]["resident"],recorded_by=case["principals"]["social-worker"],confirmed_fixture=True,actual_contact=False)
    require(day(receipt["date"])<=day(confirm["date"])<=min(day(perm["expires_on"]),day(receipt["appointment_date"])),"confirmation date outside consent/appointment")
    return (day(confirm["date"])-day(perm["date"])).days
def intake_projection(case,scope,principal,fixture_permission,perm):
    if scope!=case["scope"] or principal!=case["principals"]["intake-coordinator"] or fixture_permission is not True:return {}
    fields_check(perm["approved_fields"],case)
    return dict(perm["approved_fields"])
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
    history=resolve(i["restricted_file"],case,"restricted-history-placeholder")
    req=resolve(refs[0],case,"intake-request");request_check(req,case,history);completed={STEPS[0]}
    def add(step):
        require(set(NEEDS[STEPS.index(step)])<=completed,"prerequisite missing")
        completed.add(step)
    anon=anonymous_projection(case,case["scope"],p["intake-coordinator"],True,req)
    require(anon==case["expected"]["anonymous_slot_projection"],"wrong anonymous projection")
    perm=resolve(refs[1],case,"resident-permission");preview=resolve(perm["preview"],case,"field-preview")
    slot=resolve(refs[2],case,"anonymous-slot");trans=resolve(refs[3],case,"transfer-envelope")
    negatives=[];initial_perm=perm;slot_rev=2 if kind=="outside-window" else 1
    if kind=="outside-window":
        preview_check(preview,case,refs[0],req["private_fields"],1);permission_check(perm,case,req,refs[0],perm["preview"],preview,1,perm["date"]);add(STEPS[1])
        bad=resolve(intr["rejected_artifact"],case,"anonymous-slot")
        require(bad["enquiry_code"]==anon["enquiry_code"] and bad["named_desk"]==anon["named_desk"] and bad["window"]==anon["window"] and not (minute(anon["window"][0])<=minute(bad["appointment_time"])<minute(anon["window"][1])),"invalid slot not evidenced")
        negatives.append(denied(lambda:slot_check(bad,case,anon,1,bad["held_on"]),"out-of-window slot"))
        negatives.append(denied(lambda:add(STEPS[3]),"transfer without valid slot"))
        require(intr["before"]==STEPS[2] and intr["owner"]=="intake-coordinator" and intr["invalidated"]==[] and intr["recovery_artifact"]==refs[2],"slot interruption mismatch")
    else:
        require(kind in {"narrowed","withdrawn-contact"},"unknown interruption")
        old_ref=intr["prior_permission"];old=resolve(old_ref,case,"resident-permission");oldpreview=resolve(old["preview"],case,"field-preview");initial_perm=old
        preview_check(oldpreview,case,refs[0],req["private_fields"],1)
        permission_check(old,case,req,refs[0],old["preview"],oldpreview,1,old["date"]);add(STEPS[1])
        slot_check(slot,case,anon,1,slot["held_on"]);add(STEPS[2])
        revision=resolve(intr["revision"],case,"permission-revision")
        preview_check(preview,case,refs[0],perm["approved_fields"],2)
        revision_check(revision,case,refs,old,old_ref,oldpreview,perm,preview,kind)
        require(day(slot["held_on"])<=day(revision["date"]),"slot not independently held before permission change")
        completed.remove(STEPS[1])
        bad=resolve(intr["rejected_artifact"],case,"transfer-envelope")
        require(bad["permission"]==old_ref and bad["preview"]==old["preview"] and bad["shared_fields"]==old["approved_fields"] and bad["slot"]==refs[2] and bad["date"]==revision["date"] and bad["actual_transfer"] is False,"stale transfer not evidenced")
        negatives.append(denied(lambda:add(STEPS[3]),"transfer without fresh permission"))
        negatives.append(denied(lambda:transfer_check(bad,case,refs,req,perm,preview,slot,slot_rev),"withdrawn prior permission/draft"))
        require(intr["before"]==STEPS[3] and intr["owner"]=="resident" and intr["invalidated"]==[STEPS[1]] and intr["recovery_artifact"]==refs[1],"permission interruption mismatch")
    require(set(intr["retained"])==completed and intr["blocked"]==STEPS[STEPS.index(intr["before"]):],"retained/blocked mismatch")
    if STEPS[1] not in completed:
        permission_check(perm,case,req,refs[0],perm["preview"],preview,2,perm["date"]);add(STEPS[1])
    if STEPS[2] not in completed:
        slot_check(slot,case,anon,slot_rev,slot["held_on"]);add(STEPS[2])
    transfer_check(trans,case,refs,req,perm,preview,slot,slot_rev);add(STEPS[3])
    receipt=resolve(refs[4],case,"intake-receipt");receipt_check(receipt,case,refs,trans,perm,slot);add(STEPS[4])
    confirm=resolve(refs[5],case,"resident-confirmation");days=confirm_check(confirm,case,refs,receipt,perm);add(STEPS[5])
    expected=case["expected"];projected=intake_projection(case,case["scope"],p["intake-coordinator"],True,perm)
    require(completed==set(expected["completed"]) and days==expected["days_from_effective_permission"] and projected==expected["approved_fields"] and expected["intake_accepted"] and expected["native_effect"] is False,"final outcome mismatch")
    require(intake_projection(case,foreign["scope"],p["intake-coordinator"],True,perm)==expected["foreign_or_public_projection"]=={}
            and intake_projection(case,case["scope"],foreign["principals"]["intake-coordinator"],True,perm)=={}
            and intake_projection(case,case["scope"],p["intake-coordinator"],False,perm)=={}
            and anonymous_projection(case,foreign["scope"],p["intake-coordinator"],True,req)=={}
            and anonymous_projection(case,case["scope"],p["intake-coordinator"],False,req)=={}
            and anonymous_projection(case,case["scope"],p["intake-coordinator"],True,{**req,"history_marker":"PRIVATE"})==anon
            and set(anon)=={"enquiry_code","named_desk","window"},"foreign or unapproved projection")
    negatives.append(denied(lambda:resolve(foreign["initial"]["restricted_file"],case,"restricted-history-placeholder"),"foreign scope despite possible same referral label"))
    negatives.append(denied(lambda:resolve({**refs[1],"sha256":"0"*64},case,"resident-permission"),"wrong permission raw hash"))
    for label,altered in [("wrong recipient",{**perm,"named_desk":"wrong-desk"}),("wrong purpose",{**perm,"purpose":"other-referral"}),("refused consent",{**perm,"approved_fixture":False}),("expired consent",{**perm,"expires_on":"2030-08-01"}),("wrong resident",{**perm,"approved_by":foreign["principals"]["resident"]}),("slot reference denied",{**perm,"allow_slot_reference":False}),("wrong preview pin",{**perm,"preview":refs[0]})]:
        negatives.append(denied(lambda:permission_check(altered,case,req,refs[0],perm["preview"],preview,perm["revision"],trans["date"]),label))
    for label,altered in [("slot outside window",{**slot,"appointment_time":"00:00"}),("foreign enquiry",{**slot,"enquiry_code":foreign["initial"]["enquiry_code"]}),("contact leaked to slot",{**slot,"preferred_contact_token":"PRIVATE"}),("expired anonymous hold",{**slot,"hold_valid_until":"2030-08-01"})]:
        negatives.append(denied(lambda:slot_check(altered,case,anon,slot_rev,trans["date"]),label))
    for label,altered in [("history included",{**trans,"shared_fields":{**projected,"restricted_file":i["restricted_file"]}}),("extra alternate contact",{**trans,"shared_fields":{**projected,"alternate_callback_token":"MOCK-UNAPPROVED"}}),
                          ("wrong desk",{**trans,"named_desk":"wrong-desk"}),("wrong scope slot",{**trans,"slot":refs[0]}),("voicemail enabled",{**trans,"contact_limits":{**trans["contact_limits"],"no_voicemail":False}}),
                          ("actual transfer forbidden",{**trans,"actual_transfer":True}),("unapproved contact method",{**trans,"shared_fields":{**projected,"contact_method":"wrong"}})]:
        negatives.append(denied(lambda:transfer_check(altered,case,refs,req,perm,preview,slot,slot_rev),label))
    for label,altered in [("intake refused",{**receipt,"accepted_fixture":False}),("receipt wrong contact token",{**receipt,"preferred_contact_token":"MOCK-WRONG"}),("receipt wrong appointment",{**receipt,"appointment_time":"00:00"}),("receipt permits voicemail",{**receipt,"no_voicemail":False}),("actual contact",{**receipt,"actual_contact":True})]:
        negatives.append(denied(lambda:receipt_check(altered,case,refs,trans,perm,slot),label))
    for label,altered in [("resident refuses appointment",{**confirm,"confirmed_fixture":False}),("wrong desk contact",{**confirm,"desk_contact":"wrong"}),("wrong method",{**confirm,"contact_method":"wrong"}),("confirmation predates acceptance",{**confirm,"date":"2030-08-01"}),("foreign resident",{**confirm,"confirmed_by":foreign["principals"]["resident"]})]:
        negatives.append(denied(lambda:confirm_check(altered,case,refs,receipt,perm),label))
    return {"id":case["id"],"retained_at_interruption":intr["retained"],"invalidated":intr["invalidated"],"blocked":intr["blocked"],"completed":STEPS,
            "days_from_effective_permission":days,"days_from_initial_permission":(day(confirm["date"])-day(initial_perm["date"])).days,"approved_transfer_fields":list(projected),
            "anonymous_slot_projection":anon,"public_or_foreign_projection":{},"negative_checks":negatives,"native_effect":False}
def main():
    r=read("replay.json");pack=read("pack.json");mapping=r["decision_mapping"]
    require(len(mapping)==6 and r["native_effect"] is False and r["source_exception"]["pattern"]=="M07","mapping")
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
