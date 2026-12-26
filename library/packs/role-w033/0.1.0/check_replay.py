"""Read-only assertions over the three R033 fictional evidence sets, not a workflow executor."""
import copy
import datetime
import json
from pathlib import Path

ROOT = Path(__file__).parent
STEPS = tuple(f"step-{n:02}" for n in range(1, 8))
NOTICE = {"fictional", "decision_ref", "decision_date", "subject", "commitments", "as_of", "next_update", "notice_kind"}
ROW = {"item", "location", "delivery_owner", "target_date", "status"}


def day(value):
    return datetime.date.fromisoformat(value)


def notice_matches(notice, decision, rows, kind, fields=None):
    """Strict allowlist and exact fictional projection; never grant release."""
    if set(notice) != NOTICE or notice["fictional"] is not True or notice["notice_kind"] != kind:
        return False
    if (notice["decision_ref"], notice["decision_date"], notice["subject"]) != (decision["ref"], decision["date"], decision["subject"]):
        return False
    if len(notice["commitments"]) != 2 or len(rows) != 2:
        return False
    observed = {f["item"]: f for f in fields or []}
    for n, r in zip(notice["commitments"], rows):
        if set(n) != ROW | ({"observed_on"} if kind == "completion" else set()):
            return False
        if (n["item"], n["location"], n["delivery_owner"], n["target_date"]) != (r["item"], r["location"], r["owner"], r["target_date"]):
            return False
        if not n["delivery_owner"] or n["status"] != ("installed-observed" if kind == "completion" else "accepted-planned"):
            return False
        if kind == "completion" and (n["item"] not in observed or n["observed_on"] != observed[n["item"]]["observed_on"] or day(n["observed_on"]) > day(notice["as_of"])):
            return False
    return day(notice["as_of"]) >= day(decision["date"]) and (
        notice["next_update"] is None if kind == "completion" else day(notice["next_update"]) > day(notice["as_of"])
    )


def check_fixture(scenario, fixture, recovered):
    """Check known R033 evidence against each step, including localized exception."""
    done = []
    d = fixture["initial"]["decision"]
    approved = d["approved"]
    items = [a["item"] for a in approved]
    initial_rows = fixture["evidence"]["step-04"]["body"]["assignments"]
    rows = copy.deepcopy(initial_rows)
    recovery = fixture["interruption"]["recovery_evidence"]
    refusal = fixture["scenario"] == "correction"
    scope = fixture["scope"]
    valid_recovery = (recovered and recovery.get("fictional") is True and
                      recovery.get("scope") == scope and recovery.get("version") == "fixture-v2" and
                      recovery.get("affected_item") == items[1])
    if valid_recovery and refusal:
        replacement = recovery.get("replacement", {})
        valid_recovery = (
            recovery.get("accepted") is True and recovery.get("reviewed_by") == "works-coordinator" and
            recovery.get("refused_owner") == initial_rows[1]["owner"] and
            replacement.get("revision") == initial_rows[1]["revision"] + 1 and
            replacement.get("location") == approved[1]["location"] and replacement.get("item") == items[1] and
            bool(replacement.get("owner")) and replacement["owner"] != initial_rows[1]["owner"] and
            day(recovery["reviewed_on"]) >= day(recovery["refused_on"]) and bool(recovery.get("refusal_record")))
        if valid_recovery:
            rows[1] = replacement
    elif valid_recovery:
        valid_recovery = (
            recovery.get("clerk_confirmed") is True and recovery.get("reviewed_by") == "council-clerk" and
            recovery.get("old_ref") == fixture["initial"]["draft_order"]["map_reference"] and
            bool(recovery.get("new_ref")) and recovery["new_ref"] != recovery["old_ref"] and
            recovery.get("location") == approved[1]["location"] and recovery.get("drawing_revision") == 2)
    fields = fixture["evidence"]["step-06"]["body"]["field_records"]
    for st in scenario["steps"]:
        sid = st["id"]
        e = fixture["evidence"][sid]
        if not set(st["needs"]) <= set(done):
            continue
        if (e.get("fictional") is not True or e.get("scope") != scope or e.get("version") != "fixture-v1" or
                e.get("step") != sid or e.get("actor") != st["role"] or st["scope"] != scope):
            continue
        if sid == fixture["interruption"]["before"] and not valid_recovery:
            continue
        body = e["body"]
        valid = False
        if sid == "step-01":
            valid = body["decision_ref"] == d["ref"] and body["omitted_items"] == items and body["draft_order"] == fixture["initial"]["draft_order"]["draft_order"]
        elif sid == "step-02":
            valid = body["decision"] == d and body["record_version"] == "minutes-v1" and body["reviewed_by"] == "council-clerk"
        elif sid == "step-03":
            valid = body == fixture["initial"]["draft_order"] and bool(body["crew_availability"]) and body["drawing_revision"] == 1 and not any(i in body["line_items"] for i in items)
        elif sid == "step-04":
            valid = body["decision_ref"] == d["ref"] and len(initial_rows) == 2 and all(
                q["item"] == a["item"] and q["location"] == a["location"] and q["owner"] and q["revision"] == 1 and day(q["target_date"]) >= day(d["date"])
                for q,a in zip(initial_rows,approved))
        elif sid == "step-05":
            valid = body["guard_reviewed"] is True and len(body["acceptances"]) == 2 and all(
                acc["accepted"] is True and (acc["item"],acc["owner"],acc["revision"]) == (q["item"],q["owner"],q["revision"]) and day(acc["accepted_on"]) <= day(body["notice"]["as_of"])
                for acc,q in zip(body["acceptances"],rows)) and notice_matches(body["notice"],d,rows,"progress")
        elif sid == "step-06":
            valid = len(fields) == 2 and len({f["record_id"] for f in fields}) == 2 and body["drawing_revision"] == (1 if refusal else 2) and all(
                (f["item"],f["location"],f["assignment_revision"]) == (q["item"],q["location"],q["revision"]) and
                f["status"] == "installed" and day(f["observed_on"]) >= day(fixture["evidence"]["step-05"]["body"]["notice"]["as_of"])
                for f,q in zip(fields,rows))
        elif sid == "step-07":
            valid = body["guard_reviewed"] is True and body["field_record_refs"] == [f["record_id"] for f in fields] and notice_matches(body["notice"],d,rows,"completion",fields)
        if valid:
            done.append(sid)
    retained = fixture["interruption"]["independent_retained"]
    independent_ok = retained == (initial_rows[0] if refusal else fields[0])
    if not refusal:
        first = fields[0]
        independent_ok = independent_ok and (first["item"],first["location"],first["assignment_revision"]) == (initial_rows[0]["item"],initial_rows[0]["location"],initial_rows[0]["revision"]) and first["status"] == "installed"
    return {"completed":done,"blocked":[s for s in STEPS if s not in done],"independent_retained":independent_ok,"native_effect":False}


def main():
    pack = json.loads((ROOT/"pack.json").read_text())
    replay = json.loads((ROOT/"replay.json").read_text())
    scenarios = {s["id"]:s for s in pack["models"][0]["scenarios"]}
    tests = 0
    def check(condition):
        nonlocal tests
        if not condition:
            raise AssertionError(f"R033 assertion group {tests+1} failed")
        tests += 1
    def negative(s, f, transform, blocked):
        bad = copy.deepcopy(f)
        transform(bad)
        result = check_fixture(s,bad,True)
        check(blocked in result["blocked"] and "step-07" in result["blocked"])
    check(set(scenarios)=={"original","transfer","correction"})
    check(len({f["scope"] for f in replay["scenarios"]})==3)
    check(replay["projection"]["public_release_authorized"] is False)
    for f in replay["scenarios"]:
        s=scenarios[f["scenario"]]
        check([st["id"] for st in s["steps"]]==list(STEPS))
        before=check_fixture(s,f,False)
        after=check_fixture(s,f,True)
        check(before["blocked"]==f["expected_before_recovery"]["blocked"] and before["completed"]==f["expected_before_recovery"]["retained"])
        check(after["completed"]==f["expected_after_recovery"]["completed"] and not after["blocked"])
        check(set(before["completed"])<=set(after["completed"]) and before["independent_retained"] and after["independent_retained"])
        progress=f["evidence"]["step-05"]["body"]["notice"]
        check((day(progress["as_of"])-day(f["initial"]["decision"]["date"])).days==f["expected_after_recovery"]["progress_days"])
        check([row["item"] for row in progress["commitments"]]==f["expected_after_recovery"]["complete_items"])
        target=f["interruption"]["before"]
        for key, value in [("scope","fiction-other"),("version","stale"),("actor","mayor" if target=="step-06" else "council-clerk")]:
            negative(s,f,lambda x,k=key,v=value:x["evidence"][target].update({k:v}),target)
        for key,value in [("scope","fiction-other"),("version","stale"),("affected_item","wrong"),("fictional",False)]:
            negative(s,f,lambda x,k=key,v=value:x["interruption"]["recovery_evidence"].update({k:v}),target)
        negative(s,f,lambda x:x["evidence"]["step-05"]["body"].update(guard_reviewed=False),"step-05")
        negative(s,f,lambda x:x["evidence"]["step-07"]["body"].update(guard_reviewed=False),"step-07")
        negative(s,f,lambda x:x["evidence"]["step-05"]["body"]["acceptances"][1].update(accepted=False),"step-05")
        negative(s,f,lambda x:x["evidence"]["step-05"]["body"]["notice"]["commitments"][1].update(delivery_owner=""),"step-05")
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"]["field_records"][1].update(location="wrong location"),"step-06")
        negative(s,f,lambda x:x["evidence"]["step-05"]["body"]["notice"].update(resident_contact_stub="FICTIONAL"),"step-05")
        negative(s,f,lambda x:x["evidence"]["step-07"]["body"]["notice"]["commitments"][0].update(private_comment="FICTIONAL"),"step-07")
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"]["field_records"][0].update(assignment_revision=99),"step-06")
        if f["scenario"]=="correction":
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"].update(accepted=False),target)
            rec=f["interruption"]["recovery_evidence"]
            check((day(rec["reviewed_on"])-day(rec["refused_on"])).days==f["expected_after_recovery"]["refusal_to_revised_days"])
        else:
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"].update(clerk_confirmed=False),target)
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"].update(location="wrong corner"),target)
        # Cross-scenario evidence never inherits source context.
        other=next(x for x in replay["scenarios"] if x["scope"]!=f["scope"])
        negative(s,f,lambda x:x["evidence"].update({"step-02":copy.deepcopy(other["evidence"]["step-02"])}),"step-02")
    original=replay["scenarios"][0]
    check(replay["projection_review"]["scope"]==original["scope"] and replay["projection_review"]["native_effect"] is False)
    pr = replay["projection_review"]
    decision = original["initial"]["decision"]
    rows = original["evidence"]["step-04"]["body"]["assignments"]
    fields = original["evidence"]["step-06"]["body"]["field_records"]
    def review(candidate, scope, version, kind):
        return set(candidate)=={"scope","version","payload"} and candidate["scope"]==scope and candidate["version"]==version and notice_matches(candidate["payload"],decision,rows,kind,fields)
    check(not review(pr["initial_candidate"],pr["scope"],"notice-v1","progress"))
    check(review(pr["revised_candidate"],pr["scope"],"notice-v2","progress"))
    check(review(pr["completion_candidate"],pr["scope"],"notice-v3","completion"))
    check(not review(pr["revised_candidate"],"fiction-coop","notice-v2","progress"))
    check(not review(pr["revised_candidate"],pr["scope"],"notice-v1","progress"))
    check(not replay["initial"]["native_effect"])
    print(json.dumps({"assignment":"R033","fixture_checks":tests,"scenarios":len(scenarios),"status":"pass","native_effect":False}))


if __name__ == "__main__":
    main()
