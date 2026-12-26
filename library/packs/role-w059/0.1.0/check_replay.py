"""W059 evidence checks for fictional calendar fixtures, not a workflow engine.

No owner APIs, credentials, real permissions, writes or network calls.
"""
from copy import deepcopy
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).parent
ALLOWED_DATES = ("measurement", "installation", "opening")


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def chronological(*dates):
    try:
        times = [datetime.fromisoformat(d) for d in dates]
        return all(a < b for a, b in zip(times, times[1:]))
    except (ValueError, TypeError):
        return False


def fixture_projection(plan, receipt, *, scope, audience):
    """Demonstrate minimization, not a real authorization or publication."""
    if (plan.get("scope") != scope or receipt.get("scope") != scope
            or receipt.get("fictional") is not True or receipt.get("approved") is not True
            or receipt.get("plan_version") != plan.get("version")
            or receipt.get("plan_sha256") != digest(plan)
            or audience not in {"installation", "label"}
            or audience not in receipt.get("audiences", [])):
        return None
    return {key: plan[key] for key in ALLOWED_DATES}


def replay_fixture(scenario, fixture, *, recovered=False):
    scope = fixture["scope"]
    initial = fixture["initial"]
    old = initial["calendar"][0]["installation"]
    current_tasks = initial["tasks"]
    current_plan = initial["calendar"][0]["version"]
    steps = {step["id"]: step for step in scenario["steps"]}
    ev = fixture["evidence"]
    done = set()
    projection = None
    reason = {}
    initial_ids = {task["id"] for task in current_tasks}

    def eligible(sid):
        step, item = steps[sid], ev[sid]
        return (set(step["needs"]) <= done and item.get("scope") == scope
                and step["scope"] == scope + "-project-private"
                and item.get("actor") == step["role"]
                and item.get("version") == "fixture-v1" and item.get("fictional") is True)

    def check(sid, result):
        if eligible(sid) and result:
            done.add(sid)
        else:
            reason[sid] = "missing, stale, mismatched or blocked fixture evidence"

    data = {sid: item["data"] for sid, item in ev.items()}
    handover, crew, printing, scheduling, signoff, calendar = [data[f"step-{i:02}"] for i in range(1, 7)]
    affected = handover["affected_tasks"]
    check("step-01", chronological(handover["old_handover"], handover["new_handover"])
          and affected == current_tasks and len(initial_ids) == len(current_tasks)
          and all(t["scope"] == scope and t["installation_ref"] == old for t in affected)
          and {t["team"] for t in affected} == {"installation", "label"})
    check("step-02", crew["confirmed"] is True and bool(crew["crew_slot"])
          and chronological(handover["new_handover"], crew["measurement"], crew["installation"]))
    original_slot = printing["reservation"]
    check("step-03", printing["supplier_response_verified"] is True
          and original_slot["scope"] == scope and original_slot["revision"] == 1
          and original_slot["status"] == "reserved"
          and chronological(original_slot["cutoff"], original_slot["ready"]))
    # The D03 historical observation is retained, but its withdrawn slot cannot feed D04.
    interruption = fixture["interruption"]
    replacement = interruption["recovery_evidence"]
    plan = scheduling["plan"]
    replacement_valid = (
        recovered and interruption["before"] == "step-04"
        and interruption["owner"] == "label-designer"
        and interruption["withdrawn_slot"] == original_slot["id"]
        and replacement["replaces"] == original_slot["id"]
        and replacement["id"] != original_slot["id"]
        and replacement["verified_by"] == "label-designer"
        and replacement["scope"] == scope and replacement["revision"] == 2
        and replacement["status"] == "reserved"
        and plan["scope"] == scope and plan["version"] == "plan-v2"
        and plan["measurement"] == crew["measurement"] and plan["installation"] == crew["installation"]
        and plan["slot"] == replacement["id"]
        and plan["submission_cutoff"] == replacement["cutoff"]
        and plan["production_ready"] == replacement["ready"]
        and scheduling["plan_sha256"] == digest(plan)
        and chronological(handover["new_handover"], plan["measurement"], replacement["cutoff"],
                          replacement["ready"], plan["installation"], plan["opening"]))
    check("step-04", replacement_valid)
    confirmations = signoff["confirmations"]
    expected = {("installation", "installation-lead"), ("label", "label-designer")}
    check("step-05", len(confirmations) == 2
          and {(r["team"], r["actor"]) for r in confirmations} == expected
          and all(r["scope"] == scope and r["accepted"] is True
                  and r["plan_version"] == plan["version"] and r["plan_sha256"] == digest(plan)
                  for r in confirmations))
    records, tasks = calendar["calendar"], calendar["tasks"]
    active = [r for r in records if r["status"] == "current"]
    superseded = [r for r in records if r["status"] == "superseded"]
    expected_old = dict(initial["calendar"][0], status="superseded")
    # Exact task identity, team and scope survive; only the installation reference changes.
    revised_tasks = {t["id"]: dict(t, installation_ref=plan["installation"]) for t in initial["tasks"]}
    candidate_projection = fixture_projection(plan, calendar["fixture_receipt"], scope=scope, audience="installation")
    check("step-06", active == [dict(plan, status="current")] and superseded == [expected_old]
          and len(records) == 2 and len(tasks) == len(revised_tasks)
          and {t["id"]: t for t in tasks} == revised_tasks and candidate_projection is not None)
    if "step-06" in done:
        current_tasks, current_plan, projection = tasks, plan["version"], candidate_projection
    stale_count = sum(t["installation_ref"] == old for t in current_tasks)
    return {"completed": sorted(done), "blocked": sorted(set(steps) - done),
            "stale_task_count": stale_count, "current_plan": current_plan,
            "team_projection": projection, "reasons": reason, "native_effect": False,
            "actual_permission_granted": False, "public_release_authorized": False}


def main():
    pack = json.loads((ROOT / "pack.json").read_text())
    replay = json.loads((ROOT / "replay.json").read_text())
    scenarios = {s["id"]: s for s in pack["models"][0]["scenarios"]}
    mapping = {m["local_step"]: m for m in replay["decision_mapping"]}
    expected_source = [("D01", "M04", False), ("D02", "M12", False), ("D03", "M13", True),
                       ("D04", "M29", False), ("D05", "M07", True), ("D06", "M48", True)]
    assert [(m["native_decision"], m["pattern"], m["source_guard"]) for m in mapping.values()] == expected_source
    assert replay["source_exception"]["native_before"] == "D04" and replay["source_exception"]["pattern"] == "M06"
    assert set(scenarios) == {f["scenario"] for f in replay["scenarios"]}
    assert len({f["scope"] for f in replay["scenarios"]}) == len(scenarios)
    checks = 4
    results = []
    for f in replay["scenarios"]:
        s = scenarios[f["scenario"]]
        for st in s["steps"]:
            m = mapping[st["id"]]
            assert st["pattern_ref"] == "pattern:" + m["pattern"] and st["needs"] == m["needs"]
            assert st["role"] == m["actor"].lower().replace(" ", "-")
            checks += 2
        before, after = replay_fixture(s, f), replay_fixture(s, f, recovered=True)
        expected_before, expected_after = f["expected_before_recovery"], f["expected_after_recovery"]
        assert before["completed"] == expected_before["retained"]
        assert all(before[k] == expected_before[k] for k in ("blocked", "stale_task_count", "team_projection"))
        assert all(after[k] == expected_after[k] for k in ("completed", "blocked", "stale_task_count", "current_plan", "team_projection"))
        assert set(before["completed"]) <= set(after["completed"])
        assert not after["native_effect"] and not after["actual_permission_granted"] and not after["public_release_authorized"]
        checks += 5

        def negative(change, blocked, retain=()):
            nonlocal checks
            bad = deepcopy(f)
            change(bad)
            result = replay_fixture(s, bad, recovered=True)
            assert blocked in result["blocked"] and set(retain) <= set(result["completed"])
            assert result["team_projection"] is None and result["stale_task_count"] == before["stale_task_count"]
            checks += 1

        def item(b, sid):
            return b["evidence"][sid]["data"]

        for field, val in (("scope", "alien-scope"), ("version", "withdrawn"), ("actor", "project-manager"), ("fictional", False)):
            negative(lambda b: b["evidence"]["step-03"].update({field: val}), "step-03", ["step-02"])
        negative(lambda b: item(b, "step-03").update(supplier_response_verified=False), "step-03", ["step-02"])
        for field, val in (("scope", "alien-scope"), ("revision", 1), ("status", "withdrawn"),
                           ("verified_by", "project-manager"), ("cutoff", "2030-01-01T00:00"), ("id", f["interruption"]["withdrawn_slot"])):
            negative(lambda b: b["interruption"]["recovery_evidence"].update({field: val}), "step-04", ["step-02"])
        for field, val in (("accepted", False), ("plan_version", "plan-v1"), ("plan_sha256", "0"*64), ("scope", "alien-scope"), ("actor", "project-manager")):
            negative(lambda b: item(b, "step-05")["confirmations"][1].update({field: val}), "step-05", ["step-02", "step-04"])
        negative(lambda b: item(b, "step-05")["confirmations"].pop(), "step-05", ["step-04"])
        negative(lambda b: item(b, "step-06")["tasks"][0].update(installation_ref=f["initial"]["calendar"][0]["installation"]), "step-06", ["step-05"])
        negative(lambda b: item(b, "step-06")["tasks"].pop(), "step-06", ["step-05"])
        negative(lambda b: item(b, "step-06")["calendar"][0].update(status="current"), "step-06", ["step-05"])
        for field, val in (("scope", "alien-scope"), ("approved", False), ("plan_version", "plan-v1"), ("plan_sha256", "0"*64), ("fictional", False), ("audiences", [])):
            negative(lambda b: item(b, "step-06")["fixture_receipt"].update({field: val}), "step-06", ["step-05"])
        plan = item(f, "step-04")["plan"]
        receipt = item(f, "step-06")["fixture_receipt"]
        assert fixture_projection(plan, receipt, scope=f["scope"], audience="label") == after["team_projection"]
        assert fixture_projection(plan, receipt, scope=f["scope"], audience="visitor") is None
        assert fixture_projection(plan, receipt, scope="alien-scope", audience="installation") is None
        assert set(after["team_projection"]) == set(ALLOWED_DATES)
        assert not set(replay["projection"]["private_fields"]) & set(after["team_projection"])
        checks += 5
        results.append({"scenario": f["scenario"], "scope": f["scope"], "before_recovery": before, "after_recovery": after})
    # Evidence from another genuine fixture is still denied.
    a, b = replay["scenarios"][:2]
    foreign = deepcopy(a)
    foreign["evidence"]["step-03"] = deepcopy(b["evidence"]["step-03"])
    assert "step-03" in replay_fixture(scenarios[a["scenario"]], foreign, recovered=True)["blocked"]
    checks += 1
    print(json.dumps({"assignment": "R059", "fixture_checks": checks, "scenarios": len(results),
                      "status": "pass", "native_effect": False, "results": results}, indent=2))


if __name__ == "__main__":
    main()
