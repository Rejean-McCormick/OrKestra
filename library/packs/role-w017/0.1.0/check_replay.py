"""Checks for the fixed fictional W017 documents. No pickup/attendance runtime or access grants."""
import copy
import hashlib
import json
import unittest
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIXTURE = json.loads((ROOT / "replay.json").read_text())
PACK = json.loads((ROOT / "pack.json").read_text())
SOURCE = json.loads((ROOT / "source-verification.json").read_text())
BOARD = {"activity":"Routine activity plan","message":"Generic activity information only"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def scope(record, case):
    require(record["context"] == case["context"] and record["classification"] == "fictional_simulation",
            "wrong context or non-fictional record")


def window(value):
    require(isinstance(value, list) and len(value) == 2 and all(type(v) is int for v in value)
            and 0 <= value[0] < value[1] <= 1440, "invalid fictional time window")
    return tuple(value)


def dates(case):
    initial = case["initial_state"]
    day = date.fromisoformat(initial["exception_day"])
    regular = initial["regular_entry"]
    require(day.strftime("%A") in regular["weekdays"], "exception not on regular day")
    expected_next = day + timedelta(days=1)
    while expected_next.strftime("%A") not in regular["weekdays"]:
        expected_next += timedelta(days=1)
    require(expected_next.isoformat() == initial["next_regular_day"], "not next regular attendance day")
    return day.isoformat(), expected_next.isoformat()


def approval_matches(case, request, approval):
    scope(request, case)
    scope(approval, case)
    day, _ = dates(case)
    regular = case["initial_state"]["regular_entry"]
    require(request["request_id"] == "request-a" and approval["approval_id"] == "review-a"
            and request["subject_token"] == approval["subject_token"] == regular["subject_token"]
            and request["requester_token"] == "fictional-family-a"
            and request["activity"] == approval["activity"] == case["activity"], "wrong scoped request or subject")
    require(request["day"] == request["end_date"] == approval["day"] == approval["end_date"] == day
            and approval["attendance_ref"] == "attendance-a-"+day, "not one-day attendance scope")
    require(window(request["window"]) == window(approval["window"]), "review window differs from request")
    require(request["confirmation"] == "fictional_requester_confirmation"
            and approval["reviewer"] == "centre-lead"
            and approval["confirmation"] == "fictional_scoped_review"
            and approval["status"] == "fixture_accepted", "no scoped fictional confirmation")
    require(approval["revision"] == request["revision"] and approval["request_digest"] == digest(request),
            "review not linked to exact current request")


def recover(case):
    initial = case["initial_state"]
    require(initial["completed"] == [], "initial state is not empty")
    day, nextday = dates(case)
    regular, independent = initial["regular_entry"], initial["independent_entry"]
    for entry in (regular, independent):
        scope(entry, case)
    require(regular["kind"] == independent["kind"] == "regular"
            and regular["revision"] == independent["revision"] == 1
            and regular["entry_id"] == "standing-a" and independent["entry_id"] == "standing-b"
            and regular["subject_token"] != independent["subject_token"], "incorrect independent routine")
    window(regular["window"]);window(independent["window"])
    oldreq, newreq, old, current = [case[k] for k in
                                    ("request_before","request_after","approval_before","approval_after")]
    approval_matches(case, oldreq, old)
    approval_matches(case, newreq, current)
    require(oldreq["revision"] == old["revision"] == 1 and newreq["revision"] == current["revision"] == 2,
            "stale or skipped replacement revision")
    lo, hi = window(oldreq["window"]); newlo, newhi = window(newreq["window"])
    require(lo <= newlo < newhi <= hi and newhi-newlo < hi-lo, "replacement does not narrow window")
    proof = case["recovery"];scope(proof, case)
    for key, record in [("old_request_digest",oldreq),("current_request_digest",newreq),
                        ("old_approval_digest",old),("current_approval_digest",current),
                        ("retained_regular_digest",regular),("retained_independent_digest",independent)]:
        require(proof[key] == digest(record), "recovery revision or retained record mismatch")
    require(proof["superseded_revision"] == 1 and proof["guard_confirmation"] == "fictional_lead_replacement_review"
            and proof["confirmation"] == "fictional_requester_confirmation", "missing fictional replacement review")
    refused = case["refused_candidate"]
    refusal = case["refusal_record"];scope(refusal, case)
    require(refusal["candidate_digest"] == digest(refused) and refusal["decision"] == "fixture_refused"
            and refusal["retained_regular_digest"] == digest(regular), "missing scoped refusal evidence")
    if refused["context"] != case["context"]:
        require(refusal["reason"] == "wrong-context-and-stale" and refused["revision"] < current["revision"],
                "foreign copy must be refused")
    else:
        require(refusal["reason"] == "superseded-revision" and refused == old, "superseded candidate must be refused")
    require(digest(refused) != digest(current), "refused record is current")
    return regular, independent, current


def check_note(case, current):
    note = case["day_note"];scope(note, case)
    day, _ = dates(case)
    require(note["kind"] == "exception" and note["entry_id"] == "note-a"
            and note["revision"] == note["approval_revision"] == current["revision"]
            and note["approval_digest"] == digest(current), "note refers to stale review")
    require(note["day"] == note["end_date"] == day and note["window"] == current["window"]
            and note["subject_token"] == current["subject_token"] and note["activity"] == case["activity"],
            "note scope differs from current review")
    return note


def check_ack(case, current, note):
    ack = case["acknowledgement"];scope(ack, case)
    require(ack["ack_id"] == "shift-ack-a" and ack["day"] == note["day"]
            and ack["note_digest"] == digest(note) and ack["approval_digest"] == digest(current),
            "shift acknowledgement references stale or wrong day/document")
    require(ack["outgoing"] == "early-childhood-educator" and ack["closing"] == "closing-educator"
            and ack["confirmation"] == "fictional_shift_acknowledgement", "missing explicit fictional handoff")
    return ack


def outdated_count(case, preview, current):
    """Count visible exception rows not valid for this displayed day/current review."""
    scope(preview, case)
    require(preview["view"] == "private-staff-preview", "wrong preview compartment")
    displayed = date.fromisoformat(preview["day"])
    count = 0
    for entry in preview["entries"]:
        scope(entry, case)
        require(entry["kind"] in {"regular","exception"}, "unknown record type")
        if entry["kind"] == "exception":
            expired = date.fromisoformat(entry["end_date"]) < displayed
            wrong_day = entry["day"] != preview["day"]
            superseded = entry["approval_digest"] != digest(current) or entry["approval_revision"] != current["revision"]
            count += bool(expired or wrong_day or superseded)
    return count


def check_previews(case, regular, independent, current, note, ack):
    day, nextday = dates(case)
    daypreview, candidate, final = [case[k] for k in ("staff_day_preview","next_day_candidate","next_day_preview")]
    for p, when in [(daypreview,day),(candidate,nextday),(final,nextday)]:
        scope(p, case)
        require(p["day"] == when and p["view"] == "private-staff-preview", "wrong displayed day")
        require([e for e in p["entries"] if e["kind"] == "regular"] == [regular,independent],
                "standing or independent entry changed or duplicated")
    require(daypreview["entries"] == [regular,independent,note] and daypreview["effective_entry"] == "note-a"
            and outdated_count(case, daypreview, current) == 0, "day preview is not the current scoped note")
    require(candidate["effective_entry"] == final["effective_entry"] == "standing-a", "routine not restored")
    count = outdated_count(case, candidate, current)
    require(final["entries"] == [regular,independent] and outdated_count(case, final, current) == 0,
            "outdated entry still visible in corrected next-day preview")
    audit = case["audit"];scope(audit, case)
    require(audit["day"] == nextday and audit["confirmation"] == "fictional_next_day_review",
            "missing next-day review confirmation")
    for key, record in [("regular_digest",regular),("independent_digest",independent),
                        ("candidate_preview_digest",candidate),("final_preview_digest",final),("ack_digest",ack)]:
        require(audit[key] == digest(record), "next-day audit not linked to exact evidence")
    return count


def check_board(candidate):
    # Exact authored generic phrases, not generic arbitrary string sanitization.
    require(candidate == BOARD, "private or non-generic board data")
    return copy.deepcopy(candidate)


def fixture_view(case, context, viewer, target=None):
    """Test explicit fictional projections, not authentication or real permission."""
    require(context == case["context"], "cross-context view denied")
    if viewer == "shared-activity-board" and target is None:
        return check_board(BOARD)
    if viewer == "family-requester" and target == "fictional-family-a":
        req = case["request_after"]
        scope(req,case)
        return {"day":req["day"],"window":copy.deepcopy(req["window"]),"revision":req["revision"]}
    if viewer == "closing-educator" and target == "fictional-record-a":
        _,_,ap = recover(case)
        note = check_note(case,ap)
        return {"day":note["day"],"end_date":note["end_date"],"window":copy.deepcopy(note["window"]),
                "approval_revision":note["approval_revision"]}
    raise ValueError("view denied")


def training_view(case, scope_key, learner, target):
    """Independent adult training reflection only; not the attendance or review compartment."""
    training=case["training_rehearsal"]
    require(training["classification"]=="fictional_simulation"
            and training["scope"]==case["context"]+"-training"==scope_key, "wrong training scope")
    require(learner==target, "other trainee feedback denied")
    matches=[a for a in training["attempts"] if a["learner"]==learner]
    require(len(matches)==1 and matches[0]["classification"]=="fictional_simulation", "unknown trainee")
    return {"reflection":matches[0]["reflection"],"feedback":matches[0]["feedback"]}


def replay(case):
    regular, independent, current = recover(case)
    note = check_note(case,current)
    ack = check_ack(case,current,note)
    count = check_previews(case,regular,independent,current,note,ack)
    return {"pre_interruption":{"completed":["step-01","step-02"],"available":["step-03"]},
            "before_hold":{"completed":["step-01"],"blocked":["step-02","step-03","step-04","step-05"]},
            "after_recovery":{"completed":["step-01","step-02"],"available":["step-03"],"blocked":["step-04","step-05"]},
            "final":{"completed":["step-01","step-02","step-03","step-04","step-05"],"candidate_outdated_visible":count,
                     "final_outdated_visible":0,"regular_unchanged":True,"independent_unchanged":True},
            "shared_activity_board":check_board(BOARD)}


class RehearsalTests(unittest.TestCase):
    def setUp(self):
        self.cases = copy.deepcopy(FIXTURE["cases"])
        self.original,self.transfer,self.correction=self.cases

    def rejects(self,fn,*args):
        with self.assertRaises(ValueError):
            fn(*args)

    def test_01_source_mapping(self):
        src=SOURCE["decision_mapping"]
        self.assertEqual([m["source_id"] for m in src],["D01","D02","D03","D04","D05"])
        self.assertEqual([m["pattern"] for m in src],["M01","M35","M16","M27","M54"])
        self.assertEqual([m["guard"] for m in src],[False,True,False,True,True])
        roles={r["id"]:r for r in PACK["models"][0]["roles"]}
        self.assertEqual(roles["family-requester"]["workflow_refs"],["workflow:W017","workflow:W002"])
        for case,scenario in zip(self.cases,PACK["models"][0]["scenarios"]):
            self.assertEqual(case["id"],scenario["id"])
            for local,step,m in zip(case["checkpoints"],scenario["steps"],src):
                self.assertEqual(local["local_step"],step["id"])
                self.assertEqual(local["role"],step["role"])
                self.assertEqual(roles[local["role"]]["title"],m["actor"])
                self.assertEqual(local["pattern"],"pattern:"+m["pattern"])
                self.assertEqual(local["needs"],["step-"+x[1:] for x in m["needs"]])
                self.assertEqual(local["needs"],step["needs"])
                self.assertEqual(local["guard"],m["guard"])
                self.assertEqual(local["scope"],step["scope"])
            self.assertEqual(case["interruption"]["before"],scenario["interruption"]["before"])
            self.assertEqual(case["interruption"]["pattern"],"pattern:M43")

    def test_02_source_measure(self):
        self.assertEqual(FIXTURE["source_measure"],"Check how many outdated pickup entries remain visible on the next regular attendance day.")

    def test_03_all_cases_expected(self):
        for case in self.cases:
            with self.subTest(case=case["id"]):
                self.assertEqual(replay(case),case["expected"])

    def test_04_original_friday_to_monday(self):
        a,b=dates(self.original)
        self.assertEqual(date.fromisoformat(a).weekday(),4)
        self.assertEqual(date.fromisoformat(b).weekday(),0)

    def test_05_transfer_wednesday_thursday(self):
        a,b=dates(self.transfer)
        self.assertEqual(date.fromisoformat(a).weekday(),2)
        self.assertEqual(date.fromisoformat(b).weekday(),3)
        self.assertEqual(self.transfer["activity"],"kit-return")

    def test_06_corrected_preview_counts_expired(self):
        f=replay(self.correction)["final"]
        self.assertEqual(f["candidate_outdated_visible"],2)
        self.assertEqual(f["final_outdated_visible"],0)

    def test_07_regular_and_independent_retained(self):
        for case in self.cases:
            a,b,_=recover(case)
            self.assertEqual(digest(a),case["recovery"]["retained_regular_digest"])
            self.assertEqual(digest(b),case["recovery"]["retained_independent_digest"])

    def test_08_window_validity(self):
        self.rejects(window,[50,50])
        self.rejects(window,[60,40])
        self.rejects(window,[0,1441])
        self.rejects(window,[False,30])

    def test_09_wrong_day_scope(self):
        self.original["request_after"]["end_date"]=self.original["initial_state"]["next_regular_day"]
        self.rejects(recover,self.original)

    def test_10_unconfirmed_window(self):
        self.original["request_after"]["confirmation"]=None
        self.rejects(recover,self.original)

    def test_11_request_wrong_context(self):
        self.original["request_after"]["context"]=self.transfer["context"]
        self.rejects(recover,self.original)

    def test_12_approval_wrong_subject(self):
        self.original["approval_after"]["subject_token"]="fictional-record-b"
        self.rejects(recover,self.original)

    def test_13_approval_wrong_attendance_record(self):
        self.original["approval_after"]["attendance_ref"]="wrong-attendance"
        self.rejects(recover,self.original)

    def test_14_approval_wrong_window(self):
        self.original["approval_after"]["window"]=self.original["request_before"]["window"]
        self.rejects(recover,self.original)

    def test_15_approval_wrong_request_digest(self):
        self.original["approval_after"]["request_digest"]=digest(self.original["request_before"])
        self.rejects(recover,self.original)

    def test_16_approval_guard_missing(self):
        self.original["approval_after"]["confirmation"]=None
        self.rejects(recover,self.original)

    def test_17_approval_refused(self):
        self.original["approval_after"]["status"]="fixture_refused"
        self.rejects(recover,self.original)

    def test_18_stale_replacement_revision(self):
        self.original["approval_after"]["revision"]=1
        self.rejects(recover,self.original)

    def test_19_not_narrower_rejected(self):
        c=self.original;r=c["request_after"];a=c["approval_after"]
        r["window"]=c["request_before"]["window"];a["window"]=r["window"];a["request_digest"]=digest(r)
        c["recovery"]["current_request_digest"]=digest(r);c["recovery"]["current_approval_digest"]=digest(a)
        self.rejects(recover,c)

    def test_20_no_lead_replacement_confirmation(self):
        self.original["recovery"]["guard_confirmation"]=None
        self.rejects(recover,self.original)

    def test_21_record_contaminated(self):
        self.original["initial_state"]["regular_entry"]["window"]=[0,1]
        self.rejects(recover,self.original)

    def test_22_independent_record_contaminated(self):
        self.original["initial_state"]["independent_entry"]["window"]=[0,1]
        self.rejects(recover,self.original)

    def test_23_foreign_copy_refused(self):
        self.assertNotEqual(self.correction["refused_candidate"]["context"],self.correction["context"])
        self.assertEqual(self.correction["refusal_record"]["decision"],"fixture_refused")
        recover(self.correction)

    def test_24_missing_refusal_evidence(self):
        self.correction["refusal_record"]["decision"]="fixture_accepted"
        self.rejects(recover,self.correction)

    def test_25_refused_candidate_digest_mismatch(self):
        self.correction["refused_candidate"]["window"]=[1,2]
        self.rejects(recover,self.correction)

    def test_26_stale_note_rejected(self):
        self.original["day_note"]["approval_digest"]=digest(self.original["approval_before"])
        self.rejects(replay,self.original)

    def test_27_note_wrong_end_date(self):
        self.original["day_note"]["end_date"]=self.original["initial_state"]["next_regular_day"]
        self.rejects(replay,self.original)

    def test_28_note_wrong_subject(self):
        self.original["day_note"]["subject_token"]="fictional-record-b"
        self.rejects(replay,self.original)

    def test_29_ack_wrong_revision(self):
        self.original["acknowledgement"]["approval_digest"]=digest(self.original["approval_before"])
        self.rejects(replay,self.original)

    def test_30_ack_wrong_date(self):
        self.original["acknowledgement"]["day"]=self.original["initial_state"]["next_regular_day"]
        self.rejects(replay,self.original)

    def test_31_ack_no_confirmation(self):
        self.original["acknowledgement"]["confirmation"]=None
        self.rejects(replay,self.original)

    def test_32_wrong_closing_role(self):
        self.original["acknowledgement"]["closing"]="family-requester"
        self.rejects(replay,self.original)

    def test_33_wrong_next_regular_day(self):
        self.original["initial_state"]["next_regular_day"]="2030-05-04"
        self.rejects(recover,self.original)

    def test_34_stale_day_preview(self):
        self.original["staff_day_preview"]["entries"][-1]["approval_revision"]=1
        self.rejects(replay,self.original)

    def test_35_day_effective_entry_not_current(self):
        self.original["staff_day_preview"]["effective_entry"]="standing-a"
        self.rejects(replay,self.original)

    def test_36_expired_entry_stays_visible(self):
        self.original["next_day_preview"]["entries"].append(copy.deepcopy(self.original["day_note"]))
        self.rejects(replay,self.original)

    def test_37_monday_regular_mutated(self):
        self.original["next_day_preview"]["entries"][0]["window"]=[0,1]
        self.rejects(replay,self.original)

    def test_38_independent_entry_missing(self):
        self.original["next_day_preview"]["entries"].pop()
        self.rejects(replay,self.original)

    def test_39_next_day_confirmation_missing(self):
        self.original["audit"]["confirmation"]=None
        self.rejects(replay,self.original)

    def test_40_next_day_audit_wrong_ack(self):
        self.original["audit"]["ack_digest"]="0"*64
        self.rejects(replay,self.original)

    def test_41_count_each_obsolete_visible_row_once(self):
        c=self.correction;_,_,ap=recover(c)
        self.assertEqual(outdated_count(c,c["next_day_candidate"],ap),2)

    def test_42_wrong_context_in_preview_rejected(self):
        self.correction["next_day_candidate"]["entries"][-1]["context"]="centre-foreign"
        self.rejects(replay,self.correction)

    def test_43_class_board_only_generic(self):
        view=fixture_view(self.original,self.original["context"],"shared-activity-board")
        self.assertEqual(view,BOARD)
        self.assertEqual(set(view),{"activity","message"})

    def test_44_board_private_field_rejected(self):
        self.rejects(check_board,FIXTURE["board_review"]["rejected_candidate"])

    def test_45_board_contact_in_allowed_field_rejected(self):
        contaminated=copy.deepcopy(BOARD);contaminated["message"]="FICTIONAL CONTACT PLACEHOLDER"
        self.rejects(check_board,contaminated)

    def test_46_closing_view_no_name_contact(self):
        d=fixture_view(self.original,self.original["context"],"closing-educator","fictional-record-a")
        self.assertEqual(set(d),{"day","end_date","window","approval_revision"})
        self.assertEqual(d["approval_revision"],2)

    def test_47_other_record_denied(self):
        self.rejects(fixture_view,self.original,self.original["context"],"closing-educator","fictional-record-b")

    def test_48_family_own_projection(self):
        d=fixture_view(self.original,self.original["context"],"family-requester","fictional-family-a")
        self.assertEqual(set(d),{"day","window","revision"})

    def test_49_cross_scope_denied(self):
        self.rejects(fixture_view,self.original,self.transfer["context"],"closing-educator","fictional-record-a")
        self.rejects(fixture_view,self.original,self.transfer["context"],"shared-activity-board")

    def test_50_board_cannot_view_private_note(self):
        self.rejects(fixture_view,self.original,self.original["context"],"shared-activity-board","fictional-record-a")

    def test_51_board_review_scope(self):
        v=FIXTURE["board_review"];self.assertEqual(check_board(v["clean_candidate"]),v["expected_projection"])
        sc=PACK["models"][1]["scenarios"][0]
        for local,step in zip(v["checkpoints"],sc["steps"]):
            self.assertEqual(local["local_step"],step["id"])
            for k,m in [("pattern","pattern_ref"),("role","role"),("needs","needs"),("scope","scope")]:
                self.assertEqual(local[k],step[m])
        self.assertEqual(v["expected_status"]["before_recovery"]["blocked"],["board-check","board-read"])
        self.assertEqual(v["expected_status"]["after_recovery"]["completed"],[s["id"] for s in sc["steps"]])

    def test_52_design_only_boundary(self):
        self.assertEqual(PACK["status"],"candidate_design_only")
        self.assertEqual(PACK["recipes"][1]["relations"][0]["type"],"references")
        self.assertEqual(PACK["recipes"][1]["worlds"][1]["model"],"activity-board-review")

    def test_53_training_views_are_distinct(self):
        case=self.original
        view=training_view(case,case["context"]+"-training","fictional-adult-trainee-a","fictional-adult-trainee-a")
        self.assertEqual(set(view),{"reflection","feedback"})
        self.rejects(training_view,case,case["context"]+"-training","fictional-adult-trainee-a","fictional-adult-trainee-b")
        self.rejects(training_view,case,case["context"],"fictional-adult-trainee-a","fictional-adult-trainee-a")
        self.rejects(training_view,case,self.transfer["context"]+"-training","fictional-adult-trainee-a","fictional-adult-trainee-a")
        self.rejects(fixture_view,case,case["context"],"fictional-adult-trainee-a","fictional-record-a")


if __name__=="__main__":
    unittest.main(verbosity=2)
