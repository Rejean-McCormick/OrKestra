"""Read-only fictional W078 record/peer-view checks. No real ACL, grade or competency service."""
import copy
from datetime import datetime
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent
STEPS = [f"step-{i:02d}" for i in range(1,7)]
ACTORS = ["trade-apprentice","trade-apprentice","trade-apprentice","training-supervisor","peer-reviewer","trade-apprentice"]
KEYS = ("scope","program_id","learner_id","trial_id","exercise_code")
COMMENT = "Fictional evidence feedback: the complete practice record identifies its trial and scoring sheet version."


def pin(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def time(value):
    return datetime.fromisoformat(value)


def resolve_peer(entry, viewer, scope, now, grant, view, private_entry, selected, allow):
    """Fixed fixture lookup from entry alone. Uniform denial: None, no metadata."""
    try:
        assert set(entry) == {"entry_id","link_ref"}
        assert entry == {k:private_entry[k] for k in entry}
        assert grant["entry_id"] == entry["entry_id"] and grant["link_ref"] == entry["link_ref"] == view["view_ref"]
        assert grant["status"] == "active-fictional" and grant["fictional_approval"] is True
        assert viewer == grant["viewer"] and scope == grant["scope"] == view["scope"] == private_entry["scope"] == selected["scope"]
        assert all(grant[k] == view[k] == private_entry[k] == selected[k] for k in KEYS)
        assert grant["approved_by"] == scope+"-supervisor" and grant["public_release_authorized"] is False and grant["competency_decision"] is None
        assert grant["allowed_actions"] == ["read-selected-trial","comment-selected-trial"]
        assert time(grant["valid_from"]) <= time(now) < time(grant["expires_at"])
        assert grant["view_sha256"] == pin(view) and grant["source_result_sha256"] == view["source_result_sha256"] == private_entry["source_result_sha256"] == pin(selected)
        assert view["visibility"] == "trial-only-peer" and view["fictional"] is True
        assert set(view["payload"]) == set(allow) and view["payload"] == {k:selected[k] for k in allow}
        return copy.deepcopy(view["payload"])
    except (AssertionError,KeyError,ValueError,TypeError):
        return None



def resolve_supervisor(entry_id, viewer, scope, private_entry, index, selected, raw, comments):
    """Fixed private index lookup from entry ID; no authority inferred from a role name."""
    try:
        assert viewer == scope+"-supervisor" and entry_id == private_entry["entry_id"] == index["entry_id"]
        assert all(x["scope"] == scope for x in (private_entry,index,selected,raw,comments))
        assert all(private_entry[k] == index[k] == selected[k] == raw[k] == comments[k] for k in KEYS)
        assert index["source_result_sha256"] == private_entry["source_result_sha256"] == comments["source_result_sha256"] == pin(selected)
        assert index["comment_sha256"] == pin(comments) and index["restricted_export_sha256"] == private_entry["restricted_export_sha256"] == pin(raw)
        assert raw["selected_result"] == selected and index["competency_decision"] is None
        return {"result":copy.deepcopy(selected),"comments":copy.deepcopy(comments)}
    except (AssertionError,KeyError,TypeError,ValueError):
        return None


def replay(f,recover,guards,allow):
    identity = tuple(f[k] for k in KEYS)
    scope = identity[0]
    peer, supervisor = scope+"-peer", scope+"-supervisor"
    def same(obj):
        return tuple(obj.get(k) for k in KEYS) == identity
    def stage(i):
        e=f["evidence"][STEPS[i]]
        assert same(e) and e["actor"] == ACTORS[i] and e["fictional"] is True
        assert e["version"] == "fixture-v1" and e["guard_reviewed"] is guards[STEPS[i]]
        assert same(e["data"])
        return e["data"]
    def check(fn):
        try:
            return bool(fn())
        except (AssertionError,KeyError,ValueError,TypeError,OSError,IndexError):
            return False
    initial=f["initial"]
    selected=initial["selected_result"]
    sheet=initial["current_scoring_sheet"]
    raw=initial["restricted_original"]
    screenshot=initial["screenshot"]
    revised=f["scenario"]=="revision"
    original=initial["historical_results"][0] if revised and initial["historical_results"] else selected

    def intake_ok():
        d=stage(0)
        assert f["classification"]=="fictional_simulation" and initial["native_effect"] is False and initial["competency_decision"] is None
        assert same(screenshot) and screenshot["classification"]=="synthetic_card_not_real_record"
        assert screenshot["trial_number_visible"] is False and screenshot["visible_exercise"]==f["exercise_code"]
        assert screenshot["visible_mark"]==original["practice_mark"] and screenshot["source_result_sha256"]==pin(original)
        candidates=[x for x in initial["practice_log"] if x["scope"]==scope and x["program_id"]==f["program_id"] and x["learner_id"]==f["learner_id"] and x["exercise_code"]==screenshot["visible_exercise"] and x["captured_at"]==screenshot["captured_at"]]
        assert len(candidates)==1 and same(candidates[0]) and d["selected_log_entry"]==candidates[0]
        assert candidates[0]["practice_date"]==time(screenshot["captured_at"]).date().isoformat()
        assert d["screenshot"]==screenshot and d["selected_by"]==ACTORS[0] and time(screenshot["captured_at"])<=time(d["selected_at"])
        full=ROOT/"fixtures"/(f["scenario"]+"-restricted-card.png")
        crop=ROOT/"fixtures"/(f["scenario"]+"-cropped-card.png")
        assert screenshot["source_card_path"]==full.relative_to(ROOT).as_posix() and screenshot["path"]==crop.relative_to(ROOT).as_posix()
        assert hashlib.sha256(full.read_bytes()).hexdigest()==screenshot["source_card_sha256"] and hashlib.sha256(crop.read_bytes()).hexdigest()==screenshot["sha256"]
        with Image.open(full) as a, Image.open(crop) as b:
            assert a.format == b.format == "PNG" and a.size == (740,390)
            assert screenshot["crop_box"] == [0,0,740,190] and b.size == (740,190)
            return ImageChops.difference(a.convert("RGB").crop(screenshot["crop_box"]),b.convert("RGB")).getbbox() is None

    def source_ok():
        d=stage(1)
        assert same(selected) and same(sheet) and selected["fictional"] is True and sheet["fictional"] is True
        assert selected["record_kind"]=="simulated_practice_not_competency" and sheet["kind"]=="simulated_practice_scoring_sheet"
        assert selected["result_ref"]==stage(0)["selected_log_entry"]["result_ref"] and selected["captured_at"]==screenshot["captured_at"]
        assert selected["practice_date"]==stage(0)["selected_log_entry"]["practice_date"]
        assert selected["scoring_sheet_id"]==sheet["scoring_sheet_id"] and selected["scoring_sheet_version"]==sheet["version"]
        assert time(sheet["published_at"])<=time(selected["recorded_at"])<=time(d["checked_at"])
        assert d["original_result"]==selected and d["scoring_sheet"]==sheet and d["checked_by"]==ACTORS[1]
        assert time(stage(0)["selected_at"])<=time(d["checked_at"])
        assert d["source_link"]=={"visibility":"restricted","result_ref":selected["result_ref"],"source_sha256":pin(selected),"scoring_sheet_sha256":pin(sheet)}
        assert same(raw) and raw["visibility"]=="restricted-training-staff" and raw["fictional"] is True
        assert raw["selected_result"]==selected and raw["classmate_display_name"]=="FICTIONAL CLASSMATE ALIAS Z"
        assert all(x["trial_id"]!=f["trial_id"] for x in raw["other_attempts"]) and raw["other_attempts"]
        assert raw["original_card"]=={"path":screenshot["source_card_path"],"sha256":screenshot["source_card_sha256"]}
        assert d["original_export_sha256"]==pin(raw) and time(selected["recorded_at"])<=time(raw["exported_at"])<=time(d["checked_at"])
        if revised:
            assert len(initial["historic_scoring_sheets"])==len(initial["historical_results"])==1
            old_sheet=initial["historic_scoring_sheets"][0]
            assert old_sheet==initial["original_scoring_sheet"] and same(old_sheet) and same(original)
            assert selected["result_version"]==original["result_version"]+1 and sheet["version"]==old_sheet["version"]+1
            assert original["scoring_sheet_version"]==old_sheet["version"] and original["record_kind"]=="simulated_practice_not_competency"
            assert selected["supersedes_sha256"]==pin(original) and sheet["supersedes_sha256"]==pin(old_sheet)
            assert selected["practice_status"]=="review-required-in-practice" and bool(selected["revision_reason"])
            assert d["historical_result_sha256"]==[pin(original)] and time(original["recorded_at"])<time(sheet["published_at"])<=time(selected["recorded_at"])
        else:
            assert initial["historic_scoring_sheets"]==initial["historical_results"]==[] and d["historical_result_sha256"]==[]
            assert selected["result_version"]==1 and initial["original_scoring_sheet"]==sheet
        return True

    def entry_ok():
        d=stage(2)
        assert d["visibility"]=="private-pending-peer-review" and d["classification"]=="practice_record_not_reviewed_submission"
        assert d["competency_decision"] is None and d["attached_by"]==ACTORS[2] and bool(d["entry_id"]) and bool(d["link_ref"])
        assert d["source_result_sha256"]==pin(selected) and d["scoring_sheet_sha256"]==pin(sheet)
        assert d["restricted_export_sha256"]==pin(raw) and d["screenshot_sha256"]==screenshot["sha256"]
        assert d["omitted_detail"]=="trial number and scoring sheet version" and d["screenshot_historical"] is revised
        return time(stage(1)["checked_at"])<=time(d["attached_at"])

    done=[]
    for i,fn in enumerate((intake_ok,source_ok,entry_ok)):
        if len(done)==i and check(fn):done.append(STEPS[i])
        else:break
    status="evidence_held";peer_entry=payload=None;minutes=None;verified=False
    if STEPS[2] in done:
        status="grant_blocked"
        entry=stage(2)
        intr=f["interruption"]
        rc=intr["recovery_evidence"]
        # Before approval, the same lookup returns only denial, never an export.
        descriptor={"entry_id":entry["entry_id"],"link_ref":entry["link_ref"]}
        assert resolve_peer(descriptor,peer,scope,entry["attached_at"],None,{},entry,selected,allow) is None

        def grant_ok():
            d=stage(3)
            assert intr["before"]==STEPS[3] and intr["owner"]==ACTORS[3] and intr["fictional"] is True
            assert intr["unsafe_export"]==raw and same(rc) and rc["supervisor"]==supervisor
            assert rc["restricted_original"]==raw and rc["restricted_original_sha256"]==pin(raw) and rc["raw_export_share_denied"] is True
            view, grant = rc["safe_view"],d["grant"]
            assert same(view) and same(grant) and view["created_by"]==supervisor and view["source_result_sha256"]==pin(selected)
            assert view["restricted_export_sha256"]==pin(raw) and view["scoring_sheet_sha256"]==pin(sheet)
            assert set(view["payload"])==set(allow) and view["payload"]=={k:selected[k] for k in allow}
            assert time(entry["attached_at"])<=time(view["created_at"])<=time(rc["completed_at"])<=time(grant["valid_from"])<time(grant["expires_at"])
            assert d["reviewed_by"]==supervisor and d["peer_entry"]==descriptor and grant["viewer"]==peer
            if revised:
                assert len(rc["stale_view_history"])==len(rc["withdrawn_grant_history"])==len(rc["preserved_result_history"])==1
                old_view,old_grant=rc["stale_view_history"][0],rc["withdrawn_grant_history"][0]
                assert rc["preserved_result_history"]==[original] and old_view["status"]=="withdrawn-before-peer-access"
                assert same(old_view) and old_view["source_result_sha256"]==pin(original)
                assert old_view["payload"]=={k:original[k] for k in allow}
                assert same(old_grant) and old_grant["status"]=="withdrawn" and old_grant["version"]==1 and old_grant["viewer"]==peer
                assert old_grant["view_sha256"]==pin(old_view) and grant["grant_id"]==old_grant["grant_id"] and grant["version"]==2
                assert grant["supersedes_sha256"]==pin(old_grant)
                assert resolve_peer(descriptor,peer,scope,grant["valid_from"],old_grant,old_view,entry,selected,allow) is None
            else:
                assert rc["stale_view_history"]==rc["withdrawn_grant_history"]==rc["preserved_result_history"]==[]
                assert grant["version"]==1 and grant["supersedes_sha256"] is None
            preview=d["preview"]
            assert preview["viewer"]==peer and preview["entry"]==descriptor and preview["fictional"] is True
            assert preview["other_attempts_hidden"] is True and preview["raw_export_hidden"] is True
            visible=resolve_peer(descriptor,peer,scope,preview["opened_at"],grant,view,entry,selected,allow)
            assert visible is not None and pin(visible)==preview["expected_payload_sha256"]
            # Explicit no-metadata negative retrievals, even for a guessed raw or other-trial link.
            for desc,who,where,when in [
                ({"entry_id":descriptor["entry_id"],"link_ref":raw["export_id"]},peer,scope,preview["opened_at"]),
                ({"entry_id":descriptor["entry_id"],"link_ref":raw["other_attempts"][0]["result_ref"]},peer,scope,preview["opened_at"]),
                (descriptor,"other-peer",scope,preview["opened_at"]),
                (descriptor,peer,"fiction-z",preview["opened_at"]),
                (descriptor,peer,scope,grant["expires_at"]),
                (descriptor,peer,scope,entry["attached_at"])]:
                assert resolve_peer(desc,who,where,when,grant,view,entry,selected,allow) is None
            return True

        if recover and check(grant_ok):
            done.append(STEPS[3])
            d=stage(3)
            peer_entry=d["peer_entry"]
            payload=resolve_peer(peer_entry,peer,scope,d["preview"]["opened_at"],d["grant"],rc["safe_view"],entry,selected,allow)
            status="trial_view_approved_fixture"

        def comments_ok():
            d, access=stage(4),stage(3)
            receipt, comments=d["source_receipt"],d["comments"]
            assert same(receipt) and same(comments) and receipt["fictional"] is True and comments["fictional"] is True
            assert receipt["viewer"]==peer and receipt["entry_only"]==peer_entry and receipt["resolved_view_ref"]==entry["link_ref"]
            elapsed=(time(receipt["found_at"])-time(receipt["started_at"])).total_seconds()/60
            assert elapsed>=0 and time(access["preview"]["opened_at"])<=time(receipt["started_at"])
            visible=resolve_peer(receipt["entry_only"],peer,scope,receipt["found_at"],access["grant"],rc["safe_view"],entry,selected,allow)
            assert visible==payload and visible is not None
            assert receipt["payload_sha256"]==pin(visible) and receipt["view_sha256"]==pin(rc["safe_view"]) and receipt["source_result_sha256"]==pin(selected)
            assert comments["reviewer"]==peer and bool(comments["comment_id"]) and comments["source_result_sha256"]==pin(selected)
            assert comments["view_sha256"]==pin(rc["safe_view"]) and comments["source_receipt_sha256"]==pin(receipt)
            assert comments["text"]==COMMENT and comments["comment_kind"]=="evidence-reference-feedback" and comments["competency_decision"] is None
            assert time(receipt["found_at"])<=time(comments["commented_at"])<time(access["grant"]["expires_at"])
            return True
        if STEPS[3] in done and check(comments_ok):
            done.append(STEPS[4])
            receipt=stage(4)["source_receipt"]
            minutes=(time(receipt["found_at"])-time(receipt["started_at"])).total_seconds()/60
            status="peer_comments_verified"

        def supervisor_ok():
            d=stage(5)
            idx, retrieval=d["index"],d["supervisor_retrieval"]
            comments=stage(4)["comments"]
            assert same(idx) and idx["entry_id"]==entry["entry_id"] and idx["indexed_by"]==ACTORS[5]
            assert idx["source_result_sha256"]==pin(selected) and idx["restricted_export_sha256"]==pin(raw)
            assert idx["comment_sha256"]==pin(comments) and idx["scoring_sheet_sha256"]==pin(sheet) and idx["competency_decision"] is None
            assert retrieval["supervisor"]==supervisor and retrieval["entry_id"]==entry["entry_id"] and retrieval["fictional"] is True and retrieval["competency_decision"] is None
            assert retrieval["index_sha256"]==pin(idx)
            found=resolve_supervisor(retrieval["entry_id"],retrieval["supervisor"],scope,entry,idx,selected,raw,comments)
            assert found is not None and retrieval["retrieved_result_sha256"]==pin(found["result"]) and retrieval["retrieved_comment_sha256"]==pin(found["comments"])
            assert resolve_supervisor(entry["entry_id"],peer,scope,entry,idx,selected,raw,comments) is None
            assert resolve_supervisor(entry["entry_id"],supervisor,"fiction-z",entry,idx,selected,raw,comments) is None
            return time(comments["commented_at"])<=time(idx["indexed_at"])<=time(retrieval["retrieved_at"])
        if STEPS[4] in done and check(supervisor_ok):
            done.append(STEPS[5]);status="supervisor_retrieval_verified";verified=True

    return {("completed" if STEPS[5] in done else "retained"):done,"blocked":[s for s in STEPS if s not in done],
            "status":status,"peer_entry":peer_entry,"peer_payload":payload,"minutes_to_find_trial":minutes,
            "supervisor_retrieval_verified":verified,"competency_decision":None}


def main():
    r=json.loads((ROOT/"replay.json").read_text())
    pack=json.loads((ROOT/"pack.json").read_text())
    guards={x["local_step"]:x["source_guard"] for x in r["decision_mapping"]}
    allow=r["projection"]["allowlist"]
    assert r["initial"]["native_effect"] is False and r["initial"]["competency_decision"] is None
    assert r["projection"]["public_release_authorized"] is False
    scenarios={x["id"]:x for x in pack["models"][0]["scenarios"]}
    assert set(scenarios)=={x["scenario"] for x in r["scenarios"]}
    results,negatives=[],[]
    for f in r["scenarios"]:
        for a,b in zip(scenarios[f["scenario"]]["steps"],r["decision_mapping"]):
            assert a["id"]==b["local_step"] and a["needs"]==b["needs"] and a["pattern_ref"]=="pattern:"+b["pattern"]
        preserved=copy.deepcopy(f)
        before,after=replay(f,False,guards,allow),replay(f,True,guards,allow)
        assert before==f["expected_before_recovery"],(f["scenario"],before)
        assert after==f["expected_after_recovery"],(f["scenario"],after)
        assert f==preserved
        assert not set(r["projection"]["private_fields"]) & set(after["peer_payload"])
        assert set(after["peer_entry"])==set(r["projection"]["entry_allowlist"])
        results.append({"scenario":f["scenario"],"before":before,"after":after,"independent_records_unchanged":f["initial"]["independent_records"],"restricted_original_preserved":True})
    original,community,revision=r["scenarios"]

    def d(f,i):return f["evidence"][STEPS[i-1]]["data"]
    def rc(f):return f["interruption"]["recovery_evidence"]
    def grant(f):return d(f,4)["grant"]
    def negative(name,f,mutate,retained):
        bad=copy.deepcopy(f);mutate(bad)
        x=replay(bad,True,guards,allow)
        assert x["retained"]==retained and STEPS[5] in x["blocked"] and not x["supervisor_retrieval_verified"],(name,x)
        if STEPS[3] not in retained:
            assert x["peer_payload"] is None and x["peer_entry"] is None
        if STEPS[4] not in retained:assert x["minutes_to_find_trial"] is None
        negatives.append({"test":name,"result":x})
    negative("cropped image hash changed",original,lambda f:f["initial"]["screenshot"].update(sha256="0"*64),[])
    negative("ambiguous same-time log",original,lambda f:f["initial"]["practice_log"].append(copy.deepcopy(f["initial"]["practice_log"][0])),[])
    negative("wrong screenshot exercise",original,lambda f:f["initial"]["screenshot"].update(visible_exercise="wrong"),[])
    negative("wrong trial in source",original,lambda f:d(f,2)["original_result"].update(trial_id="04"),STEPS[:1])
    negative("scoring sheet revision mismatch",original,lambda f:d(f,2)["scoring_sheet"].update(version=99),STEPS[:1])
    negative("source digest drift",original,lambda f:d(f,2)["source_link"].update(source_sha256="0"*64),STEPS[:1])
    negative("missing source guard review",original,lambda f:f["evidence"]["step-02"].update(guard_reviewed=False),STEPS[:1])
    negative("stale prior result promoted",revision,lambda f:d(f,2).update(original_result=f["initial"]["historical_results"][0]),STEPS[:1])
    negative("portfolio grants competency",original,lambda f:d(f,3).update(competency_decision="recognized"),STEPS[:2])
    negative("portfolio source mismatch",original,lambda f:d(f,3).update(source_result_sha256="0"*64),STEPS[:2])
    negative("discarded restricted original",original,lambda f:rc(f).update(restricted_original={}),STEPS[:3])
    negative("raw export allowed",original,lambda f:rc(f).update(raw_export_share_denied=False),STEPS[:3])
    negative("classmate leaked in peer payload",original,lambda f:rc(f)["safe_view"]["payload"].update(classmate_display_name="FICTIONAL CLASSMATE ALIAS Z"),STEPS[:3])
    negative("other attempts leaked",original,lambda f:rc(f)["safe_view"]["payload"].update(other_attempts=f["initial"]["restricted_original"]["other_attempts"]),STEPS[:3])
    negative("wrong trial in view",original,lambda f:rc(f)["safe_view"]["payload"].update(trial_id="04"),STEPS[:3])
    negative("foreign scope same local identifiers",community,lambda f:rc(f)["safe_view"].update(scope="fiction-z"),STEPS[:3])
    negative("wrong recipient",original,lambda f:grant(f).update(viewer="unknown-peer"),STEPS[:3])
    negative("unapproved peer grant",original,lambda f:grant(f).update(fictional_approval=False),STEPS[:3])
    negative("expired grant",original,lambda f:grant(f).update(expires_at="2030-08-12T09:29:00"),STEPS[:3])
    negative("grant permits more actions",original,lambda f:grant(f)["allowed_actions"].append("read-all-attempts"),STEPS[:3])
    negative("grant to raw export",original,lambda f:grant(f).update(link_ref=f["initial"]["restricted_original"]["export_id"]),STEPS[:3])
    negative("withdrawn grant reused",revision,lambda f:d(f,4).update(grant=rc(f)["withdrawn_grant_history"][0]),STEPS[:3])
    negative("withdrawn grant history lost",revision,lambda f:rc(f)["withdrawn_grant_history"].clear(),STEPS[:3])
    negative("stale view version reused",revision,lambda f:rc(f).update(safe_view=rc(f)["stale_view_history"][0]),STEPS[:3])
    negative("wrong supersession hash",revision,lambda f:grant(f).update(supersedes_sha256="0"*64),STEPS[:3])
    negative("peer entry exposes source path",original,lambda f:d(f,4)["peer_entry"].update(source_path="restricted-original"),STEPS[:3])
    negative("peer accessed after expiry",original,lambda f:d(f,5)["source_receipt"].update(found_at="2030-08-12T11:00:00"),STEPS[:4])
    negative("lookup not entry alone",original,lambda f:d(f,5)["source_receipt"]["entry_only"].update(trial_id="03"),STEPS[:4])
    negative("wrong peer comment source",original,lambda f:d(f,5)["comments"].update(source_result_sha256="0"*64),STEPS[:4])
    negative("peer implies competency",original,lambda f:d(f,5)["comments"].update(competency_decision="recognized"),STEPS[:4])
    negative("supervisor index mismatched comments",original,lambda f:d(f,6)["index"].update(comment_sha256="0"*64),STEPS[:5])
    negative("unexpected supervisor retrieval actor",original,lambda f:d(f,6)["supervisor_retrieval"].update(supervisor="other-supervisor"),STEPS[:5])
    negative("supervisor fictional competency award out of scope",original,lambda f:d(f,6)["supervisor_retrieval"].update(competency_decision="recognized"),STEPS[:5])
    # Directly probe denial with an otherwise valid exact grant and mutations, independent of replay.
    entry=d(original,3);g=grant(original);view=rc(original)["safe_view"];descriptor=d(original,4)["peer_entry"]
    for name,desc,who,where,when,g_override in [
        ("guess raw export",{"entry_id":descriptor["entry_id"],"link_ref":original["initial"]["restricted_original"]["export_id"]},g["viewer"],g["scope"],g["valid_from"],g),
        ("guess other trial",{"entry_id":descriptor["entry_id"],"link_ref":original["initial"]["restricted_original"]["other_attempts"][0]["result_ref"]},g["viewer"],g["scope"],g["valid_from"],g),
        ("foreign recipient",descriptor,"other-peer",g["scope"],g["valid_from"],g),
        ("foreign scope",descriptor,g["viewer"],"fiction-z",g["valid_from"],g),
        ("expired",descriptor,g["viewer"],g["scope"],g["expires_at"],g),
        ("revoked",descriptor,g["viewer"],g["scope"],g["valid_from"],{**g,"status":"withdrawn"}),
        ("ungranted",descriptor,g["viewer"],g["scope"],g["valid_from"],None)]:
        assert resolve_peer(desc,who,where,when,g_override,view,entry,original["initial"]["selected_result"],allow) is None
        negatives.append({"test":"direct lookup: "+name,"result":None,"denied_without_metadata":True})
    for name,eid,who,where in [
        ("peer tries private index",entry["entry_id"],g["viewer"],g["scope"]),
        ("another organization",entry["entry_id"],g["approved_by"],"fiction-z"),
        ("unknown index entry","other-entry",g["approved_by"],g["scope"])]:
        assert resolve_supervisor(eid,who,where,entry,d(original,6)["index"],original["initial"]["selected_result"],original["initial"]["restricted_original"],d(original,5)["comments"]) is None
        negatives.append({"test":"private lookup: "+name,"result":None,"denied_without_metadata":True})
    print(json.dumps({"assignment":"R078","classification":"fictional_simulation","scenario_results":results,
                      "negative_tests":negatives,"native_effect":False,"competency_decision":None,"public_release_authorized":False,
                      "timing_basis":"explicit synthetic event timestamps, not measured live human retrieval speed"},indent=2))


if __name__=="__main__":
    main()
