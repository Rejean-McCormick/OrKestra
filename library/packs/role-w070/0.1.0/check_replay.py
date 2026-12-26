"""Finite read-only file-byte documentary assertions.
Not a design tool, native executor, publication service, signature verifier or ACL."""
import copy,hashlib,json
from pathlib import Path

HERE=Path(__file__).resolve().parent
CHECKS=0


def require(c,m):
    global CHECKS
    CHECKS+=1
    if not c:raise ValueError(m)


def sha(b):return hashlib.sha256(b).hexdigest()


def digest(x):return sha(json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode())


def match(e,**v):
    require(all(e.get(k)==x for k,x in v.items()),"record mismatch: "+str(e.get("ref")))


def read_fixture(entry,overrides=None):
    # Only exact local metadata specimen files; no outside paths or real source files.
    rel=Path(entry["path"])
    require(not rel.is_absolute() and len(rel.parts)==2 and rel.parts[0]=="fixture-files" and rel.suffix==".json",
            "invalid fixture file path")
    path=(HERE/rel).resolve()
    require(path.parent==HERE/"fixture-files" and path.is_file() and not (HERE/rel).is_symlink(),"file outside reservation or unavailable")
    raw=(overrides or {}).get(entry["path"],path.read_bytes())
    require(sha(raw)==entry["sha256"],"exact fixture file digest mismatch")
    return json.loads(raw)


def manifest_files(manifest,s,overrides=None):
    require(len(manifest)>=2 and len({x["sheet_id"] for x in manifest})==len(manifest)
            and len({x["path"] for x in manifest})==len(manifest),"duplicate/missing sheet")
    objs={}
    for e in manifest:
        require(set(e)=={"sheet_id","revision","path","sha256"},"unexpected manifest field")
        o=read_fixture(e,overrides)
        match(o,classification="fictional_sheet_metadata",scope=s["scope"],project=s["project"],sheet_id=e["sheet_id"],revision=e["revision"])
        require(set(o)=={"classification","scope","project","sheet_id","sheet_kind","revision","rows","note"}
                and len(o["rows"])==len({r["row_id"] for r in o["rows"]}),"sheet metadata or duplicate rows")
        require(all(set(r)=={"row_id","doorway_id","room_label"} for r in o["rows"]),"unexpected sheet row")
        objs[e["sheet_id"]]=o
    return objs


def conflict_count(objs,roomlist):
    reg={r["doorway_id"]:r["room_label"] for r in roomlist["rows"]}
    require(len(reg)==len(roomlist["rows"]),"duplicate register doorway")
    return sum(row["doorway_id"] not in reg or row["room_label"]!=reg[row["doorway_id"]]
               for o in objs.values() for row in o["rows"])


def review_approval(a,d,submitted,register):
    match(d,actor="project-owner-fixture",set_ref=submitted["ref"],designated_role="review-architect",
          authority="exact-set-review-fixture-only")
    match(a,actor="review-architect",reviewer_ref=d["reviewer_ref"],designation_ref=d["ref"],set_ref=submitted["ref"],
          manifest=submitted["manifest"],manifest_sha256=submitted["manifest_sha256"],register_sha256=register["register_file"]["sha256"],
          decision="approved-fixture",signature_ref=a["ref"]+"-signature-fixture")
    require(d["tick"]<a["tick"] and submitted["tick"]<a["tick"],"review before submission or designation")


def team_read(s,scope,recipient,requested_entry):
    """Exact approved-file fixture lookup, not live permission enforcement."""
    viewer=s["initial"]["reader_designation"];dist=s["steps"]["step-06"]
    require(scope==s["scope"] and recipient==viewer["recipient_ref"]==dist["recipient_ref"]
            and viewer["role"]=="project-team-reader" and viewer["set_ref"]==dist["set_ref"]
            and viewer["authority"]=="approved-set-read-fixture-only" and dist["state"]=="fictional-distribution-preview",
            "reader not in authorized fixture scope")
    require(requested_entry in dist["manifest"],"draft or unapproved file denied")
    return read_fixture(requested_entry)


def project(s,scope,recipient):
    require(scope==s["scope"] and recipient=="receipt-review-fixture","projection denied")
    expected={"scope":scope,"case_ref":s["steps"]["step-01"]["ref"],"state":"approved-set-preview-fixture",
              "conflicting_room_references":0,"actual_publication":False}
    require(s["public_projection"]==expected and not set(expected)&set(s["private_fields"]),"private projection")
    return expected


def inspect(s,overrides=None):
    scope,project_id,door,date=(s[k] for k in ("scope","project","doorway_id","date"))
    require(s["classification"]=="fictional_simulation" and s["native_effect"] is False,"not fictional")
    init,st,exc,rec=(s[k] for k in ("initial","steps","interruption","recovery"))
    reg,des,viewer=(init[k] for k in ("register","reviewer_designation","reader_designation"))
    issue,coord,inv,sub,a1,dist=(st["step-%02d"%i] for i in range(1,7))
    opening=s["team_opening"]
    records=[*init.values(),*st.values(),exc,*rec.values(),opening]
    require(len({x["ref"] for x in records})==len(records),"duplicate evidence refs")
    for e in records:
        require(e["scope"]==scope and e["project"]==project_id and e["date"]==date and e["fictional"] is True
                and type(e["tick"]) is int,"foreign or non-fictional record")
    require([e["actor"] for e in st.values()]==["architect","document-coordinator","architect","architect","review-architect","architect"],"step actor mismatch")
    match(reg,actor="project-record-owner-fixture",status="approved-record-fixture",issue_date=date,signature_ref=reg["ref"].replace("-room-register","-room-list-signature-fixture"))
    roomlist=read_fixture(reg["register_file"],overrides)
    match(roomlist,classification="fictional_document_metadata",scope=scope,project=project_id,register_id=reg["register_id"],issue_date=date)
    require(set(roomlist)=={"classification","scope","project","register_id","revision","issue_date","rows"}
            and all(set(row)=={"doorway_id","room_label"} for row in roomlist["rows"]),"invalid room list fields")
    expected={row["doorway_id"]:row["room_label"] for row in roomlist["rows"]}
    require(len(expected)==len(roomlist["rows"]) and door in expected and "control-door" in expected,"room list incomplete")
    match(issue,doorway_id=door,status="release-held")
    old=manifest_files(issue["initial_manifest"],s,overrides)
    kinds={o["sheet_kind"] for o in old.values()}
    require(kinds==({"plan","door-schedule","wayfinding-index"} if s["id"]=="transfer" else {"plan","door-schedule"}),"required sheets missing")
    old_labels={r["room_label"] for o in old.values() for r in o["rows"] if r["doorway_id"]==door}
    require(old_labels==set(issue["labels"]) and len(old_labels)==2 and expected[door] in old_labels,"not two conflicting labels")
    initial_count=conflict_count(old,roomlist)
    require(initial_count>0,"no initial conflict")
    match(coord,register_ref=reg["ref"],register_sha256=reg["register_file"]["sha256"],issue_date=reg["issue_date"],
          doorway_id=door,approved_label=expected[door],signature_ref=reg["signature_ref"],status="verified-fixture")
    match(inv,issue_ref=issue["ref"],initial_manifest_sha256=digest(issue["initial_manifest"]),doorway_id=door)
    occurrences=[dict(sheet_id=o["sheet_id"],row_id=row["row_id"],doorway_id=row["doorway_id"],room_label=row["room_label"])
                 for o in old.values() for row in o["rows"] if row["doorway_id"]==door]
    require(inv["occurrences"]==occurrences,"inventory omits or alters occurrence")
    require(reg["tick"]<issue["tick"]<coord["tick"]<sub["tick"] and issue["tick"]<inv["tick"]<sub["tick"],"source branch ordering")
    match(sub,issue_ref=issue["ref"],register_review_ref=coord["ref"],register_sha256=reg["register_file"]["sha256"],
          inventory_ref=inv["ref"],manifest_sha256=digest(sub["manifest"]),status="submitted-fixture")
    approved=manifest_files(sub["manifest"],s,overrides)
    require(set(approved)==set(old),"incomplete revised set")
    for sheet,o in old.items():
        a=approved[sheet]
        require(a["revision"]!=o["revision"] and a["sheet_kind"]==o["sheet_kind"] and a["note"]==o["note"],"unexpected metadata revision")
        rows=[dict(row,room_label=expected[door]) if row["doorway_id"]==door else row for row in o["rows"]]
        require(a["rows"]==rows,"unaffected control row altered or target not reconciled")
    require(conflict_count(approved,roomlist)==0,"revised set conflict")
    review_approval(a1,des,sub,reg)
    require(a1["supersedes"] is None,"initial approval supersession")
    match(exc,actor="review-architect",before="step-06",approved_set_ref=sub["ref"],approval_ref=a1["ref"],
          queued_manifest_sha256=digest(exc["queued_manifest"]),status="release-held")
    require(a1["tick"]<exc["tick"],"late edit before sign-off")
    queue=manifest_files(exc["queued_manifest"],s,overrides)
    late=exc["late_entry"]
    require(late["sheet_id"] in approved and late not in sub["manifest"],"late edit not distinct")
    require(exc["queued_manifest"]==[late if e["sheet_id"]==late["sheet_id"] else e for e in sub["manifest"]]
            and digest(exc["queued_manifest"])!=a1["manifest_sha256"],"late queue not correctly detected")
    queued_conflicts=conflict_count(queue,roomlist)
    if s["id"]=="transfer":
        require(queued_conflicts==0 and queue[late["sheet_id"]]["rows"]==approved[late["sheet_id"]]["rows"]
                and queue[late["sheet_id"]]["note"]!=approved[late["sheet_id"]]["note"],"byte-only late edit not represented")
    else:
        require(queued_conflicts>0,"late room conflict missing")
    quarantine,separate,qr=(rec[k] for k in ("quarantine","separate_review","queue_review"))
    match(quarantine,actor="review-architect",late_entry=late,previous_queue_sha256=exc["queued_manifest_sha256"],
          decision="removed-from-issue-queue",separate_review_ref=separate["ref"],status="not-approved")
    match(separate,actor="review-architect",late_entry=late,issue_ref=issue["ref"],not_in_issue_set=True,
          status="refused-draft" if s["id"]=="correction" else "pending-separate-review")
    require(exc["tick"]<quarantine["tick"]<separate["tick"]<qr["tick"],"late draft review missing")
    if s["id"]=="correction":
        wd,newdes,a=(rec[k] for k in ("approval_withdrawal","designation","approval"))
        match(wd,actor="project-owner-fixture",approval_ref=a1["ref"],designation_ref=des["ref"],decision="withdrawn-inactive",reason="designation-withdrawn-fixture")
        require(wd["tick"]==exc["tick"] and separate["tick"]<newdes["tick"]<a["tick"]<qr["tick"]
                and newdes["reviewer_ref"]!=des["reviewer_ref"],"withdrawn approval still active")
        review_approval(a,newdes,sub,reg);match(a,supersedes=a1["ref"])
        des_active=newdes; retained=["step-%02d"%i for i in range(1,5)];blocked=["step-05","step-06"]
    else:
        require("approval_withdrawal" not in rec and "approval" not in rec,"unnecessary approval modification")
        a=a1;des_active=des;retained=["step-%02d"%i for i in range(1,6)];blocked=["step-06"]
    require(exc["retained"]==retained and exc["blocked"]==blocked,"unaffected work erased or invalid approval retained")
    match(qr,actor="review-architect",reviewer_ref=des_active["reviewer_ref"],approval_ref=a["ref"],set_ref=sub["ref"],
          manifest=a["manifest"],manifest_sha256=a["manifest_sha256"],late_entry_excluded=True,status="exact-reviewed-queue")
    require(late not in qr["manifest"] and qr["tick"]>a["tick"],"late draft or stale approval in queue")
    manifest_files(qr["manifest"],s,overrides)
    match(viewer,actor="project-owner-fixture",role="project-team-reader",set_ref=sub["ref"],authority="approved-set-read-fixture-only")
    match(dist,set_ref=sub["ref"],manifest=qr["manifest"],manifest_sha256=qr["manifest_sha256"],approval_ref=a["ref"],queue_review_ref=qr["ref"],
          recipient_ref=viewer["recipient_ref"],state="fictional-distribution-preview",actual_publication=False)
    match(opening,actor="project-team-reader",recipient_ref=viewer["recipient_ref"],set_ref=sub["ref"],approval_ref=a["ref"],
          opened_entries=dist["manifest"],distribution_ref=dist["distribution_ref"])
    require(qr["tick"]<dist["tick"]<opening["tick"],"distribution/opening chronology wrong")
    opened=manifest_files(opening["opened_entries"],s,overrides)
    for e in opening["opened_entries"]:team_read(s,scope,viewer["recipient_ref"],e)
    final=conflict_count(opened,roomlist)
    require(final==0 and s["metric"]["name"]=="Number of conflicting room references per issued set during the final cross-check.","wrong conflict measure")
    before={"retained":retained,"blocked":blocked,"issue_preview":False,"conflicting_room_references":None}
    after={"retained":["step-%02d"%i for i in range(1,7)],"blocked":[],"issue_preview":True,"conflicting_room_references":final,
           "opened_sheet_count":len(opened),"actual_publication":False}
    require(s["expected"]=={"before":before,"after":after},"expected checkpoint mismatch")
    project(s,scope,"receipt-review-fixture")
    return {"scenario":s["id"],"before":before,"after":after,"initial_conflicting_occurrences":initial_count,
            "held_queue_conflicting_occurrences":queued_conflicts,"held_queue_digest_mismatch":True,"native_effect":False}


def reject(s,label,mutate,test=inspect):
    x=copy.deepcopy(s);mutate(x)
    try:test(x)
    except (ValueError,KeyError,StopIteration):
        return label
    raise AssertionError("invalid fixture accepted: "+label)


def main():
    r=json.loads((HERE/"replay.json").read_text());m=json.loads((HERE/"pack.json").read_text())["models"][0]
    require(r["workflow_ref"]=="workflow:W070" and len(r["decision_mapping"])==6,"source map")
    require(r["success_measure"]=="Number of conflicting room references per issued set during the final cross-check.","source measure")
    require(r["privacy_boundary"]=="Use approved project records for this document exercise. Issuing a drawing set requires the designated reviewer’s sign-off.","source boundary")
    roles={x["title"]:x["id"] for x in m["roles"]}
    require(roles["Project team reader"]=="project-team-reader","material reader missing")
    require([s["id"] for s in r["scenarios"]]==[s["id"] for s in m["scenarios"]],"scenario mismatch")
    results=[];neg=[]
    for s,p in zip(r["scenarios"],m["scenarios"]):
        for d,st in zip(r["decision_mapping"],p["steps"]):
            require(st["id"]==d["local_step"] and st["pattern_ref"]=="pattern:"+d["pattern"] and st["role"]==roles[d["actor"]]
                    and st["scope"]==s["scope"] and st["needs"]==d["needs"],"source step mismatch")
        results.append(inspect(s))
        for label,mutate in [
            ("foreign register",lambda x:x["initial"]["register"].update(scope="foreign")),
            ("missing occurrence",lambda x:x["steps"]["step-03"]["occurrences"].pop()),
            ("sheet omitted",lambda x:x["steps"]["step-04"]["manifest"].pop()),
            ("architect signs instead",lambda x:x["steps"]["step-05"].update(actor="architect")),
            ("approval wrong manifest",lambda x:x["steps"]["step-05"].update(manifest_sha256="0"*64)),
            ("late file in restored queue",lambda x:x["recovery"]["queue_review"]["manifest"].append(x["interruption"]["late_entry"])),
            ("quarantine missing",lambda x:x["recovery"].pop("quarantine")),
            ("missing team sheet",lambda x:x["team_opening"]["opened_entries"].pop()),
            ("unapproved publication",lambda x:x["steps"]["step-06"].update(actual_publication=True)),
            ("private projection",lambda x:x["public_projection"].update(manifest=[])),
            ("independent work erased",lambda x:x["interruption"]["retained"].pop()),
            ("path traversal",lambda x:x["steps"]["step-01"]["initial_manifest"][0].update(path="../pack.json")),
        ]:
            neg.append(reject(s,s["id"]+":"+label,mutate))
        entry=s["steps"]["step-04"]["manifest"][0]
        raw=(HERE/entry["path"]).read_bytes()
        neg.append(reject(s,s["id"]+":actual file bytes changed",lambda x:None,lambda x:inspect(x,{entry["path"]:raw+b"\n"})))
        reader=s["initial"]["reader_designation"]["recipient_ref"]
        neg.append(reject(s,s["id"]+":foreign reader scope",lambda x:None,lambda x:team_read(x,"foreign",reader,entry)))
        neg.append(reject(s,s["id"]+":wrong recipient",lambda x:None,lambda x:team_read(x,x["scope"],"other",entry)))
        neg.append(reject(s,s["id"]+":late draft requested",lambda x:None,lambda x:team_read(x,x["scope"],reader,x["interruption"]["late_entry"])))
    neg.append(reject(r["scenarios"][2],"withdrawn sign-off reused",lambda x:x["steps"]["step-06"].update(approval_ref=x["steps"]["step-05"]["ref"])))
    print(json.dumps({"assignment":"R070","status":"pass","fixture_checks":CHECKS,"scenarios":len(results),
                      "negative_cases_rejected":neg,"native_effect":False,"results":results},indent=2))


if __name__=="__main__":
    main()
