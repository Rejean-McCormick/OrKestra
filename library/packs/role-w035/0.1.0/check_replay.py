"""Read-only R035-specific fictional evidence checks, not a workflow engine, routing or security service."""
import copy
import datetime
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).parent
STEPS=tuple(f"step-{n:02}" for n in range(1,7))
GUARDS={"step-04","step-05","step-06"}
GATE_FIELDS={"id","label","kind","schematic_point"}
FIELD_FIELDS={"ref","revision","scope","gate","observed_open_at","verified_access_at","observed_status","gate_access_confirmed","observer_role","source_record"}
MARKER_FIELDS={"ref","revision","scope","gate_id","label","schematic_point","kind","source_record","sha256"}
NOTICE_FIELDS={"fictional","notice_ref","revision","audience","context","gate","observed_open_at","verified_access_at","field_ref","field_revision","status","delivery_marker"}
MARKER_PROJECTION={"ref","revision","gate_id","label","schematic_point","sha256"}


def stamp(value):
    t=datetime.datetime.fromisoformat(value)
    if t.tzinfo is None:
        raise ValueError("Fictional timestamps require explicit offset")
    return t


def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def elapsed_minutes(start,end):
    seconds=(stamp(end)-stamp(start)).total_seconds()
    if seconds<0 or seconds%60!=0:
        return None
    return int(seconds//60)


def gate_valid(g):
    return set(g)==GATE_FIELDS and all(isinstance(v,str) and v for v in g.values())


def field_valid(field,scope,gate,ticket):
    return (set(field)==FIELD_FIELDS and field["scope"]==scope and gate_valid(field["gate"]) and field["gate"]==gate and
            type(field["revision"]) is int and field["revision"]>=1 and bool(field["source_record"]) and
            field["observed_status"]=="open" and field["gate_access_confirmed"] is True and
            field["observer_role"]=="site-supervisor" and
            stamp(ticket["reported_at"])<=stamp(field["observed_open_at"])<=stamp(field["verified_access_at"]))


def marker_digest_valid(marker):
    return set(marker)==MARKER_FIELDS and marker["sha256"]==digest({k:v for k,v in marker.items() if k!="sha256"})


def marker_valid(marker,scope,gate,field):
    return (marker_digest_valid(marker) and marker["scope"]==scope and
            (marker["gate_id"],marker["label"],marker["kind"],marker["schematic_point"])==(gate["id"],gate["label"],"delivery",gate["schematic_point"]) and
            marker["source_record"]==field["source_record"] and type(marker["revision"]) is int and marker["revision"]>=1)


def notice_matches(notice,scope,audience,context,gate,field,marker):
    return (set(notice)==NOTICE_FIELDS and notice["fictional"] is True and bool(notice["notice_ref"]) and
            type(notice["revision"]) is int and notice["revision"]==2 and
            notice["audience"]==audience and notice["context"]==context and
            notice["gate"]=={"id":gate["id"],"label":gate["label"]} and
            notice["observed_open_at"]==field["observed_open_at"] and notice["verified_access_at"]==field["verified_access_at"] and
            notice["field_ref"]==field["ref"] and notice["field_revision"]==field["revision"] and
            notice["status"]=="open-confirmed-candidate" and
            notice["delivery_marker"]=={k:marker[k] for k in MARKER_PROJECTION} and marker_valid(marker,scope,gate,field))


def reader_valid(reader,scope,audience,notice,prepared_at):
    return (reader=={"scope":scope,"audience":audience,"notice_ref":notice["notice_ref"],"notice_revision":notice["revision"],
                    "notice_sha256":digest(notice),"reader_role":"vendor","seen_at":reader.get("seen_at"),
                    "actual_read_authorized":False,"native_effect":False} and
            isinstance(reader["seen_at"],str) and stamp(reader["seen_at"])>=stamp(prepared_at))


def inspect_case(scenario,f,recovered):
    """Inspect this role's known record types; local completion is not owner acceptance."""
    done=[]
    scope=f["scope"];audience=f["audience"];context=f["context"];initial=f["initial"];ev=f["evidence"]
    gate=initial["target_gate"];other=initial["other_gate"];ticket=initial["ticket"];permit=initial["permit"]
    initial_field=ev["step-03"]["body"]["field"];field=initial_field
    old_marker=initial["map_preview"];marker=old_marker
    old_reader=initial["reader_request"];reader=old_reader
    rec=f["interruption"]["recovery_evidence"];kind={"original":"map","transfer":"scope","correction":"field"}[f["scenario"]]
    valid_rec=(recovered and rec.get("fictional") is True and rec.get("scope")==scope and rec.get("version")=="fixture-v2" and rec.get("kind")==kind)
    if valid_rec and kind=="map":
        fixed=rec.get("corrected_marker",{})
        valid_rec=(rec.get("reviewed_by")=="municipal-project-coordinator" and rec.get("requested_from")=="site-supervisor" and
                   rec.get("supervisor_confirmed") is True and rec.get("preview_rebuilt") is True and
                   marker_digest_valid(old_marker) and old_marker["scope"]==scope and
                   old_marker["gate_id"]==other["id"] and old_marker["kind"]=="pedestrian" and
                   old_marker["schematic_point"]==other["schematic_point"] and rec.get("old_marker_sha256")==old_marker["sha256"] and
                   rec.get("affected_gate")==gate["id"] and rec.get("correction_source")==field["source_record"] and
                   marker_valid(fixed,scope,gate,field) and fixed["ref"]==old_marker["ref"] and
                   fixed["revision"]==old_marker["revision"]+1 and fixed["sha256"]!=old_marker["sha256"])
        if valid_rec:marker=fixed
    elif valid_rec and kind=="scope":
        corrected=rec.get("corrected_request",{})
        prepared=ev["step-05"]["body"]["prepared_at"];notice=ev["step-05"]["body"]["notice"]
        valid_rec=(rec.get("reviewed_by")=="municipal-project-coordinator" and rec.get("rejected_request")==old_reader and
                   old_reader["scope"]!=scope and old_reader["audience"]!=audience and
                   rec.get("wrong_scope_payload_returned") is False and rec.get("reviewed_same_scope") is True and
                   reader_valid(corrected,scope,audience,notice,prepared))
        if valid_rec:reader=corrected
    elif valid_rec and kind=="field":
        revised=rec.get("corrected_field",{});fixed=rec.get("corrected_marker",{})
        valid_rec=(rec.get("reviewed_by")=="site-supervisor" and rec.get("withdrawn_for_target") is True and
                   rec.get("old_field")==initial_field and field_valid(initial_field,scope,other,ticket) and
                   initial_field["gate"]["id"]!=gate["id"] and rec.get("unchanged_permit_ref")==permit["ref"] and
                   field_valid(revised,scope,gate,ticket) and revised["ref"]==initial_field["ref"] and
                   revised["revision"]==initial_field["revision"]+1 and revised["source_record"]!=initial_field["source_record"] and
                   stamp(revised["verified_access_at"])>stamp(initial_field["verified_access_at"]) and
                   marker_digest_valid(old_marker) and rec.get("old_marker_sha256")==old_marker["sha256"] and
                   marker_valid(fixed,scope,gate,revised) and fixed["ref"]==old_marker["ref"] and fixed["revision"]==old_marker["revision"]+1)
        if valid_rec:field=revised;marker=fixed
    for st in scenario["steps"]:
        sid=st["id"];record=ev[sid];body=record["body"]
        if not set(st["needs"])<=set(done):continue
        if (record.get("fictional") is not True or record.get("scope")!=scope or record.get("version")!="fixture-v1" or
            record.get("actor")!=st["role"] or record.get("step")!=sid or st["scope"]!=scope):continue
        if sid in GUARDS and body.get("guard_reviewed") is not True:continue
        if sid==f["interruption"]["before"] and not valid_rec:continue
        valid=False
        if sid=="step-01":
            valid=(gate_valid(gate) and gate["kind"]=="delivery" and gate_valid(other) and gate["id"]!=other["id"] and
                   gate["schematic_point"]!=other["schematic_point"] and body["ticket"]==ticket and ticket["scope"]==scope and
                   ticket["gate_id"]==gate["id"] and ticket["reporter_role"]=="vendor" and
                   ticket["reported_status"]=="locked" and initial["listed_status"]==ticket["listed_status"]=="closed-pending-field-report" and
                   initial["closed_notice_candidate"]=={"fictional":True,"scope":scope,"notice_ref":ev["step-05"]["body"]["notice"]["notice_ref"],
                       "revision":1,"gate_id":gate["id"],"status":"closed-pending-field-report","publication_authorized":False})
        elif sid=="step-02":
            valid=(body["permit"]==permit and permit["scope"]==scope and permit["gate"]==gate and
                   permit["decision"]=="authorized-reopening" and permit["issuer_role"]=="permit-clerk" and
                   permit["source_checked"] is True and permit["revision"]==1 and stamp(permit["authorized_at"])<=stamp(ticket["reported_at"]))
        elif sid=="step-03":
            # The correction variant explicitly retains the other-gate observation as historical evidence, never target access.
            valid=field_valid(initial_field,scope,other if kind=="field" else gate,ticket) and initial_field["revision"]==1
        elif sid=="step-04":
            expected={"permit_ref":permit["ref"],"permit_revision":permit["revision"],"field_ref":field["ref"],"field_revision":field["revision"],
                      "gate_id":gate["id"],"authorized_at":permit["authorized_at"],"observed_open_at":field["observed_open_at"],
                      "verified_access_at":field["verified_access_at"],"authorization_is_not_observation":True}
            valid=(permit["gate"]==field["gate"]==gate and field_valid(field,scope,gate,ticket) and
                   stamp(permit["authorized_at"])<stamp(field["observed_open_at"]) and body["timeline"]==expected)
        elif sid=="step-05":
            notice=body["notice"];prepared=body["prepared_at"]
            valid=(notice_matches(notice,scope,audience,context,gate,field,marker) and
                   stamp(prepared)>=stamp(field["verified_access_at"]) and body["vendor_view"]==reader and
                   reader_valid(reader,scope,audience,notice,prepared) and body["publication_authorized"] is False)
        elif sid=="step-06":
            notice=ev["step-05"]["body"]["notice"];ack=body["vendor_confirmation"]
            valid=(ack=={"scope":scope,"role":"vendor","notice_ref":notice["notice_ref"],"notice_revision":notice["revision"],"notice_sha256":digest(notice),
                         "gate_id":gate["id"],"marker_ref":marker["ref"],"marker_revision":marker["revision"],"usable":True,
                         "acknowledged_at":ack.get("acknowledged_at"),"actual_delivery":False} and
                   isinstance(ack["acknowledged_at"],str) and stamp(ack["acknowledged_at"])>=stamp(reader["seen_at"]))
        if valid:done.append(sid)
    retained=f["interruption"]["retained_independent_evidence"]
    independent_ok=(retained["permit"]==permit and retained["ticket_ref"]==ticket["ref"] and retained["field_history"]==initial_field)
    metric=elapsed_minutes(field["verified_access_at"],reader["seen_at"]) if "step-05" in done else None
    return {"completed":done,"blocked":[s for s in STEPS if s not in done],"independent_retained":independent_ok,
            "notice_eligible":"step-05" in done,"metric_minutes":metric,"vendor_confirmation":"step-06" in done,
            "gate_id":gate["id"],"field_revision":field["revision"],"marker_revision":marker["revision"],
            "native_effect":False,"publication_authorized":False}


def main():
    pack=json.loads((ROOT/"pack.json").read_text());replay=json.loads((ROOT/"replay.json").read_text())
    scenarios={s["id"]:s for s in pack["models"][0]["scenarios"]};count=0
    def check(ok):
        nonlocal count
        if not ok:raise AssertionError(f"R035 assertion group {count+1} failed")
        count+=1
    def negative(s,f,transform,blocked,notice_blocked=True):
        bad=copy.deepcopy(f);transform(bad);result=inspect_case(s,bad,True)
        check(blocked in result["blocked"] and "step-06" in result["blocked"] and
              (not notice_blocked or (not result["notice_eligible"] and result["metric_minutes"] is None)))
    check(set(scenarios)=={"original","transfer","correction"})
    check(len({f["scope"] for f in replay["scenarios"]})==3)
    check(replay["projection"]["public_release_authorized"] is False)
    for f in replay["scenarios"]:
        s=scenarios[f["scenario"]]
        check([st["id"] for st in s["steps"]]==list(STEPS))
        check({x["local_step"] for x in replay["decision_mapping"] if x["source_guard"]}==GUARDS)
        before=inspect_case(s,f,False);after=inspect_case(s,f,True)
        check(all(before[k]==v for k,v in f["expected_before_recovery"].items()))
        check(all(after[k]==v for k,v in f["expected_after_recovery"].items()))
        check(set(before["completed"])<=set(after["completed"]) and before["independent_retained"] and after["independent_retained"])
        check(not after["publication_authorized"] and not after["native_effect"])
        check(after["metric_minutes"] is not None and after["metric_minutes"]>=0)
        target=f["interruption"]["before"]
        for key,value in [("scope","fiction-other"),("version","stale"),("actor","resident"),("fictional",False)]:
            negative(s,f,lambda x,k=key,v=value:x["evidence"][target].update({k:v}),target)
        for key,value in [("scope","fiction-other"),("version","stale"),("kind","other"),("fictional",False)]:
            negative(s,f,lambda x,k=key,v=value:x["interruption"]["recovery_evidence"].update({k:v}),target)
        for g in sorted(GUARDS):
            negative(s,f,lambda x,k=g:x["evidence"][k]["body"].update(guard_reviewed=False),g,g!="step-06")
        negative(s,f,lambda x:x["evidence"]["step-02"]["body"]["permit"].update(source_checked=False),"step-02")
        negative(s,f,lambda x:x["evidence"]["step-03"]["body"]["field"].update(observed_status="locked"),"step-03")
        negative(s,f,lambda x:x["evidence"]["step-03"]["body"]["field"].update(verified_access_at=x["initial"]["permit"]["authorized_at"]),"step-03")
        negative(s,f,lambda x:x["initial"]["closed_notice_candidate"].update(status="open-confirmed-candidate"),"step-01")
        negative(s,f,lambda x:x["evidence"]["step-04"]["body"]["timeline"].update(observed_open_at=x["initial"]["permit"]["authorized_at"]),"step-04")
        negative(s,f,lambda x:x["evidence"]["step-04"]["body"]["timeline"].update(gate_id=x["initial"]["other_gate"]["id"]),"step-04")
        negative(s,f,lambda x:x["evidence"]["step-05"]["body"]["notice"].update(observed_open_at=x["initial"]["permit"]["authorized_at"]),"step-05")
        negative(s,f,lambda x:x["evidence"]["step-05"]["body"]["notice"].update(vendor_contact_stub="FICTIONAL"),"step-05")
        negative(s,f,lambda x:x["evidence"]["step-05"]["body"]["notice"]["gate"].update(private_message="FICTIONAL"),"step-05")
        negative(s,f,lambda x:x["evidence"]["step-05"]["body"]["notice"]["delivery_marker"].update(schematic_point=x["initial"]["other_gate"]["schematic_point"]),"step-05")
        negative(s,f,lambda x:x["evidence"]["step-05"]["body"]["vendor_view"].update(scope="fiction-other"),"step-05")
        negative(s,f,lambda x:x["evidence"]["step-05"]["body"]["vendor_view"].update(notice_revision=1),"step-05")
        negative(s,f,lambda x:x["evidence"]["step-05"]["body"]["vendor_view"].update(seen_at=x["initial"]["permit"]["authorized_at"]),"step-05")
        negative(s,f,lambda x:x["evidence"]["step-05"]["body"].update(publication_authorized=True),"step-05")
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"]["vendor_confirmation"].update(usable=False),"step-06",False)
        declined=copy.deepcopy(f);declined["evidence"]["step-06"]["body"]["vendor_confirmation"]["usable"]=False
        declined_result=inspect_case(s,declined,True)
        check(declined_result["notice_eligible"] and declined_result["metric_minutes"]==after["metric_minutes"] and not declined_result["vendor_confirmation"])
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"]["vendor_confirmation"].update(gate_id=x["initial"]["other_gate"]["id"]),"step-06",False)
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"]["vendor_confirmation"].update(notice_revision=1),"step-06",False)
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"]["vendor_confirmation"].update(actual_delivery=True),"step-06",False)
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"]["vendor_confirmation"].update(acknowledged_at=x["initial"]["permit"]["authorized_at"]),"step-06",False)
        other=next(y for y in replay["scenarios"] if y["scope"]!=f["scope"])
        negative(s,f,lambda x:x["evidence"].update({"step-03":copy.deepcopy(other["evidence"]["step-03"])}),"step-03")
        if f["scenario"]=="original":
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"].update(supervisor_confirmed=False),target)
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"].update(preview_rebuilt=False),target)
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"]["corrected_marker"].update(gate_id=x["initial"]["other_gate"]["id"]),target)
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"].update(old_marker_sha256="0"*64),target)
        elif f["scenario"]=="transfer":
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"]["corrected_request"].update(audience="public-candidate"),target)
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"].update(wrong_scope_payload_returned=True),target)
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"]["corrected_request"].update(actual_read_authorized=True),target)
        else:
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"].update(withdrawn_for_target=False),target)
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"]["corrected_field"].update(revision=1),target)
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"]["corrected_field"].update(gate=x["initial"]["other_gate"]),target)
            negative(s,f,lambda x:x["evidence"]["step-04"]["body"]["timeline"].update(field_revision=1),target)
    original=replay["scenarios"][0];pr=replay["projection_review"]
    field=original["evidence"]["step-03"]["body"]["field"];marker=original["interruption"]["recovery_evidence"]["corrected_marker"]
    gate=original["initial"]["target_gate"]
    def review(candidate,scope,version):
        return (set(candidate)=={"scope","version","payload"} and candidate["scope"]==scope and candidate["version"]==version and
                notice_matches(candidate["payload"],scope,original["audience"],original["context"],gate,field,marker))
    check(not review(pr["initial_candidate"],pr["scope"],"draft-v1"))
    check(review(pr["revised_candidate"],pr["scope"],"draft-v2"))
    check(not review(pr["revised_candidate"],"fiction-campus","draft-v2"))
    check(not review(pr["revised_candidate"],pr["scope"],"draft-v1"))
    check(not pr["native_effect"] and not pr["public_release_authorized"])
    print(json.dumps({"assignment":"R035","fixture_checks":count,"main_scenarios":len(scenarios),"notice_review_scenarios":1,"status":"pass","native_effect":False}))


if __name__=="__main__":
    main()
