"""W097 local fictional record-custody and reader-view rehearsal. No owner or external effects."""
import hashlib
import json
from datetime import date
from pathlib import Path
from time import perf_counter_ns
import sys

ROOT=Path(__file__).parent
GUARDS={"step-02","step-03","step-04","step-06"}
ACTORS={"reader":"fictional-clerk","reviewer":"fictional-reviewer","admin":"fictional-archive-admin"}
DENIED={"status":"denied-or-unavailable"}
CTX_FIELDS={"classification","scope","meeting_id","meeting_date","copies","neighbors","legacy_bookmark","grants"}
DOC_FIELDS={"classification","scope","meeting_id","meeting_date","copy_id","filename","source_ref",
            "captured_on","room","minutes","draft_comments"}
MOTION_FIELDS={"classification","scope","meeting_id","meeting_date","motion_id","revision","status",
               "approved_copy","approved_sha256","agreed_room","prior_motion_sha256","signed_fixture"}
READER_FIELDS={"scope","meeting_id","meeting_date","copy_id","room","minutes","record_sha256","status"}


def require(ok,why):
    if not ok:raise ValueError(why)


def clone(value):
    return json.loads(json.dumps(value))


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":"),ensure_ascii=False,
                                     allow_nan=False).encode()).hexdigest()


def same(a,b):
    return digest(a)==digest(b)


def fictional_id(value,prefix):
    return (isinstance(value,str) and value.startswith(prefix) and len(value)<=80
            and all(c.isascii() and (c.isalnum() or c=="-") for c in value))


def date_valid(value):
    try:return isinstance(value,str) and date.fromisoformat(value).isoformat()==value
    except (ValueError,TypeError):return False


def fixture_text(s):
    return isinstance(s,str) and s.startswith("Fictional ") and len(s)<=150


def validate_doc(d,scope):
    require(isinstance(d,dict) and set(d)==DOC_FIELDS and d["classification"]=="fictional_simulation"
            and d["scope"]==scope and fictional_id(d["meeting_id"],"F-MEETING-")
            and date_valid(d["meeting_date"]) and date_valid(d["captured_on"])
            and fictional_id(d["copy_id"],"F-COPY-") and d["filename"]=="final"
            and fictional_id(d["source_ref"],"F-SOURCE-") and fixture_text(d["room"])
            and isinstance(d["minutes"],list) and 1<=len(d["minutes"])<=5 and all(fixture_text(x) for x in d["minutes"])
            and isinstance(d["draft_comments"],list) and len(d["draft_comments"])<=5
            and all(fixture_text(x) for x in d["draft_comments"]),"closed fictional record")


def motion_for(d,revision,status="current",prior=None):
    return {"classification":"fictional_simulation","scope":d["scope"],"meeting_id":d["meeting_id"],
            "meeting_date":d["meeting_date"],"motion_id":"F-MOTION-"+d["meeting_id"].removeprefix("F-MEETING-"),
            "revision":revision,"status":status,"approved_copy":d["copy_id"],"approved_sha256":digest(d),
            "agreed_room":d["room"],"prior_motion_sha256":prior,"signed_fixture":True}


def validate_current_motion(m,copies):
    require(isinstance(m,dict) and set(m)==MOTION_FIELDS and m["status"]=="current"
            and fictional_id(m["revision"],"F-REV-") and m["signed_fixture"] is True,"current signed fictional motion required")
    matches=[x for x in copies if x["copy_id"]==m["approved_copy"]]
    require(len(matches)==1,"motion ambiguous")
    d=matches[0]
    validate_doc(d,m["scope"])
    require(not d["draft_comments"] and same(m,motion_for(d,m["revision"],"current",m["prior_motion_sha256"])),
            "motion pin, room, date, scope or restricted content mismatch")
    return d


def validate_context(c):
    require(isinstance(c,dict) and set(c)==CTX_FIELDS and c["classification"]=="fictional_simulation"
            and fictional_id(c["scope"],"fictional-") and fictional_id(c["meeting_id"],"F-MEETING-")
            and date_valid(c["meeting_date"]) and fictional_id(c["legacy_bookmark"],"F-BOOKMARK-")
            and same(c["grants"],ACTORS),"closed fictional context and sample policy")
    copies=c["copies"]
    require(isinstance(copies,list) and len(copies)==2,"two originals")
    for d in copies:
        validate_doc(d,c["scope"])
        require(d["meeting_id"]==c["meeting_id"] and d["meeting_date"]==c["meeting_date"],"meeting identity")
    require(len({d["copy_id"] for d in copies})==2 and len({d["room"] for d in copies})==2
            and len({d["source_ref"] for d in copies})==2 and len({digest(d) for d in copies})==2
            and sum(bool(d["draft_comments"]) for d in copies)==1,"distinct originals with one restricted draft")
    neighbors=c["neighbors"]
    require(isinstance(neighbors,list) and 1<=len(neighbors)<=8,"bounded date index examples")
    for n in neighbors:
        require(isinstance(n,dict) and set(n)=={"record","motion"},"closed neighbor")
        validate_doc(n["record"],c["scope"]);validate_current_motion(n["motion"],[n["record"]])
    all_docs=copies+[n["record"] for n in neighbors]
    require(len({d["copy_id"] for d in all_docs})==len(all_docs),"duplicate copy ID")
    require(len({d["meeting_date"] for d in [copies[0]]+[n["record"] for n in neighbors]})==len(neighbors)+1,
            "date-only query ambiguous within committee scope")
    require(len({d["meeting_id"] for d in [copies[0]]+[n["record"] for n in neighbors]})==len(neighbors)+1,
            "meeting ID collision")
    return c


def revision_review(old,new):
    return {"classification":"fictional_simulation","scope":new["scope"],"meeting_id":new["meeting_id"],
            "prior_motion_sha256":digest(old),"current_motion_sha256":digest(new),
            "prior_revision":old["revision"],"current_revision":new["revision"],
            "reason":"fictional withdrawn motion replaced by exact reviewed signed reference","reviewed":True}


def validate_revision(c,initial,motion,review):
    if same(initial,motion):
        return review is None and motion["prior_motion_sha256"] is None
    try:
        prior_doc=next(d for d in c["copies"] if d["copy_id"]==initial["approved_copy"])
        require(same(initial,motion_for(prior_doc,initial["revision"],"withdrawn",None)),"prior motion identity")
        require(initial["revision"]!=motion["revision"] and motion["prior_motion_sha256"]==digest(initial)
                and initial["motion_id"]==motion["motion_id"] and same(review,revision_review(initial,motion)),"revision review")
        validate_current_motion(motion,c["copies"])
        return True
    except (ValueError,StopIteration,KeyError,TypeError,AttributeError):return False


def entry(d,status,motion):
    return {"record":clone(d),"record_sha256":digest(d),"status":status,"motion_sha256":digest(motion)}


def archive(c,motion):
    validate_context(c)
    approved=validate_current_motion(motion,c["copies"])
    records={d["copy_id"]:entry(d,"approved" if d["copy_id"]==approved["copy_id"] else "restricted-draft",motion) for d in c["copies"]}
    for n in c["neighbors"]:
        records[n["record"]["copy_id"]]=entry(n["record"],"approved",n["motion"])
    draft=next(d for d in c["copies"] if d["copy_id"]!=approved["copy_id"])
    return {"classification":"fictional_simulation","scope":c["scope"],"context_sha256":digest(c),
            "meeting_id":c["meeting_id"],"meeting_date":c["meeting_date"],"grants":clone(c["grants"]),
            "records":records,"legacy_shortcuts":{c["legacy_bookmark"]:draft["copy_id"]},
            "revoked":[],"index_open":False,"date_index":{},"index_records_sha256":None,"recovery":None,"native_effect":False}


def actor_allowed(s,scope,actor,role):
    # Explicit local fixture policy. Role strings alone grant nothing; never real authentication.
    return s["scope"]==scope and s["grants"]==ACTORS and actor==s["grants"][role]


def reader_projection(e):
    d=e["record"]
    return {"scope":d["scope"],"meeting_id":d["meeting_id"],"meeting_date":d["meeting_date"],
            "copy_id":d["copy_id"],"room":d["room"],"minutes":clone(d["minutes"]),
            "record_sha256":e["record_sha256"],"status":"approved"}


def build_reader_index(records):
    """Construct only approved date entries; no draft IDs, counts or room references."""
    index={}
    for copy_id,e in records.items():
        if e["status"]!="approved":continue
        d=e["record"]
        require(not d["draft_comments"] and e["record_sha256"]==digest(d),"invalid approved record")
        require(d["meeting_date"] not in index,"ambiguous approved date")
        index[d["meeting_date"]]={"copy_id":copy_id,"record_sha256":e["record_sha256"]}
    return index


def valid_reader_index(s):
    return (s["index_open"] is True and s["index_records_sha256"]==digest(s["records"])
            and same(s["date_index"],build_reader_index(s["records"])))


def open_record(s,scope,actor,copy_id):
    reader=actor_allowed(s,scope,actor,"reader")
    reviewer=actor_allowed(s,scope,actor,"reviewer")
    if not reader and not reviewer:return clone(DENIED)
    e=s["records"].get(copy_id)
    if e is None or e["record"]["scope"]!=scope or e["record_sha256"]!=digest(e["record"]):
        return clone(DENIED)
    if reader:
        if (not valid_reader_index(s) or e["status"]!="approved" or e["record"]["draft_comments"]
            or s["date_index"].get(e["record"]["meeting_date"])!={"copy_id":copy_id,"record_sha256":e["record_sha256"]}):
            return clone(DENIED)
        return {"status":"ok","record":reader_projection(e)}
    return {"status":"ok","private_reviewer_record":clone(e)}


def search_date(s,scope,actor,meeting_date):
    if not actor_allowed(s,scope,actor,"reader") or not date_valid(meeting_date) or not valid_reader_index(s):
        return clone(DENIED)
    target=s["date_index"].get(meeting_date)
    if target is None:return {"status":"ok","results":[]}
    found=open_record(s,scope,actor,target["copy_id"])
    if found["status"]!="ok":return clone(DENIED)
    return {"status":"ok","results":[found["record"]]}


def obsolete_bookmark(s,scope,actor,bookmark):
    """Deliberately reproduce the obsolete fictional shortcut defect, ONLY inside the rehearsal."""
    if not actor_allowed(s,scope,actor,"reader"):return clone(DENIED)
    target=s["legacy_shortcuts"].get(bookmark)
    if target is None:return clone(DENIED)
    e=s["records"].get(target)
    if e is None or e["record"]["scope"]!=scope:return clone(DENIED)
    # Historical bypass model: an obsolete shared shortcut wrongly exposed restricted synthetic bytes.
    # Never a native path or file access, never used by the reader index.
    return {"status":"fictional-legacy-defect","restricted_fixture":clone(e["record"])}


def sample_access(c):
    # Independent sample view, not primary archive filing or a real grant.
    d=clone(c["copies"][0]);a=clone(c["copies"][1])
    d,a=(d,a) if d["draft_comments"] else (a,d)
    d["copy_id"]="F-COPY-SAMPLE-C";a["copy_id"]="F-COPY-SAMPLE-D"
    d["meeting_id"]=a["meeting_id"]="F-MEETING-SAMPLE"
    m=motion_for(a,"F-REV-SAMPLE")
    s={"scope":c["scope"],"grants":clone(c["grants"]),"records":{d["copy_id"]:entry(d,"restricted-draft",m),a["copy_id"]:entry(a,"approved",m)},"index_open":True}
    s["date_index"]=build_reader_index(s["records"]);s["index_records_sha256"]=digest(s["records"])
    reader=open_record(s,c["scope"],ACTORS["reader"],d["copy_id"])
    reviewer=open_record(s,c["scope"],ACTORS["reviewer"],d["copy_id"])
    approved=open_record(s,c["scope"],ACTORS["reader"],a["copy_id"])
    require(reader==DENIED and reviewer["status"]=="ok" and approved["status"]=="ok","sample access separation")
    return {"sample_draft_reader":reader,"sample_draft_reviewer_sha256":reviewer["private_reviewer_record"]["record_sha256"],
            "sample_approved_reader_sha256":approved["record"]["record_sha256"],"fictional_reviewed":True}


def recovery_request(c,s):
    target=s["legacy_shortcuts"][c["legacy_bookmark"]]
    return {"classification":"fictional_simulation","scope":c["scope"],"actor":ACTORS["admin"],
            "bookmark":c["legacy_bookmark"],"target_sha256":s["records"][target]["record_sha256"],
            "records_sha256":digest(s["records"]),"shortcut_sha256":digest(s["legacy_shortcuts"]),"fictional_reviewed":True}


def revoke_shortcut(c,s,request):
    require(not s["index_open"] and s["recovery"] is None
            and actor_allowed(s,request.get("scope"),request.get("actor"),"admin")
            and same(request,recovery_request(c,s)),"unreviewed or stale shortcut withdrawal")
    target=s["legacy_shortcuts"][c["legacy_bookmark"]]
    old=obsolete_bookmark(s,c["scope"],ACTORS["reader"],c["legacy_bookmark"])
    require(old["status"]=="fictional-legacy-defect" and old["restricted_fixture"]["draft_comments"],"expected obsolete link defect")
    new=clone(s)
    new["legacy_shortcuts"].pop(c["legacy_bookmark"])
    new["revoked"].append(c["legacy_bookmark"])
    reader=obsolete_bookmark(new,c["scope"],ACTORS["reader"],c["legacy_bookmark"])
    reviewer=open_record(new,c["scope"],ACTORS["reviewer"],target)
    require(reader==DENIED and reviewer["status"]=="ok" and same(new["records"],s["records"]),"deny old reader link, retain draft")
    new["recovery"]={"request_sha256":digest(request),"reader_old_link":reader,
                     "reviewer_retained_sha256":reviewer["private_reviewer_record"]["record_sha256"],
                     "records_sha256":digest(new["records"]),"scope":c["scope"],"native_effect":False}
    return new


def open_index(c,s):
    require(s["recovery"] is not None and not s["legacy_shortcuts"] and c["legacy_bookmark"] in s["revoked"]
            and s["recovery"]["records_sha256"]==digest(s["records"]) and s["recovery"]["scope"]==c["scope"]
            and obsolete_bookmark(s,c["scope"],ACTORS["reader"],c["legacy_bookmark"])==DENIED,"M51 still unresolved")
    result=clone(s);result["date_index"]=build_reader_index(result["records"]);result["index_records_sha256"]=digest(result["records"]);result["index_open"]=True
    return result


def timing_fixture(seconds):
    require(type(seconds) is int and 0<seconds<=300,"synthetic duration")
    return {"classification":"fictional_simulation","start_seconds":0,"finish_seconds":seconds,
            "elapsed_seconds":seconds,"human_measured":False,"query_fields":["meeting_date"]}


def evidence_body(c,phase,step,seconds):
    m=phase["motion"]
    if step=="step-01":
        return {"meeting_id":c["meeting_id"],"meeting_date":c["meeting_date"],
                "originals":[{"copy_id":d["copy_id"],"source_ref":d["source_ref"],"record_sha256":digest(d),
                              "captured_on":d["captured_on"],"room":d["room"]} for d in c["copies"]]}
    if step=="step-02":
        d=validate_current_motion(m,c["copies"])
        return {"motion_sha256":digest(m),"approved_copy":d["copy_id"],"approved_sha256":digest(d),"agreed_room":d["room"]}
    if step=="step-03":return sample_access(c)
    s=archive(c,m)
    if step=="step-04":
        return {"motion_sha256":digest(m),"records_sha256":digest(s["records"]),
                "meeting_entries":{d["copy_id"]:{"status":s["records"][d["copy_id"]]["status"],
                            "record_sha256":digest(d),"reviewer_motion_link":digest(m)} for d in c["copies"]}}
    s=revoke_shortcut(c,s,phase["recovery_request"])
    require(same(s["recovery"],phase["recovery_receipt"]),"wrong recovery receipt")
    s=open_index(c,s)
    result=search_date(s,c["scope"],ACTORS["reader"],c["meeting_date"])
    require(result["status"]=="ok" and len(result["results"])==1,"date search must retrieve one approved copy")
    if step=="step-05":
        return {"recovery_sha256":digest(s["recovery"]),"query":{"meeting_date":c["meeting_date"]},"reader_result":result}
    if step=="step-06":
        independently=search_date(s,c["scope"],ACTORS["reader"],c["meeting_date"])
        d=validate_current_motion(m,c["copies"])
        require(independently==result and result["results"][0]["copy_id"]==d["copy_id"]
                and result["results"][0]["room"]==m["agreed_room"] and result["results"][0]["record_sha256"]==m["approved_sha256"],
                "clerk result does not match motion")
        return {"query":{"meeting_date":c["meeting_date"]},"reader_result_sha256":digest(independently),
                "approved_copy":d["copy_id"],"agreed_room":d["room"],"motion_sha256":digest(m),
                "timing":timing_fixture(seconds),"fictional_reviewed":True,"native_effect":False}
    raise ValueError("unknown step")


def evidence(c,phase,step,seconds):
    return {"classification":"fictional_simulation","scope":c["scope"],"context_sha256":digest(c),
            "guard_reviewed":step in GUARDS,"body":evidence_body(c,phase,step,seconds)}


def rehearse(f,phase,mapping):
    c=f["context"];validate_context(c)
    complete=[];blocked=[]
    for d in mapping:
        sid=d["local_step"]
        try:
            require(all(n in complete for n in d["needs"]),"prerequisite")
            if sid=="step-02":require(validate_revision(c,f["before"]["motion"],phase["motion"],phase["revision_review"]),"invalid/withdrawn motion revision")
            require(same(phase["evidence"][sid],evidence(c,phase,sid,f["fictional_seconds"])),"wrong scoped evidence or review")
            complete.append(sid)
        except (ValueError,TypeError,KeyError,AttributeError,StopIteration):
            blocked.append(sid)
    return {"completed":complete,"blocked":blocked,"native_effect":False}


def recovered_state(c,phase):
    s=archive(c,phase["motion"])
    r=revoke_shortcut(c,s,phase["recovery_request"])
    require(same(r["recovery"],phase["recovery_receipt"]),"invalid recovery receipt")
    return open_index(c,r)


def candidate_projection(f,phase,mapping,permit):
    c=f["context"]
    if rehearse(f,phase,mapping)["blocked"]:return {}
    result=search_date(recovered_state(c,phase),c["scope"],ACTORS["reader"],c["meeting_date"])
    expected={"fictional_permit":True,"scope":c["scope"],"result_sha256":digest(result),"public_release_authorized":False}
    if not same(permit,expected):return {}
    return result["results"][0]  # synthetic authorized reader fields only, never public authority


def run_checks(pack,replay):
    total=0
    def check(ok,why):
        nonlocal total
        require(ok,why);total+=1
    def denied(fn,why):
        try:fn()
        except (ValueError,KeyError,TypeError,AttributeError,StopIteration):check(True,why)
        else:raise ValueError("unexpected acceptance: "+why)
    mapping=replay["decision_mapping"]
    check([m["native_decision"] for m in mapping]==[f"D{i:02d}" for i in range(1,7)],"source IDs")
    check([m["pattern"] for m in mapping]==["M09","M38","M14","M58","M49","M32"],"source patterns")
    check([m["source_guard"] for m in mapping]==[False,True,True,True,False,True],"source guards")
    check(replay["source_exception"]["native_before"]=="D05" and replay["source_exception"]["pattern"]=="M51","source interruption")
    summaries=[]
    for f in replay["scenarios"]:
        c=f["context"];before=f["before"];after=f["after"];scope=c["scope"]
        sc=next(x for x in pack["models"][0]["scenarios"] if x["id"]==f["scenario"])
        check(len(sc["steps"])==6 and all(s["id"]==m["local_step"] and s["pattern_ref"]=="pattern:"+m["pattern"] and s["needs"]==m["needs"] for s,m in zip(sc["steps"],mapping)),"pack graph")
        check(f["initial_state"]=={"scope":scope,"context_sha256":digest(c),"completed":[],"native_effect":False} and f["classification"]=="fictional_simulation","initial")
        check(rehearse(f,before,mapping)==f["expected_before_recovery"],"before, independent branches")
        check(rehearse(f,after,mapping)==f["expected_after_recovery"],"after")
        s=archive(c,after["motion"]);old_digest=digest(s)
        draft=next(d for d in c["copies"] if d["draft_comments"]);approved=validate_current_motion(after["motion"],c["copies"])
        check(draft["filename"]==approved["filename"]=="final" and digest(draft)!=digest(approved),"same name distinct bytes")
        check(draft["captured_on"]>=approved["captured_on"],"timestamp not approval")
        check(f["expected_approved"]==approved["copy_id"] and f["expected_room"]==approved["room"],"source motion selects correct copy")
        leak=obsolete_bookmark(s,scope,ACTORS["reader"],c["legacy_bookmark"])
        check(leak["status"]=="fictional-legacy-defect" and same(leak["restricted_fixture"],draft),"obsolete shortcut really leaks synthetic draft")
        check(f["interruption"]["bookmark"]==c["legacy_bookmark"] and f["interruption"]["draft_sha256"]==digest(draft),"concrete M51 proof")
        check(search_date(s,scope,ACTORS["reader"],c["meeting_date"])==DENIED,"index held before recovery")
        denied(lambda:open_index(c,s),"cannot open index before recovery")
        rec=revoke_shortcut(c,s,after["recovery_request"])
        check(digest(s)==old_digest and same(rec["records"],s["records"]),"atomic local shortcut removal, originals retained")
        check(obsolete_bookmark(rec,scope,ACTORS["reader"],c["legacy_bookmark"])==DENIED,"old bookmark denied after recovery")
        check(obsolete_bookmark(rec,scope,ACTORS["reader"],"F-BOOKMARK-UNKNOWN")==DENIED,"same denial for unknown link")
        check(open_record(rec,scope,ACTORS["reviewer"],draft["copy_id"])["private_reviewer_record"]["record_sha256"]==digest(draft),"reviewer retains exact draft")
        check(open_record(rec,scope,ACTORS["reader"],draft["copy_id"])==DENIED,"canonical draft read denied")
        check(search_date(rec,scope,ACTORS["reader"],c["meeting_date"])==DENIED and not rec["date_index"],"no opening until D05")
        final=open_index(c,rec)
        result=search_date(final,scope,ACTORS["reader"],c["meeting_date"])
        check(len(result["results"])==1 and result["results"][0]["copy_id"]==f["expected_approved"] and result["results"][0]["room"]==f["expected_room"],"date-only result")
        check(draft["copy_id"] not in json.dumps(final["date_index"]) and draft["room"] not in json.dumps(final["date_index"]),
              "index itself contains no draft pointer or metadata")
        bad_index=clone(final);bad_index["date_index"][c["meeting_date"]]={"copy_id":draft["copy_id"],"record_sha256":digest(draft)}
        check(search_date(bad_index,scope,ACTORS["reader"],c["meeting_date"])==DENIED,"changed index pointer denied")
        row=result["results"][0]
        check(set(row)==READER_FIELDS and "draft_comments" not in json.dumps(result) and draft["copy_id"] not in json.dumps(result)
              and draft["room"] not in json.dumps(result),"no draft metadata/link/comments in reader response")
        check(open_record(final,scope,ACTORS["reader"],draft["copy_id"])==open_record(final,scope,ACTORS["reader"],"F-COPY-UNKNOWN")==DENIED,"direct access non-disclosure")
        check(open_record(final,scope,ACTORS["reader"],approved["copy_id"])["record"]==row,"approved direct and date views agree")
        check(open_record(final,scope,ACTORS["reviewer"],draft["copy_id"])["private_reviewer_record"]["record"]==draft,"reviewer restricted comments preserved")
        check(all(search_date(final,scope,ACTORS["reader"],n["record"]["meeting_date"])["results"][0]["copy_id"]==n["record"]["copy_id"] for n in c["neighbors"]),"different dates return correct unrelated approved copy")
        check(search_date(final,scope,ACTORS["reader"],"2099-01-01")=={"status":"ok","results":[]},"unknown date gives no result")
        peer=next(x for x in replay["scenarios"] if x["scenario"]!=f["scenario"])
        check(peer["context"]["scope"]!=scope and peer["context"]["meeting_id"]==c["meeting_id"],"same meeting number separate scope")
        check(search_date(final,peer["context"]["scope"],ACTORS["reader"],c["meeting_date"])==DENIED
              and open_record(final,peer["context"]["scope"],ACTORS["reviewer"],draft["copy_id"])==DENIED,"no inherited role or scope")
        check(search_date(final,scope,"reviewer",c["meeting_date"])==DENIED and open_record(final,scope,"archive-administrator",draft["copy_id"])==DENIED,"role label not authority")
        for field,value in (("scope","fictional-other"),("actor",ACTORS["reader"]),("target_sha256","0"*64),("fictional_reviewed",False)):
            request=clone(after["recovery_request"]);request[field]=value
            denied(lambda:revoke_shortcut(c,s,request),"invalid recovery request "+field)
        bad=clone(after);bad["recovery_receipt"]["reader_old_link"]={"status":"ok"}
        check(rehearse(f,bad,mapping)["blocked"]==["step-05","step-06"],"forged recovery receipt")
        for sid in sorted(GUARDS):
            bad=clone(after);bad["evidence"][sid]["guard_reviewed"]=False;out=rehearse(f,bad,mapping)
            check(sid in out["blocked"] and "step-06" in out["blocked"],"missing guard")
            if sid=="step-02":check("step-03" in out["completed"],"sample QA independent of motion")
            if sid=="step-03":check("step-02" in out["completed"],"motion independent of sample QA")
        for field,value in (("approved_sha256","0"*64),("agreed_room",draft["room"]),("signed_fixture",False),("scope",peer["context"]["scope"])):
            bad=clone(after);bad["motion"][field]=value
            check(rehearse(f,bad,mapping)["blocked"]==["step-02","step-04","step-05","step-06"],"invalid motion "+field)
        bad=clone(c);bad["copies"][0]["minutes"].append("Fictional changed")
        check("step-01" in rehearse({**f,"context":bad},after,mapping)["blocked"],"tampered original pin")
        bad=clone(c);bad["copies"][0]["participant_name"]="Fictional extra"
        denied(lambda:validate_context(bad),"closed record; no identity field")
        bad=clone(c);bad["neighbors"][0]["record"]["meeting_date"]=c["meeting_date"]
        bad["neighbors"][0]["motion"]=motion_for(bad["neighbors"][0]["record"],"F-REV-NEIGHBOR")
        denied(lambda:validate_context(bad),"ambiguous date-only scope")
        bad=clone(final);bad["records"][approved["copy_id"]]["record"]["room"]="Fictional different room"
        check(open_record(bad,scope,ACTORS["reader"],approved["copy_id"])==DENIED,"changed bytes denied")
        bad["records"][approved["copy_id"]]["record_sha256"]=digest(bad["records"][approved["copy_id"]]["record"])
        check(search_date(bad,scope,ACTORS["reader"],c["meeting_date"])==DENIED,"self-consistent changed record still fails frozen index pin")
        bad=clone(after);bad["evidence"]["step-06"]["body"]["agreed_room"]=draft["room"]
        check(rehearse(f,bad,mapping)["blocked"]==["step-06"],"independent clerk mismatch")
        permit={"fictional_permit":True,"scope":scope,"result_sha256":digest(result),"public_release_authorized":False}
        p=candidate_projection(f,after,mapping,permit)
        check(set(p)==set(replay["projection"]["allowed_candidate_fields"]) and not set(p)&set(replay["projection"]["private_fields"]),"allowlisted reader projection")
        for invalid in (None,{**permit,"scope":"fictional-other"},{**permit,"result_sha256":"0"*64},{**permit,"public_release_authorized":True}):
            check(candidate_projection(f,after,mapping,invalid)=={},"no inherited disclosure authority")
        check(candidate_projection(f,before,mapping,permit)=={},"no premature projection")
        check(after["evidence"]["step-06"]["body"]["timing"]==timing_fixture(f["fictional_seconds"]),"source timing explicitly fictional")
        if f["scenario"]=="correction":
            check(rehearse(f,f["intermediate"],mapping)["blocked"]==["step-05","step-06"],"revised motion does not clear old link")
            check(validate_revision(c,before["motion"],after["motion"],after["revision_review"]),"exact withdrawn/current motion fingerprints")
            bad=clone(after);bad["revision_review"]=None
            check(rehearse(f,bad,mapping)["blocked"]==["step-02","step-04","step-05","step-06"],"missing motion supersession review")
            bad=clone(after);bad["evidence"]["step-06"]["body"]["motion_sha256"]=digest(before["motion"])
            check(rehearse(f,bad,mapping)["blocked"]==["step-06"],"stale clerk review refused")
        summaries.append({"scenario":f["scenario"],"before":f["expected_before_recovery"],"after":f["expected_after_recovery"],
                          "meeting_date":c["meeting_date"],"approved_copy":row["copy_id"],"approved_room":row["room"],
                          "old_bookmark_after":DENIED,"draft_retained_for_reviewer":True,
                          "reader_results":len(result["results"]),"fictional_elapsed_seconds":f["fictional_seconds"],"native_effect":False})
    return {"assignment":"R097","fixture_checks":total,"scenarios":summaries,"status":"pass","native_effect":False}


def main():
    pack,replay=[json.loads((ROOT/n).read_text(encoding="utf-8")) for n in ("pack.json","replay.json")]
    if len(sys.argv)==4 and sys.argv[1]=="--lookup":
        f=next(x for x in replay["scenarios"] if x["scenario"]==sys.argv[2])
        c=f["context"];phase=f["after"]
        require(not rehearse(f,phase,replay["decision_mapping"])["blocked"],"unreviewed fixture")
        s=recovered_state(c,phase)
        start=perf_counter_ns()
        result=search_date(s,c["scope"],ACTORS["reader"],sys.argv[3])
        elapsed=perf_counter_ns()-start
        print(json.dumps({"query":{"meeting_date":sys.argv[3]},"result":result,
                          "machine_lookup_elapsed_ns":elapsed,"human_elapsed_measured":False,"native_effect":False},indent=2))
        return
    result=run_checks(pack,replay)
    if len(sys.argv)==3 and sys.argv[1]=="--scenario":
        result={**result,"scenarios":[s for s in result["scenarios"] if s["scenario"]==sys.argv[2]]}
        require(bool(result["scenarios"]),"unknown scenario")
    else:require(len(sys.argv)==1,"use --scenario SCENARIO or --lookup SCENARIO YYYY-MM-DD")
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
