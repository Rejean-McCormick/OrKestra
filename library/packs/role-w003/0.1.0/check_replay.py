"""Manually invoked R003 fixture assertions only; no runtime, owner calls or real grants."""
import json
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).parent
INVITEES = ["first-visitor", "second-visitor"]
ACK_ACTORS = {"host", *INVITEES}
STEPS = [f"step-{i:02}" for i in range(1, 7)]


def interval(value):
    return (isinstance(value, list) and len(value) == 2
            and all(type(x) is int for x in value) and 0 <= value[0] < value[1])


def covered_minutes(window, intervals):
    """Union of half-open intervals clipped to the agreed break (no double count)."""
    assert interval(window) and all(interval(x) for x in intervals)
    lo, hi = window
    segments = sorted((max(lo, a), min(hi, b)) for a, b in intervals)
    total, end = 0, lo
    for a, b in segments:
        if b > max(a, end):
            total += b - max(a, end)
            end = b
    return total


def ack(row, actor, scope, revision):
    return (row.get("actor") == actor and row.get("scope") == scope
            and row.get("revision") == revision and row.get("accepted") is True)


def acks(rows, scope, revision):
    return (len(rows) == len(ACK_ACTORS) and {x.get("actor") for x in rows} == ACK_ACTORS
            and all(ack(x, x["actor"], scope, revision) for x in rows))


def replay(scenario, fixture, mapping, phase):
    """Check a recorded snapshot, not a workflow session executor."""
    scope = fixture["scope"]
    recovery = fixture["recovery"]
    if phase == "initial":
        evidence = fixture["evidence_before_interruption"]
    elif phase == "held":
        evidence = fixture["interruption"]["held_evidence"]
    else:
        evidence = fixture["evidence"]
    expected_revisions = {step: 1 for step in STEPS}
    if phase == "recovered":
        expected_revisions.update({s: 2 for s in STEPS[3:]})
        expected_revisions["step-03"] = recovery["late_evidence_revision"]
    completed, payloads = [], {}
    for step in scenario["steps"]:
        key = step["id"]
        guard = mapping[key]["source_guard"]
        e = evidence.get(key, {})
        if (not set(step["needs"]) <= set(completed) or step["scope"] != scope
                or e.get("scope") != scope or e.get("fictional") is not True
                or e.get("actor") != step["role"] or e.get("revision") != expected_revisions[key]
                or (guard and e.get("confirmed") is not True)):
            continue
        p = e.get("payload", {})
        if key == "step-01":
            valid = (p.get("invitees") == INVITEES and bool(p.get("activity"))
                     and p.get("requested") == fixture["initial"]["requested"]
                     and interval(p["requested"]) and ack(p.get("host_ack", {}), "host", scope, 1))
        elif key in ("step-02", "step-03"):
            valid = (p.get("visitor") == step["role"] and p.get("visitor") in payloads["step-01"]["invitees"]
                     and p.get("withdrawn") is False and interval(p.get("interval")))
        elif key == "step-04":
            # No pre-interruption D04 acceptance; require explicit new plan and scope-bound consent.
            if phase != "recovered":
                continue
            early, late = (payloads[s]["interval"] for s in ("step-02", "step-03"))
            win = p.get("interval")
            original = payloads["step-01"]["requested"]
            valid = (recovery.get("scope") == scope and recovery.get("accepted") is True
                     and recovery.get("plan_revision") == 2 and p.get("invitees") == INVITEES
                     and recovery.get("invitees") == INVITEES and p.get("activity") == payloads["step-01"]["activity"]
                     and interval(win) and win == recovery.get("agreed")
                     and original[0] <= win[0] < win[1] <= original[1]
                     and min(early[1], late[1]) > max(early[0], late[0])
                     and covered_minutes(win, [early, late]) == win[1]-win[0]
                     and acks(recovery.get("acks", []), scope, 2) and acks(p.get("acks", []), scope, 2))
        elif key == "step-05":
            actual = p.get("actual", [])
            valid = (len(actual) == 2 and [x.get("visitor") for x in actual] == INVITEES
                     and all(interval(x.get("interval")) for x in actual)
                     and type(p.get("handoff_minute")) is int
                     and all(x["interval"][0] <= p["handoff_minute"] < x["interval"][1] for x in actual)
                     and acks(p.get("acks", []), scope, 2))
        else:
            valid = bool(p.get("feedback")) and ack(p.get("host_ack", {}), "host", scope, 2)
        if valid:
            completed.append(key)
            payloads[key] = p
    metrics = None
    if "step-06" in completed:
        requested = payloads["step-01"]["requested"]
        agreed = payloads["step-04"]["interval"]
        actual = [x["interval"] for x in payloads["step-05"]["actual"]]
        covered = covered_minutes(agreed, actual)
        metrics = {"requested_minutes": requested[1]-requested[0], "agreed_minutes": agreed[1]-agreed[0],
                   "covered_minutes": covered, "shortfall_minutes": agreed[1]-agreed[0]-covered,
                   "original_request_shortfall_minutes": requested[1]-requested[0]-covered}
    return {"completed": completed, "blocked": [s for s in STEPS if s not in completed],
            "metrics": metrics, "native_effect": False}


def projection(fixture, actor, scope, revision):
    """Evaluate this example's allowlist only; not an authorization service."""
    policy, record = fixture["projection_policy"], fixture["private_record"]
    if scope != policy["scope"] or revision != policy["revision"]:
        return {}
    if actor in policy["invited_audience"]:
        fields = list(policy["invited_fields"])
        if actor in ("host", "family-caregiver"):
            fields += policy["caregiver_fields"]
    elif actor == "reviewer" and policy["review_authorized"] is True:
        fields = policy["review_fields"]
    else:
        return {}
    return {k: record[k] for k in fields}


def main():
    pack = json.loads((ROOT/"pack.json").read_text())
    fixtures = json.loads((ROOT/"replay.json").read_text())
    scenarios = {s["id"]: s for s in pack["models"][0]["scenarios"]}
    mapping = {s["local_step"]: s for s in fixtures["decision_mapping"]}
    assert set(scenarios) == {f["scenario"] for f in fixtures["scenarios"]}
    assert len({f["scope"] for f in fixtures["scenarios"]}) == 3
    checks = 0
    results = []
    for f in fixtures["scenarios"]:
        s = scenarios[f["scenario"]]
        def run(phase, fixture=f):
            return replay(s, fixture, mapping, phase)
        for step in s["steps"]:
            m = mapping[step["id"]]
            assert step["pattern_ref"] == "pattern:"+m["pattern"] and step["needs"] == m["needs"]
            checks += 1
        assert run("initial")["completed"] == STEPS[:3]
        assert run("held")["completed"] == f["interruption"]["expected_current"]
        assert run("held")["blocked"] == f["interruption"]["expected_blocked"] and run("held")["metrics"] is None
        rejected = f["interruption"]["rejected_reply"]
        assert rejected["accepted"] is False
        if f["scenario"] == "transfer":
            assert rejected["scope"] != f["scope"]
        elif f["scenario"] == "correction":
            assert rejected["refused_actor"] not in f["recovery"]["invitees"]
        else:
            assert f["interruption"]["held_evidence"]["step-03"]["payload"]["withdrawn"] is True
        checks += 2
        assert set(run("held")["completed"]) <= set(run("recovered")["completed"])
        assert f["evidence"]["step-02"] == f["evidence_before_interruption"]["step-02"]
        result = run("recovered")
        assert result["completed"] == f["expected_after_recovery"]["completed"] and not result["blocked"]
        assert result["metrics"] == {k:v for k,v in f["expected_after_recovery"].items() if k.endswith("_minutes")}
        checks += 7
        for step in STEPS:
            for field, bad in (("scope", "wrong-scope"), ("revision", 999), ("actor", "uninvited-substitute"), ("fictional", False)):
                changed = deepcopy(f); changed["evidence"][step][field] = bad
                assert step in run("recovered", changed)["blocked"]
                checks += 1
            if mapping[step]["source_guard"]:
                changed = deepcopy(f); changed["evidence"][step]["confirmed"] = False
                assert step in run("recovered", changed)["blocked"]
                checks += 1
        # Recovery is separately checked; no synthetic approval inferred from graph completion.
        for key, bad in (("scope", "wrong-scope"), ("accepted", False), ("plan_revision", 1), ("invitees", ["uninvited-substitute"])):
            changed = deepcopy(f); changed["recovery"][key] = bad
            assert "step-04" in run("recovered", changed)["blocked"]
            checks += 1
        for actor in ACK_ACTORS:
            changed = deepcopy(f)
            next(a for a in changed["recovery"]["acks"] if a["actor"] == actor)["accepted"] = False
            assert "step-04" in run("recovered", changed)["blocked"]
            checks += 1
        changed = deepcopy(f); changed["evidence"]["step-03"]["payload"]["withdrawn"] = True
        assert run("recovered", changed)["completed"] == STEPS[:2]
        changed = deepcopy(f); changed["evidence"]["step-03"]["payload"]["interval"] = [100,120]
        assert "step-04" in run("recovered", changed)["blocked"]
        changed = deepcopy(f); changed["evidence"]["step-05"]["payload"]["handoff_minute"] = 999
        assert "step-05" in run("recovered", changed)["blocked"]
        changed = deepcopy(f); changed["evidence"]["step-01"]["payload"]["host_ack"]["accepted"] = False
        assert not run("recovered", changed)["completed"]
        checks += 4
        for actor in ("public", "reviewer", "uninvited-substitute"):
            assert projection(f, actor, f["scope"], 2) == {}
            checks += 1
        assert projection(f, "first-visitor", "wrong-household", 2) == {}
        assert projection(f, "first-visitor", f["scope"], 1) == {}
        visible = projection(f, "first-visitor", f["scope"], 2)
        assert set(visible) == set(f["projection_policy"]["invited_fields"])
        assert not {"feedback","interruption_reason"} & set(visible)
        assert set(projection(f, "host", f["scope"], 2)) == set(f["projection_policy"]["invited_fields"]+f["projection_policy"]["caregiver_fields"])
        # Counterfactual test only: even explicit fictional reviewer approval exposes two status fields.
        changed = deepcopy(f); changed["projection_policy"]["review_authorized"] = True
        assert set(projection(changed,"reviewer",f["scope"],2)) == {"case_ref","review_status"}
        checks += 6
        results.append({"scenario":f["scenario"],"held":run("held")["completed"],**result})
    assert covered_minutes([0,120], [[0,70],[50,120]]) == 120
    assert covered_minutes([0,120], [[0,70],[80,120]]) == 110
    assert covered_minutes([10,90], [[0,20],[30,100]]) == 70
    assert covered_minutes([0,90], []) == 0
    checks += 4
    print(json.dumps({"assignment":"R003","fixture_checks":checks,"scenarios":len(results),"status":"pass","native_effect":False,"results":results},indent=2))


if __name__ == "__main__":
    main()
