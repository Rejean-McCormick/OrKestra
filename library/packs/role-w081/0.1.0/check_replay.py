"""R081 local fixture assertions only. No workflow executor, adapter, permissions or effects."""
from copy import deepcopy
import hashlib
from pathlib import Path
import json

ROOT = Path(__file__).parent
STEPS = ["step-01", "step-02", "step-03", "step-04", "step-05", "step-06"]


def scoped(record, case, owner, revision):
    return (
        record.get("fictional") is True
        and record.get("scope") == case["scope"]
        and record.get("item") == case["item"]
        and record.get("owner") == owner
        and type(record.get("revision")) is int
        and record["revision"] == revision
    )


def tally(groups):
    """Fixture-only disjoint histogram of credential frequency, not a headcount."""
    if not isinstance(groups, list) or not groups:
        return None
    if any(type(g.get("keys")) is not int or g["keys"] <= 0 or
           type(g.get("events_per_key")) is not int or g["events_per_key"] <= 0
           for g in groups):
        return None
    return {"events": sum(g["keys"] * g["events_per_key"] for g in groups),
            "keys": sum(g["keys"] for g in groups)}


def fixture_state(case, *, recovered):
    """Evaluate the six fixed W081 checkpoints, comparing explicit fixture records."""
    completed = []
    candidate = None
    traceable = 0
    release = case["release"]
    gate = case["aggregate_v1"]
    consent = case["witness_v1"]
    recovery = case["recovery"]
    affected = case["interruption"]["affected_step"]
    units = case["expected_units"]
    date = case["event_date"]
    gate_revision = 2 if affected == "step-02" else 1
    consent_revision = 2 if affected == "step-03" else 1

    if (scoped(release, case, "journalist", 1) and release.get("id") == "release"
            and release.get("date") == date and release.get("edition")
            and type(release.get("count")) is int and release["count"] >= 0
            and release.get("unit") and release.get("wording")
            and release.get("rights") == "fixture_reference_only"):
        completed.append("step-01")

    initial_gate_valid = (
        scoped(gate, case, "box-office-manager", 1)
        and gate.get("id") == "gate-export"
        and gate.get("disjoint_fixture_groups") is True
        and gate.get("export_date") == date
        and tally(gate.get("groups")) == gate.get("counts")
        and [gate.get("unit"), gate.get("key_unit")] == units
        and gate.get("key_definition") == "Distinct credential codes within event scope; not persons"
        and gate.get("event_definition") == "Eligible successful entry/check-in events including re-entry"
    )
    valid_gate = initial_gate_valid
    if affected == "step-02":
        original_gate = gate
        gate = recovery
        desired = [g for g in original_gate["groups"] if g["kind"] == "event" and g["period"] == date]
        excluded = [g for g in original_gate["groups"] if g not in desired]
        excluded_counts = tally(excluded)
        valid_gate = (
            recovered and initial_gate_valid and scoped(gate, case, "box-office-manager", 2)
            and gate.get("id") == "gate-export" and gate.get("reviewed") is True
            and gate.get("replaces_revision") == 1
            and gate.get("groups") == desired and bool(excluded_counts)
            and gate.get("excluded_events") == excluded_counts["events"]
            and gate.get("excluded_keys") == excluded_counts["keys"]
            and gate.get("counts") == tally(desired)
            and original_gate["counts"]["events"] == gate["counts"]["events"] + gate["excluded_events"]
            and original_gate["counts"]["keys"] == gate["counts"]["keys"] + gate["excluded_keys"]
        )
    valid_gate = (valid_gate and gate.get("included_period") == date
                  and gate.get("export_date") == date and gate.get("disjoint_fixture_groups") is True
                  and all(g["kind"] == "event" and g["period"] == date for g in gate.get("groups", []))
                  and [gate.get("unit"), gate.get("key_unit")] == units
                  and gate.get("key_definition") == "Distinct credential codes within event scope; not persons"
                  and gate.get("event_definition") == "Eligible successful entry/check-in events including re-entry")
    if "step-01" in completed and valid_gate:
        completed.append("step-02")

    initial_consent_valid = (
        scoped(consent, case, "journalist", 1) and consent.get("id") == "consent-note"
        and consent.get("date") == date and consent.get("allowed") is True
        and type(consent.get("entries")) is int and consent["entries"] >= 2
        and consent.get("returns") == consent["entries"] - 1
        and consent.get("allowed_text") == "One credential was used for repeat entry (fictional paraphrase)."
        and consent.get("rights") == "fictional_paraphrase_only"
    )
    valid_consent = initial_consent_valid
    if affected == "step-03":
        consent = recovery
        valid_consent = (
            recovered and initial_consent_valid and scoped(consent, case, "journalist", 2)
            and consent.get("id") == "consent-note" and consent.get("date") == date
            and consent.get("reviewed") is True and consent.get("revoked_revision") == 1
            and consent.get("allowed") is False and consent.get("allowed_text") is None
        )
    if "step-01" in completed and valid_consent:
        completed.append("step-03")

    if set(completed) == set(STEPS[:3]):
        # Independently derive the two traceable structured claims from correct version + fields.
        counts = gate["counts"]
        claims = [
            {"value": counts[field], "unit": unit, "source": "gate-export",
             "revision": gate_revision, "source_field": field}
            for field, unit in zip(("events", "keys"), units)
        ]
        draft = case["draft"]
        proposed = draft.get("proposed_public", {})
        # Exact allowlist plus generated count/limitation strings; no free-form private evidence.
        # The subject is fictional fixture display text, tied to the fixed release issuer.
        subject = release["issuer"].removeprefix("Fictional ").removesuffix(" press desk")
        expected_projection = {
            "subject": subject, "event_date": date,
            "headline": f"{subject}: {counts['events']} {units[0]} on {counts['keys']} {units[1]}",
            "counts": [{"value": claim["value"], "unit": claim["unit"]} for claim in claims],
            "count_source": f"Fictional box office aggregate, edition {gate_revision}",
            "headcount": "unknown", "limitation": "Credentials and repeat entries are not unique people."
        }
        if consent["allowed"]:
            expected_projection["witness_illustration"] = consent["allowed_text"]
        if (scoped(draft, case, "journalist", 1) and draft.get("id") == "draft"
                and draft.get("guard_reviewed") is True
                and draft.get("aggregate_revision") == gate_revision
                and draft.get("consent_revision") == consent_revision
                and draft.get("claims") == claims and "headcount" in draft and draft["headcount"] is None
                and proposed == expected_projection):
            completed.append("step-04")
            editor = case["editor_review"]
            if (scoped(editor, case, "copy-editor", 1) and editor.get("id") == "second-reading"
                    and editor.get("guard_reviewed") is True and editor.get("draft_revision") == 1
                    and editor.get("aggregate_revision") == gate_revision
                    and editor.get("consent_revision") == consent_revision
                    and editor.get("verified_claims") == claims
                    and editor.get("quote_check") == ("allowed_paraphrase" if consent["allowed"] else "omitted_after_withdrawal")):
                completed.append("step-05")
                preview = case["candidate"]
                if (scoped(preview, case, "copy-editor", 1) and preview.get("id") == "publication-preview"
                        and preview.get("guard_reviewed") is True and preview.get("draft_revision") == 1
                        and preview.get("review_revision") == 1
                        and preview.get("public_release_authorized") is False
                        and "native_receipt" in preview and preview["native_receipt"] is None
                        and preview.get("projection") == expected_projection):
                    completed.append("step-06")
                    candidate = deepcopy(expected_projection)
                    traceable = len(claims)
    return {"completed": sorted(completed), "blocked": sorted(set(STEPS) - set(completed)),
            "candidate": candidate, "traceable_claim_count": traceable,
            "native_effect": False, "public_release_authorized": False}


def desk_state(f, ref):
    expected = {"scope": f["scope"], "revision": f["current_revision"], "fictional": True,
                "rights": "fixture_preview_only", "candidate_id": f["candidate_id"],
                "audience": f["audience"], "projection_sha256": f["current_projection_sha256"]}
    return "candidate_receipt_preview_only" if ref == expected and f["native_receipt"] is None else "blocked"


def main():
    p = json.loads((ROOT / "pack.json").read_text())
    r = json.loads((ROOT / "replay.json").read_text())
    model = p["models"][0]
    scenario_index = {s["id"]: s for s in model["scenarios"]}
    mapping = {m["local_step"]: m for m in r["decision_mapping"]}
    checks = 0
    results = []

    def check(condition, label):
        nonlocal checks
        if not condition:
            raise AssertionError(label)
        checks += 1

    check(set(mapping) == set(STEPS), "source decision mapping")
    check([mapping[s]["native_decision"] for s in STEPS] == ["D01", "D02", "D03", "D04", "D05", "D06"], "native IDs")
    check([mapping[s]["source_guard"] for s in STEPS] == [False, False, False, True, True, True], "source guards")
    check(set(scenario_index) == {s["scenario"] for s in r["scenarios"]}, "fixture coverage")
    check(r["source_exception"]["pattern"] == "M38" and r["source_exception"]["before"] == "step-04", "source exception")
    for f in r["scenarios"]:
        sid = f["scenario"]
        s = scenario_index[sid]
        for step in s["steps"]:
            m = mapping[step["id"]]
            check(step["pattern_ref"] == "pattern:" + m["pattern"] and step["needs"] == m["needs"],
                  sid + " pattern/dependencies " + step["id"])
        check(s["interruption"]["before"] == f["interruption"]["before"] == "step-04"
              and s["interruption"]["owner"] == f["interruption"]["owner"], sid + " exception mapping")
        before = fixture_state(f, recovered=False)
        after = fixture_state(f, recovered=True)
        check(before["completed"] == f["expected_before_recovery"]["retained"], sid + " retained independent branch")
        check(before["blocked"] == f["expected_before_recovery"]["blocked"] and before["candidate"] is None,
              sid + " pre-recovery hold")
        check(after["completed"] == STEPS and not after["blocked"], sid + " full fixture replay")
        check(after["traceable_claim_count"] == f["expected_after_recovery"]["traceable_claim_count"] == 2, sid + " measure")
        check(after["candidate"] == f["candidate"]["projection"] and not after["native_effect"]
              and not after["public_release_authorized"], sid + " candidate no effect")
        check(set(after["candidate"]) <= set(r["projection"]["allowed_candidate_fields"])
              and not set(after["candidate"]) & set(r["projection"]["private_fields"])
              and "SYNTHETIC_RESTRICTED" not in json.dumps(after["candidate"]), sid + " private omission")
        # Mutation tests: each bad current-version, scope, role or evidence blocks release.
        mutations = [
            ("release", "scope", "unrelated-scope"), ("release", "item", "wrong-event"),
            ("release", "revision", 2), ("release", "fictional", False),
            ("aggregate_v1", "counts", {"events": 999, "keys": 1}),
            ("aggregate_v1", "key_definition", "unique people"), ("aggregate_v1", "unit", "people"),
            ("recovery", "scope", "unrelated-scope"), ("recovery", "item", "wrong-event"),
            ("recovery", "revision", 1), ("recovery", "reviewed", False),
            ("recovery", "owner", "copy-editor"), ("witness_v1", "allowed", False),
            ("draft", "guard_reviewed", False), ("draft", "aggregate_revision", 999),
            ("draft", "consent_revision", 999), ("draft", "headcount", 123),
            ("editor_review", "guard_reviewed", False), ("editor_review", "owner", "journalist"),
            ("editor_review", "draft_revision", 0), ("editor_review", "verified_claims", []),
            ("candidate", "guard_reviewed", False), ("candidate", "public_release_authorized", True),
            ("candidate", "native_receipt", "forged"),
        ]
        if f["interruption"]["affected_step"] == "step-02":
            mutations += [("recovery", "excluded_events", 0), ("recovery", "groups", f["aggregate_v1"]["groups"])]
        else:
            mutations += [("recovery", "allowed", True), ("recovery", "allowed_text", "Revoked material")]
        for key, field, val in mutations:
            mutant = deepcopy(f)
            mutant[key][field] = val
            check(fixture_state(mutant, recovered=True)["candidate"] is None, f"{sid} rejects {key}.{field}")
        mutant = deepcopy(f)
        mutant["candidate"]["projection"]["ticket_code"] = "SYNTHETIC_PRIVATE"
        check(fixture_state(mutant, recovered=True)["candidate"] is None, sid + " private field injection")
        mutant = deepcopy(f)
        mutant["draft"]["claims"][0]["unit"] = "people"
        check(fixture_state(mutant, recovered=True)["candidate"] is None, sid + " wrong claim unit")
        mutant = deepcopy(f)
        mutant["draft"]["claims"][0]["revision"] = 999
        check(fixture_state(mutant, recovered=True)["candidate"] is None, sid + " stale claim revision")
        results.append({"scenario": sid, "before_recovery": before, "after_recovery": after})
    check("witness_illustration" not in results[2]["after_recovery"]["candidate"], "withdrawal suppresses paraphrase")
    # Reused model is not a shared private case: each case intentionally has a different scope and item.
    check(len({f["scope"] for f in r["scenarios"]}) == len(r["scenarios"]), "independent fixture scopes")
    cross = deepcopy(r["scenarios"][0])
    cross["recovery"] = deepcopy(r["scenarios"][1]["recovery"])
    check(fixture_state(cross, recovered=True)["candidate"] is None, "cross-context evidence denied")
    desk = r["desk_fixture"]
    check(p["models"][1]["scenarios"][0]["id"] == desk["scenario"], "desk fixture coverage")
    projection_hash = hashlib.sha256(json.dumps(results[1]["after_recovery"]["candidate"], sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()
    check(projection_hash == desk["current_projection_sha256"], "desk exact fictional candidate projection digest")
    check(desk_state(desk, desk["initial_reference"]) == desk["expected_before"], "stale desk reference")
    check(desk_state(desk, desk["replacement_reference"]) == desk["expected_after"], "fresh desk reference")
    for change in ({"scope": "fiction-a"}, {"rights": "native_release"}, {"fictional": False}, {"private_marker": "denied"}, {"projection_sha256": "0" * 64}, {"candidate_id": "unrelated"}, {"audience": "unrelated"}):
        check(desk_state(desk, {**desk["replacement_reference"], **change}) == "blocked", "desk rejects " + str(change))
    print(json.dumps({"assignment": "R081", "status": "pass", "fixture_checks": checks,
                      "scenarios": len(results) + 1, "results": results,
                      "desk_result": desk["expected_after"], "native_effect": False}, indent=2))


if __name__ == "__main__":
    main()
