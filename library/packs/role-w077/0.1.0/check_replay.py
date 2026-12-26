"""Fixed fictional W077 record-review tests; no diagnosis, repair, purchase or message send."""
import copy
from collections import Counter
from datetime import datetime, timedelta
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STEPS = [f"step-{i:02d}" for i in range(1,7)]
ACTORS = ["automotive-mechanic","automotive-mechanic","service-adviser","automotive-mechanic","review-mechanic","automotive-mechanic"]
REPLY = ("Today’s acknowledgement matches the current visit. The cause remains unknown and the requested "
         "appendix is unavailable. A documentation update is proposed at noon. No repair or purchase is authorized.")


def pin(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",",":")).encode()).hexdigest()


def time(value):
    return datetime.fromisoformat(value)


def replay(f, recover, guards, allowlist):
    identity = tuple(f[k] for k in ("scope","vehicle_file","model"))

    def same(obj):
        return tuple(obj.get(k) for k in ("scope","vehicle_file","model")) == identity

    def visit_match(obj, visit):
        return same(obj) and same(visit) and all(obj[k] == visit[k] and bool(obj[k]) for k in ("session_id","visit_id","request_id"))

    def no_authority(obj):
        return obj.get("repair_authorized") is False and obj.get("purchase_authorized") is False

    def stage(i):
        e = f["evidence"][STEPS[i]]
        assert same(e) and e["actor"] == ACTORS[i] and e["fictional"] is True
        assert e["version"] == "fixture-v1" and e["guard_reviewed"] is guards[STEPS[i]]
        assert same(e["data"])
        return e["data"]

    def check(fn):
        try:
            return bool(fn())
        except (AssertionError, KeyError, TypeError, ValueError, IndexError):
            return False

    initial = f["initial"]
    current, history, alternate = [initial[k] for k in ("current_request","historical_visit","same_date_other_visit")]
    obs = {x["observation_id"]:x for x in initial["original_observations"]}
    o1,o2,o3,o4 = [obs[k] for k in ("O1","O2","O3","O4")]

    def intake_ok():
        d = stage(0)
        assert f["classification"] == "fictional_simulation" and initial["native_effect"] is False and no_authority(initial)
        assert len(initial["original_observations"]) == 4 and set(obs) == {"O1","O2","O3","O4"}
        assert d["request"] == current and d["observation"] == o1 and visit_match(o1,current)
        assert o1["record_type"] == "report_received" and o1["recorded_at"] == current["report_time"]
        return d["linked_by"] == ACTORS[0] and time(o1["recorded_at"]) <= time(d["linked_at"]) and time(current["report_time"]).date().isoformat() == current["date"]

    def historical_ok():
        d = stage(1)
        assert d["observation"] == o2 and d["history_visit"] == history and visit_match(o2,history)
        assert all(history[k] != current[k] for k in ("session_id","visit_id","request_id"))
        assert o2["record_type"] == "request_acknowledgement" and d["classification"] == "history_only"
        assert d["current_citation_allowed"] is False and d["checked_by"] == ACTORS[1]
        assert time(history["report_time"]).date().isoformat() == history["date"]
        assert time(o2["recorded_at"]).date() == time(current["report_time"]).date()-timedelta(days=1)
        return time(history["report_time"]) <= time(o2["recorded_at"]) < time(current["report_time"]) <= time(d["checked_at"])

    def packet_ok():
        d = stage(2)
        assert d["recorded_by"] == ACTORS[2] and bool(d["packet_id"])
        assert d["current_candidate_visit"] == current and d["other_same_date_visit"] == alternate
        assert visit_match(o4,alternate) and same(o3) and o3["session_id"] is None and o3["visit_id"] is None
        assert o3["request_id"] == current["request_id"] and o3["record_type"] == o4["record_type"] == "request_acknowledgement"
        assert all(alternate[k] != current[k] for k in ("session_id","visit_id","request_id"))
        assert alternate["date"] == current["date"] and time(alternate["report_time"]).date().isoformat() == current["date"]
        assert d["original_records"] == [o1,o3,o4] and all(same(x) for x in d["original_records"])
        assert d["unassigned_observation_ids"] == ["O3"] and d["historical_observation_ids"] == ["O2"]
        assert all(time(x["recorded_at"]).date().isoformat() == current["date"] for x in d["original_records"])
        return time(alternate["report_time"]) <= time(o4["recorded_at"]) and time(current["report_time"]) <= time(o3["recorded_at"]) and max(time(x["recorded_at"]) for x in d["original_records"]) <= time(d["collected_at"])

    done = []
    if check(intake_ok):
        done.append(STEPS[0])
        if check(historical_ok):
            done.append(STEPS[1])
        if check(packet_ok):
            done.append(STEPS[2])
    foreign_draft = draft_count = None
    current_ids = []
    foreign_count = None
    unassigned = ["O3"]
    status = "evidence_held"
    projection = None
    if set(STEPS[:3]) <= set(done):
        status = "unassigned_receipt_required"
        intr = f["interruption"]
        draft = intr["candidate_draft"]
        def draft_ok():
            ids = draft["current_observation_ids"]
            return (intr["before"] == STEPS[3] and intr["owner"] == ACTORS[0] and intr["fictional"] is True
                    and draft["status"] == "rejected_unreviewed_candidate" and draft["fictional"] is True
                    and len(ids) == len(set(ids)) and set(ids) <= set(obs) and "O3" in ids)
        if check(draft_ok):
            foreign_draft = sorted(x for x in draft["current_observation_ids"] if obs[x]["session_id"] is not None and obs[x]["session_id"] != current["session_id"])
            draft_count = len(foreign_draft)

            def recovered_review_ok():
                rc = intr["recovery_evidence"]
                receipt = rc["source_receipt"]
                assert same(rc) and visit_match(receipt,current)
                assert rc["requested_by"] == ACTORS[0] and rc["requested_from"] == ACTORS[2]
                assert rc["held_observation_ids"] == ["O3"] and rc["preserved_original_observation"] == o3
                assert rc["original_observation_sha256"] == pin(o3)
                assert receipt["observation_id"] == "O3" and receipt["observation_sha256"] == pin(o3)
                assert receipt["original_request_sha256"] == pin(current) and receipt["status"] == "confirmed_source_receipt"
                assert receipt["issued_by"] == ACTORS[2] and receipt["fictional_signature"] is True and bool(receipt["receipt_id"])
                assert rc["accepted_by"] == ACTORS[0] and time(stage(2)["collected_at"]) <= time(rc["requested_at"]) <= time(receipt["issued_at"]) <= time(rc["accepted_at"])
                previous = rc["prior_receipt_history"]
                if f["scenario"] == "correction":
                    assert len(previous) == 1
                    old = previous[0]
                    assert same(old) and visit_match(old,alternate) and not visit_match(old,current)
                    assert old["status"] == "withdrawn_wrong_visit" and old["revision"] == 1 and receipt["revision"] == 2
                    assert old["receipt_id"] == receipt["receipt_id"] and old["observation_id"] == "O3"
                    assert old["original_request_sha256"] == pin(alternate) and old["observation_sha256"] == pin(o3)
                    assert old["issued_by"] == ACTORS[2] and old["fictional_signature"] is True
                    assert time(rc["requested_at"]) <= time(old["issued_at"]) < time(receipt["issued_at"])
                    assert receipt["supersedes_sha256"] == pin(old) and bool(receipt["correction_reason"])
                else:
                    assert previous == [] and receipt["revision"] == 1 and receipt["supersedes_sha256"] is None and receipt["correction_reason"] is None
                review = stage(3)
                assert visit_match(review,current) and bool(review["review_id"])
                assert review["compiled_by"] == ACTORS[3] and no_authority(review)
                assert review["cause_status"] == "unknown" and review["appendix_status"] == "unavailable"
                assert review["history_sha256"] == pin(stage(1)) and review["packet_sha256"] == pin(stage(2))
                assert review["source_receipt_sha256"] == pin(receipt)
                citations = review["current_citations"]
                assert Counter(x["observation_id"] for x in citations) == Counter(["O1","O3"])
                for c in citations:
                    assert all(c[k] == current[k] for k in ("session_id","visit_id","request_id"))
                    assert c["source_sha256"] == pin(obs[c["observation_id"]])
                    if c["observation_id"] == "O3":
                        assert c["source_receipt_sha256"] == pin(receipt)
                assert review["historical_citations"] == [{"observation_id":"O2","source_sha256":pin(o2),
                    "session_id":history["session_id"],"visit_id":history["visit_id"],"request_id":history["request_id"]}]
                assert review["other_visit_records"] == ["O4"] and review["unassigned_observation_ids"] == []
                return time(rc["accepted_at"]) <= time(review["compiled_at"])
            if recover and check(recovered_review_ok):
                done.append(STEPS[3])
                current_ids = [x["observation_id"] for x in stage(3)["current_citations"]]
                # Resolve actual origins; O3's immutable raw source has no assigned session,
                # so only the separately verified receipt supplies the current origin.
                actual = {"O1": o1["session_id"], "O3": intr["recovery_evidence"]["source_receipt"]["session_id"],
                          "O2": o2["session_id"], "O4": o4["session_id"]}
                foreign_count = sum(actual[x] != current["session_id"] for x in current_ids)
                unassigned = []
                status = "review_ready"
    if STEPS[3] in done:
        def second_ok():
            d, review = stage(4), stage(3)
            assert d["review_id"] == review["review_id"] and d["review_sha256"] == pin(review)
            assert d["reviewed_by"] == ACTORS[4] and d["reviewed_by"] != review["compiled_by"]
            assert d["reviewer_distinct_from_compiler"] is True and d["fictional_signoff"] is True
            assert d["result"] == "session_match_confirmed" and d["appendix_id"] == identity[1]+"-appendix"
            assert d["appendix_status"] == "unavailable" and d["cause_status"] == "unknown"
            return time(review["compiled_at"]) <= time(d["reviewed_at"])
        if check(second_ok):
            done.append(STEPS[4])
            status = "second_review_confirmed"

    if STEPS[4] in done:
        def reply_ok():
            d, review, second = stage(5), stage(3), stage(4)
            reply = d["reply"]
            assert visit_match(reply,current) and reply["recipient"] == identity[0]+"-case-recipient"
            assert reply["review_sha256"] == pin(review) and reply["second_review_sha256"] == pin(second)
            assert reply["applicable_observation_id"] == "O3" and reply["current_acknowledgement_confirmed"] is True
            assert reply["cause_status"] == "unknown" and reply["appendix_id"] == second["appendix_id"] and reply["appendix_status"] == "unavailable"
            assert reply["status"] == "saved_fictional_reply" and reply["message_sent"] is False and no_authority(reply)
            assert reply["saved_by"] == ACTORS[5] and bool(reply["reply_id"]) and reply["reply_text"] == REPLY
            callback = time(reply["callback_at"])
            return time(second["reviewed_at"]) <= time(reply["saved_at"]) < callback and callback.date().isoformat() == current["date"] and callback.hour == 12 and callback.minute == callback.second == 0
        if check(reply_ok):
            done.append(STEPS[5])
            status = "saved_fictional_reply"
            d, reply = stage(5), stage(5)["reply"]
            def projection_ok():
                rv = d["projection_review"]
                return (same(rv) and rv["recipient"] == reply["recipient"] and rv["audience"] == "case-recipient"
                        and rv["approved"] is True and rv["fictional"] is True and rv["approved_by"] == ACTORS[4]
                        and rv["reply_sha256"] == pin(reply) and rv["second_review_sha256"] == pin(stage(4))
                        and rv["review_sha256"] == pin(stage(3)))
            if check(projection_ok):
                summary = {"case_reference":identity[0]+"-case","review_status":stage(4)["result"],
                           "current_acknowledgement_confirmed":True,"cause_status":reply["cause_status"],
                           "appendix_status":reply["appendix_status"],"callback_at":reply["callback_at"]}
                if set(summary) == set(allowlist):
                    projection = summary
    return {("completed" if STEPS[5] in done else "retained"):done,"blocked":[s for s in STEPS if s not in done],
            "status":status,"rejected_draft_foreign_session_citations":foreign_draft,
            "rejected_draft_foreign_session_count":draft_count,"unassigned_observation_ids":unassigned,
            "accepted_current_citations":current_ids,"accepted_foreign_session_count":foreign_count,
            "summary_projection":projection}


def main():
    r = json.loads((ROOT/"replay.json").read_text())
    pack = json.loads((ROOT/"pack.json").read_text())
    guards = {x["local_step"]:x["source_guard"] for x in r["decision_mapping"]}
    allow = r["projection"]["allowlist"]
    assert r["initial"]["native_effect"] is False and r["initial"]["repair_authorized"] is False and r["initial"]["purchase_authorized"] is False
    assert r["projection"]["public_release_authorized"] is False
    scenarios = {x["id"]:x for x in pack["models"][0]["scenarios"]}
    assert set(scenarios) == {x["scenario"] for x in r["scenarios"]}
    results, negatives = [], []
    for f in r["scenarios"]:
        s = scenarios[f["scenario"]]
        for a,b in zip(s["steps"],r["decision_mapping"]):
            assert a["id"] == b["local_step"] and a["needs"] == b["needs"] and a["pattern_ref"] == "pattern:"+b["pattern"]
        before_snapshot = copy.deepcopy(f)
        pre, post = replay(f,False,guards,allow), replay(f,True,guards,allow)
        assert pre == f["expected_before_recovery"],(f["scenario"],pre)
        assert post == f["expected_after_recovery"],(f["scenario"],post)
        assert f == before_snapshot and not set(r["projection"]["private_fields"]) & set(post["summary_projection"])
        results.append({"scenario":f["scenario"],"before":pre,"after":post,"independent_records_unchanged":f["initial"]["independent_records"],
                        "prior_receipt_history_preserved":f["interruption"]["recovery_evidence"]["prior_receipt_history"]})
    original,fleet,correction = r["scenarios"]

    def d(f,i):
        return f["evidence"][STEPS[i-1]]["data"]
    def rc(f):
        return f["interruption"]["recovery_evidence"]
    def receipt(f):
        return rc(f)["source_receipt"]
    def reply(f):
        return d(f,6)["reply"]
    def negative(name,f,mutate,retained,projection_only=False):
        bad = copy.deepcopy(f)
        mutate(bad)
        x = replay(bad,True,guards,allow)
        if projection_only:
            assert x["completed"] == STEPS and x["summary_projection"] is None
        else:
            assert x["retained"] == retained and STEPS[5] in x["blocked"] and x["summary_projection"] is None,(name,x)
        negatives.append({"test":name,"result":x})

    negative("foreign first observation",original,lambda f:d(f,1)["observation"].update(scope="fiction-b"),[])
    negative("prior acknowledgement labeled current",original,lambda f:d(f,2).update(current_citation_allowed=True),[STEPS[0],STEPS[2]])
    negative("history loses original request",original,lambda f:d(f,2)["observation"].update(request_id="R8"),[STEPS[0],STEPS[2]])
    negative("prior observation guard missing",original,lambda f:f["evidence"]["step-02"].update(guard_reviewed=False),[STEPS[0],STEPS[2]])
    negative("adviser packet omits O3",original,lambda f:d(f,3)["original_records"].pop(1),STEPS[:2])
    negative("adviser assigns without visit proof",original,lambda f:d(f,3).update(unassigned_observation_ids=[]),STEPS[:2])
    negative("withdrawn fixture version",original,lambda f:f["evidence"]["step-03"].update(version="withdrawn"),STEPS[:2])
    negative("source receipt unavailable",original,lambda f:rc(f).pop("source_receipt"),STEPS[:3])
    negative("same date wrong visit",original,lambda f:receipt(f).update(visit_id="D27-visit-S9"),STEPS[:3])
    negative("wrong session despite same model",original,lambda f:receipt(f).update(session_id="S9"),STEPS[:3])
    negative("wrong model",original,lambda f:receipt(f).update(model="Model-Z"),STEPS[:3])
    negative("identical local IDs from other scope",fleet,lambda f:receipt(f).update(scope="fiction-z"),STEPS[:3])
    negative("wrong original request",original,lambda f:receipt(f).update(request_id="R9"),STEPS[:3])
    negative("receipt signature absent",original,lambda f:receipt(f).update(fictional_signature=False),STEPS[:3])
    negative("wrong observation pin",original,lambda f:receipt(f).update(observation_sha256="0"*64),STEPS[:3])
    negative("wrong original request pin",original,lambda f:receipt(f).update(original_request_sha256="0"*64),STEPS[:3])
    negative("raw observation rewritten",original,lambda f:rc(f)["preserved_original_observation"].update(session_id="S8"),STEPS[:3])
    negative("withdrawn wrong-visit receipt reused",correction,lambda f:rc(f).update(source_receipt=rc(f)["prior_receipt_history"][0]),STEPS[:3])
    negative("prior receipt history deleted",correction,lambda f:rc(f)["prior_receipt_history"].clear(),STEPS[:3])
    negative("successor pin not exact",correction,lambda f:receipt(f).update(supersedes_sha256="0"*64),STEPS[:3])
    negative("old acknowledgement cited as current",original,lambda f:d(f,4)["current_citations"].append(copy.deepcopy(d(f,4)["historical_citations"][0])),STEPS[:3])
    negative("cause invented",original,lambda f:d(f,4).update(cause_status="established"),STEPS[:3])
    negative("repair authority invented",original,lambda f:d(f,4).update(repair_authorized=True),STEPS[:3])
    negative("reviewer same as compiler",original,lambda f:d(f,5).update(reviewed_by=ACTORS[3]),STEPS[:4])
    negative("appendix treated as present",original,lambda f:d(f,5).update(appendix_status="available"),STEPS[:4])
    negative("reply based on stale review",original,lambda f:reply(f).update(review_sha256="0"*64),STEPS[:5])
    negative("wrong callback time",original,lambda f:reply(f).update(callback_at="2030-05-12T15:00:00"),STEPS[:5])
    negative("customer message sent",original,lambda f:reply(f).update(message_sent=True),STEPS[:5])
    negative("purchase authority invented",original,lambda f:reply(f).update(purchase_authorized=True),STEPS[:5])
    negative("unexpected reply text",original,lambda f:reply(f).update(reply_text="Fictional unsupported release statement."),STEPS[:5])
    negative("projection denied",original,lambda f:d(f,6)["projection_review"].update(approved=False),STEPS,True)
    negative("projection foreign scope",original,lambda f:d(f,6)["projection_review"].update(scope="fiction-b"),STEPS,True)
    negative("projection stale reply",original,lambda f:d(f,6)["projection_review"].update(reply_sha256="0"*64),STEPS,True)
    print(json.dumps({"assignment":"R077","classification":"fictional_simulation","scenario_results":results,
                      "negative_tests":negatives,"native_effect":False,"repair_authorized":False,
                      "purchase_authorized":False,"public_release_authorized":False},indent=2))


if __name__ == "__main__":
    main()
