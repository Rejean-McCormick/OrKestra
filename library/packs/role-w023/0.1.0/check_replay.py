"""Inspect fictional artifacts only; not a workflow executor, signature or grant service."""
from pathlib import Path
from copy import deepcopy
import hashlib
import json

BASE = Path(__file__).resolve().parent
STEPS = [f"step-{i:02}" for i in range(1, 6)]
ROLES = ["specialist-physician", "referral-clerk", "specialist-physician",
         "specialist-physician", "referring-physician"]
GUARDS = [False, True, False, True, True]
PATTERNS = ["M01", "M38", "M42", "M35", "M26"]

class Rejected(ValueError):
    pass

def require(condition, message):
    if not condition:
        raise Rejected(message)

def read(name):
    return json.loads((BASE / name).read_text())

def resolve(ref, case, kind):
    require(set(ref) == {"path", "sha256"}, "exact artifact pin required")
    path = (BASE / ref["path"]).resolve()
    require(path.parent == BASE / "fixtures" and path.suffix == ".json", "outside fixture boundary")
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise Rejected("missing evidence") from exc
    require(hashlib.sha256(raw).hexdigest() == ref["sha256"], "raw digest mismatch")
    ob = json.loads(raw)
    require(ob["classification"] == "fictional_nonclinical_fixture" and ob["scope"] == case["scope"]
            and ob["case_ref"] == case["case_ref"] and ob["kind"] == kind, "foreign scope, case or kind")
    return ob

def keys(ob, *fields):
    require(set(ob) == {"classification", "scope", "case_ref", "kind", *fields}, "unexpected/private field")

def page_shape(pages, count, code):
    require(len(pages) == count, "missing/extra page")
    for i, page in enumerate(pages, 1):
        require(set(page) == {"page", "body_marker", "footer_code"} and page["page"] == i,
                "page order/shape mismatch")
        require(page["footer_code"] == code, "stale or incorrect footer")
        require(page["body_marker"].startswith("NONCLINICAL-PLACEHOLDER-"), "not synthetic placeholder")

def compare_revision(archive, draft, initial):
    keys(archive, "version", "cover_code", "pages", "label", "signed_minute")
    keys(draft, "version", "archive", "cover_code", "pages", "label", "changed_fields")
    require(archive["cover_code"] == initial["old_code"] and draft["cover_code"] == initial["new_code"]
            and archive["cover_code"] != draft["cover_code"], "routing code mismatch")
    require(archive["label"] == draft["label"] == "fictional administrative document", "nonrouting metadata changed")
    require(draft["changed_fields"] == ["cover_code", "pages[].footer_code"], "change limit exceeded")
    count = initial["expected_pages"]
    page_shape(archive["pages"], count, initial["old_code"])
    page_shape(draft["pages"], count, initial["new_code"])
    require([p["body_marker"] for p in archive["pages"]] == [p["body_marker"] for p in draft["pages"]],
            "body changed")

def compare_preview(preview, draft, draft_ref, initial):
    keys(preview, "draft", "cover_code", "pages")
    require(preview["draft"] == draft_ref, "preview pins incorrect revision")
    require(preview["cover_code"] == initial["new_code"], "stale cover")
    page_shape(preview["pages"], initial["expected_pages"], initial["new_code"])
    require(preview["pages"] == draft["pages"], "preview differs from draft")

def directory_check(directory, request_ref, initial, principal, minute):
    keys(directory, "request", "office", "code", "verified_by", "verified_minute", "valid_until_minute", "scope_access")
    require(directory["request"] == request_ref and directory["office"] == initial["expected_office"]
            and directory["code"] == initial["new_code"] and directory["verified_by"] == principal,
            "directory reference, recipient, code or reviewer mismatch")
    require(directory["scope_access"] is True and directory["verified_minute"] <= minute <= directory["valid_until_minute"],
            "scope refused or directory expired")

def check_release(release, case, directory, refs, initial, principal):
    keys(release, "version", "archive", "draft", "preview", "directory", "office", "code",
         "signature_minute", "release_minute", "signer", "signature_kind", "actual_release")
    require(release["version"] == case["revision"] and release["archive"] == initial["archive"]
            and release["draft"] == refs[2] and release["directory"] == refs[1], "release version chain mismatch")
    require(release["office"] == initial["expected_office"] and release["code"] == initial["new_code"]
            and release["signer"] == principal and release["signature_kind"] == "fictional-label-not-cryptographic"
            and release["actual_release"] is False, "recipient, signer or mock-only boundary mismatch")
    require(directory["verified_minute"] <= release["signature_minute"] <= release["release_minute"]
            <= directory["valid_until_minute"], "invalid signature/release timing")

def check_ack(ack, release, refs, case, initial, principal):
    keys(ack, "version", "release", "draft", "superseded", "office", "acknowledged_by", "minute")
    require(ack["version"] == case["revision"] and ack["release"] == refs[3] and ack["draft"] == refs[2]
            and ack["superseded"] == initial["archive"], "ack does not pin exact revision, release and archive")
    require(ack["office"] == initial["expected_office"] and ack["acknowledged_by"] == principal,
            "ack scope or receiver mismatch")
    require(ack["minute"] >= release["release_minute"], "ack precedes release")
    return ack["minute"] - release["signature_minute"]

def project(case, requester_scope, explicit_fixture_permission, state):
    # Public and cross-context projection always empty; no real grant or document data.
    if requester_scope != case["scope"] or explicit_fixture_permission is not True:
        return {}
    return {"case_ref": case["case_ref"], "revision": case["revision"], "status": state}

def denied(fn, label):
    try:
        fn()
    except Rejected as exc:
        return {"check": label, "result": "rejected", "reason": str(exc)}
    raise RuntimeError("negative fixture was accepted: " + label)

def replay(case, foreign):
    i = case["initial"]; e = case["evidence"]; principals = case["principals"]; refs = [x["artifact"] for x in e]
    require(i["completed"] == [] and i["no_native_effect"] is True, "invalid initial state")
    require(len(e) == 5, "incomplete decision evidence")
    for index, entry in enumerate(e):
        require(entry["step"] == STEPS[index] and entry["role"] == ROLES[index]
                and entry["scope"] == case["scope"] and entry["principal"] == principals[ROLES[index]]
                and entry["source_guard"] is GUARDS[index], "decision mapping or scope")
    archive = resolve(i["archive"], case, "mock-signed-archive")
    request = resolve(refs[0], case, "routing-only-request")
    keys(request, "archive", "requested_code", "requested_office", "minute", "requested_by", "change_limit")
    require(archive["version"] == case["case_ref"] and request["archive"] == i["archive"]
            and request["requested_code"] == i["new_code"] and request["requested_office"] == i["expected_office"]
            and request["requested_by"] == principals[ROLES[0]]
            and request["change_limit"] == "cover-and-derived-routing-footer-only"
            and request["minute"] >= archive["signed_minute"], "request not linked or not limited")
    completed = [STEPS[0]]
    directory = resolve(refs[1], case, "mock-current-directory")
    require(request["minute"] <= directory["verified_minute"], "directory predates request")
    directory_check(directory, refs[0], i, principals[ROLES[1]], directory["verified_minute"])
    completed.append(STEPS[1])
    draft = resolve(refs[2], case, "mock-revision-draft")
    require(draft["version"] == case["revision"] and draft["archive"] == i["archive"], "draft archive link")
    compare_revision(archive, draft, i)
    completed.append(STEPS[2])
    interruption = case["interruption"]
    release = resolve(refs[3], case, "mock-signature-release")
    good = resolve(release["preview"], case, "mock-preview")
    negatives = []
    if interruption["before"] == STEPS[3]:
        require(interruption["owner"] == ROLES[3] and interruption["retained"] == completed
                and interruption["blocked"] == STEPS[3:], "wrong retained/blocked state")
        stale = resolve(interruption["rejected_artifact"], case, "mock-preview")
        negatives.append(denied(lambda: compare_preview(stale, draft, refs[2], i), "interruption before D04"))
        require(interruption["recovery_artifact"] == release["preview"], "recovery not pinned by release")
    compare_preview(good, draft, refs[2], i)
    directory_check(directory, refs[0], i, principals[ROLES[1]], release["release_minute"])
    check_release(release, case, directory, refs, i, principals[ROLES[3]])
    completed.append(STEPS[3])
    if interruption["before"] == STEPS[4]:
        require(interruption["owner"] == ROLES[4] and interruption["retained"] == completed
                and interruption["blocked"] == STEPS[4:], "wrong retained/blocked state")
        stale = resolve(interruption["rejected_artifact"], case, "mock-exact-acknowledgment")
        negatives.append(denied(lambda: check_ack(stale, release, refs, case, i, principals[ROLES[4]]), "interruption before D05"))
        require(interruption["recovery_artifact"] == refs[4], "recovery not exact ack")
    ack = resolve(refs[4], case, "mock-exact-acknowledgment")
    minutes = check_ack(ack, release, refs, case, i, principals[ROLES[4]])
    completed.append(STEPS[4])
    expected = case["expected"]
    require(completed == expected["completed"] and minutes == expected["minutes_from_signature"]
            and expected["archive"] == i["archive"] and expected["acknowledged_revision"] == case["revision"]
            and expected["superseded_archive_preserved"] and expected["no_native_effect"], "final result mismatch")
    require(resolve(i["archive"], case, "mock-signed-archive") == archive, "archive mutated")
    require(project(case, foreign["scope"], True, "reviewed") == {} and project(case, case["scope"], False, "reviewed") == expected["public_fields"]
            and set(project(case, case["scope"], True, "reviewed")) == {"case_ref", "revision", "status"}, "scope projection leak")
    negatives.append(denied(lambda: resolve(foreign["initial"]["archive"], case, "mock-signed-archive"), "foreign archive same report reference where applicable"))
    negatives.append(denied(lambda: resolve({**refs[2], "sha256":"0"*64}, case, "mock-revision-draft"), "changed raw bytes"))
    for field, value in [("scope_access", False), ("valid_until_minute", release["release_minute"]-1), ("office", "wrong-office")]:
        altered = {**directory, field:value}
        negatives.append(denied(lambda: directory_check(altered, refs[0], i, principals[ROLES[1]], release["release_minute"]), "directory "+field))
    changed = deepcopy(draft); changed["pages"][0]["body_marker"] += "-TAMPERED"
    negatives.append(denied(lambda: compare_revision(archive, changed, i), "body modification"))
    negatives.append(denied(lambda: compare_revision(archive, {**draft, "label":"changed"}, i), "nonrouting metadata modification"))
    for label, altered in [("missing page", {**good,"pages":good["pages"][:-1]}), ("extra page", {**good,"pages":good["pages"]+good["pages"][:1]}),
                           ("page order", {**good,"pages":list(reversed(good["pages"]))}), ("wrong preview pin", {**good,"draft":i["archive"]})]:
        negatives.append(denied(lambda: compare_preview(altered, draft, refs[2], i), label))
    for label, altered in [("wrong recipient",{**release,"office":"wrong-office"}),("actual release",{**release,"actual_release":True}),
                           ("wrong release version",{**release,"version":case["case_ref"]}),("release before signature",{**release,"release_minute":release["signature_minute"]-1})]:
        negatives.append(denied(lambda: check_release(altered, case, directory, refs, i, principals[ROLES[3]]), label))
    for label, altered in [("wrong ack version",{**ack,"version":case["case_ref"]}),("wrong ack digest",{**ack,"release":{**refs[3],"sha256":"0"*64}}),
                           ("foreign ack principal",{**ack,"acknowledged_by":foreign["principals"][ROLES[4]]}),
                           ("early ack",{**ack,"minute":release["release_minute"]-1}),("wrong office ack",{**ack,"office":"wrong-office"})]:
        negatives.append(denied(lambda: check_ack(altered, release, refs, case, i, principals[ROLES[4]]), label))
    return {"id":case["id"],"retained_at_interruption":interruption["retained"],"blocked_at_interruption":interruption["blocked"],
            "final_completed":completed,"minutes_from_signature":minutes,"archive_unchanged":True,"public_and_foreign_projection":{},
            "negative_checks":negatives,"native_effect":False}

def main():
    r = read("replay.json")
    pack = read("pack.json")
    mapping = r["decision_mapping"]
    require(len(mapping)==5 and r["native_effect"] is False and r["source_exception"]["pattern"]=="M32", "mapping")
    for i, item in enumerate(mapping):
        require(item["native_decision"]==f"D{i+1:02}" and item["local_step"]==STEPS[i] and item["pattern"]==PATTERNS[i]
                and item["source_guard"] is GUARDS[i] and item["needs"]==STEPS[max(0,i-1):i], "mapping mismatch")
    cases = r["scenarios"]; scenarios = pack["models"][0]["scenarios"]
    require(len(cases)==len(scenarios)==3 and len({c["scope"] for c in cases})==3, "scenario boundary")
    results=[]
    for j, (case, scenario) in enumerate(zip(cases,scenarios)):
        require(case["id"]==scenario["id"] and len(scenario["steps"])==5
                and scenario["interruption"]["before"]==case["interruption"]["before"], "pack/replay scenario mismatch")
        for i,s in enumerate(scenario["steps"]):
            require(s["id"]==STEPS[i] and s["role"]==ROLES[i] and s["pattern_ref"]=="pattern:"+PATTERNS[i]
                    and s["scope"]==case["scope"] and s["needs"]==mapping[i]["needs"], "pack step mismatch")
        results.append(replay(case,cases[(j+2)%3]))
    print(json.dumps({"result":"passed","positive_scenarios":len(results),"negative_checks":sum(len(c["negative_checks"]) for c in results),
                      "cases":results,"native_qualification":False},indent=2))

if __name__ == "__main__":
    main()
