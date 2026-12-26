"""Opt-in verification of a finite fictional document corpus, not an inspection engine."""
import copy
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).parent
PACK=json.loads((ROOT/"pack.json").read_text())
REPLAY=json.loads((ROOT/"replay.json").read_text())
ROLE={"step-01":"site-inspector","step-02":"construction-foreperson","step-03":"site-inspector",
      "step-04":"site-inspector","step-05":"site-inspector","step-06":"city-project-officer"}
CASES={
 "INSP-A":("roadworks-a","CH17","sector A","R4","P1","P2",["A12","A13"],"D17","city-project-officer","wrong-block"),
 "INSP-B":("facilities-b","FAC8","east wing","IR7","C3","C4",["E07","E08"],"FAC-D4","facilities-review-office","foreign-project"),
 "INSP-C":("regional-c","RC9","north corridor","IR12","Q7","Q8",["N11","N12","N13"],"RC-D6","contract-review-office","withdrawn-signoff")}
PENDING="pending-owner-decision"
NO_NOTICE="not-authorized"
CLEARED="documentary-issue-cleared-fixture"


def digest(v):
    return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def findings(record):
    return [{"task":p["task"],"page_ref":p["page_ref"],"page_version":p["page_version"],
             "finding_date":p["finding_date"],"signoff_date":p["signoff"]["date"]} for p in record["pages"]]


def inspect(f, *, recovered=False):
    case=f["case_ref"];scope,project,block,issue,old,new,tasks,authority,recipient,kind=CASES[case]
    ids=f["identities"];ev=f["evidence"];intr=f["interruption"];initial=f["initial"]
    inspector,fore,off,signer=[ids[x] for x in ["site-inspector","construction-foreperson","city-project-officer","record-reviewer"]]
    query=case+"-inspection";original=case+"-completion-original";work=case+"-work-record"
    prior=case+"-replacement-v1";corrected=case+"-replacement-v2";target=tasks[1]
    good_initial=(f["scope"]==scope and f["project"]==project and f["block"]==block
                  and initial=={"issue":issue,"completion_plan":old,"work_plan":new,"task_list":tasks,
                                "opened_minute":0,"handoff":"held","reopening":PENDING,"public_notice":NO_NOTICE,"native_effect":False}
                  and len(set(ids.values()))==4)
    steps=next(s["steps"] for s in PACK["models"][0]["scenarios"] if s["id"]==f["scenario"])
    guards={s["local_step"]:s["source_guard"] for s in REPLAY["decision_mapping"]}
    retained=[];status="held";receipt=False;hours=None

    def page(t,v):
        return {"page_ref":case+"-page-"+t,"page_version":v,"scope":scope,"project":project,"block":block,
                "issue":issue,"plan":new,"task":t,"finding":"documented revision match","finding_date":"2030-04-12",
                "signoff":{"by":signer,"status":"current","date":"2030-04-13","fictional":True}}
    def record(ref,pages):
        return {"ref":ref,"scope":scope,"project":project,"block":block,"issue":issue,"plan":new,"submitted_by":fore,
                "submitted_date":"2030-04-13","original_report_ref":original,"pages":pages}
    old_pages=[page(t,"v1") for t in tasks]
    submitted=record(prior,old_pages)
    rejected=copy.deepcopy(submitted);bad=next(p for p in rejected["pages"] if p["task"]==target)
    if kind=="wrong-block":bad["block"]="other block"
    elif kind=="foreign-project":bad.update(scope="foreign-campus",project="OTHER8")
    else:bad["signoff"]["status"]="withdrawn"
    provisional=rejected if kind!="withdrawn-signoff" else submitted
    final=record(corrected,[page(t,"v2" if t==target else "v1") for t in tasks])
    full_digest=digest(final)
    package={"case_ref":case,"scope":scope,"project":project,"block":block,"inspection_issue":issue,
             "plan":new,"corrected_file_ref":corrected,"corrected_file_sha256":full_digest,"clearance":CLEARED,
             "reopening":PENDING,"public_notice":NO_NOTICE,"clearance_date":"2030-04-15","reviewed_by":inspector}
    package_hash=digest(package)
    for s in steps:
        sid=s["id"];e=ev.get(sid,{});d=e.get("data",{})
        if (not good_initial or not set(s["needs"]).issubset(retained)
                or e.get("fictional") is not True or e.get("scope")!=scope or s["scope"]!=scope
                or e.get("project")!=project or e.get("block")!=block or e.get("case_ref")!=case
                or e.get("actor")!=ids[ROLE[sid]] or type(e.get("minute")) is not int
                or any(e["minute"]<ev[k]["minute"] for k in s["needs"])
                or (guards[sid] and e.get("source_guard_reviewed") is not True)
                or d.get("query_ref")!=query):continue
        minute=e["minute"];ok=False
        if sid=="step-01":
            ok=(minute==0 and d.get("opened_minute")==0 and d.get("issue")==issue and d.get("project")==project
                and d.get("block")==block and d.get("city_handoff")=="held"
                and d.get("original_report")=={"ref":original,"scope":scope,"project":project,"block":block,"plan":old}
                and d.get("work_record")=={"ref":work,"scope":scope,"project":project,"block":block,"plan":new})
        elif sid=="step-02":
            # Collect the exact incomplete/soon-to-be-superseded file alongside
            # original. Collection is not authorization or complete validation.
            ok=d.get("replacement")==provisional
        elif sid=="step-03":
            ok=d.get("approved_scope")=={"scope":scope,"project":project,"block":block,"issue":issue,"decision_ref":authority,
                 "plan":new,"task_list":tasks,"effective_date":"2030-04-10","status":"approved-fixture-only","signed_fixture":True}
        elif sid=="step-04":
            # Provisional finding review covers required task labels, date and
            # sign-off references. Per-page identity (or later withdrawal)
            # interruption blocks D05 until full corrected-file review.
            ok=(d.get("record_ref")==prior and d.get("checked_plan")==new and d.get("provisional") is True
                and d.get("reviewed_by")==inspector and d.get("findings")==findings(provisional))
        elif sid=="step-05":
            r=intr["recovery_evidence"];recheck=r.get("full_recheck",{})
            ok=(recovered and intr.get("before")=="step-05" and intr.get("type")==kind
                and intr.get("target_task")==target and intr.get("original_and_rejected_history_only") is True
                and intr.get("rejected_record")==rejected and r.get("scope")==scope and r.get("project")==project
                and r.get("block")==block and r.get("actor")==fore and r.get("fictional") is True
                and r.get("supersedes")==prior and type(r.get("minute")) is int
                and type(recheck.get("minute")) is int and ev["step-04"]["minute"]<r["minute"]<recheck["minute"]<minute
                and r.get("corrected_record")==final and recheck.get("reviewed_by")==inspector
                and recheck.get("record_sha256")==full_digest and recheck.get("source_guard_reviewed") is True
                and recheck.get("findings")==findings(final) and d.get("package")==package
                and d.get("package_sha256")==package_hash and d.get("handoff_recipient")==recipient and d.get("issue_only") is True)
            if ok:status=CLEARED
        elif sid=="step-06":
            ok=(minute>ev["step-05"]["minute"] and status==CLEARED and d.get("receipt_ref")==case+"-receipt"
                and d.get("recipient_role")==recipient and d.get("acknowledged_by")==off
                and d.get("package_sha256")==package_hash and d.get("plan")==new and d.get("issue")==issue
                and d.get("received_minute")==minute and d.get("response_date")=="2030-04-18"
                and d.get("reopening")==PENDING and d.get("public_notice")==NO_NOTICE and d.get("acknowledged") is True)
            if ok:receipt=True;hours=(minute-ev["step-01"]["minute"])/60
        if ok:retained.append(sid)
    return {"retained":retained,"blocked":[s["id"] for s in steps if s["id"] not in retained],
            "issue_status":status,"city_receipt":receipt,"reopening":PENDING,"public_notice":NO_NOTICE,
            "acknowledgement_elapsed_hours":hours,"native_effect":False}


def projection(f, *, scope, reader, recovered=False, public=False):
    """Finite synthetic recipient view; never disclose raw documents or public notice."""
    if public or f["case_ref"] not in CASES:return None
    case=f["case_ref"];expected_scope,project,block,issue,_,new,*_=CASES[case];p=f["fixture_projection_policy"]
    if (scope!=expected_scope or scope!=f["scope"] or p.get("scope")!=scope or reader!=case+"-receipt-reviewer"
            or p.get("recipient_reader")!=reader or p.get("public_release_authorized") is not False):return None
    state=inspect(f,recovered=recovered)
    if not state["city_receipt"]:return None
    return {"scope":scope,"case_ref":case,"project":project,"block":block,"inspection_issue":issue,"plan":new,
            "issue_status":CLEARED,"receipt_status":"acknowledged-fixture","response_date":"2030-04-18",
            "reopening":PENDING,"public_notice":NO_NOTICE}


def main():
    count=0
    def check(condition,label):
        nonlocal count
        if not condition:raise AssertionError(label)
        count+=1
    mapping=REPLAY["decision_mapping"]
    graph=[("D01","M40","Site inspector",True,[]),("D02","M42","Construction foreperson",False,["step-01"]),
           ("D03","M38","Site inspector",True,["step-01"]),("D04","M32","Site inspector",True,["step-02","step-03"]),
           ("D05","M22","Site inspector",True,["step-04"]),("D06","M26","City project officer",True,["step-05"])]
    check([(m["native_decision"],m["pattern"],m["actor"],m["source_guard"],m["needs"]) for m in mapping]==graph,"source graph")
    check(REPLAY["source_exception"]["native_before"]=="D05" and REPLAY["source_exception"]["pattern"]=="M04","source exception")
    scenarios={s["id"]:s for s in PACK["models"][0]["scenarios"]}
    check(set(scenarios)=={f["scenario"] for f in REPLAY["scenarios"]},"scenario coverage")
    check(len({f["scope"] for f in REPLAY["scenarios"]})==3,"independent scope")
    outputs=[]
    for f in REPLAY["scenarios"]:
        label=f["scenario"];sc=scenarios[label];case=f["case_ref"];scope,project,block,issue,old,new,tasks,*_=CASES[case]
        for m,s in zip(mapping,sc["steps"]):
            check(s["id"]==m["local_step"] and s["pattern_ref"]=="pattern:"+m["pattern"] and s["needs"]==m["needs"] and s["role"]==ROLE[s["id"]],label+" graph "+s["id"])
        before=inspect(f);after=inspect(f,recovered=True)
        check(before==f["expected_before_recovery"],label+" blocked and historical evidence retained")
        check(after==f["expected_after_recovery"],label+" exact issue-only outcome/metric")
        check(set(before["retained"]).issubset(after["retained"]),label+" independent evidence retained")
        for sid in ROLE:
            for key,value in [("scope","foreign"),("case_ref","foreign"),("project","other"),("block","other"),("actor","unassigned"),("fictional",False)]:
                bad=copy.deepcopy(f);bad["evidence"][sid][key]=value
                check(sid in inspect(bad,recovered=True)["blocked"],label+" invalid "+sid+" "+key)
            if next(m["source_guard"] for m in mapping if m["local_step"]==sid):
                bad=copy.deepcopy(f);bad["evidence"][sid]["source_guard_reviewed"]=False
                check(sid in inspect(bad,recovered=True)["blocked"],label+" unreviewed guard")
        mutations=[
            ("step-01",("original_report","plan"),new),("step-01",("work_record","project"),"foreign"),
            ("step-01",("city_handoff",),"sent"),("step-02",("replacement","original_report_ref"),"deleted"),
            ("step-02",("replacement","pages"),[]),("step-02",("replacement","submitted_date"),"2030-04-01"),
            ("step-03",("approved_scope","task_list"),tasks+["extra-task"]),("step-03",("approved_scope","plan"),old),
            ("step-03",("approved_scope","effective_date"),"2030-05-01"),("step-03",("approved_scope","signed_fixture"),False),
            ("step-04",("findings",),[]),("step-04",("reviewed_by",),"unassigned"),
            ("step-04",("checked_plan",),old),("step-05",("issue_only",),False),
            ("step-05",("package","reopening"),"reopened"),("step-05",("package","public_notice"),"approved"),
            ("step-05",("package","inspection_issue"),"unrelated-issue"),("step-05",("package","corrected_file_sha256"),"stale"),
            ("step-05",("package_sha256",),"0"*64),("step-06",("package_sha256",),"wrong"),
            ("step-06",("recipient_role",),"other"),("step-06",("acknowledged",),False),
            ("step-06",("reopening",),"reopened"),("step-06",("public_notice",),"publish"),
            ("step-06",("response_date",),"2030-04-01"),("step-06",("received_minute",),0)]
        for sid,path,val in mutations:
            bad=copy.deepcopy(f);node=bad["evidence"][sid]["data"]
            for k in path[:-1]:node=node[k]
            node[path[-1]]=val;res=inspect(bad,recovered=True)
            check(sid in res["blocked"] and "step-06" in res["blocked"] and res["reopening"]==PENDING and res["public_notice"]==NO_NOTICE,label+" invalid "+str(path))
            if sid=="step-02":check("step-03" in res["retained"],label+" independent scope retained")
            if sid=="step-03":check("step-02" in res["retained"],label+" documentary submission retained")
            if sid=="step-05":check(res["issue_status"]=="held",label+" issue not prematurely cleared")
        for key,value in [("scope","foreign"),("project","other"),("block","other"),("actor","wrong"),("minute",0),("supersedes","unrelated")]:
            bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"][key]=value
            check("step-05" in inspect(bad,recovered=True)["blocked"],label+" invalid recovery "+key)
        for key,value in [("block","other"),("scope","foreign"),("project","foreign"),("plan",old),("task","unrelated"),("finding_date","2030-04-01"),("page_version","obsolete")]:
            bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"]["corrected_record"]["pages"][1][key]=value
            check("step-05" in inspect(bad,recovered=True)["blocked"],label+" invalid replacement page "+key)
        for key,val in [("status","withdrawn"),("date","2030-04-01"),("by","unassigned"),("fictional",False)]:
            bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"]["corrected_record"]["pages"][1]["signoff"][key]=val
            check("step-05" in inspect(bad,recovered=True)["blocked"],label+" invalid signoff "+key)
        bad=copy.deepcopy(f);rows=bad["interruption"]["recovery_evidence"]["corrected_record"]["pages"];rows[1]=copy.deepcopy(rows[0])
        check("step-05" in inspect(bad,recovered=True)["blocked"],label+" duplicate/missing task rejected")
        for key,val in [("record_sha256","stale"),("findings",[]),("reviewed_by","other"),("source_guard_reviewed",False),("minute",0)]:
            bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"]["full_recheck"][key]=val
            check("step-05" in inspect(bad,recovered=True)["blocked"],label+" incomplete recheck "+key)
        # Rehashing an unauthorized reopening or private-field payload is not sufficient.
        bad=copy.deepcopy(f);pkg=bad["evidence"]["step-05"]["data"]["package"];pkg["reopening"]="reopened"
        ph=digest(pkg);bad["evidence"]["step-05"]["data"]["package_sha256"]=ph;bad["evidence"]["step-06"]["data"]["package_sha256"]=ph
        check("step-05" in inspect(bad,recovered=True)["blocked"],label+" rehashed reopening denied")
        bad=copy.deepcopy(f);pkg=bad["evidence"]["step-05"]["data"]["package"];pkg["private_note"]=f["private_evidence"]["restricted_note"]
        ph=digest(pkg);bad["evidence"]["step-05"]["data"]["package_sha256"]=ph;bad["evidence"]["step-06"]["data"]["package_sha256"]=ph
        check("step-05" in inspect(bad,recovered=True)["blocked"],label+" rehashed private payload denied")
        reader=f["fixture_projection_policy"]["recipient_reader"]
        check(projection(f,scope=scope,reader=reader) is None,label+" no premature receipt projection")
        v=projection(f,scope=scope,reader=reader,recovered=True)
        check(v is not None and v["reopening"]==PENDING and v["public_notice"]==NO_NOTICE,label+" bounded recipient status")
        check(all(x not in json.dumps(v) for x in [f["private_evidence"]["restricted_note"],*f["identities"].values()]),label+" restricted evidence not projected")
        check(projection(f,scope="foreign",reader=reader,recovered=True) is None,label+" foreign scope denied")
        check(projection(f,scope=scope,reader="other",recovered=True) is None,label+" incorrect reader denied")
        check(projection(f,scope=scope,reader=reader,recovered=True,public=True) is None,label+" public denied")
        bad=copy.deepcopy(f);bad["private_evidence"]["restricted_note"]="PRIVATE-INJECT"
        check(projection(bad,scope=scope,reader=reader,recovered=True)==v,label+" free-text exclusion")
        outputs.append({"scenario":label,"before":before,"after":after})
    a,b,*_=REPLAY["scenarios"]
    check(projection(b,scope=a["scope"],reader=a["fixture_projection_policy"]["recipient_reader"],recovered=True) is None,"cross-context reuse denied")
    print(json.dumps({"assignment":"R064","fixture_checks":count,"scenarios":len(outputs),"status":"pass","native_effect":False,"results":outputs},indent=2))


if __name__=="__main__":main()
