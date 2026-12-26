"""Independent pinned JSON-only supplementary scenario review. No owner adapters."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import argparse
import json

ROOT = Path(__file__).resolve().parents[4]
MANIFEST = "workstreams/integration/role-admission/review-2026-12-24/I001-reviewed-role-manifest.json"
MANIFEST_PIN = "06e50d452e8a9673aa0d86b12e7329a324bc844cf21ccc41da0860aa392c8bbf"

# Explicit reviewer correlations. Never infer them from similar names.
CASES = {
    "R011": ("private-feedback", "feedback_fixture", "candidate_reference", "return-feedback"),
    "R012": ("individual-review", "feedback_fixture", "attempt_reference", "prepare-feedback"),
    "R013": ("private-contribution-review", "feedback_fixture", "reference", "prepare-feedback"),
    "R014": ("individual-feedback", "feedback_fixture", "reference", "prepare-feedback"),
    "R031": ("public-review", "review_fixture", None, "inspect"),
    "R032": ("recipient-review", "review_fixture", None, "inspect"),
    "R040": ("public-review", "review_fixture", None, "inspect"),
    "R050": ("recipient-review", "handoff_review", None, "review-offer"),
    "R085": ("receipt-only", "notice_review", None, "verify"),
    "R086": ("station-only", "station_review", None, "verify"),
    "R087": ("calendar-only", "calendar_review", None, "verify"),
    "R089": ("aggregate-only", "aggregate_review", None, "verify"),
    "R090": ("notice-only", "notice_review", None, "verify"),
    "R091": ("buyer-review", "handoff_review", None, "review-reply"),
    "R092": ("shift-review", "handoff_review", None, "review-visibility"),
}
HANDOFF_FIELDS = {
    "R050": {"paper_specification", "delivery_terms"},
    "R091": {"crate_numbers", "timing"},
    "R092": {"cart_ref", "hold_ref", "hold_status", "review_owner", "review_packet_ref", "review_ack_ref"},
}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def digest(obj):
    return sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()

def read_pinned(root, rel, pin):
    p = root / rel
    require(p.resolve().is_relative_to(root.resolve()) and p.is_file(), "Invalid pinned path")
    data = p.read_bytes()
    require(sha256(data).hexdigest() == pin, f"Pin mismatch: {rel}")
    return json.loads(data.decode("utf-8"))

def graph(scenario, admitted):
    """Local dependency/gate model, not execution of the role's actions."""
    steps = scenario["steps"]
    ids = [s["id"] for s in steps]
    require(len(ids) == len(set(ids)), "Duplicate steps")
    gate = scenario["interruption"]["before"]
    require(gate in ids, "Unknown gate")
    for s in steps:
        require(set(s["needs"]) <= set(ids) and s["id"] not in s["needs"], "Invalid dependency")
    pending = list(steps)
    visited = []
    while pending:
        ready = [s for s in pending if set(s["needs"]) <= set(visited)]
        require(bool(ready), "Cyclic graph")
        for s in ready:
            pending.remove(s)
            visited.append(s["id"])
    completed = []
    for step_id in visited:
        step = next(s for s in steps if s["id"] == step_id)
        if (step_id != gate or admitted) and set(step["needs"]) <= set(completed):
            completed.append(step_id)
    return {"completed": completed, "blocked": [s for s in visited if s not in completed]}

def feedback_allowed(f, ref_key, ref, scope, recipient, reviewed, revoked=False):
    return (reviewed is True and revoked is False and scope == f["scope"]
            and recipient == f["recipient"] and ref == f[ref_key]
            and f["scope"] != f["source_scope"] and ref["scope"] == f["source_scope"]
            and ref["revision"] == f["current_revision"] != f["withdrawn_revision"]
            and ref["fictional"] is True and ref["reviewed"] is True and f["native_effect"] is False)

def projection(f, req, assignment, revoked=False):
    if revoked or not isinstance(req, dict):
        return {}
    scope_key = "scope" if assignment == "R032" else "intended_scope"
    field_key = "fields" if assignment == "R040" else "requested_fields"
    fields = req.get(field_key)
    if (req.get(scope_key) != f["scope"] or not isinstance(fields, list)
        or not fields or any(not isinstance(i,str) for i in fields)
        or len(fields) != len(set(fields)) or set(fields) != set(f["row"])):
        return {}
    if assignment == "R031" and req.get("actual_publish") is not False:
        return {}
    if assignment == "R032" and (req.get("recipient") != f["recipient"] or req.get("channel_ref") != f["channel_ref"]
                                 or req.get("audience") != "private" or req.get("actual_send") is not False):
        return {}
    # No permissive interpretation of unknown request fields.
    if set(req) != set(f["valid_request"]):
        return {}
    return deepcopy(f["row"])

def handoff(f, assignment, candidate, scope, recipient, reviewed, revoked=False):
    if (reviewed is not True or revoked or scope != f["scope"] or recipient != f["recipient"]
        or f["scope"] == f["source_scope"] or f["classification"] != "fictional_simulation"
        or f["native_effect"] is not False or f["public_release_authorized"] is not False
        or (assignment == "R092" and f["release_authorized"] is not False)
        or set(candidate) != HANDOFF_FIELDS[assignment] or digest(candidate) != digest(f["candidate"])):
        return {}
    return deepcopy(candidate)

def receipt_expected(f, assignment):
    c = f["candidate"]
    if assignment == "R085":
        return {"scope": f["scope"], "revision": f["revision"], "event": c["event"], "fictional": True}
    keys = {"R086": ("scope","station","excerpt_ref","revision"),
            "R087": ("scope","revision"), "R089": ("scope","revision"),
            "R090": ("scope","occurrence","revision","reservation_ref")}[assignment]
    result = {k: c[k] for k in keys}
    result["fictional"] = True
    if assignment == "R087":
        result.update({k: c["public_slot"][k] for k in ("slot_ref","start","end")})
    if assignment == "R089":
        result["aggregate_sha256"] = digest(c["aggregate"])
    if assignment == "R090":
        result["notice_sha256"] = digest(c["notice"])
    return result

def receipt_matches(f, assignment, receipt):
    expected = receipt_expected(f, assignment)
    if assignment == "R085":
        minute = receipt.get("verified_minute")
        if type(minute) is not int or minute < f["received_minute"]:
            return False
        expected["verified_minute"] = minute
    return receipt == expected and receipt.get("fictional") is True and type(receipt.get("revision")) is int

def verify_case(assignment, f, scenario):
    _, fixture, ref_key, gate = CASES[assignment]
    require(scenario["classification"] == "fictional_simulation", "Nonfictional scenario")
    require(scenario["interruption"]["before"] == gate, "Gate differs")
    before, after = graph(scenario, False), graph(scenario, True)
    if fixture == "feedback_fixture":
        ref = f[ref_key]
        check = lambda x=ref, scope=f["scope"], recipient=f["recipient"], reviewed=True, revoked=False: feedback_allowed(f, ref_key, x, scope, recipient, reviewed, revoked)
        require(check(), "Current reference failed")
        require(not check({**ref, "revision": f["withdrawn_revision"]}), "Withdrawn reference accepted")
        require(not check({**ref, "scope": "foreign"}) and not check({**ref, "reviewed": False}) and not check({**ref, "fictional": False}), "Invalid reference accepted")
        require(not check(scope="foreign") and not check(recipient="foreign") and not check(reviewed=False) and not check(revoked=True), "Invalid feedback scope accepted")
        require(before == {"completed":f["expected_before"],"blocked":f["expected_blocked"]} and after == {"completed":f["expected_after"],"blocked":[]}, "Feedback graph mismatch")
        checks = ["current-reference", "withdrawn-revision-denied", "wrong-scope-denied", "wrong-recipient-denied", "unreviewed-denied", "revoked-denied"]
    elif fixture == "review_fixture":
        req = f["valid_request"]
        require(projection(f, req, assignment) == f["row"] and not projection(f, f["invalid_request"], assignment), "Projection mismatch")
        require(not projection(f, req, assignment, True), "Revoked projection")
        scope_key = "scope" if assignment == "R032" else "intended_scope"
        field_key = "fields" if assignment == "R040" else "requested_fields"
        require(not projection(f, {**req, scope_key:"foreign"}, assignment), "Wrong scope accepted")
        require(not projection(f, {**req, field_key:req[field_key]+["private-unlisted"]}, assignment), "Private field accepted")
        if assignment == "R032":
            require(not projection(f,{**req,"recipient":"foreign"},assignment) and not projection(f,{**req,"audience":"public"},assignment) and not projection(f,{**req,"actual_send":True},assignment), "Wrong audience or native send")
        if assignment == "R031":
            require(not projection(f,{**req,"actual_publish":True},assignment), "Native publish accepted")
        require(before == f["expected_before"] and after == {k:v for k,v in f["expected_after"].items() if k!="native_effect"} and f["expected_after"]["native_effect"] is False, "Projection graph mismatch")
        checks = ["exact-projection", "invalid-request-denied", "scope-denied", "private-field-denied", "revoked-denied"]
    elif fixture == "handoff_review":
        c = f["candidate"]
        check = lambda candidate=c,scope=f["scope"],recipient=f["recipient"],reviewed=True,revoked=False: handoff(f,assignment,candidate,scope,recipient,reviewed,revoked)
        require(check() == f["expected_reviewed_projection"] == c, "Handoff projection mismatch")
        require(not check(scope="foreign") and not check(recipient="foreign") and not check(reviewed=False) and not check(revoked=True), "Unreviewed or wrong handoff")
        require(not check(candidate={**c,"unlisted-private":"fictional"}) and not check(candidate={**c,next(iter(c)):"modified"}), "Modified handoff")
        require(before == f["expected_before_review"] and after == f["expected_after_review"], "Handoff graph mismatch")
        checks = ["exact-handoff", "unreviewed-denied", "wrong-recipient-denied", "scope-denied", "revoked-denied", "changed-content-denied"]
    else:
        require(f["classification"] == "fictional_simulation", "Nonfictional receipt")
        replacement = f["replacement_receipt"]
        require(not receipt_matches(f, assignment, f["initial_receipt"]) and receipt_matches(f, assignment, replacement), "Receipt mismatch")
        for k,v in replacement.items():
            if k != "verified_minute":
                require(not receipt_matches(f, assignment, {**replacement,k:False if k=="fictional" else "wrong"}), f"Wrong receipt {k} accepted")
        if assignment == "R085":
            require(replacement["verified_minute"] - f["received_minute"] == f["expected_elapsed_minutes"], "Elapsed time differs")
            require(not receipt_matches(f,assignment,{**replacement,"verified_minute":f["received_minute"]-1}), "Earlier receipt accepted")
        require(before == {"completed":["inspect"],"blocked":["verify"]} and after == {"completed":["inspect","verify"],"blocked":[]}, "Receipt graph mismatch")
        checks = ["initial-receipt-denied", "exact-replacement", "wrong-field-denied", "nonfictional-denied"]
    return {"checks":checks,"before":before,"after":after,"native_effect":False,"admission":"blocked"}

def review(root=ROOT):
    manifest = read_pinned(root, MANIFEST, MANIFEST_PIN)
    pinned = {}
    manual = {}
    for row in manifest["roles"]:
        assignment = row["assignment"]
        pack = read_pinned(root, row["path"]+"/pack.json", row["pack_sha256"])
        read_pinned(root, row["path"]+"/bindings.json", row["bindings_sha256"])
        pinned[assignment] = True
        for c in row["supplementary_replay_correlation"]:
            if c["status"] != "manual_correlation_required":
                continue
            name, key, _, _ = CASES[assignment]
            require(c["scenario"]==name and c["unlabelled_possible_reference"]==[key], "Correlation mismatch")
            require(assignment not in manual, "Duplicate correlation")
            replay = read_pinned(root, row["path"]+"/replay.json", row["replay_artifact_sha256"])
            require(replay["classification"]=="fictional_simulation" and replay["assignment"]==assignment, "Replay classification differs")
            matches = [(m["id"], s) for m in pack["models"] for s in m["scenarios"] if s["id"]==name]
            require(len(matches)==1, "Ambiguous scenario")
            model, scenario = matches[0]
            manual[assignment] = {"scenario":name, "model":model, "replay_key":key,
                                  "pack_sha256":row["pack_sha256"], "replay_sha256":row["replay_artifact_sha256"],
                                  **verify_case(assignment,replay[key],scenario)}
    require(set(manual)==set(CASES) and len(pinned)==100, "Review coverage differs")
    return {"format":"orkestra.i001.supplementary-local-review/1.0",
            "review_date":"2026-12-25", "source_manifest_sha256":MANIFEST_PIN,
            "role_pack_and_binding_pairs_verified":len(pinned), "supplementary_correlations_resolved_locally":len(manual),
            "previously_correlated_not_behaviorally_rerun":26,
            "remaining_manual_correlation_gaps":0,
            "scope":"Independent JSON-only exact correlation and selected fixture boundary checks; not contributor code execution or full scenario replay.",
            "admitted":0,"native_qualified":0,"native_effect":False,"release_admission":"blocked",
            "cases":manual}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo",type=Path,default=ROOT)
    arguments = parser.parse_args()
    print(json.dumps(review(arguments.repo.resolve()),indent=2,ensure_ascii=False,sort_keys=True))
