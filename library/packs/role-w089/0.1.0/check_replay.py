"""Fixed nonbinding W089 synthetic tally evidence checks; not a voting system."""
import copy
import hashlib
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT=Path(__file__).resolve().parent
F=json.loads((ROOT/"replay.json").read_text())
PACK=json.loads((ROOT/"pack.json").read_text())
STEPS=["step-%02d"%n for n in range(1,8)]
PUBLIC={"totals_by_design","unresolved_slips"}
ROW={"scope","event","fictional","row_ref","channel","slip","choice","complete","fragment"}


def digest(data):
    return hashlib.sha256(json.dumps(data,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def date(value):
    at=datetime.fromisoformat(value)
    if at.tzinfo is None:raise ValueError("timezone required")
    return at


def matches_fragment(fragment,number):
    text=str(number)
    return (isinstance(fragment,str) and len(fragment)==len(text) and "?" in fragment
            and all(a=="?" or a==b for a,b in zip(fragment,text)))


def reconcile(rows,dispositions,stubs,options,lo,hi,same):
    """Check only the supplied fictional slip records and explicit dispositions."""
    if not all(same(d) and d.get("confirmed") is True for d in dispositions):
        raise ValueError("unreviewed/wrong-scope disposition")
    if len({q["stub_ref"] for q in stubs})!=len(stubs):
        raise ValueError("duplicate stub")
    groups={};unresolved=[];used_dispositions=set()
    for row in rows:
        slip=row["slip"]
        if slip is None:
            related=[(j,d) for j,d in enumerate(dispositions) if d.get("row_ref")==row["row_ref"]]
            if len(related)!=1:raise ValueError("explicit torn ballot disposition required")
            j,d=related[0];used_dispositions.add(j)
            if d["kind"]=="unresolved-torn" and d.get("stub_ref") is None:
                unresolved.append({"unit":"unidentified:"+row["row_ref"],"reason":"unmatched-torn","row_refs":[row["row_ref"]]})
                continue
            if d["kind"]!="verified-stub":raise ValueError("unknown torn ballot disposition")
            matched=[s for s in stubs if same(s) and s.get("reviewed") is True
                     and s.get("stub_ref")==d.get("stub_ref") and s.get("row_ref")==row["row_ref"]
                     and s.get("verified_slip")==d.get("verified_slip")]
            slip=d.get("verified_slip")
            if (len(matched)!=1 or type(slip) is not int or not lo<=slip<=hi
                or not matches_fragment(row["fragment"],slip)):
                raise ValueError("missing exact reviewed stub/fragment match")
        groups.setdefault(slip,[]).append(row)
    register=[];totals={k:0 for k in options}
    for slip,group in sorted(groups.items()):
        choices={q["choice"] for q in group}
        refs=sorted(q["row_ref"] for q in group)
        if len(choices)>1:
            matches=[(j,d) for j,d in enumerate(dispositions)
                     if d.get("kind")=="unresolved-conflict" and d.get("slip")==slip
                     and d.get("row_refs")==refs]
            if len(matches)!=1:raise ValueError("conflicting choices need explicit unresolved disposition")
            j,_=matches[0];used_dispositions.add(j)
            unresolved.append({"unit":"slip:"+str(slip),"reason":"conflicting-choices","row_refs":refs})
        else:
            choice=next(iter(choices))
            totals[choice]+=1
            register.append({"slip":slip,"choice":choice,"row_refs":refs,"channels":sorted({q["channel"] for q in group})})
    if len(used_dispositions)!=len(dispositions):
        raise ValueError("unused or duplicate disposition")
    unresolved.sort(key=lambda q:q["unit"])
    represented=[ref for unit in register+unresolved for ref in unit["row_refs"]]
    if sorted(represented)!=sorted(q["row_ref"] for q in rows):
        raise ValueError("incomplete or duplicate row accounting")
    repeats=sum(len(q["row_refs"])-1 for q in register)
    units=len(register)+len(unresolved)
    if units>hi-lo+1:raise ValueError("accounting units exceed issued range")
    return register,unresolved,totals,repeats,units


def review(f,recovered=False):
    i=f["initial"];e=copy.deepcopy(f["evidence"])
    if recovered:e["step-05"]=copy.deepcopy(f["interruption"]["replacement"])
    scope,event=i["scope"],i["event"]
    completed=[]
    def same(rec):
        return rec.get("scope")==scope and rec.get("event")==event and rec.get("fictional") is True
    def ok(step,condition):
        needs=next(m["needs"] for m in F["decision_mapping"] if m["local_step"]==step)
        if condition and same(e[step]) and set(needs)<=set(completed):
            completed.append(step)
    d1,d2,d3,d4,d5,d6,d7=(e[s] for s in STEPS)
    options=d1["options"];lo,hi=d1["anonymous_range"]
    valid_plan=(len(options)>1 and len(set(options))==len(options)
        and all(isinstance(q,str) and q for q in options) and type(lo) is int and type(hi) is int
        and 0<lo<=hi and d1["issued_count"]==hi-lo+1)
    ok(STEPS[0],valid_plan and d1["one_slip_policy"] is True and d1["issuance_roster_present"] is False
       and not i["actual_participant_identity_values_present"] and date(d1["paper_opens_at"])<date(d1["close_at"]))
    def valid_row(row,channel):
        return (set(row)==ROW and same(row) and row["channel"]==channel
            and row["complete"] is True and row["choice"] in options
            and isinstance(row["row_ref"],str) and row["row_ref"].startswith(event+"-")
            and ((type(row["slip"]) is int and lo<=row["slip"]<=hi and row["fragment"] is None)
                or (channel=="paper" and row["slip"] is None and isinstance(row["fragment"],str)
                    and "?" in row["fragment"] and all(ch.isdigit() or ch=="?" for ch in row["fragment"]))))
    paper,tablet=d2["rows"],d4["rows"]
    ok(STEPS[1],valid_plan and d2["completed_count"]==len(paper)
       and all(valid_row(q,"paper") for q in paper) and len({q["row_ref"] for q in paper})==len(paper)
       and date(d2["opened_at"])==date(d1["paper_opens_at"]) and date(d2["closed_at"])==date(d1["close_at"]))
    ok(STEPS[2],d3["confirmed"] is True and d3["options"]==options
       and d3["anonymous_range"]==d1["anonymous_range"] and d3["practice_rows_cleared"] is True
       and type(d3["live_initial_count"]) is int and d3["live_initial_count"]==0
       and date(d1["paper_opens_at"])<=date(d3["opened_at"])<date(d1["close_at"]))
    ok(STEPS[3],d4["revision"]==i["current_tablet_revision"] and d4["completed_count"]==len(tablet)
       and all(valid_row(q,"tablet") for q in tablet) and len({q["row_ref"] for q in tablet})==len(tablet)
       and date(d4["exported_at"])>=date(d1["close_at"])
       and d4["export_manifest_sha256"]==digest(tablet))
    result=None
    if set(STEPS[:4])<=set(completed) and len({q["row_ref"] for q in paper+tablet})==len(paper+tablet):
        try:result=reconcile(paper+tablet,d5["dispositions"],d5["stubs"],options,lo,hi,same)
        except ValueError:pass
    counted_twice=len([n for n,k in Counter(q["slip"] for q in d5["register"]).items() if k>1])
    ok(STEPS[4],result is not None and d5["confirmed"] is True and d5["revision"]==2
       and d5["paper_sha256"]==digest(paper) and d5["tablet_sha256"]==digest(tablet)
       and d5["tablet_revision"]==d4["revision"]
       and d5["register"]==result[0] and d5["unresolved"]==result[1]
       and d5["identical_repeat_rows"]==result[3] and counted_twice==0)
    if result is not None:
        reg,unresolved,totals,repeats,units=result
        public={"totals_by_design":totals,"unresolved_slips":len(unresolved)}
        # Distinct identifiable slip groups plus unidentified unresolved rows, not persons.
        ok(STEPS[5],d6["confirmed"] is True and d6["reconciliation_revision"]==d5["revision"]
           and d6["totals_by_design"]==totals and d6["unresolved_count"]==len(unresolved)
           and d6["accounted_units"]==units==sum(totals.values())+len(unresolved)
           and d6["completed_input_rows"]==len(paper)+len(tablet)
           and d6["identical_repeat_rows"]==repeats and d6["counted_twice"]==counted_twice==0)
        ok(STEPS[6],d7["confirmed"] is True and d7["reconciliation_revision"]==d5["revision"]
           and d7["public_candidate"]==public and set(d7["public_candidate"])==PUBLIC)
    else:public=None
    ready=STEPS[6] in completed
    return {"completed":completed,"blocked":[s for s in STEPS if s not in completed],
            "public_candidate":public if ready else None,
            "source_measure":len(result[1])+counted_twice if ready else None,
            "counted_twice":counted_twice if ready else None,
            "accounted_units":result[4] if ready else None,
            "identical_repeat_rows":result[3] if ready else None,
            "publication_authorized":False,"native_effect":False}


def receipt_review(c,r):
    a=c["aggregate"]
    return (set(a)==PUBLIC and type(a["unresolved_slips"]) is int and a["unresolved_slips"]>=0
            and isinstance(a["totals_by_design"],dict) and all(type(v) is int and v>=0 for v in a["totals_by_design"].values())
            and set(r)=={"scope","revision","aggregate_sha256","fictional"} and r["fictional"] is True
            and r["scope"]==c["scope"] and r["revision"]==c["revision"] and r["aggregate_sha256"]==digest(a))


def main():
    results=[];checks=0
    def check(condition):
        nonlocal checks
        assert condition
        checks+=1
    for f,sc in zip(F["scenarios"],PACK["models"][0]["scenarios"],strict=True):
        check(f["scenario"]==sc["id"])
        check(all((s["id"],s["pattern_ref"],s["needs"])==(m["local_step"],"pattern:"+m["pattern"],m["needs"])
            for s,m in zip(sc["steps"],F["decision_mapping"],strict=True)))
        pre,post=review(f),review(f,True);before=f["expected_before_recovery"];after=f["expected_after_recovery"]
        check(pre["blocked"]==before["blocked"])
        check(pre["completed"]==before["retained"])
        check(pre["public_candidate"] is None and pre["source_measure"] is None)
        check(post["completed"]==after["completed"])
        check(post["public_candidate"]=={"totals_by_design":after["totals_by_design"],"unresolved_slips":after["unresolved_slips"]})
        check(post["source_measure"]==after["source_measure"] and post["counted_twice"]==0)
        check(post["accounted_units"]==after["accounted_units"] and post["identical_repeat_rows"]==after["identical_repeat_rows"])
        check(not post["native_effect"] and not post["publication_authorized"])
        mutations=[
            ("step-01",["one_slip_policy"],False,"step-01"),
            ("step-01",["issuance_roster_present"],True,"step-01"),
            ("step-02",["completed_count"],999,"step-02"),
            ("step-02",["rows",0,"scope"],"other","step-02"),
            ("step-02",["rows",0,"participant_name"],"FICTION-ID-NOT-ALLOWED","step-02"),
            ("step-02",["rows",0,"slip"],99999,"step-02"),
            ("step-03",["confirmed"],False,"step-03"),
            ("step-03",["practice_rows_cleared"],False,"step-03"),
            ("step-03",["live_initial_count"],1,"step-03"),
            ("step-03",["options"],["other"],"step-03"),
            ("step-04",["revision"],0,"step-04"),
            ("step-04",["export_manifest_sha256"],"0"*64,"step-04"),
            ("step-04",["rows",0,"choice"],"unknown","step-04"),
            ("step-05",["dispositions"],[],"step-05"),
            ("step-05",["confirmed"],False,"step-05"),
            ("step-05",["tablet_sha256"],"0"*64,"step-05"),
            ("step-05",["register",0,"choice"],"unknown","step-05"),
            ("step-06",["confirmed"],False,"step-06"),
            ("step-06",["accounted_units"],999,"step-06"),
            ("step-07",["public_candidate","slip_numbers"],[101],"step-07"),
            ("step-07",["confirmed"],False,"step-07")]
        for step,path,value,block in mutations:
            bad=copy.deepcopy(f)
            target=bad["interruption"]["replacement"] if step=="step-05" else bad["evidence"][step]
            for key in path[:-1]:target=target[key]
            target[path[-1]]=value
            out=review(bad,True)
            check(block in out["blocked"] and out["public_candidate"] is None)
            if block=="step-02":check("step-04" in out["completed"])
            if block in {"step-03","step-04"}:check("step-02" in out["completed"])
        # Double-counted private register is rejected, not silently normalized.
        bad=copy.deepcopy(f);reg=bad["interruption"]["replacement"]["register"];reg.append(copy.deepcopy(reg[0]))
        check("step-05" in review(bad,True)["blocked"])
        # Cross-context row with identical numeric range still does not match.
        bad=copy.deepcopy(f);other=next(s for s in F["scenarios"] if s["scenario"]!=f["scenario"])
        bad["evidence"]["step-02"]["rows"][0]=copy.deepcopy(other["evidence"]["step-02"]["rows"][0])
        check("step-02" in review(bad,True)["blocked"])
        if f["scenario"]=="transfer":
            for key,value in (("verified_slip",103),("row_ref","wrong-row"),("reviewed",False),("scope","other")):
                bad=copy.deepcopy(f);bad["interruption"]["replacement"]["stubs"][0][key]=value
                check("step-05" in review(bad,True)["blocked"])
            check(matches_fragment("?02",102) and not matches_fragment("?02",103))
        if f["scenario"]=="correction":
            bad=copy.deepcopy(f);bad["interruption"]["replacement"]["dispositions"][0]["kind"]="prefer-digital"
            check("step-05" in review(bad,True)["blocked"])
        results.append({"scenario":f["scenario"],"before":pre,"after":post})
    n=F["aggregate_review"]
    check(not receipt_review(n["candidate"],n["initial_receipt"]))
    check(receipt_review(n["candidate"],n["replacement_receipt"]))
    check(not receipt_review(n["candidate"],{**n["replacement_receipt"],"slip_numbers":[101]}))
    check(len({s["initial"]["scope"] for s in F["scenarios"]})==3)
    print(json.dumps({"assignment":"R089","status":"pass","scenarios":4,"fixture_checks":checks,
                      "results":results,"aggregate_receipt_review":"pass","native_effect":False},indent=2))


if __name__=="__main__":
    main()
