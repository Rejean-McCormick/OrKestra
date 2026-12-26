"""Opt-in check of finite fictional documents; no native register or workflow execution."""
import copy
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).parent
PACK=json.loads((ROOT/"pack.json").read_text())
REPLAY=json.loads((ROOT/"replay.json").read_text())
ROLE={"step-01":"civil-engineer","step-02":"city-project-officer","step-03":"civil-engineer",
      "step-04":"civil-engineer","step-05":"review-engineer","step-06":"civil-engineer"}
# Independent finite corpus boundaries, not a live authority registry.
CASES={
 "REV-A":("roadworks-a","CH17","Maple Street","Market Street","D17","A","B",["A12","A13"],["B21","B22"],"P2","P1","PB1","missing-code"),
 "REV-B":("campus-b","FAC8","Campus walkway register","East-west campus boundary","FAC-D4","east","west",["E07","E08"],["W09","W10"],"C4","C3","CW2","foreign-project"),
 "REV-C":("regional-c","RC9","Regional corridor register","North-south corridor boundary","RC-D6","north","south",["N11","N12"],["S13","S14"],"Q8","Q7","QS2","conflicting-sector")}


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def outside_count(register, excluded, revision):
    return sum(register.get(t)==revision for t in excluded)


def inspect(f, *, recovered=False):
    case=f["case_ref"]
    scope,project,location,boundary,decision,s_in,s_out,inside,outside,new,prior,outplan,kind=CASES[case]
    tasks=inside+outside
    sectors={t:s_in if t in inside else s_out for t in tasks}
    initial={t:prior if t in inside else outplan for t in tasks}
    desired={t:new if t in inside else initial[t] for t in tasks}
    ids=f["identities"];ev=f["evidence"];intr=f["interruption"]
    team={s_in:case+"-included-team",s_out:case+"-excluded-team"}
    expected_title={t:{"scope":scope,"project":project,"task":t,"sector":sectors[t],
                       "sheet_ref":case+"-sheet-"+t,"issue_version":"issue-2" if t in inside else "issue-1",
                       "issue_date":"2030-04-14" if t in inside else "2030-04-01",
                       "signed_source_fixture":True} for t in tasks}
    state=f["initial"];query=case+"-query";note_ref=case+"-scope-note"
    old_index=case+"-index-v1";new_index=case+"-index-v2"
    correct_initial=(f["scope"]==scope and f["project"]==project and f["location"]==location
                     and state["register_links"]==initial and state["assignment_sectors"]==sectors
                     and state["requested_revision"]==new and state["authority_expansion"] is False
                     and state["native_effect"] is False and len(set(ids.values()))==4
                     and f["title_block_evidence"]==expected_title and f["team_readers"]==team)
    steps=next(s["steps"] for s in PACK["models"][0]["scenarios"] if s["id"]==f["scenario"])
    guards={m["local_step"]:m["source_guard"] for m in REPLAY["decision_mapping"]}
    completed=[];register=dict(initial);validated=False

    def exact_index(index, ref, complete):
        rows=index.get("rows",[])
        if (index.get("ref")!=ref or index.get("scope")!=scope or index.get("project")!=project
                or len(rows)!=len(tasks) or {r.get("task") for r in rows}!=set(tasks)): return False
        differences=[r for r in rows if r!=expected_title[r["task"]]]
        if complete: return not differences
        # D03 merely collects the unresolved entry; only exactly one named
        # issue is acceptable as documentary evidence, not an approved match.
        target=outside[0] if kind=="conflicting-sector" else inside[1]
        if len(differences)!=1 or differences[0]["task"]!=target: return False
        bad=copy.deepcopy(expected_title[target])
        if kind=="missing-code":bad["sector"]=None
        elif kind=="foreign-project":bad.update(scope="other-campus",project="OTHER8")
        else:bad["sector"]=s_in
        return differences[0]==bad

    expected_note={"note_ref":note_ref,"scope":scope,"project":project,"query_ref":query,
                   "decision_ref":decision,"revision":new,"index_ref":new_index,
                   "included":inside,"excluded":outside,"boundary":boundary}
    note_digest=digest(expected_note)

    def review_ok(r,actor,time):
        return r=={"reviewed_by":actor,"scope":scope,"note_ref":note_ref,"note_sha256":note_digest,
                    "decision_ref":decision,"review_date":"2030-04-15","minute":time,"included":inside,"excluded":outside,"fictional":True}

    for s in steps:
        sid=s["id"];e=ev.get(sid,{});d=e.get("data",{})
        if (not correct_initial or not set(s["needs"]).issubset(completed)
                or e.get("scope")!=scope or s["scope"]!=scope or e.get("case_ref")!=case
                or e.get("project")!=project or e.get("actor")!=ids[ROLE[sid]] or e.get("fictional") is not True
                or type(e.get("minute")) is not int or any(e["minute"]<ev[k]["minute"] for k in s["needs"])
                or (guards[sid] and e.get("source_guard_reviewed") is not True) or d.get("query_ref")!=query):continue
        minute=e["minute"];ok=False
        if sid=="step-01":
            ok=(d.get("project")==project and d.get("location")==location and d.get("revision")==new
                and d.get("requested_assignments")==tasks)
        elif sid=="step-02":
            ok=d.get("approval")=={"decision_ref":decision,"scope":scope,"project":project,"revision":new,
                 "boundary":boundary,"authorized_sector":s_in,"authorized_assignments":inside,
                 "status":"current-approved-fixture","signed_fixture":True,"issuer_ref":ids["city-project-officer"]}
        elif sid=="step-03":
            ok=(exact_index(d.get("index",{}),old_index,False) and d.get("observation")=="collection only; target row unresolved")
        elif sid=="step-04":
            r=intr["recovery_evidence"];target=outside[0] if kind=="conflicting-sector" else inside[1]
            ok=(recovered and intr.get("before")=="step-04" and intr.get("type")==kind and intr.get("history_only") is True
                and r.get("scope")==scope and r.get("project")==project and r.get("actor")==ids["document-control"]
                and r.get("fictional") is True and r.get("reviewed_fixture") is True and r.get("supersedes")==old_index
                and type(r.get("minute")) is int and ev["step-03"]["minute"]<r["minute"]<minute
                and r.get("target_task")==target and r.get("title_block_check")==expected_title[target]
                and exact_index(r.get("corrected_index",{}),new_index,True)
                and d.get("note")==expected_note and d.get("note_sha256")==note_digest
                and review_ok(d.get("author_review"),ids["civil-engineer"],minute))
        elif sid=="step-05":
            ok=(minute>ev["step-04"]["minute"] and d.get("note_sha256")==note_digest
                and ids["review-engineer"]!=ids["civil-engineer"]
                and review_ok(d.get("independent_review"),ids["review-engineer"],minute))
        elif sid=="step-06":
            proposed=d.get("proposed_register",{})
            confirmations=d.get("confirmations",[])
            # Each sector team confirms its own links, never the other team's.
            ok=(d.get("note_sha256")==note_digest and proposed==desired
                and outside_count(proposed,outside,new)==0 and minute>ev["step-05"]["minute"]
                and len(confirmations)==2 and {r.get("sector") for r in confirmations}=={s_in,s_out}
                and all(c=={"scope":scope,"project":project,"sector":c["sector"],"reader":team[c["sector"]],
                           "register_links":{t:desired[t] for t in (inside if c["sector"]==s_in else outside)},
                           "note_sha256":note_digest,"minute":minute,"fictional":True} for c in confirmations))
            if ok:register=dict(proposed);validated=True
        if ok:completed.append(sid)
    return {"retained":completed,"blocked":[s["id"] for s in steps if s["id"] not in completed],
            "register_links":register,"outside_inherited_revision":outside_count(register,outside,new),
            "proposed_register_validated":validated,"native_effect":False}


def projection(f, *, scope, reader, sector, recovered=False, public=False):
    """Construct only the exact fictional sector-specific link projection."""
    if public or f["case_ref"] not in CASES:return None
    case=f["case_ref"];expected_scope,project,_,_,_,s_in,s_out,inside,outside,*_=CASES[case]
    p=f["fixture_projection_policy"];team={s_in:case+"-included-team",s_out:case+"-excluded-team"}
    if (scope!=expected_scope or scope!=f["scope"] or scope!=p.get("scope") or sector not in team
            or reader!=team[sector] or p.get("team_readers")!=team or p.get("public_release_authorized") is not False):return None
    result=inspect(f,recovered=recovered)
    if not result["proposed_register_validated"]:return None
    tasks=inside if sector==s_in else outside
    return {"scope":scope,"project":project,"sector":sector,"register_links":{t:result["register_links"][t] for t in tasks}}


def main():
    checks=0
    def check(condition,label):
        nonlocal checks
        if not condition:raise AssertionError(label)
        checks+=1
    mapping=REPLAY["decision_mapping"]
    graph=[("D01","M04","Civil engineer",False,[]),("D02","M38","City project officer",True,["step-01"]),
           ("D03","M09","Civil engineer",False,["step-01"]),("D04","M03","Civil engineer",True,["step-02","step-03"]),
           ("D05","M33","Review engineer",True,["step-04"]),("D06","M16","Civil engineer",True,["step-05"])]
    check([(m["native_decision"],m["pattern"],m["actor"],m["source_guard"],m["needs"]) for m in mapping]==graph,"source graph")
    check(REPLAY["source_exception"]["native_before"]=="D04" and REPLAY["source_exception"]["pattern"]=="M38","source exception")
    scenarios={s["id"]:s for s in PACK["models"][0]["scenarios"]}
    check(set(scenarios)=={f["scenario"] for f in REPLAY["scenarios"]},"scenario coverage")
    check(len({f["scope"] for f in REPLAY["scenarios"]})==3,"independent scopes")
    outputs=[]
    for f in REPLAY["scenarios"]:
        label=f["scenario"];sc=scenarios[label];case=f["case_ref"];scope,project,_,_,_,s_in,s_out,inside,outside,new,*_=CASES[case]
        for m,s in zip(mapping,sc["steps"]):
            check(s["id"]==m["local_step"] and s["pattern_ref"]=="pattern:"+m["pattern"] and s["needs"]==m["needs"] and s["role"]==ROLE[s["id"]],label+" graph "+s["id"])
        before=inspect(f);after=inspect(f,recovered=True)
        check(before==f["expected_before_recovery"],label+" blocked and retained")
        check(after==f["expected_after_recovery"],label+" exact register links and zero leakage")
        check(set(before["retained"]).issubset(after["retained"]),label+" retained independent evidence")
        for sid in ROLE:
            for key,value in [("scope","foreign"),("case_ref","foreign"),("project","other"),("actor","unassigned"),("fictional",False)]:
                bad=copy.deepcopy(f);bad["evidence"][sid][key]=value
                check(sid in inspect(bad,recovered=True)["blocked"],label+" invalid "+sid+" "+key)
            if next(m["source_guard"] for m in mapping if m["local_step"]==sid):
                bad=copy.deepcopy(f);bad["evidence"][sid]["source_guard_reviewed"]=False
                check(sid in inspect(bad,recovered=True)["blocked"],label+" missing guard")
        mutations=[
            ("step-01",("revision",),"obsolete"),("step-01",("requested_assignments",),inside),
            ("step-02",("approval","scope"),"foreign"),("step-02",("approval","revision"),"old"),
            ("step-02",("approval","signed_fixture"),False),("step-02",("approval","status"),"withdrawn"),
            ("step-02",("approval","authorized_assignments"),inside+outside),("step-02",("approval","authorized_sector"),s_out),
            ("step-02",("approval","decision_ref"),"unverified"),("step-03",("index","rows"),[]),
            ("step-03",("index","rows",0,"issue_version"),"old"),
            ("step-04",("note","included"),inside+outside),("step-04",("note","excluded"),[]),
            ("step-04",("note_sha256",),"0"*64),("step-04",("author_review","reviewed_by"),f["identities"]["review-engineer"]),
            ("step-05",("independent_review","reviewed_by"),f["identities"]["civil-engineer"]),
            ("step-05",("independent_review","note_sha256"),"0"*64),("step-05",("independent_review","included"),inside+outside),
            ("step-05",("independent_review","minute"),0),("step-05",("independent_review","review_date"),"2030-04-01"),("step-06",("proposed_register",outside[0]),new),
            ("step-06",("proposed_register",inside[0]),"old"),("step-06",("confirmations",0,"reader"),case+"-excluded-team"),
            ("step-06",("confirmations",1,"register_links"),f["evidence"]["step-06"]["data"]["proposed_register"]),
            ("step-06",("confirmations",),[]),("step-06",("note_sha256",),"stale")]
        for sid,path,value in mutations:
            bad=copy.deepcopy(f);node=bad["evidence"][sid]["data"]
            for k in path[:-1]:node=node[k]
            node[path[-1]]=value;result=inspect(bad,recovered=True)
            check(sid in result["blocked"] and "step-06" in result["blocked"] and result["register_links"]==f["initial"]["register_links"],label+" rejected "+str(path))
            if sid=="step-02":check("step-03" in result["retained"],label+" collected index independent of decision")
            if sid=="step-03":check("step-02" in result["retained"],label+" authority evidence independent of index")
        for key,value in [("scope","foreign"),("project","foreign"),("actor","wrong"),("minute",0),("reviewed_fixture",False),("supersedes","old"),("title_block_check",{})]:
            bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"][key]=value
            check("step-04" in inspect(bad,recovered=True)["blocked"],label+" invalid recovery "+key)
        for key,value in [("sector","wrong"),("project","other"),("issue_version","old"),("issue_date","2030-04-01"),("sheet_ref","unverified"),("signed_source_fixture",False)]:
            bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"]["corrected_index"]["rows"][0][key]=value
            check("step-04" in inspect(bad,recovered=True)["blocked"],label+" incorrect corrected row "+key)
        bad=copy.deepcopy(f)
        rows=bad["interruption"]["recovery_evidence"]["corrected_index"]["rows"]
        rows[1]=copy.deepcopy(rows[0])
        check("step-04" in inspect(bad,recovered=True)["blocked"],label+" duplicate row rejected")
        bad=copy.deepcopy(f)
        note=bad["evidence"]["step-04"]["data"]["note"]
        note["included"]=inside+outside
        forged=digest(note)
        bad["evidence"]["step-04"]["data"]["note_sha256"]=forged
        bad["evidence"]["step-04"]["data"]["author_review"]["note_sha256"]=forged
        bad["evidence"]["step-05"]["data"]["note_sha256"]=forged
        bad["evidence"]["step-05"]["data"]["independent_review"]["note_sha256"]=forged
        check("step-04" in inspect(bad,recovered=True)["blocked"],label+" rehashed unauthorized expansion rejected")
        bad=copy.deepcopy(f)
        bad["evidence"]["step-06"]["data"]["confirmations"][1]=copy.deepcopy(bad["evidence"]["step-06"]["data"]["confirmations"][0])
        check("step-06" in inspect(bad,recovered=True)["blocked"],label+" duplicate team receipt rejected")
        poisoned=copy.deepcopy(f["evidence"]["step-06"]["data"]["proposed_register"]);poisoned[outside[0]]=new
        check(outside_count(poisoned,outside,new)==1,label+" metric detects one leaked assignment")
        for sector,tasks in [(s_in,inside),(s_out,outside)]:
            reader=f["team_readers"][sector]
            check(projection(f,scope=scope,reader=reader,sector=sector) is None,label+" no unreviewed projection")
            v=projection(f,scope=scope,reader=reader,sector=sector,recovered=True)
            check(set(v["register_links"])==set(tasks) and f["private_evidence"]["restricted_note"] not in json.dumps(v),label+" own-sector projection")
            other=s_out if sector==s_in else s_in
            check(projection(f,scope=scope,reader=reader,sector=other,recovered=True) is None,label+" cross-sector denied")
            check(projection(f,scope="other",reader=reader,sector=sector,recovered=True) is None,label+" cross-scope denied")
            check(projection(f,scope=scope,reader=reader,sector=sector,recovered=True,public=True) is None,label+" public denied")
        bad=copy.deepcopy(f);bad["private_evidence"]["restricted_note"]="FICTIONAL-PRIVATE-INJECT"
        check(projection(bad,scope=scope,reader=f["team_readers"][s_in],sector=s_in,recovered=True)==projection(f,scope=scope,reader=f["team_readers"][s_in],sector=s_in,recovered=True),label+" restricted note excluded")
        bad=copy.deepcopy(f);bad["initial"]["register_links"][inside[0]]=f["private_evidence"]["restricted_note"]
        check(projection(bad,scope=scope,reader=f["team_readers"][s_in],sector=s_in,recovered=True) is None,label+" private text in link rejected")
        outputs.append({"scenario":label,"before":before,"after":after})
    a,b,*_=REPLAY["scenarios"]
    check(projection(b,scope=a["scope"],reader=a["team_readers"]["A"],sector="east",recovered=True) is None,"context reuse denied")
    print(json.dumps({"assignment":"R063","fixture_checks":checks,"scenarios":len(outputs),"status":"pass","native_effect":False,"results":outputs},indent=2))


if __name__=="__main__":main()
