"""R083 fixed local fixture assertions; no native executor, permission, publication or send."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from datetime import date
import json

ROOT = Path(__file__).parent
STEPS = [f"step-{i:02}" for i in range(1, 7)]


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


def bound(f, record, id, actor, revision):
    return (record.get("fictional") is True and record.get("scope") == f["scope"]
            and record.get("item") == f["item"] and record.get("id") == id
            and record.get("owner") == actor and type(record.get("revision")) is int
            and record["revision"] == revision)


def state(f, recovered):
    completed = []
    def result(candidate=None, disclosures=None):
        return {"completed": completed.copy(), "blocked": sorted(set(STEPS)-set(completed)),
                "candidate": candidate, "contact_disclosures": disclosures, "native_effect": False}
    report, consent, channel = (f[k] for k in ("report", "privacy_receipt", "channel"))
    ticket = "ticket-" + f["item"]
    article = "fixture://" + f["scope"] + "/" + f["item"] + "/story"
    revref = article + "#revision-2"
    if not (bound(f, report, "report", "reader-and-witness", 1)
            and report.get("ticket") == ticket and report.get("article_ref") == article
            and report.get("selected_sentence") and report.get("reported_stop_number")
            and report.get("street") and report.get("private_observation") == "SYNTHETIC_PRIVATE_ROUTINE_NOT_FOR_EXPORT"):
        return result()
    completed.append("step-01")
    events = f.get("contact_events", [])
    origin = channel.get("origin")
    expected_first = "disclosure" if origin == "new" else "reuse"
    if not (bound(f, consent, "privacy-receipt", "reader-and-witness", 1)
            and consent.get("guard_reviewed") is True and consent.get("ticket") == ticket
            and consent.get("channel") == "private-ticket" and consent.get("publish_name") is False
            and consent.get("publish_account") is False and consent.get("share_contact") is False
            and bound(f, channel, "channel", "private-ticket-owner", 1)
            and channel.get("ticket") == ticket and channel.get("channel") == "private-ticket"
            and channel.get("scope_reviewed") is True and channel.get("native_grant") is False
            and origin in {"new","existing"} and consent.get("channel_origin") == origin
            and report.get("contact_marker") == ("SYNTHETIC_CONTACT_NOT_AN_ADDRESS" if origin == "new" else None)
            and events and isinstance(events, list) and events[0].get("kind") == expected_first
            and len({e.get("id") for e in events}) == len(events)
            and all(set(e) == {"id","kind","scope","ticket","fictional"} and e["fictional"] is True
                    and e["scope"] == f["scope"] and e["ticket"] == ticket
                    and e["kind"] in {"disclosure","reuse","refused_repeat_request"} for e in events)
            and all(e["kind"] == "refused_repeat_request" for e in events[1:])):
        return result()
    disclosures = sum(e["kind"] == "disclosure" for e in events)
    completed.append("step-02")
    if not recovered:
        return result()

    initial, recovery = f["notice_v1"], f["recovery"]
    affected = f["interruption"]["affected"]
    if not (bound(f, initial, "transit-notice", "transit-register-owner", 1)
            and initial.get("source_kind") == "fictional_public_transit_register"
            and initial.get("rights") == "fixture_public_fields_only"):
        return result()
    if affected == "ambiguity":
        if not (report.get("direction") is None and report.get("landmark") is None
                and initial.get("status") == "current"
                and bound(f, recovery, "clarification", "reader-and-witness", 2)
                and recovery.get("ticket") == ticket and recovery.get("report_revision") == 1
                and recovery.get("street") == report["street"] and recovery.get("stop_number") == report["reported_stop_number"]
                and recovery.get("direction") and recovery.get("landmark")
                and recovery.get("contact_redisclosed") is False and recovery.get("reviewed") is True):
            return result()
        notice = initial
        number, direction, landmark = (recovery[k] for k in ("stop_number","direction","landmark"))
        # The original street alone must actually be ambiguous.
        if sum(row.get("street") == report["street"] for row in notice.get("rows", [])) < 2:
            return result()
    elif affected == "revision":
        if not (initial.get("status") == "withdrawn" and bound(f, recovery, "transit-notice", "transit-register-owner", 2)
                and recovery.get("supersedes_revision") == 1 and recovery.get("reviewed") is True
                and report.get("direction") and report.get("landmark")
                and any(e["kind"] == "refused_repeat_request" for e in events)):
            return result()
        notice = recovery
        number, direction, landmark = report["reported_stop_number"], report["direction"], report["landmark"]
    else:
        return result()
    if not (notice.get("status") == "current" and notice.get("rights") == "fixture_public_fields_only"
            and notice.get("source_kind") == "fictional_public_transit_register"):
        return result()
    try:
        if date.fromisoformat(notice["date"]) < date.fromisoformat(initial["date"]):
            return result()
    except (KeyError, ValueError, TypeError):
        return result()
    rows = notice.get("rows", [])
    if not isinstance(rows, list) or not rows or any(set(row) != {"stop_number","street","direction","landmark","verified_public_location"} for row in rows):
        return result()
    matches = [x for x in rows if x["stop_number"] == number and x["street"] == report["street"]
               and x["direction"] == direction and x["landmark"] == landmark]
    if len(matches) != 1 or not matches[0]["verified_public_location"]:
        return result()
    chosen = matches[0]
    # Reject duplicate stop/direction identity even when landmark strings differ.
    if sum(x["stop_number"] == number and x["direction"] == direction for x in rows) != 1:
        return result()
    expected = {k: chosen[k] for k in ("stop_number","direction","landmark","verified_public_location")}
    review = f["source_review"]
    if not (bound(f, review, "source-review", "local-reporter", 1)
            and review.get("guard_reviewed") is True and review.get("ticket") == ticket
            and review.get("notice_revision") == notice["revision"] and review.get("notice_sha256") == digest(notice)
            and review.get("selected") == expected):
        return result()
    completed.append("step-03")

    draft = f["correction"]
    public = {k: chosen[k] for k in ("stop_number","verified_public_location")}
    if any("SYNTHETIC_PRIVATE" in v or "SYNTHETIC_CONTACT" in v for v in public.values()):
        return result()
    if not (bound(f, draft, "correction", "local-reporter", 2)
            and draft.get("article_ref") == article and draft.get("revision_ref") == revref
            and draft.get("notice_revision") == notice["revision"] and draft.get("notice_sha256") == digest(notice)
            and draft.get("citation") == {"source_id":"transit-notice","revision":notice["revision"],"date":notice["date"]}
            and draft.get("projection") == public):
        return result()
    completed.append("step-04")
    editor, reply = f["editor_preview"], f["private_reply"]
    if not (bound(f, editor, "editor-preview", "news-editor", 1)
            and editor.get("guard_reviewed") is True and editor.get("draft_revision") == 2
            and editor.get("draft_sha256") == digest(draft) and editor.get("public_revision_ref") == revref
            and editor.get("projection") == public and editor.get("native_receipt","missing") is None
            and editor.get("native_publication") is False
            and bound(f, reply, "private-reply", "news-editor", 1)
            and reply.get("ticket") == ticket and reply.get("channel") == "private-ticket"
            and reply.get("privacy_receipt_revision") == consent["revision"]
            and reply.get("public_revision_ref") == revref and reply.get("public_revision_sha256") == digest(public)
            and reply.get("native_receipt","missing") is None and reply.get("native_send") is False):
        return result()
    completed.append("step-05")
    reader = f["reader_check"]
    if not (bound(f, reader, "reader-check", "reader-and-witness", 1)
            and reader.get("guard_reviewed") is True and reader.get("ticket") == ticket
            and reader.get("reply_revision") == 1 and reader.get("opened_public_revision_ref") == revref
            and reader.get("public_content") == public and reader.get("private_response_received_in_fixture") is True
            and reader.get("personal_details_absent") is True and reader.get("native_effect") is False):
        return result()
    completed.append("step-06")
    return result(deepcopy(public), disclosures)


def return_state(f, reference):
    return "fixture_return_preview_only" if reference == f["expected_reference"] and f["native_receipt"] is None else "blocked"


def main():
    p = json.loads((ROOT / "pack.json").read_text())
    r = json.loads((ROOT / "replay.json").read_text())
    scenarios = {s["id"]: s for s in p["models"][0]["scenarios"]}
    mapping = {m["local_step"]: m for m in r["decision_mapping"]}
    checks, results = 0, []
    def check(cond, label):
        nonlocal checks
        if not cond:
            raise AssertionError(label)
        checks += 1
    check(set(mapping) == set(STEPS), "source mapping")
    check([mapping[s]["native_decision"] for s in STEPS] == ["D01","D02","D03","D04","D05","D06"], "native decision labels")
    check([mapping[s]["source_guard"] for s in STEPS] == [False,True,True,False,True,True], "source guards")
    check(r["source_exception"]["native_before"] == "D03" and r["source_exception"]["pattern"] == "M04", "source exception")
    check(set(scenarios) == {f["scenario"] for f in r["scenarios"]}, "scenario coverage")
    check(len({f["scope"] for f in r["scenarios"]}) == 3, "scope isolation")
    for f in r["scenarios"]:
        sid = f["scenario"]
        for step in scenarios[sid]["steps"]:
            m = mapping[step["id"]]
            check(step["pattern_ref"] == "pattern:" + m["pattern"] and step["needs"] == m["needs"], sid+" graph "+step["id"])
        check(scenarios[sid]["interruption"]["owner"] == f["interruption"]["owner"]
              and f["interruption"]["before"] == "step-03", sid+" interruption")
        before, after = state(f, False), state(f, True)
        check(before["completed"] == f["expected_before"]["completed"]
              and before["blocked"] == f["expected_before"]["blocked"] and before["candidate"] is None, sid+" hold; retained private ticket")
        check(after["completed"] == STEPS and not after["blocked"], sid+" recovery")
        check(after["contact_disclosures"] == f["expected_after"]["contact_disclosures"], sid+" disclosure count")
        check(after["candidate"] == f["expected_after"]["public_projection"] and not after["native_effect"], sid+" exact public stop")
        check(set(after["candidate"]) == set(r["projection"]["public_fields"])
              and not set(after["candidate"]) & set(r["projection"]["private_fields"]), sid+" projection isolation")
        mutations = [
            ("report","scope","other"), ("report","ticket","other"), ("report","reported_stop_number","wrong"),
            ("privacy_receipt","guard_reviewed",False), ("privacy_receipt","publish_name",True),
            ("privacy_receipt","publish_account",True), ("privacy_receipt","share_contact",True),
            ("channel","scope","wrong"), ("channel","native_grant",True), ("channel","ticket","wrong"),
            ("notice_v1","rights","native"), ("notice_v1","fictional",False),
            ("recovery","scope","wrong"), ("recovery","revision",1), ("recovery","reviewed",False),
            ("source_review","guard_reviewed",False), ("source_review","notice_sha256","0"*64),
            ("correction","notice_revision",999), ("correction","notice_sha256","0"*64),
            ("editor_preview","guard_reviewed",False), ("editor_preview","native_receipt","forged"),
            ("private_reply","ticket","wrong"), ("private_reply","native_send",True),
            ("private_reply","public_revision_ref","wrong"), ("reader_check","guard_reviewed",False),
            ("reader_check","personal_details_absent",False), ("reader_check","opened_public_revision_ref","wrong"),
            ("reader_check","private_response_received_in_fixture",False)
        ]
        if f["interruption"]["affected"] == "ambiguity":
            mutations += [("recovery","direction","wrong"),("recovery","landmark","wrong"),("recovery","contact_redisclosed",True)]
        else:
            mutations += [("recovery","status","withdrawn"),("recovery","supersedes_revision",0)]
        for key, field, value in mutations:
            bad = deepcopy(f); bad[key][field] = value
            check(state(bad, True)["candidate"] is None, sid+" rejects "+key+"."+field)
        bad = deepcopy(f); bad["editor_preview"]["projection"]["contact_marker"] = "SYNTHETIC_PRIVATE"
        check(state(bad, True)["candidate"] is None, sid+" private-field injection")
        bad = deepcopy(f); bad["contact_events"].append(deepcopy(bad["contact_events"][0]))
        check(state(bad, True)["candidate"] is None, sid+" duplicate contact event")
        bad = deepcopy(f); bad["contact_events"].append({"id":"repeat","kind":"disclosure","scope":f["scope"],"ticket":f["report"]["ticket"],"fictional":True})
        check(state(bad, True)["candidate"] is None, sid+" repeated disclosure refused")
        bad = deepcopy(f)
        current = bad["recovery"] if f["interruption"]["affected"] == "revision" else bad["notice_v1"]
        current["rows"].append(deepcopy(current["rows"][0]))
        # Re-pin the changed fixture notice to prove duplicate identity itself is rejected, not just the old hash.
        bad["source_review"]["notice_sha256"] = digest(current)
        check(state(bad, True)["candidate"] is None, sid+" ambiguous duplicate stop rejected")
        results.append({"scenario":sid,"before_recovery":before,"after_recovery":after})
    wrong = deepcopy(r["scenarios"][0]); wrong["recovery"] = deepcopy(r["scenarios"][1]["recovery"])
    check(state(wrong, True)["candidate"] is None, "other context clarification denied")
    desk = r["return_fixture"]
    check(p["models"][1]["scenarios"][0]["id"] == desk["scenario"], "return fixture coverage")
    check(desk["expected_reference"]["public_projection_sha256"] == digest(results[1]["after_recovery"]["candidate"]), "return exact public digest")
    check(return_state(desk, desk["wrong_reference"]) == "blocked", "copied reference denied")
    check(return_state(desk, desk["corrected_reference"]) == "fixture_return_preview_only", "correct scope preview")
    for change in ({"scope":"wrong"},{"ticket_ref":"different"},{"public_projection_sha256":"0"*64},{"rights":"native"},{"fictional":False},{"contact_disclosures":1},{"contact_marker":"DENIED"}):
        check(return_state(desk, {**desk["corrected_reference"],**change}) == "blocked", "return denied "+str(change))
    print(json.dumps({"assignment":"R083","status":"pass","scenarios":4,"fixture_checks":checks,"results":results,"native_effect":False},indent=2))


if __name__ == "__main__":
    main()
