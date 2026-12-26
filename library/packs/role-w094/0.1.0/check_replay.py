"""W094 local fictional regression lab. No owner code, network, or native effects."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).parent
FIELDS = {"classification","scope","build","starting_revision","sample_sha256","query","branch","page_size","order","actions"}
ACTIONS = ["open","next","back","clear","back","next"]
BRANCHES = {"A","B"}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(d):
    return hashlib.sha256(json.dumps(d, sort_keys=True, separators=(",",":"), ensure_ascii=False, allow_nan=False).encode()).hexdigest()


def clone(d):
    return json.loads(json.dumps(d))


def validate_sample(rows):
    need(isinstance(rows,list) and 6 <= len(rows) <= 40, "sample bounds")
    need(all(isinstance(r,dict) and set(r)=={"id","title","branch"} and isinstance(r["id"],str)
             and r["id"].startswith("F") and isinstance(r["title"],str) and r["title"].startswith("Fictional ")
             and len(r["title"])<=100 and r["branch"] in BRANCHES for r in rows), "nonfictional or malformed catalogue")
    need(len({r["id"] for r in rows})==len(rows), "duplicate item ID")


def validate_note(note, rows):
    validate_sample(rows)
    need(isinstance(note,dict) and set(note)==FIELDS and note["classification"]=="fictional_simulation", "closed fictional note")
    need(note["sample_sha256"]==digest(rows) and note["order"]=="title_then_id"
         and isinstance(note["query"],str) and note["query"].startswith("Fictional ")
         and len(note["query"])<=100 and note["branch"] in BRANCHES
         and type(note["page_size"]) is int and 2<=note["page_size"]<=5
         and note["actions"]==ACTIONS and note["scope"].startswith("fictional-"),"unsupported or unpinned note")
    need(isinstance(note["build"],str) and note["build"].startswith("fictional-build-")
         and note["starting_revision"].startswith("fictional-revision-"),"missing revision/build")


def page(rows,state,limit):
    # Actual data filter, deterministic stable order, then page slice.
    found=sorted((r for r in rows if state["query"].casefold() in r["title"].casefold()
                   and (state["branch"] is None or r["branch"]==state["branch"])),
                 key=lambda r:(r["title"].casefold(),r["id"]))
    start=(state["page"]-1)*limit
    return {"state":clone(state),"ids":[r["id"] for r in found[start:start+limit]],
            "branches":[r["branch"] for r in found[start:start+limit]],"total":len(found),
            "next_available":start+limit<len(found)}


def run_search(note, rows, defect=None):
    validate_note(note,rows)
    initial={"query":note["query"],"branch":note["branch"],"page":1}
    history=[]; state=None; trace=[]
    for action in note["actions"]:
        if action=="open":
            state=clone(initial)
        elif action=="next":
            need(page(rows,state,note["page_size"])["next_available"],"no next page")
            history.append(clone(state)); state={**state,"page":state["page"]+1}
            if defect=="drop-forward":state["branch"]=None
        elif action=="back":
            need(bool(history),"no back history")
            state=history.pop()
            if defect=="drop-back":state["branch"]=None
        elif action=="clear":
            history.append(clone(state)); state={**state,"branch":None,"page":1}
        trace.append({"action":action,**page(rows,state,note["page_size"])})
    return trace


def independent_expected(note, rows):
    # Second method: pre-order the full sample, split matching IDs into branch lists,
    # then compare fixed reader itinerary. Does not use page() or history implementation.
    validate_note(note,rows)
    byid={r["id"]:r for r in rows}
    ordered=sorted(byid, key=lambda key:(byid[key]["title"].casefold(),key))
    matching=[key for key in ordered if note["query"].casefold() in byid[key]["title"].casefold()]
    filtered=[key for key in matching if byid[key]["branch"]==note["branch"]]
    size=note["page_size"]
    need(len(filtered)>size and size*2<len(matching)<=size*3, "require two filtered and three overall pages")
    return [filtered[:size],filtered[size:2*size],filtered[:size],matching[:size],filtered[:size],filtered[size:2*size]]


def trace_valid(trace,note,rows,expected):
    # Verify actual results and exact navigation state, not only a claimed pass.
    if expected!=independent_expected(note,rows): return False
    if [x["ids"] for x in trace]!=expected or [x["action"] for x in trace]!=ACTIONS: return False
    for i,x in enumerate(trace):
        st=x["state"]; branch=None if i==3 else note["branch"]
        if st!={"query":note["query"],"branch":branch,"page":[1,2,1,1,1,2][i]}:return False
        if i==3:
            if set(x["branches"])!=BRANCHES:return False
        elif set(x["branches"])!={note["branch"]}:return False
    return True


def receipt(note, rows, dated_on, trace, fictional_minutes):
    # Independently replayed exercise report; timing is fictional, not measured human speed.
    return {"classification":"fictional_simulation","scope":note["scope"],
            "build":note["build"],"sample_sha256":digest(rows),"note_sha256":digest(note),
            "dated_on":dated_on,"trace_sha256":digest(trace),"fictional_clock":{"start":"09:00","end":f"09:{fictional_minutes:02d}","measured":False},"fictional_minutes":fictional_minutes,
            "questions_to_developer":0,"native_effect":False}


def check_step(f,n,rec,scoped_review):
    note,rows=f["review_note"],f["sample"]
    try:
        validate_note(note,rows)
        e=f["evidence"][f"step-{n:02}"]
        need(e["scope"]==note["scope"] and e["revision"]==note["build"] and e["fictional"] is True,"scope/version")
        if n in (5,6): need(e["guard_reviewed"] is True,"guard")
        body=e["body"]
        if n==1:
            failing=run_search(note,rows,f["defect"])
            need(not trace_valid(failing,note,rows,f["expected_ids"]) and body=={"starting_revision":note["starting_revision"],"query":note["query"],"failing_trace_sha256":digest(failing)},"failing baseline")
        elif n==2:
            need(body=={"persist":["next","back"],"clear":{"branch":None,"page":1},"actions":ACTIONS},"acceptance checks")
        elif n==3:
            need(body=={"sample_sha256":digest(rows),"order":"title_then_id","matching_pages":3}
                 and f["expected_ids"]==independent_expected(note,rows),"sample")
        elif n==4:
            need(rec is True and scoped_review==f["recovery_expected"],"interruption not recovered")
            need(body=={"note_sha256":digest(note),"build":note["build"],"sample_sha256":digest(rows),"expected_ids":f["expected_ids"]}
                 and trace_valid(run_search(note,rows),note,rows,f["expected_ids"]),"review build")
        elif n==5:
            t=run_search(note,rows)
            need(body==f["reviewer_report"] and body==receipt(note,rows,f["dated_on"],t,f["fictional_minutes"])
                 and f["reviewer_trace"]==t and trace_valid(t,note,rows,f["expected_ids"]),"independent report")
        else:
            need(body=={"starting_revision":note["starting_revision"],"build":note["build"],
                        "note_sha256":digest(note),"sample_sha256":digest(rows),
                        "review_sha256":digest(f["reviewer_report"]),"query":note["query"],
                        "native_effect":False},"review record")
        return True
    except (ValueError,KeyError,TypeError,AttributeError):
        return False


def recovery(f):
    note,rows=f["review_note"],f["sample"]
    trace=run_search(note,rows)
    return {"fictional":True,"scope":note["scope"],"build":note["build"],
            "note_sha256":digest(note),"sample_sha256":digest(rows),
            "return_ids":trace[2]["ids"],"return_branch":trace[2]["state"]["branch"],
            "return_after_reset_ids":trace[4]["ids"],"walkthrough_sha256":digest(trace),
            "product_lead_reviewed":True,"reviewer_reviewed":True}


def rehearse(f, mapping, recovered):
    completed=[];blocked=[]
    try:
        recovered_ok=(recovered and f["interruption"]["recovery_evidence"]==recovery(f)
                      and f["interruption"]["recovery_evidence"]==f["recovery_expected"])
    except (ValueError,KeyError,TypeError,AttributeError):recovered_ok=False
    for d in mapping:
        sid=d["local_step"]; n=int(sid[-2:])
        if all(x in completed for x in d["needs"]) and check_step(f,n,recovered_ok,f["interruption"].get("recovery_evidence")):
            completed.append(sid)
        else:blocked.append(sid)
    return {"completed":completed,"blocked":blocked,"native_effect":False}


def projection(f,out,permit):
    note=f["review_note"]
    eligible={"fictional_permit":True,"scope":note["scope"],"build":note["build"],"note_sha256":digest(note),"public_release_authorized":False}
    if (out["blocked"] or not isinstance(permit,dict) or permit!=eligible
        or permit["fictional_permit"] is not True or permit["public_release_authorized"] is not False):return {}
    return {"scope":note["scope"],"build":note["build"],"sample_sha256":note["sample_sha256"],
            "note_sha256":digest(note),"status":"fictional-review-complete"}


def run_checks(pack,replay):
    checks=0
    def check(condition,reason):
        nonlocal checks
        need(condition,reason);checks+=1
    mapping=replay["decision_mapping"]
    check([m["native_decision"] for m in mapping]==["D01","D02","D03","D04","D05","D06"],"native map")
    check([m["pattern"] for m in mapping]==["M31","M08","M15","M42","M32","M58"],"pattern refs")
    check([m["source_guard"] for m in mapping]==[False]*4+[True,True],"source guards")
    check(replay["source_exception"]["before"]=="step-04" and replay["source_exception"]["pattern"]=="M55","back interruption")
    summaries=[]
    for f in replay["scenarios"]:
        note,rows=f["review_note"],f["sample"]
        sc=next(s for s in pack["models"][0]["scenarios"] if s["id"]==f["scenario"])
        check(all(s["id"]==m["local_step"] and s["pattern_ref"]=="pattern:"+m["pattern"]
                  and s["needs"]==m["needs"] for s,m in zip(sc["steps"],mapping)) and len(sc["steps"])==6,"pack graph")
        failed=run_search(note,rows,f["defect"]); fixed=run_search(note,rows)
        check(failed==f["starting_failure_trace"] and not trace_valid(failed,note,rows,f["expected_ids"]),"actual starting defect")
        check(trace_valid(fixed,note,rows,f["expected_ids"]),"actual fixed navigation")
        before=rehearse(f,mapping,False);after=rehearse(f,mapping,True)
        check(before==f["expected_before_recovery"],"scoped interruption")
        check(after==f["expected_after_recovery"],"review completion")
        check(f["interruption"]["initial_evidence"]!=recovery(f),"missing return example")
        check(f["fictional_minutes"]>0 and f["reviewer_report"]["questions_to_developer"]==0,"fictional timing trace")
        for step,field,value,blocked in [(2,"body",{},["step-02","step-04","step-05","step-06"]),
             (3,"scope","fictional-other",["step-03","step-04","step-05","step-06"]),
             (5,"guard_reviewed",False,["step-05","step-06"]),(5,"revision","fictional-build-stale",["step-05","step-06"]),
             (6,"guard_reviewed",False,["step-06"])]:
            bad=clone(f);bad["evidence"][f"step-{step:02}"][field]=value
            check(rehearse(bad,mapping,True)["blocked"]==blocked,"scope/guard/prerequisite")
        bad=clone(f);bad["interruption"]["recovery_evidence"]["return_branch"]="wrong"
        check(rehearse(bad,mapping,True)==before,"bad return path")
        bad=clone(f);bad["reviewer_trace"][1]["ids"]=["F-wrong"]
        check(rehearse(bad,mapping,True)["blocked"]==["step-05","step-06"],"changed report")
        bad=clone(f);bad["reviewer_report"]["build"]="fictional-build-stale";bad["evidence"]["step-05"]["body"]=bad["reviewer_report"]
        check(rehearse(bad,mapping,True)["blocked"]==["step-05","step-06"],"stale report rejection")
        bad=clone(f);bad["sample"][0]["title"]="Fictional tampered"
        check(not rehearse(bad,mapping,True)["completed"],"sample tamper")
        permit={"fictional_permit":True,"scope":note["scope"],"build":note["build"],"note_sha256":digest(note),"public_release_authorized":False}
        p=projection(f,after,permit)
        check(set(p)==set(replay["projection"]["allowed_candidate_fields"]) and not set(p)&set(replay["projection"]["private_fields"]),"private projection")
        for denied in (None,{**permit,"scope":"other"},{**permit,"build":"stale"},{**permit,"public_release_authorized":True}):
            check(projection(f,after,denied)=={},"no inherited grants")
        check(projection(f,before,permit)=={},"no partial release")
        if f["scenario"]=="correction":
            stale=f["withdrawn_report"]
            check(stale["trace_sha256"]==f["reviewer_report"]["trace_sha256"] and stale["build"]!=note["build"],"same results not same build")
            bad=clone(f);bad["reviewer_report"]=stale;bad["evidence"]["step-05"]["body"]=stale
            check(rehearse(bad,mapping,True)["blocked"]==["step-05","step-06"],"withdrawn report cannot complete")
        summaries.append({"scenario":f["scenario"],"before":before,"after":after,"filtered_pages":f["expected_ids"][:2],
                          "reset_ids":f["expected_ids"][3],"fictional_minutes":f["fictional_minutes"],"questions_to_developer":0})
    return {"assignment":"R094","fixture_checks":checks,"scenarios":summaries,"status":"pass","native_effect":False}


def main():
    if len(sys.argv)==3 and sys.argv[1]=="--replay-packet":
        path=Path(sys.argv[2])
        need(path.is_file() and path.stat().st_size<=64*1024,"packet missing or too large")
        data=json.loads(path.read_text(encoding="utf-8"))
        need(isinstance(data,dict) and set(data)=={"review_note","sample"},"closed review packet")
        print(json.dumps({"note_sha256":digest(data["review_note"]),
                          "trace":run_search(data["review_note"],data["sample"]),
                          "native_effect":False},indent=2))
        return
    pack,replay=[json.loads((ROOT/name).read_text(encoding="utf-8")) for name in ("pack.json","replay.json")]
    if len(sys.argv)==3 and sys.argv[1]=="--packet":
        f=next(x for x in replay["scenarios"] if x["scenario"]==sys.argv[2])
        validate_note(f["review_note"],f["sample"])
        print(json.dumps({"review_note":f["review_note"],"sample":f["sample"]},indent=2))
    elif len(sys.argv)==3 and sys.argv[1]=="--review":
        f=next(x for x in replay["scenarios"] if x["scenario"]==sys.argv[2])
        trace=run_search(f["review_note"],f["sample"])
        need(trace_valid(trace,f["review_note"],f["sample"],f["expected_ids"]),"review failed")
        print(json.dumps({"review_note":f["review_note"],"trace":trace,"report":receipt(f["review_note"],f["sample"],f["dated_on"],trace,f["fictional_minutes"])},indent=2))
    else:
        need(len(sys.argv)==1,"use --review SCENARIO, --packet SCENARIO, or --replay-packet PATH")
        print(json.dumps(run_checks(pack,replay),indent=2))


if __name__=="__main__":
    main()
