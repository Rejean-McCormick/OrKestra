"""Opt-in verifier of a finite fictional evidence corpus; no owner executor or grant."""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
ROLES = {
    "step-01": "worker", "step-02": "foreperson", "step-03": "engineer",
    "step-04": "worker", "step-05": "foreperson", "step-06": "worker",
}
FIELDS = ("case_ref", "review_status", "both_holds_recorded", "dependent_status")


def inspect(fixture, *, recovered=False):
    """Compare declared evidence against scoped source-pattern requirements.

    This is a read-only assertion harness, not actual task state or authorization.
    Missing or malformed evidence cannot complete a checkpoint.
    """
    s = fixture["scope"]
    case = fixture["case_ref"]
    ids = fixture["identities"]
    initial = fixture["initial"]
    dep, task = next(iter(initial["dependent_on"].items()))
    old = initial["plan"]
    ev = fixture["evidence"]
    a = ev["step-01"]["data"]
    rev = ev["step-03"]["data"]
    plan = rev["plan"]
    holds = ev["step-02"]["data"]["holds"]
    intr = fixture["interruption"]
    scenarios = PACK["models"][0]["scenarios"]
    steps = next(x["steps"] for x in scenarios if x["id"] == fixture["scenario"])
    guards = {x["local_step"]: x["source_guard"] for x in REPLAY["decision_mapping"]}
    good_actors = ids["worker"], ids["foreperson"], ids["engineer"]
    held_by = {task: ids["foreperson"], dep: ids["dependency_owner"]}
    reason = {task: "separate designated-authority clearance for affected task",
              dep: "separate dependency review and owner clearance"}
    completed = []
    states = dict(initial["tasks"])
    report_minute = ev["step-01"]["minute"]
    hold_elapsed = None

    def link_ok(link):
        return (link.get("scope") == s and link.get("task") == task
                and link.get("plan") == plan and link.get("worker_view") is True
                and link.get("read_by") == ids["worker"]
                and link.get("replaced_by") == ids["foreperson"])

    def clearance_ok(c):
        return (c.get("scope") == s and c.get("task") == task and c.get("plan") == plan
                and c.get("issuer") == ids["designated_authority"]
                and c["issuer"] not in good_actors
                and c.get("status") == "current" and c.get("signed_fixture") is True
                and c.get("supervisor") == ids["supervisor"] and bool(c.get("ref")))

    for step in steps:
        sid = step["id"]
        e = ev.get(sid, {})
        d = e.get("data", {})
        if (not set(step["needs"]).issubset(completed) or e.get("fictional") is not True
                or e.get("scope") != s or step["scope"] != s or e.get("case_ref") != case
                or e.get("actor") != ids[ROLES[sid]] or type(e.get("minute")) is not int
                or any(e["minute"] < ev[k]["minute"] for k in step["needs"])
                or (guards[sid] and e.get("source_guard_reviewed") is not True)):
            continue
        ok = False
        if sid == "step-01":
            ok = (states == {task: "stopped", dep: "waiting"} and report_minute == 0
                  and d.get("task") == task and d.get("plan") == old
                  and d.get("report_ref") == case + "-report" and bool(d.get("observation"))
                  and bool(d.get("stop_record")) and type(d.get("stop_minute")) is int
                  and d["stop_minute"] <= e["minute"])
        elif sid == "step-02":
            ok = (d.get("report_ref") == a["report_ref"] and len(holds) == 2
                  and {h.get("task") for h in holds} == {task, dep}
                  and len(set(held_by.values())) == 2
                  and all(h.get("status") == "held" and h.get("owner") == held_by[h["task"]]
                          and h.get("release_condition") == reason[h["task"]]
                          and type(h.get("recorded_minute")) is int and type(h.get("review_minute")) is int
                          and report_minute <= h["recorded_minute"] <= e["minute"] <= h["review_minute"]
                          for h in holds))
            if ok:
                states = {task: "held", dep: "held"}
                hold_elapsed = max(h["recorded_minute"] for h in holds) - report_minute
        elif sid == "step-03":
            ok = (d.get("scope") == s and d.get("report_ref") == a["report_ref"]
                  and isinstance(plan, str) and bool(plan) and plan != old
                  and len(d.get("tasks", [])) == 2 and set(d["tasks"]) == {task, dep}
                  and bool(d.get("review_ref")))
        elif sid == "step-04":
            link = fixture["worker_view_reference"]
            if intr["type"] == "link":
                link = intr["replacement_evidence"] if recovered else intr["rejected_evidence"]
                # A rejected link must actually be wrong; replacement must match worker-view evidence.
                if recovered and (link != fixture["worker_view_reference"] or link_ok(intr["rejected_evidence"])):
                    continue
            ok = (link_ok(link) and d.get("reader") == ids["worker"] and d.get("plan") == plan
                  and len(d.get("acknowledged_holds", [])) == 2
                  and set(d["acknowledged_holds"]) == {task, dep}
                  and d.get("dependent_wait_reason") == reason[dep]
                  and states == {task: "held", dep: "held"})
        elif sid == "step-05":
            c = d.get("clearance", {})
            if intr["type"] == "clearance":
                if not recovered:
                    c = intr["rejected_evidence"]
                elif (c != intr["replacement_evidence"] or
                      intr["rejected_evidence"].get("status") != "withdrawn" or
                      intr["rejected_evidence"].get("ref") == c.get("ref") or
                      not intr.get("history_only")):
                    continue
            ok = (clearance_ok(c) and d.get("verified_by") == ids["foreperson"]
                  and states == {task: "held", dep: "held"})
        elif sid == "step-06":
            c = ev["step-05"]["data"]["clearance"]
            ok = (d.get("task") == task and d.get("plan") == plan and clearance_ok(c)
                  and d.get("clearance_ref") == c["ref"] and d.get("supervisor") == c["supervisor"]
                  and d.get("dependent_task") == dep and d.get("dependent_state") == "held"
                  and d.get("dependent_owner") == held_by[dep]
                  and states == {task: "held", dep: "held"})
            if ok:
                states[task] = "supervised-return-rehearsed"
        if ok:
            completed.append(sid)
    return {"completed": completed, "blocked": [x["id"] for x in steps if x["id"] not in completed],
            "task_states": states, "hold_elapsed_minutes": hold_elapsed,
            "dependent_owner": held_by[dep] if "step-02" in completed else None,
            "native_effect": False}


def project(fixture, *, scope, reader, public=False):
    """Synthetic, explicitly scoped status projection only; not actual owner policy."""
    p = fixture["fixture_projection_policy"]
    if (public or scope != fixture["scope"] or scope != p["scope"]
            or reader != p["reader"] or p["public_release_authorized"] is not False):
        return None
    if set(p["fields"]) != set(FIELDS):
        return None
    data = fixture["candidate_projection"]
    # The finite corpus has an explicit vocabulary: do not project arbitrary
    # free text even if it was inserted into an otherwise allowlisted property.
    case = fixture["case_ref"]
    if case not in {"CASE-A", "CASE-B", "CASE-C"} or reader != case + "-reviewer":
        return None
    expected = {"case_ref": case, "review_status": "fictional rehearsal only",
                "both_holds_recorded": True, "dependent_status": "held"}
    if any(data.get(k) != value for k, value in expected.items()):
        return None
    return expected


def main():
    checks = 0

    def check(condition, label):
        nonlocal checks
        if not condition:
            raise AssertionError(label)
        checks += 1

    expected_graph = [
        ("D01", "M40", "Road construction worker", True, []),
        ("D02", "M39", "Construction foreperson", True, ["step-01"]),
        ("D03", "M38", "Civil engineer", True, ["step-01"]),
        ("D04", "M37", "Road construction worker", False, ["step-02", "step-03"]),
        ("D05", "M35", "Construction foreperson", True, ["step-04"]),
        ("D06", "M31", "Road construction worker", True, ["step-05"]),
    ]
    mapping = REPLAY["decision_mapping"]
    check([(m["native_decision"], m["pattern"], m["actor"], m["source_guard"], m["needs"]) for m in mapping]
          == expected_graph, "native mapping")
    check(REPLAY["source_exception"]["native_before"] == "D04" and REPLAY["source_exception"]["pattern"] == "M15", "source exception")
    scenarios = {s["id"]: s for s in PACK["models"][0]["scenarios"]}
    check(set(scenarios) == {f["scenario"] for f in REPLAY["scenarios"]}, "coverage")
    check(len({f["scope"] for f in REPLAY["scenarios"]}) == 3, "independent scopes")
    outputs = []
    for f in REPLAY["scenarios"]:
        sc = scenarios[f["scenario"]]
        label = f["scenario"]
        for m, step in zip(mapping, sc["steps"]):
            check(step["id"] == m["local_step"] and step["pattern_ref"] == "pattern:" + m["pattern"]
                  and step["needs"] == m["needs"] and step["role"] == m["actor"].lower().replace(" ", "-"),
                  label + " graph " + step["id"])
        check(sc["interruption"]["before"] == f["interruption"]["before"], label + " interruption")
        before = inspect(f)
        exp = f["expected_before_recovery"]
        check(before["completed"] == exp["retained"] and before["blocked"] == exp["blocked"], label + " blocked route")
        check(before["task_states"] == exp["task_states"], label + " both holds retained")
        after = inspect(f, recovered=True)
        check(after == f["expected_after_recovery"], label + " final outcome and measured hold time")
        check(set(before["completed"]).issubset(after["completed"]), label + " independent evidence retained")
        # Mutate each actual step envelope; fail closed even at unguarded D04.
        for sid in ROLES:
            for key, value in [("scope", "foreign"), ("case_ref", "foreign"), ("actor", "unassigned"), ("fictional", False)]:
                bad = copy.deepcopy(f)
                bad["evidence"][sid][key] = value
                check(sid in inspect(bad, recovered=True)["blocked"], label + " invalid " + sid + " " + key)
            if next(m["source_guard"] for m in mapping if m["local_step"] == sid):
                bad = copy.deepcopy(f)
                bad["evidence"][sid]["source_guard_reviewed"] = False
                check(sid in inspect(bad, recovered=True)["blocked"], label + " missing guard " + sid)
        # Substantive record failures; separate evidence branch should survive.
        mutations = [
            ("step-01", ("data", "plan"), "obsolete"),
            ("step-02", ("data", "holds", 1, "owner"), "unassigned"),
            ("step-02", ("data", "holds", 1, "release_condition"), "same as first"),
            ("step-02", ("data", "holds", 1, "recorded_minute"), 999),
            ("step-03", ("data", "scope"), "foreign"),
            ("step-03", ("data", "report_ref"), "unlinked"),
            ("step-03", ("data", "tasks"), ["unrelated"]),
            ("step-04", ("data", "acknowledged_holds"), []),
            ("step-05", ("data", "clearance", "issuer"), f["identities"]["worker"]),
            ("step-05", ("data", "clearance", "status"), "withdrawn"),
            ("step-05", ("data", "clearance", "scope"), "foreign"),
            ("step-05", ("data", "clearance", "plan"), "obsolete"),
            ("step-05", ("data", "clearance", "signed_fixture"), False),
            ("step-05", ("data", "clearance", "supervisor"), ""),
            ("step-06", ("data", "dependent_state"), "released"),
            ("step-06", ("data", "dependent_owner"), "unknown"),
            ("step-06", ("data", "clearance_ref"), "wrong"),
        ]
        for sid, path, value in mutations:
            bad = copy.deepcopy(f)
            node = bad["evidence"][sid]
            for key in path[:-1]:
                node = node[key]
            node[path[-1]] = value
            result = inspect(bad, recovered=True)
            check(sid in result["blocked"] and "step-06" in result["blocked"], label + " invalid substantive evidence " + str(path))
            if sid == "step-02":
                check("step-03" in result["completed"], label + " revision evidence independent of invalid hold")
            if sid == "step-03":
                check("step-02" in result["completed"], label + " hold evidence independent of invalid revision")
        bad = copy.deepcopy(f)
        bad["interruption"]["replacement_evidence"]["scope"] = "other"
        check(f["interruption"]["before"] in inspect(bad, recovered=True)["blocked"], label + " wrong recovery scope")
        bad = copy.deepcopy(f)
        bad["interruption"]["replacement_evidence"]["plan"] = "superseded"
        check(f["interruption"]["before"] in inspect(bad, recovered=True)["blocked"], label + " wrong recovery revision")
        reader = f["fixture_projection_policy"]["reader"]
        projection = project(f, scope=f["scope"], reader=reader)
        check(set(projection) == set(FIELDS) and f["private_refusal"]["note"] not in json.dumps(projection), label + " minimal view")
        check(project(f, scope=f["scope"], reader="unassigned") is None, label + " unauthorized reader")
        check(project(f, scope="other", reader=reader) is None, label + " cross-scope reader")
        check(project(f, scope=f["scope"], reader=reader, public=True) is None, label + " public denied")
        bad = copy.deepcopy(f)
        bad["candidate_projection"]["private_refusal"] = f["private_refusal"]
        check(project(bad, scope=f["scope"], reader=reader) == projection, label + " unexpected field excluded")
        poison = copy.deepcopy(f)
        poison["candidate_projection"]["review_status"] = f["private_refusal"]["note"]
        check(project(poison, scope=f["scope"], reader=reader) is None, label + " free-text substitution denied")
        bad["fixture_projection_policy"]["fields"].append("private_refusal")
        check(project(bad, scope=f["scope"], reader=reader) is None, label + " forged allowlist denied")
        outputs.append({"scenario": label, "before": before, "after": after})
    # A reused role/model cannot read another organization's records, including
    # when the caller has a correctly named local fixture reader.
    one, two, *_ = REPLAY["scenarios"]
    check(project(two, scope=one["scope"], reader=one["fixture_projection_policy"]["reader"]) is None,
          "cross-context reuse denied")
    print(json.dumps({"assignment": "R061", "fixture_checks": checks, "scenarios": len(outputs),
                      "status": "pass", "native_effect": False, "results": outputs}, indent=2))


if __name__ == "__main__":
    main()
