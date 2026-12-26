"""Manually invoked fictional evidence checker; not a Klinik, Orgo, policy or workflow runtime."""
from pathlib import Path, PurePosixPath
from copy import deepcopy
from hashlib import sha256
import json
import re

ROOT=Path(__file__).parent
STEPS=[f"step-{i:02}" for i in range(1,6)]
COMMON={"classification","scope","visit_ref","visit_date","kind"}
RECEIPT_KEYS=COMMON|{"source_entry","receipt_revision","timestamp_label","clock_value","clock_basis","issued_by"}
NOTE_KEYS=COMMON|{"amendment_revision","correction_owner","labelled_times","original_entries","supersedes_revision"}
CONTEXT_KEYS=("scope","visit_ref","visit_date")


def current_context(fixture):
    return {k:fixture[k] for k in CONTEXT_KEYS}


def match_context(record,fixture):
    return all(record.get(k)==fixture[k] for k in CONTEXT_KEYS)


def artifact(ref):
    if not isinstance(ref,dict) or set(ref)!={"path","sha256"} or not isinstance(ref["path"],str):
        return None
    path=PurePosixPath(ref["path"])
    if len(path.parts)!=2 or path.parts[0]!="fixtures" or not re.fullmatch(r"[a-z0-9-]+\.json",path.name):
        return None
    target=ROOT/path
    if target.parent.is_symlink() or target.is_symlink() or not target.is_file():
        return None
    raw=target.read_bytes()
    if sha256(raw).hexdigest()!=ref["sha256"]:
        return None
    try:
        v=json.loads(raw)
    except (ValueError,UnicodeError):
        return None
    if not isinstance(v,dict) or v.get("classification")!="fictional_documentation_only":
        return None
    kind=v.get("kind")
    if kind not in {"private-amendment","desk-receipt","batch-receipt"}:
        return None
    return v if set(v)==(NOTE_KEYS if kind=="private-amendment" else RECEIPT_KEYS) else None


def receipt(ref,fixture,index,revision):
    v=artifact(ref)
    if not v or not match_context(v,fixture):
        return None
    initial=fixture["initial"]
    clerk="registration-clerk" if index==0 else "records-clerk"
    if (v.get("kind")!=("desk-receipt" if index==0 else "batch-receipt")
            or v.get("source_entry")!=initial["original_entry_refs"][index]
            or v.get("timestamp_label")!=initial["label_kinds"][index]
            or v.get("issued_by")!=fixture["principals"][clerk]
            or type(v.get("receipt_revision")) is not int or v["receipt_revision"]!=revision
            or v.get("clock_basis")!="fictional-local-clock"
            or not isinstance(v.get("clock_value"),str)
            or not re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d",v["clock_value"])):
        return None
    return v


def note(ref,fixture,revision,desk,batch):
    v=artifact(ref)
    if not v or not match_context(v,fixture):
        return None
    entry=fixture["initial"]["original_entry_refs"]
    d=receipt(desk,fixture,0,1)
    b=receipt(batch,fixture,1,revision)
    if not d or not b:
        return None
    wanted=[{"source_entry":r["source_entry"],"label":r["timestamp_label"],"clock_value":r["clock_value"],"receipt":p}
            for p,r in [(desk,d),(batch,b)]]
    if (v.get("kind")!="private-amendment" or v.get("amendment_revision")!=revision
            or v.get("correction_owner")!=fixture["principals"]["registered-nurse"]
            or v.get("original_entries")!=entry or v.get("supersedes_revision")!=(revision-1 if revision>1 else None)
            or v.get("labelled_times")!=wanted):
        return None
    return v


def expected_assignment(fixture,amendment,rev):
    return {"classification":"fictional_current_assignment",**current_context(fixture),
            "shift_id":fixture["initial"]["current_shift_id"],"shift_date":fixture["visit_date"],"assignment_revision":1,
            "incoming_principal":fixture["principals"]["incoming-nurse"],"amendment":amendment,"amendment_revision":rev}


def replay(scenario,f,mapping,phase):
    e=f["evidence_before_interruption"] if phase=="initial" else f["interruption"]["held_evidence"] if phase=="held" else f["evidence"]
    rev=f["recovery"]["batch_revision"] if phase=="recovered" else 1
    nrev=f["recovery"]["amendment_revision"] if phase=="recovered" else 1
    done=[];payloads={}
    for step in scenario["steps"]:
        key=step["id"];record=e.get(key,{})
        expected_rev=rev if key=="step-03" else nrev if key=="step-04" else 1
        if (not set(step["needs"])<=set(done) or step["scope"]!=f["scope"] or not match_context(record,f)
                or record.get("fictional") is not True or record.get("role")!=step["role"]
                or record.get("principal")!=f["principals"][step["role"]]
                or type(record.get("evidence_revision")) is not int or record["evidence_revision"]!=expected_rev
                or (mapping[key]["source_guard"] and record.get("confirmed") is not True)):
            continue
        p=record.get("payload",{})
        if key=="step-01":
            valid=(p.get("flagged_entries")==f["initial"]["original_entry_refs"] and len(set(p["flagged_entries"]))==2
                   and p.get("observed_unlabelled_times")==f["initial"]["observed_unlabelled_times"]
                   and p.get("review_ticket_ref")==f["scope"]+":ticket" and p.get("no_provisional_time_passed") is True)
        elif key in ("step-02","step-03"):
            index=0 if key=="step-02" else 1
            valid=(p.get("withdrawn") is False and p.get("source_entry")==f["initial"]["original_entry_refs"][index]
                   and receipt(p.get("receipt"),f,index,1 if index==0 else rev) is not None)
        elif key=="step-04":
            desk=payloads["step-02"]["receipt"];batch=payloads["step-03"]["receipt"]
            valid=(p.get("superseded") is False and p.get("labelled_receipts")==[desk,batch]
                   and rev==nrev and note(p.get("amendment"),f,nrev,desk,batch) is not None)
        else:
            if phase!="recovered":continue
            desk=payloads["step-02"]["receipt"];batch=payloads["step-03"]["receipt"]; amendment=payloads["step-04"]["amendment"]
            rec=f["recovery"];assignment=expected_assignment(f,amendment,nrev)
            bookmark={**assignment,"classification":"fictional_private_bookmark"}
            n=note(amendment,f,nrev,desk,batch)
            valid=(rec.get("current_assignment")==assignment and rec.get("replaced_bookmark")==bookmark
                   and rec.get("verified_by")==f["principals"]["incoming-nurse"] and rec.get("verified_fixture") is True
                   and rec.get("previous_bookmark_superseded_fixture") is True and p.get("bookmark")==bookmark
                   and p.get("amendment")==amendment and p.get("original_receipts")==[desk,batch]
                   and p.get("explained_labels")==[{"label":x["label"],"clock_value":x["clock_value"]} for x in n["labelled_times"]]
                   and p.get("shift_id")==assignment["shift_id"] and p.get("shift_date")==assignment["shift_date"]
                   and p.get("handoff_ack_ref")==f["scope"]+":handoff-r"+str(nrev) and p.get("accepted_fixture") is True)
        if valid:done.append(key);payloads[key]=p
    return {"completed":done,"blocked":[k for k in STEPS if k not in done],"phase":phase,"native_effect":False}


def count_followups(f,state):
    """Count distinct acknowledged shifts asking again within a closed fictional window.

    Unknown/no validated handoff or no explicit closure is not a zero. Ignore other scopes,
    stale amendments and pre-handoff events; duplicate requests for the same shift count once.
    """
    if state.get("phase")!="recovered" or "step-05" not in state["completed"]:
        return None
    obs=f["observation"]
    if obs.get("closed") is not True or obs.get("classification")!="fictional_closed_observation_window":
        return None
    p=f["evidence"]["step-05"]["payload"];rec=f["recovery"];assignment=rec["current_assignment"]
    received=set();requested=set();closed=False;last=-1
    for event in obs.get("events",[]):
        seq=event.get("sequence")
        if type(seq) is not int or seq<=last:return None
        last=seq
        if (not match_context(event,f) or event.get("shift_id")!=assignment["shift_id"] or event.get("shift_date")!=assignment["shift_date"]
                or event.get("amendment_revision")!=rec["amendment_revision"] or event.get("amendment")!=p["amendment"]
                or event.get("recipient")!=f["principals"]["incoming-nurse"]):continue
        shift=event["shift_id"];kind=event.get("kind")
        if closed:return None
        if kind=="corrected-handoff-received" and event.get("receipt")==p["handoff_ack_ref"]:received.add(shift)
        elif kind=="request-second-explanation" and shift in received:requested.add(shift)
        elif kind=="observation-window-closed" and shift in received:closed=True
    return len(requested) if closed and received else None


AUDIENCES={"registered-nurse":"private-amendment","incoming-nurse":"private-amendment","registration-clerk":"desk-only",
           "records-clerk":"batch-only","shift-board-reader":"shift-board"}


def project(f,state,principal,scope,visit,date,shift,revision,audience):
    """Fictional allowlist; no actual grant, public release or navigation side effect."""
    policy=f["projection_policy"]
    if ((scope,visit,date)!=(f["scope"],f["visit_ref"],f["visit_date"])
            or (scope,visit,date)!=(policy["scope"],policy["visit_ref"],policy["visit_date"])
            or shift!=policy["shift_id"] or shift!=f["initial"]["current_shift_id"] or revision!=policy["assignment_revision"] or revision!=1):
        return {}
    roles=[role for role,p in f["principals"].items() if p==principal]
    if len(roles)!=1 or AUDIENCES.get(roles[0])!=audience:return {}
    grants=[g for g in policy["grants"] if g.get("principal")==principal and g.get("audience")==audience and g.get("allowed") is True]
    if len(grants)!=1:return {}
    if audience=="shift-board":
        status=("handoff_acknowledged" if "step-05" in state["completed"] else
                "amendment_reviewed_handoff_pending" if "step-04" in state["completed"] else "review_pending")
        # Display role alias only: never the scope-bearing fixture principal, visit ID, timestamps or links.
        return {"correction_owner":"Fictional documentation reviewer" if f["scenario"]=="transfer" else "Fictional registered nurse",
                "review_status":status}
    step={"desk-only":"step-02","batch-only":"step-03","private-amendment":"step-04"}[audience]
    if step not in state["completed"]:return {}
    phase=state.get("phase")
    if phase not in {"initial","held","recovered"}:return {}
    e=f["evidence"] if phase=="recovered" else f["interruption"]["held_evidence"] if phase=="held" else f["evidence_before_interruption"]
    payload=e[step]["payload"];ref=payload.get("amendment") if step=="step-04" else payload.get("receipt")
    val=artifact(ref)
    if not val or not match_context(val,f):return {}
    return {"private_amendment":ref,"labelled_times":val["labelled_times"]} if step=="step-04" else {"private_receipt":ref,"timestamp_label":val["timestamp_label"],"clock_value":val["clock_value"]}


def main():
    data=json.loads((ROOT/"replay.json").read_text());pack=json.loads((ROOT/"pack.json").read_text())
    scenarios={s["id"]:s for s in pack["models"][0]["scenarios"]};mapping={s["local_step"]:s for s in data["decision_mapping"]}
    fixtures=data["scenarios"];checks=0;results=[]
    assert set(scenarios)=={f["scenario"] for f in fixtures} and len({f["scope"] for f in fixtures})==3
    # Two distinct scopes deliberately reuse K81; visit label alone cannot resolve identity.
    assert fixtures[0]["visit_ref"]==fixtures[2]["visit_ref"] and fixtures[0]["scope"]!=fixtures[2]["scope"]
    checks+=2
    for f in fixtures:
        s=scenarios[f["scenario"]];scope,visit,date=(f[k] for k in CONTEXT_KEYS)
        shift=f["projection_policy"]["shift_id"];other=fixtures[2] if f["scenario"]=="original" else fixtures[0]
        def run(phase,fixture=f):return replay(s,fixture,mapping,phase)
        for step in s["steps"]:
            md=mapping[step["id"]];assert step["pattern_ref"]=="pattern:"+md["pattern"] and step["needs"]==md["needs"];checks+=1
        assert run("initial")["completed"]==f["interruption"]["expected_historical"]
        held=run("held")
        assert held["completed"]==f["interruption"]["expected_current"] and held["blocked"]==f["interruption"]["expected_blocked"]
        assert count_followups(f,held) is None
        assert f["evidence"]["step-02"]==f["evidence_before_interruption"]["step-02"]==f["interruption"]["held_evidence"]["step-02"]
        if f["scenario"]=="original":
            assert f["interruption"]["observed_bookmark"]["shift_date"]!=date
            assert f["evidence"]["step-04"]==f["evidence_before_interruption"]["step-04"]
        elif f["scenario"]=="transfer":
            assert "step-03" not in f["interruption"]["held_evidence"] and "step-04" not in f["interruption"]["held_evidence"]
        else:
            assert f["interruption"]["held_evidence"]["step-03"]["payload"]["withdrawn"] is True and f["interruption"]["held_evidence"]["step-04"]["payload"]["superseded"] is True
            assert artifact(f["evidence_before_interruption"]["step-04"]["payload"]["amendment"])["amendment_revision"]==1
            assert f["evidence"]["step-04"]["payload"]["amendment"]!=f["evidence_before_interruption"]["step-04"]["payload"]["amendment"]
        result=run("recovered")
        assert result["completed"]==f["expected_after_recovery"]["completed"] and not result["blocked"]
        assert f["evidence"]["step-05"]["payload"]["explained_labels"]==f["expected_after_recovery"]["labelled_times"]
        count=count_followups(f,result)
        assert count==f["expected_after_recovery"]["shifts_requesting_second_explanation"]
        checks+=9
        for step in STEPS:
            for field,bad in [("scope","wrong-scope"),("visit_ref","wrong-visit"),("visit_date","2030-12-31"),("principal","unassigned"),("evidence_revision",99),("fictional",False),("role","unassigned-role")]:
                changed=deepcopy(f);changed["evidence"][step][field]=bad
                assert step in run("recovered",changed)["blocked"];checks+=1
            if mapping[step]["source_guard"]:
                changed=deepcopy(f);changed["evidence"][step]["confirmed"]=False
                assert step in run("recovered",changed)["blocked"];checks+=1
        for key,field in [("step-02","receipt"),("step-03","receipt"),("step-04","amendment")]:
            valid=f["evidence"][key]["payload"][field]
            for bad in [{"path":"../pack.json","sha256":"0"*64},{"path":valid["path"],"sha256":"0"*64},other["evidence"][key]["payload"][field]]:
                changed=deepcopy(f);changed["evidence"][key]["payload"][field]=bad
                assert key in run("recovered",changed)["blocked"];checks+=1
        # A valid desk artifact cannot become an upload merely by relabeling it.
        changed=deepcopy(f);changed["evidence"]["step-03"]["payload"]["receipt"]=f["evidence"]["step-02"]["payload"]["receipt"]
        assert "step-03" in run("recovered",changed)["blocked"];checks+=1
        changed=deepcopy(f);changed["evidence"]["step-03"]["payload"]["withdrawn"]=True
        assert run("recovered",changed)["completed"]==STEPS[:2];checks+=1
        changed=deepcopy(f);changed["evidence"]["step-04"]["payload"]["superseded"]=True
        assert run("recovered",changed)["completed"]==STEPS[:3];checks+=1
        changed=deepcopy(f);changed["evidence"]["step-04"]["payload"]["labelled_receipts"].reverse()
        assert "step-04" in run("recovered",changed)["blocked"];checks+=1
        for field,bad in [("scope","wrong-scope"),("visit_ref","wrong-visit"),("shift_date","2030-12-31"),("shift_id","previous-shift"),("amendment_revision",999),("incoming_principal","wrong-person")]:
            for holder in ["current_assignment","replaced_bookmark"]:
                changed=deepcopy(f);changed["recovery"][holder][field]=bad
                assert "step-05" in run("recovered",changed)["blocked"];checks+=1
        for field,bad in [("verified_fixture",False),("previous_bookmark_superseded_fixture",False),("verified_by","wrong-person")]:
            changed=deepcopy(f);changed["recovery"][field]=bad
            assert "step-05" in run("recovered",changed)["blocked"];checks+=1
        changed=deepcopy(f);changed["evidence"]["step-05"]["payload"]["explained_labels"].reverse()
        assert "step-05" in run("recovered",changed)["blocked"];checks+=1
        # Follow-up count is unknown without a complete window and valid receipt.
        for condition in ["no-closure","no-receipt","window-open"]:
            changed=deepcopy(f)
            if condition=="window-open":changed["observation"]["closed"]=False
            else:
                target="observation-window-closed" if condition=="no-closure" else "corrected-handoff-received"
                changed["observation"]["events"]=[x for x in changed["observation"]["events"] if x["kind"]!=target]
            assert count_followups(changed,result) is None;checks+=1
        changed=deepcopy(f);events=changed["observation"]["events"]
        # Add an event from the other organization (possibly the same K81 label), before the closure.
        foreign={**events[1],"kind":"request-second-explanation","scope":other["scope"],"sequence":events[-1]["sequence"]}
        events[-1]["sequence"]+=1;events.insert(-1,foreign)
        assert count_followups(changed,result)==count;checks+=1
        changed=deepcopy(f);events=changed["observation"]["events"]
        earlier={**events[0],"kind":"request-second-explanation","sequence":0};events.insert(0,earlier)
        assert count_followups(changed,result)==count;checks+=1
        changed=deepcopy(f);events=changed["observation"]["events"]
        duplicate={**events[1],"kind":"request-second-explanation","sequence":events[-1]["sequence"]}
        events[-1]["sequence"]+=1;events.insert(-1,duplicate)
        assert count_followups(changed,result)==1;checks+=1
        # Strict board projection even in held state. Exact two fields, never any private case metadata.
        board=f["principals"]["shift-board-reader"]
        for state in [held,result]:
            row=project(f,state,board,scope,visit,date,shift,1,"shift-board")
            assert set(row)=={"correction_owner","review_status"} and scope not in json.dumps(row) and visit not in json.dumps(row) and date not in json.dumps(row)
            assert project(f,state,board,scope,visit,date,shift,1,"private-amendment")=={}
            checks+=2
        for role,principal in f["principals"].items():
            audience=AUDIENCES[role]
            assert project(f,result,principal,scope,visit,date,shift,1,audience)
            for args in [(other["scope"],visit,date,shift,1),(scope,"other-visit",date,shift,1),(scope,visit,"2030-12-31",shift,1),(scope,visit,date,"wrong-shift",1),(scope,visit,date,shift,2)]:
                assert project(f,result,principal,*args,audience)=={};checks+=1
            assert project(f,result,role,scope,visit,date,shift,1,audience)=={}
            changed=deepcopy(f)
            next(g for g in changed["projection_policy"]["grants"] if g["principal"]==principal)["allowed"]=False
            assert project(changed,result,principal,scope,visit,date,shift,1,audience)=={}
            checks+=3
        assert project(f,result,"public",scope,visit,date,shift,1,"shift-board")=={}
        assert project(f,result,other["principals"]["shift-board-reader"],scope,visit,date,shift,1,"shift-board")=={}
        assert project(f,result,f["principals"]["registration-clerk"],scope,visit,date,shift,1,"batch-only")=={}
        changed=deepcopy(f);changed["projection_policy"]["shift_id"]="forged-shift"
        assert project(changed,result,board,scope,visit,date,"forged-shift",1,"shift-board")=={}
        # An accepted private amendment with a failed current bookmark must never expose the superseded held-phase note.
        changed=deepcopy(f);changed["recovery"]["verified_fixture"]=False;partial=run("recovered",changed)
        assert partial["completed"]==STEPS[:4]
        private=project(changed,partial,f["principals"]["incoming-nurse"],scope,visit,date,shift,1,"private-amendment")
        assert private.get("private_amendment")==f["evidence"]["step-04"]["payload"]["amendment"]
        checks+=6
        results.append({"scenario":f["scenario"],"held":held["completed"],"labelled_times":f["evidence"]["step-05"]["payload"]["explained_labels"],"shifts_requesting_second_explanation":count,**result})
    print(json.dumps({"assignment":"R021","fixture_checks":checks,"scenarios":len(results),"status":"pass","native_effect":False,
                      "aggregate_fictional_shifts_requesting_second_explanation":sum(r["shifts_requesting_second_explanation"] for r in results),"results":results},indent=2))


if __name__=="__main__":main()
