"""Local R082 fixture assertions only. No send, publication, native engine or policy grant."""
from copy import deepcopy
from datetime import datetime, date
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).parent
STEPS = [f"step-{i:02}" for i in range(1, 8)]


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


def bound(f, record, id, owner, revision):
    return (record.get("fictional") is True and record.get("scope") == f["scope"]
            and record.get("item") == f["item"] and record.get("id") == id
            and record.get("owner") == owner and type(record.get("revision")) is int
            and record["revision"] == revision)


def clock(value):
    try:
        t = datetime.fromisoformat(value)
        return t if t.tzinfo is not None else None
    except (TypeError, ValueError):
        return None


def ordered(*times):
    t = list(map(clock, times))
    return all(t) and all(a <= b for a, b in zip(t, t[1:]))


def state(f, recovered):
    completed = []
    def result(candidate=None, minutes=None):
        return {"completed": completed.copy(), "blocked": sorted(set(STEPS)-set(completed)),
                "candidate": candidate, "elapsed_minutes": minutes, "native_effect": False}
    old, new, source_review = (f[k] for k in ("source_notice_v1", "source_notice_v2", "source_review"))
    issue, web, mail = (f[k] for k in ("sent_issue", "web_draft", "mail_draft"))
    recovery, display, audience = (f[k] for k in ("recovery", "display_v1", "audience_v1"))
    old_date, public_date = old.get("stated_date"), new.get("public_date")
    if not (bound(f, old, "operator-notice", "source-operator", 1)
            and bound(f, new, "operator-notice", "source-operator", 2)
            and old.get("classification") == "prior_claim"
            and new.get("non_public_date") == old_date
            and new.get("non_public_kind") in {"test_run", "staff_training", "staff_test"}
            and new.get("public_kind") in {"public_sailing", "public_opening", "public_service"}
            and old_date != public_date and clock(new.get("confirmed_at"))
            and bound(f, source_review, "source-review", "news-editor", 1)
            and source_review.get("guard_reviewed") is True and source_review.get("notice_revision") == 2):
        return result()
    try:
        if not date.fromisoformat(public_date) > date.fromisoformat(old_date):
            return result()
    except (TypeError, ValueError):
        return result()
    completed.append("step-01")
    article = "fixture://" + f["scope"] + "/" + f["item"] + "/article"
    issue_id = f["item"] + "-issue-1"
    issue_valid = (bound(f, issue, "sent-issue", "mailing-service", 1)
                   and issue.get("issue_id") == issue_id and issue.get("immutable") is True
                   and issue.get("announced_date") == old_date and issue.get("article_link") == article
                   and digest(issue) == f.get("sent_issue_sha256"))
    if not issue_valid:
        return result()
    day = issue["date"]
    correction = article + "#correction-" + day
    subject = issue["text"].removesuffix(" " + old_date)
    candidate = {"article_link": article, "correction_link": correction, "correction_date": day,
                 "headline": subject + " " + public_date,
                 "body": "Confirmed public date: " + public_date,
                 "listing": subject + " " + public_date,
                 "previous_date": old_date, "public_date": public_date}
    if (bound(f, web, "web-draft", "web-producer", 2) and web.get("notice_revision") == 2
            and all(web.get(k) == v for k, v in candidate.items())):
        completed.append("step-02")
    initial_aud_valid = (bound(f, audience, "audience-ref", "mailing-service", 1)
                         and audience.get("issue_id") == issue_id
                         and audience.get("audience_ref") == "fixture-audience-" + f["scope"]
                         and audience.get("private_addresses_exported") is False)
    affected = f["interruption"]["affected"]
    if affected == "audience":
        audience_ok = (recovered and initial_aud_valid and audience.get("policy") == "refused"
                       and bound(f, recovery, "audience-ref", "mailing-service", 2)
                       and recovery.get("supersedes_revision") == 1 and recovery.get("issue_id") == issue_id
                       and recovery.get("audience_ref") == audience["audience_ref"]
                       and recovery.get("policy") == "fixture_review_only"
                       and recovery.get("private_addresses_exported") is False)
        accepted_audience = recovery
    else:
        audience_ok = initial_aud_valid and audience.get("policy") == "fixture_review_only"
        accepted_audience = audience
    if (audience_ok and bound(f, mail, "mail-draft", "newsletter-producer", 2)
            and mail.get("notice_revision") == 2 and mail.get("original_issue") == issue_id
            and mail.get("original_issue_sha256") == digest(issue)
            and mail.get("article_link") == article and mail.get("correction_link") == correction
            and mail.get("correction_date") == day and mail.get("public_date") == public_date
            and mail.get("body") == "Correction to " + issue_id + ": confirmed public date " + public_date
            and mail.get("audience_revision") == accepted_audience["revision"]
            and mail.get("audience_ref") == accepted_audience["audience_ref"]):
        completed.append("step-03")
    initial_display = bound(f, display, "display-card", "screen-operator", 1) and display.get("article_link") == article
    if affected == "display":
        channel_ok = (recovered and initial_display and display.get("status") == "stale"
                      and display.get("displayed_date") == old_date
                      and bound(f, recovery, "display-card", "screen-operator", 2)
                      and recovery.get("supersedes_revision") == 1 and recovery.get("reviewed") is True
                      and recovery.get("article_link") == article
                      and ((recovery.get("status") == "withdrawn" and "displayed_date" in recovery
                            and recovery["displayed_date"] is None)
                           or (recovery.get("status") == "corrected" and recovery.get("displayed_date") == public_date))
                      and ordered(new["confirmed_at"], recovery.get("confirmed_at"), f["approval"].get("reviewed_at")))
    else:
        channel_ok = initial_display and display.get("status") == "current" and display.get("displayed_date") == public_date
    approval = f["approval"]
    if not (set(completed) == set(STEPS[:3]) and channel_ok and recovered
            and bound(f, approval, "review", "news-editor", 1)
            and approval.get("guard_reviewed") is True and approval.get("native_approval") is False
            and approval.get("web_revision") == 2 and approval.get("mail_revision") == 2
            and approval.get("notice_revision") == 2 and approval.get("issue_sha256") == digest(issue)
            and approval.get("audience_revision") == accepted_audience["revision"]
            and approval.get("order") == ["web-preview", "mail-preview"]
            and ordered(new["confirmed_at"], approval.get("reviewed_at"))):
        return result()
    completed.append("step-04")
    pub = f["publication_preview"]
    if not (bound(f, pub, "web-preview", "web-producer", 1)
            and pub.get("guard_reviewed") is True and pub.get("review_revision") == 1
            and pub.get("web_revision") == 2 and pub.get("native_receipt", "missing") is None
            and pub.get("article_link") == article and pub.get("listing_target") == article
            and pub.get("public_date") == public_date and pub.get("correction_link") == correction
            and pub.get("projection") == candidate and ordered(approval["reviewed_at"], pub.get("preview_at"))):
        return result()
    completed.append("step-05")
    dispatch = f["dispatch_preview"]
    deliveries = dispatch.get("test_deliveries", [])
    if not (bound(f, dispatch, "mail-preview", "newsletter-producer", 1)
            and dispatch.get("mail_revision") == 2 and dispatch.get("publication_preview_revision") == 1
            and dispatch.get("issue_id") == issue_id and dispatch.get("issue_sha256") == digest(issue)
            and dispatch.get("audience_ref") == accepted_audience["audience_ref"]
            and dispatch.get("audience_revision") == accepted_audience["revision"]
            and dispatch.get("private_addresses_exported") is False and dispatch.get("native_receipt", "missing") is None
            and dispatch.get("article_link") == article and dispatch.get("correction_link") == correction
            and dispatch.get("public_date") == public_date
            and ordered(pub["preview_at"], dispatch.get("dispatch_at"))
            and isinstance(deliveries, list) and len(deliveries) == 2
            and {d.get("id") for d in deliveries} == {"test-inbox-a", "test-inbox-b"}
            and all(set(d) == {"id", "delivered_at", "fictional"} and d["fictional"] is True
                    and ordered(dispatch["dispatch_at"], d["delivered_at"]) for d in deliveries)):
        return result()
    completed.append("step-06")
    final = f["final_review"]
    last = max(clock(d["delivered_at"]) for d in deliveries)
    expected_links = [{"from": origin, "target": article, "public_date": public_date,
                       "correction_link": correction} for origin in ("original-issue", "follow-up")]
    if not (bound(f, final, "final-test-review", "news-editor", 1)
            and final.get("guard_reviewed") is True and final.get("dispatch_revision") == 1
            and final.get("link_checks") == expected_links and final.get("native_effect") is False
            and ordered(last.isoformat(), final.get("reviewed_at")) and digest(issue) == f["sent_issue_sha256"]):
        return result()
    minutes = (last - clock(new["confirmed_at"])).total_seconds() / 60
    completed.append("step-07")
    return result(deepcopy(candidate), minutes)


def desk_state(f, req):
    return "fixture_receipt_preview_only" if req == f["expected_request"] and f["native_receipt"] is None else "blocked"


def main():
    p = json.loads((ROOT / "pack.json").read_text())
    r = json.loads((ROOT / "replay.json").read_text())
    scenarios = {s["id"]: s for s in p["models"][0]["scenarios"]}
    mapping = {m["local_step"]: m for m in r["decision_mapping"]}
    checks, results = 0, []
    def check(cond, msg):
        nonlocal checks
        if not cond:
            raise AssertionError(msg)
        checks += 1
    check(set(mapping) == set(STEPS), "source graph coverage")
    check([mapping[s]["source_guard"] for s in STEPS] == [True, False, False, True, True, False, True], "source guards")
    check(r["source_exception"]["native_before"] == "D04" and r["source_exception"]["pattern"] == "M51", "source interruption")
    check(set(scenarios) == {s["scenario"] for s in r["scenarios"]}, "scenario coverage")
    for f in r["scenarios"]:
        sid = f["scenario"]
        for step in scenarios[sid]["steps"]:
            m = mapping[step["id"]]
            check(step["pattern_ref"] == "pattern:" + m["pattern"] and step["needs"] == m["needs"], sid + " graph " + step["id"])
        check(scenarios[sid]["interruption"]["owner"] == f["interruption"]["owner"]
              and f["interruption"]["before"] == "step-04", sid+" interruption owner")
        before, after = state(f, False), state(f, True)
        check(before["completed"] == f["expected_before"]["completed"] and before["candidate"] is None, sid + " hold and independent work")
        check(after["completed"] == STEPS and not after["blocked"], sid + " recovery")
        check(after["elapsed_minutes"] == f["expected_after"]["elapsed_minutes"], sid + " last test receipt measure")
        check(after["candidate"]["public_date"] == f["expected_after"]["public_date"] and not after["native_effect"], sid + " corrected candidate")
        check(set(after["candidate"]) == set(r["projection"]["public_candidate_fields"])
              and not set(after["candidate"]) & set(r["projection"]["private_fields"]), sid + " candidate allowlist")
        check(digest(f["sent_issue"]) == f["sent_issue_sha256"], sid + " immutable original issue")
        mutations = [
            ("source_notice_v2","scope","other"), ("source_notice_v2","revision",1),
            ("source_notice_v2","public_date",f["source_notice_v1"]["stated_date"]), ("source_review","guard_reviewed",False),
            ("sent_issue","text","rewritten"), ("sent_issue","immutable",False),
            ("web_draft","headline","old date"), ("web_draft","listing","old date"), ("web_draft","body","old date"),
            ("mail_draft","correction_link","fixture://wrong"), ("mail_draft","original_issue","other"),
            ("mail_draft","public_date","wrong"), ("mail_draft","audience_ref","other"),
            ("recovery","scope","wrong"), ("recovery","revision",1), ("recovery","owner","news-editor"),
            ("approval","guard_reviewed",False), ("approval","order",["mail-preview","web-preview"]),
            ("approval","mail_revision",1), ("publication_preview","guard_reviewed",False),
            ("publication_preview","listing_target","different"), ("publication_preview","native_receipt","forged"),
            ("dispatch_preview","dispatch_at",f["source_notice_v2"]["confirmed_at"]),
            ("dispatch_preview","issue_id","different"), ("dispatch_preview","private_addresses_exported",True),
            ("dispatch_preview","native_receipt","forged"), ("dispatch_preview","test_deliveries",[]),
            ("final_review","guard_reviewed",False), ("final_review","link_checks",[]),
            ("final_review","reviewed_at",f["source_notice_v2"]["confirmed_at"]),
        ]
        for k, field, val in mutations:
            mutated = deepcopy(f); mutated[k][field] = val
            check(state(mutated, True)["candidate"] is None, sid + " rejected " + k + "." + field)
        mutant = deepcopy(f)
        mutant["publication_preview"]["projection"]["subscriber_addresses"] = ["DENIED-FIXTURE"]
        check(state(mutant, True)["candidate"] is None, sid + " denied private projection")
        mutant = deepcopy(f)
        mutant["dispatch_preview"]["test_deliveries"][0]["delivered_at"] = "2020-01-01T00:00:00+00:00"
        check(state(mutant, True)["candidate"] is None, sid + " invalid delivery time")
        mutant = deepcopy(f)
        mutant["dispatch_preview"]["test_deliveries"][0]["address"] = "DENIED-FIXTURE"
        check(state(mutant, True)["candidate"] is None, sid + " denied test inbox metadata")
        results.append({"scenario":sid,"before_recovery":before,"after_recovery":after})
    mutant = deepcopy(r["scenarios"][0]); mutant["recovery"] = deepcopy(r["scenarios"][1]["recovery"])
    check(state(mutant, True)["candidate"] is None, "cross-context recovery denied")
    desk = r["mailing_fixture"]
    check(desk["expected_request"]["correction_digest"] == digest(results[1]["after_recovery"]["candidate"]), "desk digest pinned")
    check(desk_state(desk, desk["stale_request"]) == "blocked", "desk stale audience")
    check(desk_state(desk, desk["corrected_request"]) == "fixture_receipt_preview_only", "desk fixture receipt")
    for mutation in ({"scope":"other"},{"issue_id":"different"},{"correction_digest":"0"*64},{"fictional":False},{"rights":"native"},{"subscriber_addresses":["DENIED-FIXTURE"]}):
        check(desk_state(desk, {**desk["corrected_request"],**mutation}) == "blocked", "desk scope/refusal")
    print(json.dumps({"assignment":"R082","status":"pass","scenarios":4,"fixture_checks":checks,"results":results,"native_effect":False},indent=2))


if __name__ == "__main__":
    main()
