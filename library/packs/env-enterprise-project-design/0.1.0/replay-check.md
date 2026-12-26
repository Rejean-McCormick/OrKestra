# Reproduce the local documentary fixture audit

This is the exact finite Python check executed locally for E032. It is presented as documentation, not an executable delivery or application runtime. Review and copy the Python block to a temporary local file and run it from the OrKestra repository root. The script reads only the candidate's JSON files, creates in-memory mutations, and prints results. No network, external state or native owner operation is attempted. Expected: 26 documented steps across four models, four scoped interruption checks, four candidate-only receipts, 22 rejected mutations. No real approval or effect.

```python
# Local finite documentary fixture checks. Not a workflow executor or owner adapter.
import copy, hashlib, json
from pathlib import Path

D = Path("library/packs/env-enterprise-project-design/0.1.0")
def read(name):
    return json.loads((D / name).read_text())
pack, fixture, mapping, dossiers = map(read, ("pack.json","rehearsal.json","source-mapping.json","dossier-seeds.json"))
def digest(payload):
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
def require(test, reason):
    if not test:
        raise ValueError(reason)

def check(f):
    require(f["classification"]=="fictional_simulation","classification")
    a=f["initial"]; c=f["correction"]; e=f["expected"]
    r1,r2,r3=f["revisions"]
    require(all(x["sha256"]==digest(x["payload"]) for x in (r1,r2,r3)),"revision_integrity")
    require([x["payload"]["revision"] for x in (r1,r2,r3)]==["r1","r2","r3"] and
            r2["payload"]["predecessor"]=="r1" and r3["payload"]["predecessor"]=="r2" and
            c["supersedes"]=="r2" and c["successor"]=="r3","correction_chain")
    require(all(x["payload"]["scope"]=="case-alpha" and x["payload"]["package"]=="A" for x in (r1,r2,r3)) and
            c["scope"]=="case-alpha" and c["package"]=="A","scope")
    require(c["revision_sha256"]==r3["sha256"],"exact_version")
    require(len(set(r2["payload"]["sheets"].values()))==2 and len(set(r3["payload"]["sheets"].values()))==1 and
            set(r3["payload"]["sheets"])=={"A-P","A-S"},"sheet_consistency")
    require(c["fictional_review_designation"] is True and c["reviewer"]=="review-architect" and
            c["preparer"]=="w070" and c["reviewer"]!=c["preparer"],"separate_review_designation")
    require(c["permitted_comparison_only"] is True and set(c["planning_ack_roles"])=={"w059","w060"},"comparison_scope")
    require(c["replacement_role_acceptance"] is True and c["coverage_window"]=="12:00-15:00","coverage_acceptance")
    require(c["publication_permission"] is False and c["native_effect"] is False,"no_publication_or_effect")
    require(a["a_active_reference"]=="r1" and a["a_work_release"] is False,"initial_hold")
    require(a["relief_role_status"]=="unavailable" and a["host_status"]=="pending" and a["quote_status"]=="pending","independent_holds")
    require(any(x["package"]!="A" for x in a["evidence_pages"]),"initial_contradiction")
    pages=c["corrected_pages"]
    require(len(pages)==2 and {x["id"] for x in pages}=={"A-Q1","A-Q3"} and
            all(x["scope"]=="case-alpha" and x["package"]=="A" and x["revision"]=="r3" for x in pages),"wrong_package_page")
    require(c["evidence_history"]==["B-Q1 rejected for A","A-Q3 successor proposed"],"evidence_history")
    require(e["b_complete"]==a["b_complete"] and a["b_complete"]["status"]=="complete" and a["b_complete"]["revision"]=="B1","independent_completed_task")
    require(e["beta"]==a["beta"] and a["beta"]["scope"]=="case-beta","independent_context")
    require(e["bid_baseline"]==a["bid_baseline"]=="BID-A1","bid_history")
    cmp_ref=c["comparison_reference"]
    require(a["comparison_reference"]=={"scope":"case-alpha","package":"A","baseline":"BID-A1","candidate_note":"NOTE-A2","status":"held"} and
            cmp_ref=={"scope":"case-alpha","package":"A","baseline":"BID-A1","candidate_note":"NOTE-A3","supersedes_note":"NOTE-A2","revision":"r3","status":"fictional_comparison_only"} and
            e["stale_active_comparison_links"]==0,"stale_comparison_reference")
    require(e["historical_revisions"]==["r1","r2"],"history_retention")
    require(e["host_status"]==a["host_status"] and e["quote_status"]==a["quote_status"],"unrelated_service_holds")
    require(e["a_documentary_reference"]=="r3" and all(e[k] is False for k in
            ("a_actual_work_release","actual_design_issue","actual_inspection_clearance","public_notice","native_effect","authorization_granted")),"documentary_only")
    require(c["handover_ack_minute"]-c["handover_offer_minute"]==e["handover_minutes"]==4,"handover_measure")
    require(e["conflicting_sheet_labels"]==e["wrong_package_pages"]==0,"outcome_counts")
    expected_models=[m["id"] for m in pack["models"]]
    require([s["model"] for s in f["stages"]]==expected_models,"model_coverage")
    require(len(f["candidate_receipts"])==e["candidate_receipt_count"]==4,"receipt_count")
    allowed={"id","scope","package","revision","revision_sha256","from_model","to_model","status","classification","native_effect","authorization_granted","owner_contract_adopted"}
    seen=set()
    for i,(m,stage,receipt) in enumerate(zip(pack["models"],f["stages"],f["candidate_receipts"])):
        require(set(receipt)==allowed,"receipt_field_allowlist")
        require(receipt["id"] not in seen and receipt["id"]==stage["receipt_id"],"receipt_identity")
        seen.add(receipt["id"])
        require(receipt["scope"]==stage["scope"]=="case-alpha" and receipt["package"]==stage["package"]=="A","receipt_scope")
        require(receipt["revision"]==stage["recovered_revision"]=="r3" and receipt["revision_sha256"]==r3["sha256"],"receipt_version")
        require(receipt["from_model"]==m["id"] and receipt["to_model"]==expected_models[(i+1)%4],"receipt_route")
        require(receipt["classification"]=="fictional_simulation" and receipt["status"]=="fictional_documentary_acknowledgement" and all(receipt[x] is False for x in ("native_effect","authorization_granted","owner_contract_adopted")),"receipt_no_authority")
        sc=m["scenarios"][0]; interrupt=sc["interruption"]
        require(stage["scenario"]==sc["id"] and stage["blocked_at"]==interrupt["before"] and stage["correction_owner"]==interrupt["owner"] and stage["correction_evidence"]==interrupt["proof"],"exception_trace")
        require(stage["simulated_acceptance_role"]==sc["steps"][-1]["role"],"accepting_role")
        steps={s["id"]:s for s in sc["steps"]}
        states=stage["status_during_interruption"]
        require(set(steps)==set(states) and states[interrupt["before"]]=="held","held_step")
        pending={interrupt["before"]}
        for s in sc["steps"]:
            if set(s["needs"]) & pending:pending.add(s["id"])
        require(all(states[x]=="blocked" for x in pending-{interrupt["before"]}),"blocked_descendants")
        invalid=set(stage["invalidated_before_recovery"])
        retained=set(stage["independent_completed_before_recovery"])
        require(retained==set(steps)-pending-invalid and not invalid & pending and
                all(states[x]=="documented" for x in retained) and all(states[x]=="superseded" for x in invalid),"retained_independent_steps")
        require(set(stage["before_evidence"])==retained|invalid|{interrupt["before"]},"interruption_evidence")
        require(stage["offered_revision"]==("r2" if i<2 else "r3"),"initial_offered_revision")
        require(stage["incoming_receipt_id"]==(None if i==0 else f["candidate_receipts"][i-1]["id"]),"candidate_receipt_sequence")
        require(all(stage["before_evidence"][x]==steps[x]["proof"] for x in retained),"retained_evidence_unchanged")
        done=set()
        for row in stage["steps"]:
            sid=row["id"]; s=steps[sid]
            require(sid not in done and set(s["needs"])<=done,"prerequisites")
            require(row["role"]==s["role"] and row["scope"]==s["scope"] and
                    row["fictional_evidence"]==s["proof"] and row["status"]=="documented_in_rehearsal","step_evidence")
            done.add(sid)
        require(done==set(steps),"step_coverage")
    return {"models":len(expected_models),"documented_steps":sum(len(x["steps"]) for x in f["stages"]),
            "scope_limited_interruptions":len(f["stages"]),"candidate_receipts":len(seen),"final":e}

def change(obj,path,value):
    cur=obj
    for key in path[:-1]:cur=cur[key]
    cur[path[-1]]=value

positive=check(fixture)
# One mutation per documented refusal condition; no actual permission decision is performed.
cases=[
 ("wrong-context",["correction","scope"],"case-beta","scope"),
 ("old-version",["correction","revision_sha256"],"0"*64,"exact_version"),
 ("tampered-bytes",["revisions",2,"payload","sheets","A-S"],"A-999","revision_integrity"),
 ("broken-correction-chain",["correction","supersedes"],"r1","correction_chain"),
 ("review-designation-missing",["correction","fictional_review_designation"],False,"separate_review_designation"),
 ("self-review",["correction","reviewer"],"w070","separate_review_designation"),
 ("stale-comparison-reference",["correction","comparison_reference","candidate_note"],"NOTE-A2","stale_comparison_reference"),
 ("late-note-unaccepted",["correction","permitted_comparison_only"],False,"comparison_scope"),
 ("replacement-not-accepted",["correction","replacement_role_acceptance"],False,"coverage_acceptance"),
 ("wrong-package-page",["correction","corrected_pages",1,"package"],"B","wrong_package_page"),
 ("destroy-b-completion",["expected","b_complete","status"],"pending","independent_completed_task"),
 ("modify-beta",["expected","beta","status"],"complete","independent_context"),
 ("publish-without-owner",["correction","publication_permission"],True,"no_publication_or_effect"),
 ("unrelated-host-released",["expected","host_status"],"confirmed","unrelated_service_holds"),
 ("purported-native-clearance",["expected","actual_design_issue"],True,"documentary_only"),
 ("out-of-scope-receipt",["candidate_receipts",0,"scope"],"case-beta","receipt_scope"),
 ("stale-receipt",["candidate_receipts",1,"revision"],"r2","receipt_version"),
 ("native-approval",["candidate_receipts",2,"authorization_granted"],True,"receipt_no_authority"),
 ("skip-hold",["stages",0,"status_during_interruption","verify-note"],"documented","held_step"),
 ("skip-dependent-hold",["stages",0,"status_during_interruption","coordinate"],"documented","blocked_descendants"),
 ("changed-step-proof",["stages",0,"steps",0,"fictional_evidence"],"invented evidence","step_evidence"),
]
negative=[]
for name,path,value,reason in cases:
    f=copy.deepcopy(fixture);change(f,path,value)
    try:check(f)
    except ValueError as exc:
        require(str(exc)==reason,name+": unexpected refusal "+str(exc))
        negative.append({"case":name,"result":"rejected","reason":str(exc)})
    else:raise AssertionError(name+" unexpectedly accepted")
f=copy.deepcopy(fixture);f["candidate_receipts"][0]["draft_prices"]="fictional private field"
try:check(f)
except ValueError as exc:
    require(str(exc)=="receipt_field_allowlist","privacy refusal")
    negative.append({"case":"private-field-in-receipt","result":"rejected","reason":str(exc)})
else:raise AssertionError("private field leaked")
# All seed IDs match the closed pack, and mapping covers exact local steps.
require({(m["id"],d["id"]) for m in pack["models"] for d in m["dossiers"]}==
        {(x["model"],x["dossier_id"]) for x in dossiers["records"]},"dossier_ids")
rows={(x["model"],x["local_step"]):x for x in mapping["steps"]}
require(len(rows)==positive["documented_steps"],"mapping_count")
for m in pack["models"]:
    for s in m["scenarios"][0]["steps"]:
        row=rows[m["id"],s["id"]]
        require(row["local_role"]==s["role"] and "pattern:"+row["pattern"]==s["pattern_ref"] and row["mapping"]=="analogy_only","mapping_trace")
print(json.dumps({"positive":positive,"negative":negative,"qualification":"local finite fixture checks only; not an owner workflow executor"},indent=2))

```
