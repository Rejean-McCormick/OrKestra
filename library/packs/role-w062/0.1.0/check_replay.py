"""Opt-in finite fictional record verifier; never executes an owner workflow."""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
ROLE = {"step-01": "construction-foreperson", "step-02": "staffing-coordinator",
        "step-03": "outgoing-crew-lead", "step-04": "construction-foreperson",
        "step-05": "incoming-crew-lead", "step-06": "construction-foreperson"}
KNOWN = {"SHIFT-A": ("roadworks-a", "A12", "A13", "P2", 180, "municipal-liaison",
                    ["open-work-record", "dependency-hold-monitor"]),
         "SHIFT-B": ("facilities-b", "C17", "C18", "C4", 120, "facilities-office",
                    ["maintenance-record-followup", "dependent-booking-hold"]),
         "SHIFT-C": ("contractor-c", "R21", "R22", "Q8", 150, "contract-client-liaison",
                    ["progress-record-review", "dependent-task-hold", "next-status-update"])}
HOLD = "dependency on first open task; separate release review required"


def coverage_ok(c, scope, case, plan, lead, duties, accepted_by_limit):
    """Check explicit, complete, currently accepted fixture coverage."""
    rows = c.get("duties", [])
    return (c.get("scope") == scope and c.get("case_ref") == case and c.get("plan") == plan
            and c.get("lead_ref") == lead and c.get("accepted_by") == lead
            and c.get("lead_role") == "incoming-crew-lead"
            and c.get("acceptance_status") == "accepted" and type(c.get("accepted_minute")) is int
            and c["window_start"] == 0 and c["window_end"] == 240
            and 0 <= c["accepted_minute"] <= accepted_by_limit < c["window_end"]
            and len(rows) == len(duties)
            and {r.get("duty") for r in rows} == set(duties)
            and all(r.get("lead_ref") == lead and r.get("role") == "incoming-crew-lead"
                    and r.get("status") == "accepted" for r in rows))


def inspect(f, *, recovered=False):
    """Check documentary prerequisites and fixture claims; no native state mutation."""
    scope,case = f["scope"],f["case_ref"]
    _,task,dep,plan,update,recipient,duties = KNOWN[case]
    initial=f["initial"]; ids=f["identities"]; ev=f["evidence"]; intr=f["interruption"]
    steps=next(s["steps"] for s in PACK["models"][0]["scenarios"] if s["id"]==f["scenario"])
    guards={m["local_step"]:m["source_guard"] for m in REPLAY["decision_mapping"]}
    completed=[]; owner="outgoing-crew-lead"; coverage_state="unconfirmed"; receipt=False; elapsed=None
    note=case+"-handover"; cutoff=case+"-cutoff"; old=case+"-coverage-v1"; new=case+"-coverage-v2"
    last=case+"-confirmed-entry-07"
    correct_initial=(scope==KNOWN[case][0] and initial["tasks"]=={task:"in-progress",dep:"held"}
                     and initial["dependent_on"]=={dep:task} and initial["active_plan"]==plan
                     and initial["open_duties"]==duties and initial["last_confirmed_entry"]==last
                     and initial["recipient_role"]==recipient and initial["next_update_minute"]==update
                     and initial["offer_minute"]==0 and initial["ownership"]=="outgoing-crew-lead"
                     and initial["native_effect"] is False and len(set(ids.values()))==5)
    for step in steps:
        sid=step["id"]; e=ev.get(sid,{}); d=e.get("data",{})
        if (not correct_initial or not set(step["needs"]).issubset(completed)
                or e.get("fictional") is not True or e.get("scope")!=scope or step["scope"]!=scope
                or e.get("case_ref")!=case or e.get("actor")!=ids[ROLE[sid]]
                or type(e.get("minute")) is not int
                or any(e["minute"]<ev[k]["minute"] for k in step["needs"])
                or (guards[sid] and e.get("source_guard_reviewed") is not True)
                or d.get("offer_ref")!=note):
            continue
        minute=e["minute"]; ok=False
        if sid=="step-01":
            ok=(minute==0 and d.get("offer_minute")==0 and d.get("sector")==f["sector"]
                and d.get("task")==task and d.get("dependent_task")==dep
                and d.get("active_plan")==plan and d.get("last_confirmed_entry")==last
                and d.get("dependent_state")=="held" and d.get("hold_reason")==HOLD)
        elif sid=="step-02":
            c=d.get("coverage",{})
            ok=(c.get("ref")==old and coverage_ok(c,scope,case,plan,ids["relief-lead"],duties,minute))
            if ok: coverage_state="initial-accepted"
        elif sid=="step-03":
            ok=(d.get("cutoff_ref")==cutoff and d.get("last_confirmed_entry") == last
                and d.get("first_unfinished_task")==task and d.get("dependent_task")==dep
                and d.get("dependent_state")=="held" and d.get("hold_reason")==HOLD and d.get("plan")==plan)
        elif sid=="step-04":
            ok=(d.get("coverage_ref")==old and d.get("cutoff_ref")==cutoff and d.get("duties")==duties
                and d.get("next_update_minute")==update and d.get("next_update_owner_role")=="construction-foreperson"
                and update>minute)
            if ok: coverage_state="interrupted"
        elif sid=="step-05":
            # D02/D04 are historical evidence, not current authorization: the
            # interruption invalidates the roster assignment, not the work cut-off.
            rejected=intr["rejected_coverage"]; r=intr["recovery_evidence"]; c=r["coverage"]
            release=d.get("outgoing_signoff",{})
            reason=intr["type"]
            invalid_reason=((reason=="withdrawn" and rejected.get("ref")==old and rejected.get("acceptance_status")=="withdrawn")
                            or (reason=="wrong-scope" and rejected.get("scope")!=scope)
                            or (reason=="partial-refusal" and rejected.get("ref")==old
                                and rejected.get("acceptance_status")=="partial-refusal"
                                and set(x["duty"] for x in rejected["duties"]) < set(duties)))
            recovery_valid=(recovered and invalid_reason and intr["before"]=="step-05"
                            and intr["prior_coverage_history_only"] is True and intr["superseded_coverage_ref"]==old
                            and r.get("scope")==scope and r.get("case_ref")==case and r.get("actor")==ids["staffing-coordinator"]
                            and r.get("fictional") is True and r.get("source_guard_reviewed") is True
                            and type(r.get("minute")) is int and ev["step-04"]["minute"] < intr["minute"] < r["minute"] < minute
                            and r.get("cutoff_ref")==cutoff and c.get("ref")==new
                            and c.get("accepted_minute")==r.get("minute")
                            and coverage_ok(c,scope,case,plan,ids["incoming-crew-lead"],duties,minute))
            ok=(recovery_valid and d.get("coverage_ref")==new and d.get("cutoff_ref")==cutoff
                and d.get("first_unfinished_task")==task and d.get("dependent_task")==dep
                and d.get("dependent_state")=="held" and d.get("plan")==plan
                and d.get("acknowledged_by")==ids["incoming-crew-lead"] and d.get("accepted_duties")==duties
                and d.get("acceptance_minute")==minute and release.get("by")==ids["outgoing-crew-lead"]
                and release.get("coverage_ref")==new and type(release.get("minute")) is int
                and r["minute"] < minute <= release["minute"] < c["window_end"])
            if ok:
                owner="incoming-crew-lead";coverage_state="accepted-revised";elapsed=minute-ev["step-01"]["minute"]
        elif sid=="step-06":
            ok=(d.get("coverage_ref")==new and d.get("recipient_role")==recipient and d.get("receipt_ref")==case+"-status-receipt"
                and d.get("acknowledged") is True and d.get("received_minute")==minute
                and ev["step-05"]["data"]["outgoing_signoff"]["minute"]<=minute<update
                and d.get("status")=={"scope":scope,"case_ref":case,"open_task":task,"dependent_state":"held",
                                       "plan":plan,"coverage_role":"incoming-crew-lead","next_update_minute":update})
            if ok: receipt=True
        if ok: completed.append(sid)
    return {"retained":completed,"blocked":[s["id"] for s in steps if s["id"] not in completed],
            "ownership":owner,"coverage_state":coverage_state,"dependent_state":"held",
            "receipt":receipt,"acknowledgement_elapsed_minutes":elapsed,"native_effect":False}


def projection(f, *, scope, reader, view="board", recovered=False, public=False):
    """Finite fixture-only projection by role, with no real policy or public release."""
    case=f["case_ref"]
    if case not in KNOWN or public: return None
    expected_scope,task,dep,plan,update,recipient,duties=KNOWN[case]
    pol=f["fixture_projection_policy"]
    suffix={"board":"-board-reviewer","receipt":"-receipt-reviewer"}.get(view)
    if (not suffix or scope!=expected_scope or scope!=f["scope"] or pol.get("scope")!=scope
            or reader!=case+suffix or pol.get("board_reader" if view=="board" else "recipient_reader")!=reader
            or pol.get("public_release_authorized") is not False): return None
    state=inspect(f,recovered=recovered)
    if view=="receipt":
        if not state["receipt"]: return None
        return {"scope":scope,"case_ref":case,"open_task":task,"dependent_state":"held","plan":plan,
                "coverage_role":"incoming-crew-lead","next_update_minute":update}
    if "step-04" not in state["retained"]: return None
    accepted=state["coverage_state"]=="accepted-revised"
    # Construct from fixed allowed vocabulary; never serialize staffing_file,
    # lead refs, user-provided free text, or fixture evidence.
    return {"scope":scope,"case_ref":case,"coverage":[{"duty":x,"role":"incoming-crew-lead",
               "status":"accepted" if accepted else "replacement-unconfirmed"} for x in duties],
            "responsible_role":state["ownership"],"dependent_state":"held","next_update_minute":update}


def main():
    checks=0
    def check(condition,label):
        nonlocal checks
        if not condition: raise AssertionError(label)
        checks+=1
    mapping=REPLAY["decision_mapping"]
    graph=[("D01","M22","Construction foreperson",False,[]),
           ("D02","M11","Staffing coordinator",True,["step-01"]),
           ("D03","M32","Outgoing crew lead",True,["step-01"]),
           ("D04","M29","Construction foreperson",False,["step-02","step-03"]),
           ("D05","M27","Incoming crew lead",True,["step-04"]),
           ("D06","M47","Construction foreperson",True,["step-05"])]
    check([(m["native_decision"],m["pattern"],m["actor"],m["source_guard"],m["needs"]) for m in mapping]==graph,"source graph")
    check(REPLAY["source_exception"]["native_before"]=="D05" and REPLAY["source_exception"]["pattern"]=="M11","source exception")
    scenarios={s["id"]:s for s in PACK["models"][0]["scenarios"]}
    check(set(scenarios)=={f["scenario"] for f in REPLAY["scenarios"]},"scenario coverage")
    check(len({f["scope"] for f in REPLAY["scenarios"]})==3,"independent scopes")
    outputs=[]
    for f in REPLAY["scenarios"]:
        label=f["scenario"]; sc=scenarios[label]; case=f["case_ref"]
        for m,s in zip(mapping,sc["steps"]):
            check(s["id"]==m["local_step"] and s["pattern_ref"]=="pattern:"+m["pattern"] and s["needs"]==m["needs"]
                  and s["role"]==ROLE[s["id"]],label+" source mapping "+s["id"])
        before=inspect(f); after=inspect(f,recovered=True)
        check(before==f["expected_before_recovery"],label+" pre-recovery blocked/retained")
        check(after==f["expected_after_recovery"],label+" final receipt and metric")
        check(set(before["retained"]).issubset(after["retained"]),label+" retain independent history")
        for sid in ROLE:
            for key,value in [("scope","foreign"),("case_ref","foreign"),("actor","unassigned"),("fictional",False)]:
                bad=copy.deepcopy(f); bad["evidence"][sid][key]=value
                check(sid in inspect(bad,recovered=True)["blocked"],label+" invalid "+sid+" "+key)
            if next(m["source_guard"] for m in mapping if m["local_step"]==sid):
                bad=copy.deepcopy(f);bad["evidence"][sid]["source_guard_reviewed"]=False
                check(sid in inspect(bad,recovered=True)["blocked"],label+" unreviewed guard")
        mutations=[
            ("step-01",("active_plan",),"old"),
            ("step-01",("dependent_state",),"released"),
            ("step-02",("coverage","accepted_by"),"wrong"),
            ("step-02",("coverage","duties",0,"status"),"refused"),
            ("step-02",("coverage","window_end"),-1),
            ("step-03",("last_confirmed_entry",),"unverified"),
            ("step-03",("first_unfinished_task",),"another-task"),
            ("step-03",("dependent_state",),"released"),
            ("step-04",("coverage_ref",),"stale"),
            ("step-04",("duties",),[]),
            ("step-04",("next_update_minute",),0),
            ("step-05",("coverage_ref",),case+"-coverage-v1"),
            ("step-05",("plan",),"obsolete"),
            ("step-05",("acknowledged_by",),f["identities"]["relief-lead"]),
            ("step-05",("dependent_state",),"released"),
            ("step-05",("accepted_duties",),[]),
            ("step-05",("outgoing_signoff","minute"),0),
            ("step-05",("outgoing_signoff","by"),"unassigned"),
            ("step-06",("recipient_role",),"other-organization"),
            ("step-06",("status","next_update_minute"),999),
            ("step-06",("status","staffing_reason"),"private"),
            ("step-06",("acknowledged",),False),
            ("step-06",("receipt_ref",),"wrong")]
        for sid,path,value in mutations:
            bad=copy.deepcopy(f);node=bad["evidence"][sid]["data"]
            for k in path[:-1]:node=node[k]
            node[path[-1]]=value
            result=inspect(bad,recovered=True)
            check(sid in result["blocked"] and "step-06" in result["blocked"],label+" malformed "+str(path))
            if sid=="step-02":check("step-03" in result["retained"],label+" independent cut-off retained")
            if sid=="step-03":check("step-02" in result["retained"],label+" independent coverage retained")
            if sid=="step-05":check(result["ownership"]=="outgoing-crew-lead",label+" no silent reassignment")
        for key,value in [("scope","foreign"),("case_ref","foreign"),("actor","wrong"),("minute",0),("source_guard_reviewed",False)]:
            bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"][key]=value
            check("step-05" in inspect(bad,recovered=True)["blocked"],label+" invalid recovery "+key)
        for key,value in [("scope","foreign"),("plan","old"),("ref",case+"-coverage-v1"),("accepted_by","wrong"),("acceptance_status","partial-refusal"),("duties",[]),("accepted_minute",999)]:
            bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"]["coverage"][key]=value
            check("step-05" in inspect(bad,recovered=True)["blocked"],label+" invalid replacement "+key)
        pol=f["fixture_projection_policy"]; scope=f["scope"]; br=pol["board_reader"]; rr=pol["recipient_reader"]
        board_before=projection(f,scope=scope,reader=br);board=projection(f,scope=scope,reader=br,recovered=True)
        check(all(x["status"]=="replacement-unconfirmed" for x in board_before["coverage"]) and board_before["responsible_role"]=="outgoing-crew-lead",label+" board does not imply acceptance")
        check(all(x["status"]=="accepted" and x["role"]=="incoming-crew-lead" for x in board["coverage"]),label+" role-based board")
        check(projection(f,scope=scope,reader=rr,view="receipt") is None,label+" no pre-acceptance receipt")
        receipt=projection(f,scope=scope,reader=rr,view="receipt",recovered=True)
        check(receipt is not None and receipt["next_update_minute"]==f["initial"]["next_update_minute"],label+" minimized receipt")
        for projected in [board_before,board,receipt]:
            serialized=json.dumps(projected)
            check(all(v not in serialized for v in [f["staffing_file"]["reason"],*f["identities"].values()]),label+" staffing detail not projected")
        check(projection(f,scope="foreign",reader=br,recovered=True) is None,label+" cross-scope denied")
        check(projection(f,scope=scope,reader=rr,recovered=True) is None,label+" wrong reader denied")
        check(projection(f,scope=scope,reader=br,public=True,recovered=True) is None,label+" public denied")
        bad=copy.deepcopy(f);bad["staffing_file"]["reason"]="FICTIONAL-INJECTED-PRIVATE"
        check(projection(bad,scope=scope,reader=br,recovered=True)==board,label+" private reason excluded")
        bad=copy.deepcopy(f);bad["initial"]["open_duties"][0]=f["staffing_file"]["reason"]
        check(projection(bad,scope=scope,reader=br,recovered=True) is None,label+" private text substitution denied")
        outputs.append({"scenario":label,"before":before,"after":after})
    first,second,*_=REPLAY["scenarios"]
    check(projection(second,scope=first["scope"],reader=first["fixture_projection_policy"]["board_reader"],recovered=True) is None,"independent context reuse denied")
    print(json.dumps({"assignment":"R062","fixture_checks":checks,"scenarios":len(outputs),"status":"pass","native_effect":False,"results":outputs},indent=2))


if __name__=="__main__":main()
