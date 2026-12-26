"""Checks fixed authored W019 review evidence. Not authorship proof, grading, or workflow runtime."""
import copy
import hashlib
import json
import unittest
from datetime import date
from pathlib import Path

ROOT=Path(__file__).resolve().parent
FIXTURE=json.loads((ROOT/"replay.json").read_text())
PACK=json.loads((ROOT/"pack.json").read_text())
SOURCE=json.loads((ROOT/"source-verification.json").read_text())
STUDENT="fictional-learner-a"
PEER="fictional-team-peer-b"


def require(ok,message):
    if not ok:
        raise ValueError(message)


def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def scope(record,case):
    require(isinstance(record,dict) and record.get("context")==case["context"]
            and record.get("classification")=="fictional_simulation","wrong context or non-fictional record")


def recover(case):
    """Verify version links and explicit fictional handoff/independent account, not real identity."""
    initial=case["initial_state"];rubric=initial["rubric"];req=initial["request"]
    for r in (rubric,req):scope(r,case)
    require(initial["completed"]==[] and rubric["rubric_id"]=="fictional-design-rubric"
            and rubric["revision"]==1 and rubric["no_numeric_grade"] is True,
            "wrong initial rubric or numeric grade")
    criteria=rubric["criteria"]
    by_criterion={c["id"]:c for c in criteria}
    require(len(criteria)==len(by_criterion)>0 and len({c["component"] for c in criteria})==len(criteria),
            "duplicate or missing rubric criterion")
    require(req["request_id"]=="review-a" and req["student"]==STUDENT
            and req["attempt_id"]=="fictional-attempt-a" and req["criteria"]==[c["id"] for c in criteria]
            and req["rubric_digest"]==digest(rubric),"request not scoped to exact rubric/learner attempt")
    sketch,draft,sub,attach=[case[k] for k in ("sketch","draft","submission","attachments")]
    for r in (sketch,draft,sub,attach):scope(r,case)
    require(sketch["version"]=="sketch-v1" and draft["version"]=="draft-v2" and sub["version"]=="submitted-v3"
            and sketch["parent_digest"] is None and draft["parent_digest"]==digest(sketch)
            and sub["parent_digest"]==digest(draft),"bad version history")
    require(sketch["author_label"]==draft["author_label"]==STUDENT and sub["author_label"]=="shared-login",
            "source labels inconsistent; shared login cannot identify author")
    require(all(r["artifact"]==req["artifact"] for r in (sketch,draft,sub)),"wrong artifact")
    dates=[date.fromisoformat(r["date"]) for r in (sketch,draft,sub)]
    require(dates[0]<dates[1]<dates[2]<=date.fromisoformat(req["submitted_on"]),"bad contribution chronology")
    components={c["component"] for c in criteria}
    require(all(set(r["components"])==components for r in (sketch,draft,sub)),"wrong artifact components")
    for comp in components:
        require(bool(sketch["components"][comp]) and
                all(v in draft["components"][comp] for v in sketch["components"][comp]),
                "sketch does not support draft component")
    require(attach["request_digest"]==digest(req) and attach["student"]==STUDENT
            and attach["attempt_id"]==req["attempt_id"] and attach["sketch_digest"]==digest(sketch)
            and attach["draft_digest"]==digest(draft),"student attachment scope/version mismatch")
    before,after,msg,account,proof=[case[k] for k in
                                  ("history_before","history_after","handoff","independent_account","recovery")]
    for r in (before,after,msg,account,proof):scope(r,case)
    require(before["history_id"]==after["history_id"]=="history-a"
            and before["revision"]==1 and after["revision"]==2
            and before["status"]=="held-shared-login" and before["confirmation"] is None
            and after["status"]=="corroborated-or-explicit-gap"
            and after["confirmation"]=="fictional_assistant_history_review",
            "history guard, scope or revision invalid")
    for hist in (before,after):
        require(hist["request_digest"]==digest(req) and hist["final_digest"]==digest(sub)
                and hist["version_digests"]==[digest(sketch),digest(draft),digest(sub)]
                and hist["shared_login"] is True,"history does not link exact versions/shared login")
    require(msg["message_id"]=="fictional-handoff-a" and msg["sender"]==STUDENT
            and msg["recipient"]==PEER and msg["artifact"]==req["artifact"]
            and msg["draft_digest"]==digest(draft),"handoff missing or wrong scope")
    require(dates[1]<=date.fromisoformat(msg["sent_on"])<dates[2],"handoff not before submission")
    require(account["account_id"]=="fictional-peer-account" and account["observer"]==PEER
            and account["observer"]!=msg["sender"] and account["message_digest"]==digest(msg)
            and account["draft_digest"]==digest(draft)
            and account["confirmation"]=="fictional_independent_handoff_account",
            "independent account absent or mismatched")
    require(set(msg["component_digests"]).issubset(components)
            and set(account["observed_components"])==set(msg["component_digests"])
            and len(account["observed_components"])==len(msg["component_digests"]),
            "component-specific account mismatch")
    for comp,d in msg["component_digests"].items():
        require(d==digest(draft["components"][comp]),"handoff claims wrong draft component")
    require(after["handoff_digest"]==digest(msg) and after["account_digest"]==digest(account),"history missing handoff/account")
    for k,r in [("old_history_digest",before),("current_history_digest",after),("retained_attachments_digest",attach),
                ("retained_sketch_digest",sketch),("retained_draft_digest",draft),("handoff_digest",msg),("account_digest",account)]:
        require(proof[k]==digest(r),"recovery/independent contribution digest mismatch")
    require(proof["affected"]=="step-03" and proof["confirmation"]=="fictional_assistant_history_review",
            "missing scoped recovery review")
    # Authored corroboration requires explicitly observed transferred components AND unchanged final content.
    supported={comp for comp in msg["component_digests"] if draft["components"][comp]==sub["components"][comp]}
    gaps=components-supported
    require(set(proof["explicit_gaps"])==gaps and len(proof["explicit_gaps"])==len(gaps),
            "unsupported attribution must remain an explicit gap")
    return by_criterion,supported


def check_contributions(case,criteria,supported):
    req=case["initial_state"]["request"];draft=case["draft"];sub=case["submission"];msg=case["handoff"];account=case["independent_account"]
    records=case["contributions"];by_id={r["criterion"]:r for r in records}
    require(len(records)==len(by_id) and set(by_id)==set(criteria),"missing or duplicate criterion contribution record")
    for cid,c in by_id.items():
        scope(c,case);comp=criteria[cid]["component"]
        require(c["component"]==comp and c["student"]==STUDENT and c["request_digest"]==digest(req)
                and c["draft_digest"]==digest(draft) and c["final_digest"]==digest(sub) and bool(c["reason"].strip()),
                "contribution wrong scope, criterion or version")
        if comp in supported:
            require(c["status"]=="fixture_corroborated" and c["handoff_digest"]==digest(msg)
                    and c["account_digest"]==digest(account),"corroborated contribution missing exact evidence")
            require(c["reason"]=="Dated sketch and draft component match submitted component; independent handoff account corroborates listed component.",
                    "unexpected authored contribution reason")
        else:
            require(c["status"]=="unresolved" and c["handoff_digest"] is None and c["account_digest"] is None,
                    "unsupported attribution claimed as established")
            require(c["reason"]=="No component-specific handoff account and submitted component differs; attribution unresolved.",
                    "unexpected authored gap explanation")
    return by_id


def check_private(case,contributions):
    """Separate D05 branch; does not depend on caption acceptance."""
    req=case["initial_state"]["request"];rubric=case["initial_state"]["rubric"];sub=case["submission"]
    decision=case["private_decision"];receipt=case["private_receipt"]
    scope(decision,case);scope(receipt,case)
    require(decision["decision_id"]=="private-review-a" and decision["recipient"]==STUDENT
            and decision["attempt_id"]==req["attempt_id"] and decision["request_digest"]==digest(req)
            and decision["rubric_digest"]==digest(rubric) and decision["final_digest"]==digest(sub)
            and decision["confirmation"]=="fictional_professor_review" and decision["numeric_grade"] is None,
            "wrong private decision scope, rubric, grade or guard")
    explanations=decision["explanations"];by_id={e["criterion"]:e for e in explanations}
    require(len(explanations)==len(by_id) and set(by_id)==set(contributions),
            "private review must explicitly address each disputed criterion")
    unresolved=[]
    for cid,e in by_id.items():
        c=contributions[cid]
        require(e["reason"]==c["reason"],"private explanation not consistent with authored contribution review")
        if c["status"]=="fixture_corroborated":
            require(e["status"]=="linked-explanation" and e["contribution_digest"]==digest(c)
                    and e["version_digest"]==digest(case["draft"]),"explanation lacks exact versioned contribution link")
        else:
            require(e["status"]=="unresolved-gap" and e["contribution_digest"] is None and e["version_digest"] is None,
                    "gap must not be misrepresented as a version-linked explanation")
            unresolved.append(cid)
    require(receipt["receipt_id"]=="fictional-private-receipt-a" and receipt["recipient"]==STUDENT
            and receipt["decision_digest"]==digest(decision) and receipt["status"]=="fictional_delivery_evidence"
            and receipt["native_effect"] is False,"missing or wrong fictional private receipt")
    return sorted(unresolved)


def expected_caption(case,contributions):
    # Presenter wording is itself part of the authored source caption; does not prove design authorship.
    require(case["submission"]["caption_before"]==[{"contributor":"Presenter B","contribution":"Presentation"}],
            "unexpected initial presenter credit")
    return {"credits":[{"contributor":"Contributor A","contribution":"Design: "+c["component"]}
                       for c in contributions.values() if c["status"]=="fixture_corroborated"]
            +copy.deepcopy(case["submission"]["caption_before"])}


def projection(candidate,expected):
    """Exact authored credit-only payload, no free-text privacy scrubber."""
    require(candidate==expected,"private, unsupported, non-agreed or stale caption")
    require(set(candidate)=={"credits"} and all(set(c)=={"contributor","contribution"} for c in candidate["credits"]),
            "non-allowlisted caption fields")
    return copy.deepcopy(candidate)


def check_caption(case,contributions):
    """Separate D06 branch, independent of private D05 decision."""
    caption=case["caption_record"];scope(caption,case)
    expected=expected_caption(case,contributions)
    require(caption["caption_id"]=="team-caption-a" and caption["revision"]==2
            and caption["final_digest"]==digest(case["submission"])
            and caption["confirmation"]=="fictional_assistant_caption_review","wrong caption revision or guard")
    payload=projection(caption["payload"],expected)
    agreements=case["team_agreements"]
    require(len(agreements)==2 and {a["member"] for a in agreements}=={STUDENT,PEER},"two distinct fictional team agreements required")
    for a in agreements:
        scope(a,case)
        require(a["caption_digest"]==digest(payload) and a["final_digest"]==digest(case["submission"])
                and a["confirmation"]=="fictional_team_wording_agreement","agreement wrong caption, final revision or missing")
    require(caption["agreement_digests"]==[digest(a) for a in agreements],"caption not linked to exact wording agreements")
    try:projection(case["rejected_caption"],expected)
    except ValueError:pass
    else:raise ValueError("contaminated draft must be refused")
    return payload


def fixture_view(case,context,viewer,target):
    """Explicit fictitious audience cases, not production identity or access controls."""
    require(context==case["context"],"cross-context view denied")
    criteria,supported=recover(case);contributions=check_contributions(case,criteria,supported)
    if target=="team-caption" and viewer in {STUDENT,PEER}:
        return check_caption(case,contributions)
    if target=="private-review" and viewer==STUDENT:
        check_private(case,contributions)
        # Only own explanations/review outcome. No private notes, rubric key, other attempt or team agreement history.
        return {"explanations":[{"criterion":e["criterion"],"status":e["status"],"reason":e["reason"],
                                 "version_digest":e["version_digest"]} for e in case["private_decision"]["explanations"]]}
    raise ValueError("view denied")


def replay(case):
    criteria,supported=recover(case);contributions=check_contributions(case,criteria,supported)
    unresolved=check_private(case,contributions);caption=check_caption(case,contributions)
    closure=case["closure"];scope(closure,case)
    require(closure["decision_digest"]==digest(case["private_decision"]) and closure["receipt_digest"]==digest(case["private_receipt"])
            and closure["caption_record_digest"]==digest(case["caption_record"])
            and closure["confirmation"]=="fictional_professor_closure_review","closure lacks exact independent branch evidence")
    return {"pre_interruption":{"completed":["step-01","step-02"],"blocked":["step-03","step-04","step-05","step-06","step-07"]},
            "after_recovery":{"completed":["step-01","step-02","step-03"],"available":["step-04"],"blocked":["step-05","step-06","step-07"]},
            "after_match":{"completed":["step-01","step-02","step-03","step-04"],"available":["step-05","step-06"],"blocked":["step-07"]},
            "private_branch_retained_on_caption_hold":{"completed":["step-01","step-02","step-03","step-04","step-05"],"blocked":["step-06","step-07"]},
            "final":{"completed":["step-01","step-02","step-03","step-04","step-05","step-06","step-07"],
                     "criteria_lacking_linked_explanation":len(unresolved),"total_disputed_criteria":len(criteria),
                     "unresolved_criteria":unresolved,"follow_up_required":bool(unresolved)},
            "team_caption":caption}


class RehearsalTests(unittest.TestCase):
    def setUp(self):
        self.cases=copy.deepcopy(FIXTURE["cases"])
        self.original,self.transfer,self.correction=self.cases
    def rejects(self,fn,*args):
        with self.assertRaises(ValueError):fn(*args)
    def contributions(self,c):
        criteria,supported=recover(c);return check_contributions(c,criteria,supported)
    def test_01_source_mapping(self):
        src=SOURCE["decision_mapping"]
        self.assertEqual([m["source_id"] for m in src],["D01","D02","D03","D04","D05","D06","D07"])
        self.assertEqual([m["pattern"] for m in src],["M46","M09","M38","M23","M43","M42","M59"])
        self.assertEqual([m["guard"] for m in src],[False,False,True,False,True,True,True])
        roles={r["id"]:r for r in PACK["models"][0]["roles"]}
        self.assertEqual(roles["team-contributor"]["workflow_refs"],["workflow:W019","workflow:W013"])
        for c,sc in zip(self.cases,PACK["models"][0]["scenarios"]):
            self.assertEqual(c["id"],sc["id"])
            for step,local,m in zip(sc["steps"],c["checkpoints"],src):
                self.assertEqual(local["local_step"],step["id"])
                self.assertEqual(local["role"],step["role"])
                self.assertEqual(roles[step["role"]]["title"],m["actor"])
                self.assertEqual(local["pattern"],"pattern:"+m["pattern"])
                self.assertEqual(local["needs"],["step-"+x[1:] for x in m["needs"]])
                self.assertEqual(local["needs"],step["needs"])
                self.assertEqual(local["guard"],m["guard"])
                self.assertEqual(local["scope"],step["scope"])
            self.assertEqual(c["interruption"]["before"],sc["interruption"]["before"])
            self.assertEqual(c["interruption"]["pattern"],"pattern:M33")
    def test_02_source_measure(self):
        self.assertEqual(FIXTURE["source_measure"],"Count disputed assessment criteria that still lack an explanation linked to a versioned contribution.")
    def test_03_all_expected(self):
        for c in self.cases:
            with self.subTest(case=c["id"]):self.assertEqual(replay(c),c["expected"])
    def test_04_shared_login_not_author(self):
        self.assertEqual(self.original["submission"]["author_label"],"shared-login")
        self.assertIsNone(self.original["history_before"]["confirmation"])
        self.assertEqual(recover(self.original)[1],{"legend"})
    def test_05_independent_attachments_retained(self):
        for c in self.cases:
            self.assertEqual(digest(c["attachments"]),c["recovery"]["retained_attachments_digest"])
            self.assertEqual(replay(c)["pre_interruption"]["completed"],["step-01","step-02"])
    def test_06_transfer_two_components(self):
        self.assertEqual(recover(self.transfer)[1],{"icons","ordering"})
        self.assertEqual(replay(self.transfer)["final"]["criteria_lacking_linked_explanation"],0)
    def test_07_correction_explicit_gap(self):
        self.assertEqual(recover(self.correction)[1],{"legend"})
        f=replay(self.correction)["final"]
        self.assertEqual(f["unresolved_criteria"],["design-scale"])
        self.assertEqual(f["criteria_lacking_linked_explanation"],1)
        self.assertTrue(f["follow_up_required"])
    def test_08_wrong_rubric_digest(self):
        self.original["initial_state"]["request"]["rubric_digest"]="0"*64
        self.rejects(recover,self.original)
    def test_09_wrong_attempt(self):
        self.original["attachments"]["attempt_id"]="fictional-attempt-other"
        self.rejects(recover,self.original)
    def test_10_wrong_student(self):
        self.original["attachments"]["student"]=PEER
        self.rejects(recover,self.original)
    def test_11_wrong_context_attachment(self):
        self.original["attachments"]["context"]=self.transfer["context"]
        self.rejects(recover,self.original)
    def test_12_missing_draft_version(self):
        self.original["draft"]["version"]="latest"
        self.rejects(recover,self.original)
    def test_13_wrong_parent_digest(self):
        self.original["draft"]["parent_digest"]="0"*64
        self.rejects(recover,self.original)
    def test_14_changed_draft_content(self):
        self.original["draft"]["components"]["legend"].append("other mark")
        self.rejects(recover,self.original)
    def test_15_wrong_submission_artifact(self):
        self.original["submission"]["artifact"]="different"
        self.rejects(recover,self.original)
    def test_16_assume_shared_login_author_rejected(self):
        self.original["submission"]["author_label"]=STUDENT
        self.rejects(recover,self.original)
    def test_17_invalid_chronology(self):
        self.original["draft"]["date"]="2030-05-05"
        self.rejects(recover,self.original)
    def test_18_history_not_current(self):
        self.original["history_after"]["revision"]=1
        self.rejects(recover,self.original)
    def test_19_history_guard_missing(self):
        self.original["history_after"]["confirmation"]=None
        self.rejects(recover,self.original)
    def test_20_history_wrong_final(self):
        self.original["history_after"]["final_digest"]=digest(self.original["draft"])
        self.rejects(recover,self.original)
    def test_21_handoff_absent(self):
        self.original["handoff"]=None
        self.rejects(recover,self.original)
    def test_22_handoff_wrong_scope(self):
        self.original["handoff"]["context"]=self.transfer["context"]
        self.rejects(recover,self.original)
    def test_23_handoff_wrong_draft(self):
        self.original["handoff"]["draft_digest"]=digest(self.original["sketch"])
        self.rejects(recover,self.original)
    def test_24_handoff_after_submission(self):
        self.original["handoff"]["sent_on"]="2030-05-05"
        self.rejects(recover,self.original)
    def test_25_account_not_independent(self):
        self.original["independent_account"]["observer"]=STUDENT
        self.rejects(recover,self.original)
    def test_26_account_wrong_message(self):
        self.original["independent_account"]["message_digest"]="0"*64
        self.rejects(recover,self.original)
    def test_27_account_missing_confirmation(self):
        self.original["independent_account"]["confirmation"]=None
        self.rejects(recover,self.original)
    def test_28_account_wrong_component(self):
        self.original["independent_account"]["observed_components"]=["other"]
        self.rejects(recover,self.original)
    def test_29_recovery_retained_attachment_mismatch(self):
        self.original["recovery"]["retained_attachments_digest"]="0"*64
        self.rejects(recover,self.original)
    def test_30_silent_gap_removal(self):
        self.correction["recovery"]["explicit_gaps"]=[]
        self.rejects(recover,self.correction)
    def test_31_unsupported_credit_claim(self):
        self.correction["contributions"][1]["status"]="fixture_corroborated"
        self.rejects(replay,self.correction)
    def test_32_wrong_contribution_final(self):
        self.original["contributions"][0]["final_digest"]=digest(self.original["draft"])
        self.rejects(replay,self.original)
    def test_33_contribution_wrong_student(self):
        self.original["contributions"][0]["student"]=PEER
        self.rejects(replay,self.original)
    def test_34_missing_criterion_record(self):
        self.correction["contributions"].pop()
        self.rejects(replay,self.correction)
    def test_35_private_decision_wrong_recipient(self):
        self.original["private_decision"]["recipient"]=PEER
        self.rejects(replay,self.original)
    def test_36_numeric_grade_not_allowed(self):
        self.original["private_decision"]["numeric_grade"]=75
        self.rejects(replay,self.original)
    def test_37_private_decision_missing_guard(self):
        self.original["private_decision"]["confirmation"]=None
        self.rejects(replay,self.original)
    def test_38_version_link_missing(self):
        self.original["private_decision"]["explanations"][0]["version_digest"]=None
        self.rejects(replay,self.original)
    def test_39_gap_wrongly_linked(self):
        self.correction["private_decision"]["explanations"][1]["version_digest"]=digest(self.correction["draft"])
        self.rejects(replay,self.correction)
    def test_40_explanation_absent(self):
        self.correction["private_decision"]["explanations"].pop()
        self.rejects(replay,self.correction)
    def test_41_private_receipt_wrong_decision(self):
        self.original["private_receipt"]["decision_digest"]="0"*64
        self.rejects(replay,self.original)
    def test_42_real_effect_marker_rejected(self):
        self.original["private_receipt"]["native_effect"]=True
        self.rejects(replay,self.original)
    def test_43_caption_wrong_revision(self):
        self.original["caption_record"]["revision"]=1
        self.rejects(replay,self.original)
    def test_44_caption_private_details(self):
        self.original["caption_record"]["payload"]["assessment_note"]="private"
        self.rejects(replay,self.original)
    def test_45_unsupported_credit_rejected(self):
        self.correction["caption_record"]["payload"]["credits"].append({"contributor":"Contributor A","contribution":"Design: scale"})
        self.rejects(replay,self.correction)
    def test_46_agreement_not_distinct(self):
        self.original["team_agreements"][1]["member"]=STUDENT
        self.rejects(replay,self.original)
    def test_47_agreement_wrong_caption(self):
        self.original["team_agreements"][0]["caption_digest"]="0"*64
        self.rejects(replay,self.original)
    def test_48_caption_guard_missing(self):
        self.original["caption_record"]["confirmation"]=None
        self.rejects(replay,self.original)
    def test_49_private_branch_survives_caption_refusal(self):
        c=self.original;records=self.contributions(c)
        c["caption_record"]["payload"]=c["rejected_caption"]
        self.assertEqual(check_private(c,records),[])
        self.rejects(check_caption,c,records)
    def test_50_caption_branch_independent_of_private_decision(self):
        c=self.original;records=self.contributions(c)
        c["private_decision"]["confirmation"]=None
        self.assertEqual(check_caption(c,records),c["expected"]["team_caption"])
        self.rejects(check_private,c,records)
    def test_51_closure_wrong_caption(self):
        self.original["closure"]["caption_record_digest"]="0"*64
        self.rejects(replay,self.original)
    def test_52_team_projection_no_private(self):
        v=fixture_view(self.original,self.original["context"],PEER,"team-caption")
        self.assertEqual(set(v),{"credits"})
        self.assertTrue(all(set(x)=={"contributor","contribution"} for x in v["credits"]))
    def test_53_team_peer_cannot_view_private(self):
        self.rejects(fixture_view,self.original,self.original["context"],PEER,"private-review")
    def test_54_own_review_no_private_keys(self):
        v=fixture_view(self.original,self.original["context"],STUDENT,"private-review")
        self.assertEqual(set(v),{"explanations"})
        self.assertTrue(all(set(e)=={"criterion","status","reason","version_digest"} for e in v["explanations"]))
    def test_55_cross_context_denied(self):
        self.rejects(fixture_view,self.original,self.transfer["context"],STUDENT,"private-review")
        self.rejects(fixture_view,self.original,self.transfer["context"],PEER,"team-caption")
    def test_56_unknown_viewer_denied(self):
        self.rejects(fixture_view,self.original,self.original["context"],"unknown-member","team-caption")
    def test_57_caption_review_projection(self):
        v=FIXTURE["caption_review"];c=self.correction;expected=expected_caption(c,self.contributions(c))
        self.rejects(projection,v["rejected_candidate"],expected)
        self.assertEqual(projection(v["clean_candidate"],expected),v["expected_projection"])
        sc=PACK["models"][1]["scenarios"][0]
        for local,step in zip(v["checkpoints"],sc["steps"]):
            self.assertEqual(local["local_step"],step["id"])
            for k,m in [("pattern","pattern_ref"),("role","role"),("needs","needs"),("scope","scope")]:self.assertEqual(local[k],step[m])
        self.assertEqual(v["expected_status"]["before_recovery"]["blocked"],["caption-check","caption-read"])
        self.assertEqual(v["expected_status"]["after_recovery"]["completed"],[s["id"] for s in sc["steps"]])
    def test_58_design_only(self):
        self.assertEqual(PACK["status"],"candidate_design_only")
        self.assertEqual(PACK["recipes"][1]["relations"][0]["type"],"references")
        self.assertEqual(PACK["recipes"][1]["worlds"][1]["model"],"team-credit-review")


if __name__=="__main__":unittest.main(verbosity=2)
