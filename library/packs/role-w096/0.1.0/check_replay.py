"""W096 bounded, fictional aggregate boarding reconciliation; no owner code/effects."""
import hashlib
import json
from datetime import date
from pathlib import Path
import sys

ROOT=Path(__file__).parent
SOURCES=("depot","relief")
GUARDS={"step-02","step-04","step-06"}
CONTEXT_FIELDS={"classification","scope","service_date","route","unit","count_rule","dispatch_plan"}
LOG_FIELDS={"classification","scope","service_date","route","source","revision","rows"}
ROW_FIELDS={"row_id","observed_run","label_status","departure","vehicle","boardings","source_ref"}
PLAN_FIELDS={"run","departure","vehicle"}
SLIP_FIELDS={"classification","scope","service_date","route","relief_revision","row_id","row_sha256",
             "old_label","assigned_run","departure","vehicle","issuer","reviewed"}
NOTE_FIELDS={"classification","scope","service_date","route","run","departure","vehicle","depot_revision",
             "relief_revision","depot_row","relief_row","depot_row_sha256","relief_row_sha256","takeover_at","reviewed"}


def require(ok,why):
    if not ok:
        raise ValueError(why)


def clone(value):
    return json.loads(json.dumps(value))


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":"),ensure_ascii=False,
                                     allow_nan=False).encode()).hexdigest()


def same(a,b):
    return digest(a)==digest(b)


def fictional_id(s,prefix):
    return (isinstance(s,str) and s.startswith(prefix) and len(s)<=64
            and all(x.isascii() and (x.isalnum() or x=="-") for x in s))


def valid_time(v):
    return (isinstance(v,str) and len(v)==5 and v[2]==":" and v[:2].isascii()
            and v[3:].isascii() and v[:2].isdigit() and v[3:].isdigit()
            and 0<=int(v[:2])<=23 and 0<=int(v[3:])<=59)


def validate_context(c):
    require(isinstance(c,dict) and set(c)==CONTEXT_FIELDS and c["classification"]=="fictional_simulation",
            "closed fictional context")
    require(fictional_id(c["scope"],"fictional-") and fictional_id(c["route"],"F-ROUTE-")
            and date.fromisoformat(c["service_date"]).weekday()==0 and c["unit"]=="boardings"
            and c["count_rule"]=="one count per service date, route and assigned run","scope/date/unit/rule")
    plan=c["dispatch_plan"]
    require(isinstance(plan,list) and 2<=len(plan)<=40 and all(isinstance(x,dict) and set(x)==PLAN_FIELDS
            and fictional_id(x["run"],"R") and valid_time(x["departure"])
            and fictional_id(x["vehicle"],"F-BUS-") for x in plan),"closed fictional dispatch plan")
    require(len({x["run"] for x in plan})==len(plan)
            and len({(x["departure"],x["vehicle"]) for x in plan})==len(plan),"ambiguous dispatch plan")
    return c


def validate_log(c,log,source):
    validate_context(c)
    require(isinstance(log,dict) and set(log)==LOG_FIELDS and log["classification"]=="fictional_simulation"
            and all(log[k]==c[k] for k in ("scope","service_date","route"))
            and log["source"]==source and fictional_id(log["revision"],"F-REV-"),"closed log or scope mismatch")
    rows=log["rows"]
    require(isinstance(rows,list) and 1<=len(rows)<=40 and all(isinstance(x,dict) and set(x)==ROW_FIELDS
            and fictional_id(x["row_id"],"F-ROW-") and fictional_id(x["observed_run"],"R")
            and x["label_status"] in ("assigned","spare-label")
            and (source=="relief" or x["label_status"]=="assigned")
            and valid_time(x["departure"]) and fictional_id(x["vehicle"],"F-BUS-")
            and type(x["boardings"]) is int and 0<=x["boardings"]<=1000
            and fictional_id(x["source_ref"],"F-SHEET-") for x in rows),"closed aggregate rows; no identities")
    require(len({x["row_id"] for x in rows})==len(rows),"duplicate row identity")
    return log


def rows_of(c,logs):
    require(isinstance(logs,dict) and set(logs)==set(SOURCES),"two exact logs")
    out=[]
    for source in SOURCES:
        log=validate_log(c,logs[source],source)
        for row in log["rows"]:
            out.append({"source":source,"revision":log["revision"],"row":row})
    return out


def row_key(x):
    return x["source"]+":"+x["row"]["row_id"]


def pins(logs):
    return {source:digest(logs[source]) for source in SOURCES}


def scope_fields(c):
    return {k:c[k] for k in ("scope","service_date","route")}


def make_slip(c,logs,row,assigned):
    return {"classification":"fictional_simulation",**scope_fields(c),"relief_revision":logs["relief"]["revision"],
            "row_id":row["row_id"],"row_sha256":digest(row),"old_label":row["observed_run"],
            "assigned_run":assigned,"departure":row["departure"],"vehicle":row["vehicle"],
            "issuer":"depot-clerk","reviewed":True}


def plan_matches(c,run,row):
    return sum(x=={"run":run,"departure":row["departure"],"vehicle":row["vehicle"]}
               for x in c["dispatch_plan"])==1


def assigned_run(c,logs,x,slips):
    row=x["row"]
    if row["label_status"]=="assigned":
        return row["observed_run"] if plan_matches(c,row["observed_run"],row) else None
    candidates=[s for s in slips if isinstance(s,dict) and s.get("row_id")==row["row_id"]]
    if x["source"]!="relief" or len(candidates)!=1:
        return None
    s=candidates[0];run=s.get("assigned_run")
    if (set(s)!=SLIP_FIELDS or not fictional_id(run,"R") or not same(s,make_slip(c,logs,row,run))
            or not plan_matches(c,run,row)):
        return None
    return run


def make_note(c,logs,run,depot,relief):
    return {"classification":"fictional_simulation",**scope_fields(c),"run":run,
            "departure":depot["departure"],"vehicle":depot["vehicle"],
            "depot_revision":logs["depot"]["revision"],"relief_revision":logs["relief"]["revision"],
            "depot_row":depot["row_id"],"relief_row":relief["row_id"],
            "depot_row_sha256":digest(depot),"relief_row_sha256":digest(relief),"takeover_at":depot["departure"],"reviewed":True}


def overlap_note(c,logs,run,x,y,notes):
    if x["source"]==y["source"] or x["row"]["departure"]!=y["row"]["departure"] or x["row"]["vehicle"]!=y["row"]["vehicle"]:
        return None
    d,r=(x["row"],y["row"]) if x["source"]=="depot" else (y["row"],x["row"])
    candidates=[n for n in notes if isinstance(n,dict) and n.get("run")==run]
    if len(candidates)!=1 or set(candidates[0])!=NOTE_FIELDS or not same(candidates[0],make_note(c,logs,run,d,r)):
        return None
    return candidates[0]


def trace_entry(x,run,disposition,reason,kept=None,evidence=None):
    return {"source":x["source"],"revision":x["revision"],"row_id":x["row"]["row_id"],
            "row_sha256":digest(x["row"]),"assigned_run":run,"reported_boardings":x["row"]["boardings"],
            "disposition":disposition,"contribution":x["row"]["boardings"] if disposition=="included" else 0,
            "reason":reason,"kept_row":kept,"evidence_sha256":evidence}


def validate_auxiliary(logs,slips,notes):
    require(isinstance(slips,list) and len(slips)<=40 and all(isinstance(s,dict) and set(s)==SLIP_FIELDS for s in slips),
            "closed bounded fictional dispatch slips")
    require(isinstance(notes,list) and len(notes)<=40 and all(isinstance(n,dict) and set(n)==NOTE_FIELDS for n in notes),
            "closed bounded fictional takeover notes")
    relief_spares={x["row_id"] for x in logs["relief"]["rows"] if x["label_status"]=="spare-label"}
    depot_ids={x["row_id"] for x in logs["depot"]["rows"]}
    relief_ids={x["row_id"] for x in logs["relief"]["rows"]}
    require(all(s["row_id"] in relief_spares for s in slips),"unrelated slip")
    require(all(n["depot_row"] in depot_ids and n["relief_row"] in relief_ids for n in notes),"unrelated takeover note")


def analyze(c,logs,slips,notes):
    """Analyst method: dictionary buckets by validated assigned run; never merge by vehicle or raw label."""
    allrows=rows_of(c,logs);validate_auxiliary(logs,slips,notes);groups={};trace={}
    for x in allrows:
        run=assigned_run(c,logs,x,slips)
        if run is None:trace[row_key(x)]=trace_entry(x,None,"held","unresolved-assigned-run")
        else:groups.setdefault(run,[]).append(x)
    for run,members in groups.items():
        if len(members)==1:
            x=members[0];trace[row_key(x)]=trace_entry(x,run,"included","unique-assigned-run")
        elif len(members)==2:
            x,y=members;note=overlap_note(c,logs,run,x,y,notes)
            if note is not None and x["row"]["boardings"]==y["row"]["boardings"]:
                keep,drop=(x,y) if x["source"]=="depot" else (y,x)
                trace[row_key(keep)]=trace_entry(keep,run,"included","reviewed-overlap-kept",evidence=digest(note))
                trace[row_key(drop)]=trace_entry(drop,run,"excluded-duplicate","same-run-same-count-reviewed",
                                                kept=row_key(keep),evidence=digest(note))
            else:
                reason="conflicting-counts" if x["row"]["boardings"]!=y["row"]["boardings"] else "unproved-overlap"
                for x in members:trace[row_key(x)]=trace_entry(x,run,"held",reason)
        else:
            for x in members:trace[row_key(x)]=trace_entry(x,run,"held","ambiguous-multiple-rows")
    reported={s:sum(x["row"]["boardings"] for x in allrows if x["source"]==s) for s in SOURCES}
    total=sum(t["contribution"] for t in trace.values())
    excluded=sum(t["reported_boardings"] for t in trace.values() if t["disposition"]=="excluded-duplicate")
    held=sum(t["reported_boardings"] for t in trace.values() if t["disposition"]=="held")
    require(sum(reported.values())==total+excluded+held,"conservation")
    return {"unit":"boardings",**scope_fields(c),"log_pins":pins(logs),"reported":reported,"reported_total":sum(reported.values()),
            "candidate_total":total,"excluded_boardings":excluded,"held_boardings":held,
            "untraceable_rows":sum(t["disposition"]=="held" for t in trace.values()),
            "ready":not any(t["disposition"]=="held" for t in trace.values()),"lineage":dict(sorted(trace.items())),
            "native_effect":False}


def independent_review(c,logs,slips,notes):
    """Planner method: independently traverse the explicit dispatch plan, find each matching row."""
    allrows=rows_of(c,logs);validate_auxiliary(logs,slips,notes)
    assignments=[(assigned_run(c,logs,x,slips),x) for x in allrows]
    require(all(run is not None for run,x in assignments),"planner cannot trace all rows")
    per_run={};expected={}
    for plan in c["dispatch_plan"]:
        run=plan["run"]
        matched=[x for identified,x in assignments if identified==run]
        if not matched:continue
        require(len(matched)<=2,"ambiguous planner match")
        if len(matched)==1:
            x=matched[0];per_run[run]=x["row"]["boardings"]
            expected[row_key(x)]=trace_entry(x,run,"included","unique-assigned-run")
        else:
            d=next((x for x in matched if x["source"]=="depot"),None)
            r=next((x for x in matched if x["source"]=="relief"),None)
            require(d is not None and r is not None and d["row"]["boardings"]==r["row"]["boardings"],"planner conflict")
            note=overlap_note(c,logs,run,d,r,notes)
            require(note is not None,"planner lacks overlap proof")
            per_run[run]=d["row"]["boardings"]
            expected[row_key(d)]=trace_entry(d,run,"included","reviewed-overlap-kept",evidence=digest(note))
            expected[row_key(r)]=trace_entry(r,run,"excluded-duplicate","same-run-same-count-reviewed",
                                            kept=row_key(d),evidence=digest(note))
    require(set(expected)=={row_key(x) for x in allrows},"planner row coverage")
    return {"unit":"boardings",**scope_fields(c),"log_pins":pins(logs),"per_run":dict(sorted(per_run.items())),
            "total":sum(per_run.values()),"lineage":dict(sorted(expected.items())),"native_effect":False}


def measure(c,logs,lineage,expected=None):
    """Count raw active-source rows without a traceable contribution or explained exclusion."""
    count=0
    for x in rows_of(c,logs):
        key=row_key(x);t=lineage.get(key)
        if (not isinstance(t,dict) or t.get("source")!=x["source"] or t.get("revision")!=x["revision"]
            or t.get("row_id")!=x["row"]["row_id"] or t.get("row_sha256")!=digest(x["row"])
            or type(t.get("reported_boardings")) is not int or t["reported_boardings"]!=x["row"]["boardings"]
            or t.get("disposition") not in ("included","excluded-duplicate")
            or (expected is not None and not same(t,expected.get(key)))):
            count+=1;continue
        if t["disposition"]=="included":
            if type(t.get("contribution")) is not int or t["contribution"]!=x["row"]["boardings"]:count+=1
        else:
            keep=lineage.get(t.get("kept_row"))
            if (t.get("reason")!="same-run-same-count-reviewed" or not t.get("evidence_sha256")
                or t.get("contribution")!=0 or not isinstance(keep,dict) or keep.get("disposition")!="included"
                or keep.get("assigned_run")!=t.get("assigned_run") or keep.get("reported_boardings")!=t["reported_boardings"]):
                count+=1
    return count


def correction_evidence(c,old,new,old_row,new_row):
    return {"classification":"fictional_simulation",**scope_fields(c),"source":"relief","issuer":"relief-dispatcher",
            "prior_log_sha256":digest(old),"revised_log_sha256":digest(new),"prior_revision":old["revision"],
            "revised_revision":new["revision"],"row_id":old_row["row_id"],"prior_row_sha256":digest(old_row),
            "revised_row_sha256":digest(new_row),"reason":"fictional count transcription correction from run sheet",
            "corrected_run_sheet":{"source_ref":new_row["source_ref"],"assigned_label":new_row["observed_run"],
                "departure":new_row["departure"],"vehicle":new_row["vehicle"],"prior_reported_boardings":old_row["boardings"],
                "corrected_boardings":new_row["boardings"],"fictional_reviewed":True},"reviewed":True}


def validate_correction(c,initial_logs,active_logs,record):
    if same(initial_logs,active_logs):return record is None
    if not same(initial_logs["depot"],active_logs["depot"]):return False
    old,new=initial_logs["relief"],active_logs["relief"]
    try:
        validate_log(c,old,"relief");validate_log(c,new,"relief")
        if old["revision"]==new["revision"]:return False
        a={x["row_id"]:x for x in old["rows"]};b={x["row_id"]:x for x in new["rows"]}
        if set(a)!=set(b):return False
        changed=[k for k in a if not same(a[k],b[k])]
        if len(changed)!=1:return False
        k=changed[0];x,y=a[k],b[k]
        if not same({**x,"boardings":y["boardings"]},y):return False
        return same(record,correction_evidence(c,old,new,x,y))
    except (KeyError,ValueError,TypeError,AttributeError):
        return False


def revision_lineage(c,old,active,record):
    """Keep every historical relief row traceable; none enters active-source arithmetic twice."""
    require(validate_correction(c,old,active,record) and record is not None,"unreviewed source revision")
    byid={x["row_id"]:x for x in active["relief"]["rows"]}
    return [{"source":"relief","row_id":x["row_id"],"prior_revision":old["relief"]["revision"],
             "prior_row_sha256":digest(x),"prior_boardings":x["boardings"],
             "active_revision":active["relief"]["revision"],"active_row_sha256":digest(byid[x["row_id"]]),
             "active_boardings":byid[x["row_id"]]["boardings"],
             "disposition":"superseded-corrected-row" if x["row_id"]==record["row_id"] else "superseded-identical-row",
             "reason":"retained prior snapshot; active revision counted only once","correction_sha256":digest(record)}
            for x in old["relief"]["rows"]]


def report(c,logs,slips,notes):
    independent=independent_review(c,logs,slips,notes)
    return {"classification":"fictional_simulation","scope":c["scope"],"service_date":c["service_date"],
            "route":c["route"],"unit":"boardings","log_pins":pins(logs),"slips_sha256":digest(slips),
            "notes_sha256":digest(notes),"independent_total":independent["total"],
            "per_run_sha256":digest(independent["per_run"]),"lineage_sha256":digest(independent["lineage"]),
            "reviewer":"transit-planner","fictional_reviewed":True,"native_effect":False}


def evidence_body(c,logs,slips,notes,step):
    if step=="step-01":
        return {"context_sha256":digest(c),**scope_fields(c),"unit":"boardings","count_rule":c["count_rule"]}
    if step=="step-02":
        d=logs["depot"]
        return {"log_sha256":digest(d),"total":sum(x["boardings"] for x in d["rows"]),
                "signed_run_sheets_fixture":[{"row_id":x["row_id"],"sheet":x["source_ref"],"row_sha256":digest(x),"fictional_reviewed":True} for x in d["rows"]]}
    if step=="step-03":
        r=logs["relief"]
        return {"log_sha256":digest(r),"total":sum(x["boardings"] for x in r["rows"]),
                "row_ids":[x["row_id"] for x in r["rows"]],"takeover_notes_sha256":digest(notes)}
    result=analyze(c,logs,slips,notes)
    require(result["ready"],"unresolved comparison")
    if step=="step-04":
        return {"log_pins":pins(logs),"dispatch_slips_sha256":digest(slips),"takeover_notes_sha256":digest(notes),
                "matched_rows":{k:v for k,v in result["lineage"].items() if v["disposition"]=="excluded-duplicate"}}
    if step=="step-05":
        # Explicit verify later distinct relief run rather than treating same vehicle as a duplicate.
        nextrow=max(logs["relief"]["rows"],key=lambda x:x["departure"])
        key="relief:"+nextrow["row_id"]
        require(result["lineage"][key]["disposition"]=="included","next run must remain included")
        return {"result_sha256":digest(result),"unit":"boardings","raw_total":result["reported_total"],
                "total":result["candidate_total"],"excluded":result["excluded_boardings"],
                "next_run_row":key,"next_run_trace_sha256":digest(result["lineage"][key])}
    if step=="step-06":
        indie=independent_review(c,logs,slips,notes)
        require(indie["total"]==result["candidate_total"] and same(indie["lineage"],result["lineage"])
                and measure(c,logs,result["lineage"],indie["lineage"])==0,"review disagreement")
        return report(c,logs,slips,notes)
    raise ValueError("unknown step")


def evidence(c,logs,slips,notes,step):
    return {"classification":"fictional_simulation","scope":c["scope"],"context_sha256":digest(c),
            "guard_reviewed":step in GUARDS,"body":evidence_body(c,logs,slips,notes,step)}


def rehearse(f,phase,mapping):
    c=f["context"];logs=phase["logs"];slips=phase["slips"];notes=phase["takeover_notes"]
    rows_of(c,logs)
    complete=[];blocked=[]
    correction_ok=validate_correction(c,f["before"]["logs"],logs,phase["correction"])
    for m in mapping:
        sid=m["local_step"]
        try:
            require(all(n in complete for n in m["needs"]),"prerequisite")
            # Revalidate relief branch independently if the log changed; never carry stale D03 or later review.
            if sid=="step-03":require(correction_ok,"unreviewed correction")
            supplied=phase["evidence"][sid]
            require(same(supplied,evidence(c,logs,slips,notes,sid)),"scoped evidence/guard")
            complete.append(sid)
        except (ValueError,TypeError,KeyError,AttributeError):
            blocked.append(sid)
    return {"completed":complete,"blocked":blocked,"native_effect":False}


def project(f,phase,mapping,permit):
    c=f["context"];out=rehearse(f,phase,mapping)
    if out["blocked"]:return {}
    result=analyze(c,phase["logs"],phase["slips"],phase["takeover_notes"])
    expected={"fictional_permit":True,**scope_fields(c),"result_sha256":digest(result),"public_release_authorized":False}
    if not same(permit,expected):return {}
    return {**scope_fields(c),"unit":"boardings","total":result["candidate_total"],
            "excluded_boardings":result["excluded_boardings"],"untraceable_rows":result["untraceable_rows"],
            "result_sha256":digest(result),"status":"fictional-reviewed"}


def run_checks(pack,replay):
    total=0
    def check(ok,why):
        nonlocal total
        require(ok,why);total+=1
    def denied(fn,why):
        try:fn()
        except (ValueError,KeyError,TypeError,AttributeError):check(True,why)
        else:raise ValueError("unexpected acceptance: "+why)
    mapping=replay["decision_mapping"]
    check([m["native_decision"] for m in mapping]==[f"D{i:02d}" for i in range(1,7)],"source IDs")
    check([m["pattern"] for m in mapping]==["M03","M38","M22","M23","M21","M36"],"source patterns")
    check([m["source_guard"] for m in mapping]==[False,True,False,True,False,True],"source guards")
    check(replay["source_exception"]["native_before"]=="D04" and replay["source_exception"]["pattern"]=="M04","source interruption")
    summaries=[]
    for f in replay["scenarios"]:
        c=f["context"];before=f["before"];after=f["after"]
        sc=next(x for x in pack["models"][0]["scenarios"] if x["id"]==f["scenario"])
        check(len(sc["steps"])==6 and all(s["id"]==m["local_step"] and s["pattern_ref"]=="pattern:"+m["pattern"]
              and s["needs"]==m["needs"] for s,m in zip(sc["steps"],mapping)),"pack graph")
        check(f["initial_state"]=={"scope":c["scope"],"context_sha256":digest(c),"completed":[],"native_effect":False},"exact initial")
        check(f["classification"]=="fictional_simulation" and sc["classification"]=="fictional_simulation","fictional only")
        check(f["interruption"]["before"]=="step-04" and f["interruption"]["pattern"]=="M04"
              and f["interruption"]["held_row_ids"]==[s["row_id"] for s in after["slips"]],"concrete interruption references")
        b=analyze(c,before["logs"],before["slips"],before["takeover_notes"])
        a=analyze(c,after["logs"],after["slips"],after["takeover_notes"])
        i=independent_review(c,after["logs"],after["slips"],after["takeover_notes"])
        check(rehearse(f,before,mapping)==f["expected_before_recovery"],"scoped interruption; independent D02/D03 retained")
        check(rehearse(f,after,mapping)==f["expected_after_recovery"],"guarded recovered route")
        check(b["untraceable_rows"]==f["expected_before_untraceable"] and not b["ready"] and
              measure(c,before["logs"],b["lineage"])==b["untraceable_rows"],"actual held rows")
        check(a["ready"] and a["reported"]==f["expected_reported"] and a["candidate_total"]==f["expected_total"]
              and a["excluded_boardings"]==f["expected_excluded"] and a["held_boardings"]==0,"actual totals")
        check(i["total"]==a["candidate_total"] and i["per_run"]==f["expected_per_run"] and same(i["lineage"],a["lineage"]),"independent rebuild")
        check(measure(c,after["logs"],a["lineage"],i["lineage"])==a["untraceable_rows"]==0,"source success measure")
        check(len(a["lineage"])==len(rows_of(c,after["logs"])) and a["reported_total"]==a["candidate_total"]+a["excluded_boardings"],"every source row conserved")
        check(a["unit"]=="boardings" and a["native_effect"] is False,"not unique passengers")
        # Wrong or missing slip blocks only comparison branch; original raw data retained.
        for change in ("missing","scope","service_date","row_sha256","assigned_run","relief_revision"):
            bad=clone(after)
            if change=="missing":bad["slips"]=[]
            else:bad["slips"][0][change]="invalid"
            x=analyze(c,bad["logs"],bad["slips"],bad["takeover_notes"])
            check(not x["ready"] and "step-04" in rehearse(f,bad,mapping)["blocked"],"invalid dispatch slip "+change)
        bad=clone(after);bad["slips"].append(clone(bad["slips"][0]))
        check(not analyze(c,bad["logs"],bad["slips"],bad["takeover_notes"])["ready"],"ambiguous slip")
        bad=clone(after);bad["slips"][0]["row_id"]="F-ROW-UNKNOWN"
        denied(lambda:analyze(c,bad["logs"],bad["slips"],bad["takeover_notes"]),"unrelated slip refused")
        bad=clone(after);bad["takeover_notes"][0]["depot_row"]="F-ROW-UNKNOWN"
        denied(lambda:analyze(c,bad["logs"],bad["slips"],bad["takeover_notes"]),"unrelated takeover note refused")
        zero=clone(before)
        spare=next(x for x in zero["logs"]["relief"]["rows"] if x["label_status"]=="spare-label")
        spare["boardings"]=0
        zero_result=analyze(c,zero["logs"],zero["slips"],zero["takeover_notes"])
        check(not zero_result["ready"] and zero_result["lineage"]["relief:"+spare["row_id"]]["disposition"]=="held",
              "zero-count unresolved row still blocks")
        bad=clone(after);bad["takeover_notes"]=[]
        check(not analyze(c,bad["logs"],bad["slips"],bad["takeover_notes"])["ready"],"no inferred duplicate")
        bad=clone(after);bad["takeover_notes"][0]["relief_row_sha256"]="0"*64
        check(not analyze(c,bad["logs"],bad["slips"],bad["takeover_notes"])["ready"],"wrong overlap evidence")
        bad=clone(after);bad["takeover_notes"][0]["takeover_at"]="00:00"
        check(not analyze(c,bad["logs"],bad["slips"],bad["takeover_notes"])["ready"],"wrong takeover time")
        bad=clone(after);bad["slips"][0]["rider_identity"]="fictional forbidden"
        denied(lambda:analyze(c,bad["logs"],bad["slips"],bad["takeover_notes"]),"closed slip, no identity")
        for sid in GUARDS:
            bad=clone(after);bad["evidence"][sid]["guard_reviewed"]=False
            out=rehearse(f,bad,mapping)
            check(sid in out["blocked"] and "step-06" in out["blocked"],"missing guard")
            if sid=="step-02":check("step-03" in out["completed"],"independent relief branch survives depot denial")
        bad=clone(after);bad["evidence"]["step-03"]["scope"]="fictional-other"
        check("step-02" in rehearse(f,bad,mapping)["completed"] and "step-03" in rehearse(f,bad,mapping)["blocked"],"independent depot branch survives relief denial")
        bad=clone(after);bad["evidence"]["step-06"]["body"]["independent_total"]+=1
        check(rehearse(f,bad,mapping)["blocked"]==["step-06"],"planner disagreement")
        bad=clone(after);bad["logs"]["relief"]["rows"][0]["boardings"]+=1
        check("step-03" in rehearse(f,bad,mapping)["blocked"],"tampered log pin")
        bad=clone(after);bad["logs"]["depot"]["rows"][0]["rider_identity"]="fictional forbidden"
        denied(lambda:analyze(c,bad["logs"],bad["slips"],bad["takeover_notes"]),"reject identity field")
        bad=clone(after);bad["logs"]["depot"]["rows"][0]["boardings"]=True
        denied(lambda:analyze(c,bad["logs"],bad["slips"],bad["takeover_notes"]),"numeric boolean rejected")
        bad=clone(after);bad["logs"]["depot"]["rows"].append(clone(bad["logs"]["depot"]["rows"][0]))
        denied(lambda:analyze(c,bad["logs"],bad["slips"],bad["takeover_notes"]),"duplicate raw ID rejected")
        peer=next(p for p in replay["scenarios"] if p["scenario"]!=f["scenario"])
        denied(lambda:analyze(c,{"depot":after["logs"]["depot"],"relief":peer["after"]["logs"]["relief"]},after["slips"],after["takeover_notes"]),"cross-scope dataset denied")
        removed=clone(a["lineage"]);key=next(k for k,v in removed.items() if v["disposition"]=="excluded-duplicate");removed.pop(key)
        check(measure(c,after["logs"],removed,i["lineage"])==1,"missing lineage measured")
        changed=clone(a["lineage"]);changed[key]["kept_row"]="depot:unknown"
        check(measure(c,after["logs"],changed,i["lineage"])==1,"unexplained exclusion measured")
        permit={"fictional_permit":True,**scope_fields(c),"result_sha256":digest(a),"public_release_authorized":False}
        p=project(f,after,mapping,permit)
        check(set(p)==set(replay["projection"]["allowed_candidate_fields"]) and not set(p)&set(replay["projection"]["private_fields"]),"allowlisted candidate projection")
        for invalid in (None,{**permit,"scope":"fictional-other"},{**permit,"result_sha256":"0"*64},{**permit,"public_release_authorized":True}):
            check(project(f,after,mapping,invalid)=={},"no inherited grant")
        check(project(f,before,mapping,permit)=={},"no partial result projection")
        if f["scenario"]=="correction":
            mid=f["intermediate"];m=analyze(c,mid["logs"],mid["slips"],mid["takeover_notes"])
            check(not m["ready"] and m["untraceable_rows"]==2 and m["held_boardings"]==42,"count conflict survives slip")
            check(rehearse(f,mid,mapping)["blocked"]==["step-04","step-05","step-06"],"no chosen winner before correction")
            check(validate_correction(c,before["logs"],after["logs"],after["correction"]),"rev1 retained, explicit pinned correction")
            prior=revision_lineage(c,before["logs"],after["logs"],after["correction"])
            check(same(prior,f["historical_revision_lineage"]) and len(prior)==len(before["logs"]["relief"]["rows"])
                  and sum(x["disposition"]=="superseded-corrected-row" for x in prior)==1,"all historical rows traced, not counted again")
            check(next(x for x in prior if x["disposition"]=="superseded-corrected-row")["prior_boardings"]==22
                  and next(x for x in prior if x["disposition"]=="superseded-corrected-row")["active_boardings"]==20,"explicit count correction")
            bad=clone(after);bad["correction"]["corrected_run_sheet"]["corrected_boardings"]=22
            check("step-03" in rehearse(f,bad,mapping)["blocked"],"unmatched corrected sheet")
            bad=clone(after);bad["correction"]=None
            check(rehearse(f,bad,mapping)["blocked"]==["step-03","step-04","step-05","step-06"],"unapproved revision blocked")
            bad=clone(after);bad["evidence"]["step-03"]=before["evidence"]["step-03"]
            check("step-03" in rehearse(f,bad,mapping)["blocked"],"stale relief branch")
            bad=clone(after);bad["evidence"]["step-06"]["body"]["log_pins"]["relief"]=digest(before["logs"]["relief"])
            check(rehearse(f,bad,mapping)["blocked"]==["step-06"],"stale planner log pin")
        summaries.append({"scenario":f["scenario"],"before":f["expected_before_recovery"],"after":f["expected_after_recovery"],
                          "reported":a["reported"],"reported_total":a["reported_total"],"excluded_boardings":a["excluded_boardings"],
                          "boardings":a["candidate_total"],"untraceable_before":b["untraceable_rows"],"untraceable_after":a["untraceable_rows"],
                          "source_rows":len(a["lineage"]),"native_effect":False})
    return {"assignment":"R096","fixture_checks":total,"scenarios":summaries,"status":"pass","native_effect":False}


def main():
    pack,replay=[json.loads((ROOT/name).read_text(encoding="utf-8")) for name in ("pack.json","replay.json")]
    if len(sys.argv)==3 and sys.argv[1]=="--planner":
        # Independent planner uses source rows and normalization proofs, not analyst totals or expected fixture outputs.
        f=next(s for s in replay["scenarios"] if s["scenario"]==sys.argv[2])
        phase=f["after"]
        require(validate_correction(f["context"],f["before"]["logs"],phase["logs"],phase["correction"]),"unreviewed revision")
        print(json.dumps(independent_review(f["context"],phase["logs"],phase["slips"],phase["takeover_notes"]),indent=2))
        return
    result=run_checks(pack,replay)
    if len(sys.argv)==3 and sys.argv[1]=="--scenario":
        result={**result,"scenarios":[s for s in result["scenarios"] if s["scenario"]==sys.argv[2]]}
        require(bool(result["scenarios"]),"unknown scenario")
    elif len(sys.argv)==3 and sys.argv[1] in ("--trace","--before"):
        f=next(s for s in replay["scenarios"] if s["scenario"]==sys.argv[2])
        phase=f["after"] if sys.argv[1]=="--trace" else f["before"]
        result=analyze(f["context"],phase["logs"],phase["slips"],phase["takeover_notes"])
    else:require(len(sys.argv)==1,"use --scenario, --trace, --before or --planner SCENARIO")
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
