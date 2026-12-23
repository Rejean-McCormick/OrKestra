"""Check only local fictional replay evidence, not native workflow execution or permissions."""
import json
from pathlib import Path

ROOT=Path(__file__).parent

def check_fixture(scenario, guard_map, fixture, *, recovered=False, negative=None):
    """Validate fixture-level DAG and token scope. Never perform an owner action."""
    steps={s["id"]:s for s in scenario["steps"]}
    interruption=fixture["interruption"]
    evidence=fixture["evidence"]
    completed=set()
    pending=set(steps)
    while True:
        ready=[]
        for sid in sorted(pending):
            step=steps[sid]
            e=evidence[sid].copy()
            if negative and sid==negative[0]:
                e.update(negative[1])
            if not set(step["needs"])<=completed:
                continue
            if not e.get("fictional") or e.get("scope")!="fiction-a" or e.get("version")!="fixture-v1" or not e.get("token"):
                continue
            if guard_map[sid] and not e.get("guard_reviewed"):
                continue
            if sid==interruption["before"]:
                r=interruption["recovery_evidence"]
                if not recovered or not r.get("fictional") or not r.get("reviewed") or r.get("scope")!="fiction-a" or r.get("version")!="fixture-v2" or not r.get("token"):
                    continue
            ready.append(sid)
        if not ready: break
        completed.update(ready)
        pending.difference_update(ready)
    return {"completed":sorted(completed),"blocked":sorted(pending),"native_effect":False}

def main():
    pack=json.loads((ROOT/"pack.json").read_text())
    replay=json.loads((ROOT/"replay.json").read_text())
    scenarios={s["id"]:s for s in pack["models"][0]["scenarios"]}
    guard={s["local_step"]:s["source_guard"] for s in replay["decision_mapping"]}
    assert set(scenarios)=={s["scenario"] for s in replay["scenarios"]}
    checks=0
    for f in replay["scenarios"]:
        s=scenarios[f["scenario"]]
        assert set(guard)=={t["id"] for t in s["steps"]}
        before=check_fixture(s,guard,f)
        assert before["blocked"]==f["expected_before_recovery"]["blocked"]
        assert before["completed"]==f["expected_before_recovery"]["retained"]
        after=check_fixture(s,guard,f,recovered=True)
        assert after["completed"]==f["expected_after_recovery"]["completed"] and not after["blocked"]
        assert set(before["completed"])<=set(after["completed"])
        target=f["interruption"]["before"]
        assert target in check_fixture(s,guard,f,recovered=True,negative=(target,{"scope":"fiction-b"}))["blocked"]
        assert target in check_fixture(s,guard,f,recovered=True,negative=(target,{"version":"withdrawn"}))["blocked"]
        for guarded,is_guard in guard.items():
            if is_guard:
                assert guarded in check_fixture(s,guard,f,recovered=True,negative=(guarded,{"guard_reviewed":False}))["blocked"]
                checks+=1
        checks+=5
    p=replay["projection"]
    assert set(p["candidate"])==set(p["allowed_candidate_fields"])
    assert not (set(p["private"])&set(p["candidate"]))
    assert not p["public_release_authorized"] and not replay["initial"]["native_effect"]
    print(json.dumps({"assignment":replay["assignment"],"fixture_checks":checks+3,"scenarios":len(scenarios),"status":"pass","native_effect":False}))

if __name__=="__main__":
    main()
