"""Manually invoked local W022 fictional records checker; no call, grant, booking or native executor."""
from pathlib import Path, PurePosixPath
from copy import deepcopy
from hashlib import sha256
from datetime import date
import json
import re

ROOT=Path(__file__).parent
STEPS=[f"step-{i:02}" for i in range(1,6)]
COMMON={"classification","scope","referral_ref","kind"}
FIELDS={
 "referral-receipt":COMMON|{"receipt_revision","receipt_date","destination_service","receipt_ref"},
 "intake-acknowledgment":COMMON|{"ack_revision","receipt","destination_service","desk","extension_token","expected_call_date","accepted_by"},
 "callback-choice":COMMON|{"consent_revision","chosen_by","channel_token","allow_message","message_policy"},
 "call-plan":COMMON|{"plan_revision","referral_receipt","intake_acknowledgment","callback_choice","desk","extension_token",
                    "expected_call_date","channel_token","allow_message","message_policy","followup_contact","followup_principal","agreed_by"}}
AUDIENCES={"family-physician":"practice-coordination","patient":"own-plan","intake-coordinator":"intake-scheduling","practice-contact":"missed-call-followup"}


def same_scope(record,f):
    return record.get("scope")==f["scope"] and record.get("referral_ref")==f["referral_ref"]


def artifact(ref):
    if not isinstance(ref,dict) or set(ref)!={"path","sha256"} or not isinstance(ref["path"],str):
        return None
    rel=PurePosixPath(ref["path"])
    if len(rel.parts)!=2 or rel.parts[0]!="fixtures" or not re.fullmatch(r"[a-z0-9-]+\.json",rel.name):
        return None
    target=ROOT/rel
    if target.is_symlink() or target.parent.is_symlink() or not target.is_file():return None
    raw=target.read_bytes()
    if sha256(raw).hexdigest()!=ref["sha256"]:return None
    try:v=json.loads(raw)
    except (ValueError,UnicodeError):return None
    return v if isinstance(v,dict) and v.get("classification")=="fictional_admin_coordination_only" and set(v)==FIELDS.get(v.get("kind")) else None


def parse_date(x):
    try:
        return date.fromisoformat(x) if isinstance(x,str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}",x) else None
    except ValueError:return None


def record(ref,f,kind):
    v=artifact(ref)
    return v if v and v.get("kind")==kind and same_scope(v,f) else None


def receipt(ref,f):
    v=record(ref,f,"referral-receipt")
    if not v:return None
    return v if (v["receipt_revision"]==1 and parse_date(v["receipt_date"]) and v["receipt_date"]==f["initial"]["receipt_date"]
                 and v["destination_service"]==f["initial"]["destination_service"] and v["receipt_ref"]==f["scope"]+":receipt") else None


def intake(ref,f,rec,rev):
    v=record(ref,f,"intake-acknowledgment");original=receipt(rec,f)
    if not v or not original:return None
    received=parse_date(original["receipt_date"]);expected=parse_date(v["expected_call_date"])
    return v if (v["ack_revision"]==rev and v["receipt"]==rec and v["destination_service"]==original["destination_service"]
                 and v["accepted_by"]==f["principals"]["intake-coordinator"] and bool(v["desk"])
                 and isinstance(v["extension_token"],str) and v["extension_token"].startswith("MOCK-EXT-")
                 and expected and received<=expected) else None


def consent(ref,f,rev):
    v=record(ref,f,"callback-choice")
    return v if (v and v["consent_revision"]==rev and v["chosen_by"]==f["principals"]["patient"]
                 and isinstance(v["channel_token"],str) and v["channel_token"].startswith("private-callback-")
                 and type(v["allow_message"]) is bool and v["message_policy"]==("generic-callback-only" if v["allow_message"] else "no-message")) else None


def call_plan(ref,f,receipt_ref,ack_ref,consent_ref,intake_rev,consent_rev):
    v=record(ref,f,"call-plan")
    ack=intake(ack_ref,f,receipt_ref,intake_rev);choice=consent(consent_ref,f,consent_rev)
    if not v or not ack or not choice:return None
    valid=(v["plan_revision"]==1 and v["referral_receipt"]==receipt_ref and v["intake_acknowledgment"]==ack_ref
           and v["callback_choice"]==consent_ref and all(v[k]==ack[k] for k in ("desk","extension_token","expected_call_date"))
           and all(v[k]==choice[k] for k in ("channel_token","allow_message","message_policy"))
           and v["followup_principal"]==f["principals"]["practice-contact"] and bool(v["followup_contact"])
           and v["agreed_by"]==[f["principals"]["family-physician"],f["principals"]["intake-coordinator"]])
    return v if valid else None


def replay(scenario,f,mapping,phase):
    e=f["evidence_before_interruption"] if phase=="initial" else f["interruption"]["held_evidence"] if phase=="held" else f["evidence"]
    rec=f["recovery"];irev=rec["intake_revision"] if phase=="recovered" else 1;crev=rec["consent_revision"] if phase=="recovered" else 1
    done=[];payloads={};days=None
    for step in scenario["steps"]:
        key=step["id"];evidence=e.get(key,{})
        revision=irev if key=="step-02" else crev if key=="step-03" else 1
        if (not set(step["needs"])<=set(done) or step["scope"]!=f["scope"] or not same_scope(evidence,f)
                or evidence.get("fictional") is not True or evidence.get("role")!=step["role"]
                or evidence.get("principal")!=f["principals"][step["role"]]
                or type(evidence.get("evidence_revision")) is not int or evidence["evidence_revision"]!=revision
                or (mapping[key]["source_guard"] and evidence.get("confirmed") is not True)):continue
        p=evidence.get("payload",{})
        if key=="step-01":
            v=receipt(p.get("receipt"),f)
            valid=(v is not None and p.get("matched_receipt_date")==v["receipt_date"] and p.get("matched_destination")==v["destination_service"])
        elif key=="step-02":
            valid=p.get("withdrawn") is False and intake(p.get("acknowledgment"),f,payloads["step-01"]["receipt"],irev) is not None
        elif key=="step-03":
            valid=p.get("revoked") is False and consent(p.get("callback_choice"),f,crev) is not None
        elif key=="step-04":
            if phase!="recovered":continue
            receipt_ref=payloads["step-01"]["receipt"];ack_ref=payloads["step-02"]["acknowledgment"];choice_ref=payloads["step-03"]["callback_choice"]
            plan=call_plan(p.get("call_plan"),f,receipt_ref,ack_ref,choice_ref,irev,crev)
            desk=p.get("desk_verification",{});fallback=p.get("followup_acceptance",{})
            valid=(plan is not None and p.get("no_call_or_booking_effect") is True and desk==rec["desk_verification"]
                   and same_scope(desk,f) and desk.get("classification")=="fictional_desk_verification"
                   and desk.get("intake_acknowledgment")==ack_ref and desk.get("ack_revision")==irev
                   and desk.get("desk")==plan["desk"] and desk.get("extension_token")==plan["extension_token"]
                   and desk.get("verified_by")==f["principals"]["intake-coordinator"]
                   and desk.get("booking_desk_verified_fixture") is True and desk.get("actual_call_made") is False
                   and fallback==rec["fallback_acceptance"] and same_scope(fallback,f)
                   and fallback.get("classification")=="fictional_followup_acceptance"
                   and fallback.get("principal")==f["principals"]["practice-contact"]
                   and fallback.get("display_contact")==plan["followup_contact"] and fallback.get("accepted_fixture") is True
                   and fallback.get("plan_revision")==1 and fallback.get("responsibility")=="follow-up-if-call-missed")
        else:
            plan=artifact(payloads["step-04"]["call_plan"]);orig=artifact(payloads["step-01"]["receipt"])
            when=parse_date(p.get("confirmation_date"));start=parse_date(orig["receipt_date"]);future=parse_date(plan["expected_call_date"])
            expected={k:plan[k] for k in ("desk","extension_token","expected_call_date","followup_contact","channel_token","allow_message")}
            valid=(p.get("call_plan")==payloads["step-04"]["call_plan"] and p.get("readback")==expected
                   and p.get("accepted_fixture") is True and p.get("actual_call_or_booking_confirmed") is False
                   and when is not None and start<=when<=future)
            if valid:days=(when-start).days
        if valid:done.append(key);payloads[key]=p
    return {"completed":done,"blocked":[k for k in STEPS if k not in done],"phase":phase,
            "days_from_referral_receipt_to_confirmation":days if "step-05" in done else None,"native_effect":False}


def project(f,state,principal,scope,ref,revision,audience):
    """Local allowlist on a fictional plan; not a policy engine or real permission."""
    policy=f["projection_policy"]
    if (scope,ref,revision)!=(f["scope"],f["referral_ref"],1) or (scope,ref,revision)!=(policy["scope"],policy["referral_ref"],policy["plan_revision"]):
        return {}
    roles=[role for role,p in f["principals"].items() if p==principal]
    if len(roles)!=1 or AUDIENCES.get(roles[0])!=audience:return {}
    grants=[g for g in policy["grants"] if g.get("principal")==principal and g.get("audience")==audience and g.get("allowed") is True]
    if len(grants)!=1 or state.get("phase")!="recovered" or "step-04" not in state["completed"]:return {}
    e=f["evidence"];rec=f["recovery"]
    if e["step-03"]["payload"]["revoked"] is not False or e["step-02"]["payload"]["withdrawn"] is not False:return {}
    p=call_plan(e["step-04"]["payload"]["call_plan"],f,e["step-01"]["payload"]["receipt"],e["step-02"]["payload"]["acknowledgment"],e["step-03"]["payload"]["callback_choice"],rec["intake_revision"],rec["consent_revision"])
    if not p:return {}
    if audience=="intake-scheduling":
        fields=("referral_ref","desk","extension_token","expected_call_date","channel_token","allow_message","message_policy")
    elif audience=="missed-call-followup":
        fields=("referral_ref","expected_call_date","followup_contact")
    else:
        fields=("referral_ref","desk","extension_token","expected_call_date","channel_token","allow_message","message_policy","followup_contact")
    return {k:p[k] for k in fields}


def message_preview(f,state,principal,scope,ref,revision):
    """Only an allowed generic neutral fixture message; never send it."""
    p=project(f,state,principal,scope,ref,revision,"intake-scheduling")
    return "Fictional generic callback reminder." if p.get("allow_message") is True and p.get("message_policy")=="generic-callback-only" else None


def main():
    data=json.loads((ROOT/"replay.json").read_text());pack=json.loads((ROOT/"pack.json").read_text())
    scenarios={s["id"]:s for s in pack["models"][0]["scenarios"]};mapping={s["local_step"]:s for s in data["decision_mapping"]}
    fixtures=data["scenarios"];checks=0;results=[]
    assert set(scenarios)=={f["scenario"] for f in fixtures} and len({f["scope"] for f in fixtures})==3
    assert fixtures[0]["referral_ref"]==fixtures[2]["referral_ref"] and fixtures[0]["scope"]!=fixtures[2]["scope"];checks+=2
    for f in fixtures:
        s=scenarios[f["scenario"]];scope,ref=f["scope"],f["referral_ref"]
        other=fixtures[2] if f["scenario"]=="original" else fixtures[0]
        def run(phase,fixture=f):return replay(s,fixture,mapping,phase)
        for step in s["steps"]:
            md=mapping[step["id"]];assert step["pattern_ref"]=="pattern:"+md["pattern"] and step["needs"]==md["needs"];checks+=1
        assert run("initial")["completed"]==f["interruption"]["expected_historical"]
        held=run("held")
        assert held["completed"]==f["interruption"]["expected_current"] and held["blocked"]==f["interruption"]["expected_blocked"]
        assert held["days_from_referral_receipt_to_confirmation"] is None
        if f["scenario"]=="original":
            assert f["interruption"]["held_evidence"]["step-02"]["payload"]["withdrawn"] is True
            assert f["evidence"]["step-03"]==f["evidence_before_interruption"]["step-03"]
            assert artifact(f["evidence"]["step-02"]["payload"]["acknowledgment"])["extension_token"]!=artifact(f["evidence_before_interruption"]["step-02"]["payload"]["acknowledgment"])["extension_token"]
        elif f["scenario"]=="transfer":
            assert "step-02" not in f["interruption"]["held_evidence"]
            assert f["evidence"]["step-03"]==f["evidence_before_interruption"]["step-03"]
        else:
            assert f["interruption"]["held_evidence"]["step-03"]["payload"]["revoked"] is True
            assert f["evidence"]["step-02"]==f["evidence_before_interruption"]["step-02"]
            assert artifact(f["evidence"]["step-03"]["payload"]["callback_choice"])["allow_message"] is False
            assert artifact(f["evidence_before_interruption"]["step-03"]["payload"]["callback_choice"])["allow_message"] is True
        result=run("recovered")
        assert result["completed"]==f["expected_after_recovery"]["completed"] and not result["blocked"]
        assert result["days_from_referral_receipt_to_confirmation"]==f["expected_after_recovery"]["days_from_referral_receipt_to_confirmation"]
        plan=artifact(f["evidence"]["step-04"]["payload"]["call_plan"])
        assert all(plan[k]==f["expected_after_recovery"][k] for k in ("desk","expected_call_date","followup_contact"))
        checks+=7
        for step in STEPS:
            for field,bad in [("scope","wrong-scope"),("referral_ref","wrong-number"),("principal","unassigned"),("role","wrong-role"),("evidence_revision",99),("fictional",False)]:
                changed=deepcopy(f);changed["evidence"][step][field]=bad
                assert step in run("recovered",changed)["blocked"];checks+=1
            if mapping[step]["source_guard"]:
                changed=deepcopy(f);changed["evidence"][step]["confirmed"]=False
                assert step in run("recovered",changed)["blocked"];checks+=1
        for key,field in [("step-01","receipt"),("step-02","acknowledgment"),("step-03","callback_choice"),("step-04","call_plan")]:
            valid=f["evidence"][key]["payload"][field]
            for bad in [{"path":"../pack.json","sha256":"0"*64},{"path":valid["path"],"sha256":"0"*64},other["evidence"][key]["payload"][field]]:
                changed=deepcopy(f);changed["evidence"][key]["payload"][field]=bad
                assert key in run("recovered",changed)["blocked"];checks+=1
        for key,field in [("step-02","withdrawn"),("step-03","revoked")]:
            changed=deepcopy(f);changed["evidence"][key]["payload"][field]=True
            assert key in run("recovered",changed)["blocked"] and "step-04" in run("recovered",changed)["blocked"];checks+=1
        if f["scenario"] in ("original","correction"):
            key,field=("step-02","acknowledgment") if f["scenario"]=="original" else ("step-03","callback_choice")
            changed=deepcopy(f);changed["evidence"][key]["payload"][field]=f["evidence_before_interruption"][key]["payload"][field]
            assert key in run("recovered",changed)["blocked"];checks+=1
        for field,bad in [("scope","wrong-scope"),("referral_ref","wrong-ref"),("ack_revision",99),("extension_token","MOCK-EXT-RETIRED"),("verified_by","unassigned"),("booking_desk_verified_fixture",False),("actual_call_made",True)]:
            changed=deepcopy(f);changed["recovery"]["desk_verification"][field]=bad;changed["evidence"]["step-04"]["payload"]["desk_verification"][field]=bad
            assert "step-04" in run("recovered",changed)["blocked"];checks+=1
        for field,bad in [("scope","wrong-scope"),("referral_ref","wrong-ref"),("principal","unassigned"),("accepted_fixture",False),("plan_revision",2),("display_contact","wrong-contact")]:
            changed=deepcopy(f);changed["recovery"]["fallback_acceptance"][field]=bad;changed["evidence"]["step-04"]["payload"]["followup_acceptance"][field]=bad
            assert "step-04" in run("recovered",changed)["blocked"];checks+=1
        for field,bad in [("desk","wrong-desk"),("extension_token","MOCK-EXT-WRONG"),("expected_call_date","2031-01-01"),("followup_contact","wrong-fallback"),("channel_token","wrong-channel"),("allow_message",not plan["allow_message"])]:
            changed=deepcopy(f);changed["evidence"]["step-05"]["payload"]["readback"][field]=bad
            assert "step-05" in run("recovered",changed)["blocked"];checks+=1
        for bad in ("2030-00-01","2029-12-31","2031-01-01"):
            changed=deepcopy(f);changed["evidence"]["step-05"]["payload"]["confirmation_date"]=bad
            assert run("recovered",changed)["days_from_referral_receipt_to_confirmation"] is None;checks+=1
        changed=deepcopy(f);changed["evidence"]["step-05"]["payload"]["confirmation_date"]=f["initial"]["receipt_date"]
        assert run("recovered",changed)["days_from_referral_receipt_to_confirmation"]==0;checks+=1
        # Scheduling projections contain no referral reason or restricted record. The exact principal is distinct from role label.
        for role,principal in f["principals"].items():
            aud=AUDIENCES[role];view=project(f,result,principal,scope,ref,1,aud)
            assert view.get("referral_ref")==ref and "reason" not in json.dumps(view).lower() and "restricted" not in json.dumps(view).lower()
            assert project(f,held,principal,scope,ref,1,aud)=={}
            assert project(f,result,principal,other["scope"],ref,1,aud)=={}
            assert project(f,result,principal,scope,"wrong-ref",1,aud)=={}
            assert project(f,result,principal,scope,ref,2,aud)=={}
            assert project(f,result,role,scope,ref,1,aud)=={}
            changed=deepcopy(f);next(g for g in changed["projection_policy"]["grants"] if g["principal"]==principal)["allowed"]=False
            assert project(changed,result,principal,scope,ref,1,aud)=={}
            changed=deepcopy(f);changed["evidence"]["step-03"]["payload"]["revoked"]=True
            assert project(changed,result,principal,scope,ref,1,aud)=={}
            checks+=8
        intake_principal=f["principals"]["intake-coordinator"]
        assert bool(message_preview(f,result,intake_principal,scope,ref,1))==plan["allow_message"]
        assert message_preview(f,held,intake_principal,scope,ref,1) is None
        changed=deepcopy(f);changed["evidence"]["step-03"]["payload"]["revoked"]=True
        assert message_preview(changed,result,intake_principal,scope,ref,1) is None
        fallback=project(f,result,f["principals"]["practice-contact"],scope,ref,1,"missed-call-followup")
        assert set(fallback)=={"referral_ref","expected_call_date","followup_contact"}
        assert project(f,result,"public",scope,ref,1,"intake-scheduling")=={}
        assert project(f,result,other["principals"]["intake-coordinator"],scope,ref,1,"intake-scheduling")=={}
        checks+=6
        results.append({"scenario":f["scenario"],"held":held["completed"],"desk":plan["desk"],"expected_call_date":plan["expected_call_date"],"followup_contact":plan["followup_contact"],"allow_message":plan["allow_message"],**result})
    print(json.dumps({"assignment":"R022","fixture_checks":checks,"scenarios":len(results),"status":"pass","native_effect":False,"results":results},indent=2))


if __name__=="__main__":main()
