"""P019 scoped, deterministic data-only workflow rehearsal; no native execution."""
from __future__ import annotations
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import re
from typing import Callable, Mapping
from jsonschema import Draft202012Validator
from orkestra.core import schema, check_pack, no_duplicates, reject_constant, ValidationError
from orkestra.ecosystem import check_bindings

DIR = Path(__file__).resolve().parent
ROOT = DIR.parents[2]
C = json.loads((DIR / "contract.json").read_text(encoding="utf-8"))
UP = "b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f"
ECO = "e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783"
LOCK = "6a470619866b7a762ecadb2d24ae814a45661ffa53b8f0c367379383b1d78c3c"
WF = "koa-workflow.role-rehearsal"
FRAME = "kontexte.mission-frames"
ABI = "konductor.agent-run"
ABI_DIGEST = "7faddf8aa566f85d552637b48ad2ef500cdc88a1f8cf843344181d987e4bd06b"
VERSION = "0.1.0"
PREDECESSORS = {
    "P001": ("registry", "a58b6a0c71ee304a391d7187f7d1669b91ea79318e76e9ffe9b01b7c31d48c85"),
    "P015": ("provenance", "252315b936c7d3d7cc89344188b026bbdf24c45109c09434ed36295402ebf01a"),
    "P003": ("model-graph", "49ac084de5e9f60b9c87b48d461da9784facffc75b16320ebbbd357a5953093a"),
}


class Stop(Exception):
    def __init__(self, code, status="blocked"):
        self.code, self.status = code, status


def need(condition, code, status="blocked"):
    if not condition:
        raise Stop(code, status)


def encode(value):
    todo = [(value, 0)]
    nodes = 0
    while todo:
        v, d = todo.pop()
        nodes += 1
        if nodes > 100000 or d > 24:
            raise ValueError("bounded JSON")
        if type(v) is dict:
            if any(type(k) is not str or len(k) > 512 for k in v):
                raise ValueError("JSON key")
            todo.extend((x, d + 1) for x in v.values())
        elif type(v) is list:
            todo.extend((x, d + 1) for x in v)
        elif type(v) is str:
            if len(v) > 524288:
                raise ValueError("JSON string bound")
        elif v is not None and type(v) not in (int, bool):
            raise ValueError("plain JSON")
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
    if len(raw) > 1_500_000:
        raise ValueError("JSON size")
    return raw


def fingerprint(v):
    return sha256(encode(v)).hexdigest()


def text_hash(v):
    return sha256(v.encode("utf-8")).hexdigest()


def strict(raw):
    return json.loads(raw, object_pairs_hook=no_duplicates, parse_constant=reject_constant)


def valid(spec, v):
    return Draft202012Validator(spec).is_valid(v)


def pinned_file(path, pin, max_size=1_500_000):
    try:
        # Fixed project-relative paths only. Refuse symlinked intermediate nodes.
        relative = path.relative_to(ROOT)
        next_path = ROOT
        for part in relative.parts:
            next_path /= part
            need(not next_path.is_symlink(), "source-unavailable")
        need(path.is_file() and path.stat().st_size <= max_size, "source-unavailable")
        raw = path.read_bytes()
        need(len(raw) <= max_size and sha256(raw).hexdigest() == pin, "source-pin-mismatch")
        return raw
    except Stop:
        raise
    except (OSError, ValueError):
        raise Stop("source-unavailable") from None


def invoke(ports, name, obj):
    fn = ports.get(name)
    need(callable(fn), "port-unavailable")
    try:
        encode(obj)
        out = fn(deepcopy(obj))
        encode(out)
        return deepcopy(out)
    except Exception:
        raise Stop("port-unavailable") from None


def synthetic(ports, name, req):
    spec = C["ports"][name]
    need(valid(spec["request_schema"], req), "invalid-local-port", "error")
    res = invoke(ports, name, req)
    need(valid(spec["response_schema"], res), "fixture-response-invalid")
    need(res["echo"] == req and res["allowed"] is True and res["revoked"] is False,
         "fixture-policy-unresolved")
    return res


def authority(q, ports, phase):
    p = q["payload"]
    req = {"scope": p["scope"], "subject": p["subject"], "operation": q["operation"],
           "request_id": q["request_id"], "payload_sha256": fingerprint(p), "phase": phase,
           "port_version": VERSION, "simulation_only": True}
    synthetic(ports, "fixture-authority", req)


def dependency(q, ports, name, operation, payload):
    slug, digest = PREDECESSORS[name]
    raw = pinned_file(ROOT / "workstreams/platform" / slug / "contract.json", digest)
    spec = strict(raw)["operations"][operation]
    reqschema = spec.get("request", spec.get("request_schema"))
    resschema = spec.get("result", spec.get("result_schema"))
    need(valid(reqschema, payload), "dependency-request-incompatible", "error")
    # Correlation is tied to both parent request and exact dependency payload.
    rid = "p019-" + name.lower() + "-" + fingerprint({"parent": q["request_id"], "operation": operation, "payload": payload})
    req = {"format": "orkestra.workstream-request/1.0", "workstream": slug,
           "operation": operation, "request_id": rid, "simulation_only": True,
           "payload": payload}
    res = invoke(ports, name, req)
    try:
        schema("workstream-result", res)
    except (ValidationError, ValueError, TypeError):
        raise Stop("dependency-response-invalid") from None
    need(all(res[k] == req[k] for k in ("workstream", "operation", "request_id"))
         and res["status"] == "ok" and res["issues"] == [],
         "dependency-unresolved")
    need(valid(resschema, res["data"]), "dependency-response-invalid")
    return res["data"]


def load_sources():
    upstream = strict(pinned_file(ROOT / "library/upstream/index.json", UP))["entries"]
    catalogue = strict(pinned_file(ROOT / "library/ecosystem/catalog.json", ECO))
    lock = strict(pinned_file(DIR / "fixtures/source-graph-lock.json", LOCK))
    need(lock["upstream_sha256"] == UP and lock["ecosystem_sha256"] == ECO, "source-pin-mismatch")
    return upstream, {o["capability_id"]: o for o in catalogue["components"]}, lock


def owner_ref(q, ports, caps, capability, locator):
    owner = caps[capability]
    ev = next((e for e in owner["evidence"] if e["locator"] == locator), None)
    need(ev is not None, "owner-reference-unresolved")
    s = q["payload"]["scope"]
    reference = {"owner": capability, "id": locator, "version": "2026-12-23",
                 "digest": ev["sha256"], "scope": s}
    result = dependency(q, ports, "P015", "resolve_ref", {"scope": s, "reference": reference,
                       "expected_digest": ev["sha256"], "verification": "catalogue_reference"})
    need(result == {"reference": reference, "evidence_level": "pinned-catalogue-member-reference-only"},
         "dependency-response-mismatch")
    return ev["sha256"]


def read_workflow(p, upstream, lock):
    w = p["workflow"]
    source = lock["workflows"].get(w["id"])
    entry = upstream.get("workflow:" + w["id"])
    need(source is not None and entry is not None, "source-reference-unresolved")
    need(source["version"] == w["version"] == entry["version"]
         and source["sha256"] == w["sha256"] == entry["sha256"]
         and source["locator"] == entry["locator"], "source-pin-mismatch")
    ids = {d["id"] for d in source["decisions"]}
    need(len(ids) == len(source["decisions"]) and source["interruption"]["before"] in ids,
         "source-graph-unresolved")
    pending = {d["id"]: set(d["requires"]) for d in source["decisions"]}
    done = set()
    while pending:
        ready = sorted(k for k, deps in pending.items() if deps <= done)
        need(bool(ready), "source-graph-unresolved")
        for k in ready:
            del pending[k]
            done.add(k)
    patterns = {}
    for mid in sorted({d["pattern"] for d in source["decisions"]} | {source["interruption"]["pattern"]}):
        pat = lock["patterns"].get(mid)
        e = upstream.get("pattern:" + mid)
        need(pat is not None and e is not None and mid in entry["pattern_ids"]
             and all(pat[k] == e[k] for k in ("version", "sha256", "locator")),
             "source-pattern-unresolved")
        patterns[mid] = deepcopy(pat)
    return deepcopy(source), list(patterns.values())


def selection(q, ports, upstream, caps):
    p = q["payload"]
    sel = p["selection"]
    pin = {k: sel[k] for k in ("pack_id", "version", "pack_sha256", "bindings_sha256")}
    req = {"scope": p["scope"], **pin}
    registry = dependency(q, ports, "P001", "resolve_revision", req)
    expected = {**req, "upstream_sha256": UP, "ecosystem_sha256": ECO,
                "status": "candidate_design_only", "owner_admitted": False, "deployed": False}
    expected["review_receipt"] = {"format": "orkestra.registry-local-review/1.0",
         "evidence_level": "local_schema_and_reference_checks_only",
         "sha256": fingerprint(expected), "native_qualified": False}
    need(registry == expected, "dependency-response-mismatch")
    path = ROOT / "library/packs" / sel["pack_id"] / sel["version"]
    raw = pinned_file(path / "pack.json", sel["pack_sha256"], 524288)
    overlay = pinned_file(path / "bindings.json", sel["bindings_sha256"], 524288)
    try:
        a, b = raw.decode("utf-8"), overlay.decode("utf-8")
        pack, binding = strict(a), strict(b)
        check_pack(pack, upstream, UP)
        rows = check_bindings(binding, {"pack": pack, "sha256": pin["pack_sha256"]}, caps, ECO)
        need((pack["pack_id"], pack["version"]) == (pin["pack_id"], pin["version"]), "selection-unresolved")
    except (ValidationError, ValueError, TypeError, KeyError):
        raise Stop("selection-unresolved") from None
    recipe = next((r for r in pack["recipes"] if r["id"] == sel["recipe_id"]), None)
    need(recipe is not None and any(w["model"] == sel["model_id"] for w in recipe["worlds"]), "selection-unresolved")
    model = next((m for m in pack["models"] if m["id"] == sel["model_id"]), None)
    need(model is not None and "workflow:" + p["workflow"]["id"] in model["source_refs"], "selection-unresolved")
    sc = next((s for s in model["scenarios"] if s["id"] == sel["scenario_id"]), None)
    need(sc is not None and sc["classification"] == "fictional_simulation", "selection-unresolved")
    active = [v for v in rows.values() if v["model"] == sel["model_id"]]
    need(any(v["capability_id"] == WF and v["mode"] == "reference" for v in active), "binding-unresolved")
    # P003 checks a single pinned recipe; it owns its graph semantics, not P019.
    graph = dependency(q, ports, "P003", "check_compatibility", {
        "scope": p["scope"], "artifacts": [{**pin, "pack_json": a, "bindings_json": b}],
        "nodes": [{"id": "rehearsal", "pin": {**pin, "recipe_id": sel["recipe_id"]}}], "edges": []})
    need(graph["scope"] == p["scope"] and graph["compatible"] is True and graph["conflicts"] == []
         and graph["handoff_blocked_nodes"] in ([], ["rehearsal"]), "graph-unresolved")
    return model, sc, active, "blocked" if graph["handoff_blocked_nodes"] else "reference_plan_only"


def frame_ref(q, ports, caps, lock, active):
    p = q["payload"]
    frame = p["frame"]
    if frame is None:
        return None
    source = lock["frames"]
    need(frame["id"] in source["ids"] and frame["version"] == source["version"]
         and frame["catalogue_sha256"] == source["sha256"], "frame-unresolved")
    need(any(r["capability_id"] == FRAME and r["mode"] == "reference" for r in active), "binding-unresolved")
    owner_ref(q, ports, caps, FRAME, "docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md")
    req = {"scope": p["scope"], "subject": p["subject"], "operation": q["operation"],
           "request_id": q["request_id"], "payload_sha256": fingerprint(p), "frame": frame,
           "selection": p["selection"], "port_version": VERSION, "simulation_only": True}
    synthetic(ports, "frame-review", req)
    return dict(frame, locator=source["locator"], association="fixture-reference-only")


def resolve(q, ports, upstream, caps, lock):
    p = q["payload"]
    source, patterns = read_workflow(p, upstream, lock)
    model, sc, active, graph_state = selection(q, ports, upstream, caps)
    owner_ref(q, ports, caps, WF, "docs/roles.md")
    frame = frame_ref(q, ports, caps, lock, active)
    return source, patterns, model, sc, graph_state, frame


def compile_plan(q, ports, upstream, caps, lock):
    p = q["payload"]
    w, patterns, model, sc, graph_state, frame = resolve(q, ports, upstream, caps, lock)
    selection_map = {m["decision_id"]: m["step_id"] for m in p["mapping"]}
    source_ids = {d["id"] for d in w["decisions"]}
    local_steps = {s["id"]: s for s in sc["steps"]}
    need(len(selection_map) == len(p["mapping"]) == len(source_ids)
         and set(selection_map) == source_ids and len(set(selection_map.values())) == len(local_steps)
         and len(local_steps) == len(sc["steps"]) and set(selection_map.values()) == set(local_steps),
         "coverage-unresolved")
    roles = {r["id"]: r for r in model["roles"]}
    drows = []
    for d in w["decisions"]:
        local = local_steps[selection_map[d["id"]]]
        actor = roles.get(local["role"])
        need(local["pattern_ref"] == "pattern:" + d["pattern"]
             and len(local["needs"]) == len(d["requires"])
             and set(local["needs"]) == {selection_map[k] for k in d["requires"]},
             "mapping-unresolved")
        need(actor is not None and text_hash(actor["title"]) == d["actor_sha256"],
             "actor-mapping-unresolved")
        need(isinstance(local["proof"], str) and bool(local["proof"].strip()), "evidence-unresolved")
        drows.append(dict(d, local_step_id=local["id"], local_role_id=local["role"],
                          local_proof_sha256=text_hash(local["proof"])))
    ex = w["interruption"]
    interruption = sc["interruption"]
    actor = roles.get(interruption["owner"])
    need(interruption["before"] == selection_map[ex["before"]]
         and actor is not None and text_hash(actor["title"]) == ex["actor_sha256"]
         and bool(interruption["proof"].strip()) and bool(interruption["recovery"].strip()),
         "interruption-unresolved")
    intr = dict(ex, local_before=interruption["before"], local_role_id=interruption["owner"],
                local_proof_sha256=text_hash(interruption["proof"]),
                local_recovery_sha256=text_hash(interruption["recovery"]))
    plan = {"scope": p["scope"], "subject": p["subject"], "selection": p["selection"],
            "workflow": p["workflow"], "patterns": patterns, "frame": frame,
            "decisions": drows, "interruption": intr, "graph_state": graph_state,
            "abi": p["abi"], "native_qualification": "blocked", "native_run": False}
    pin = fingerprint(plan)
    abi_state = "not_requested"
    if p["abi"] is not None:
        need(p["abi"] == {"version": "2.0", "sha256": ABI_DIGEST}, "abi-unresolved")
        owner_ref(q, ports, caps, ABI, "contracts/KONDUCTOR_ABI.schema.json")
        # This is a fictional compatibility review, NOT a native MissionRequest.
        req = {"scope": p["scope"], "subject": p["subject"], "operation": q["operation"],
               "request_id": q["request_id"], "payload_sha256": fingerprint(p),
               "abi": p["abi"], "plan_sha256": pin, "port_version": VERSION,
               "simulation_only": True}
        synthetic(ports, "konductor-fixture", req)
        abi_state = "fixture-review-only"
    return plan, pin, abi_state


def event_pin(plan_sha256, event):
    return fingerprint({"classification": "fictional", "plan_sha256": plan_sha256,
                         **{k: event[k] for k in ("decision_id", "evidence_id", "guard_state")}})


def replay(q, ports, plan, pin, abi_state):
    p = q["payload"]
    need(p["expected_plan_sha256"] == pin, "plan-pin-mismatch")
    decisions = {d["id"]: d for d in plan["decisions"]}
    seen, evidence = set(), set()
    for event in p["completed"]:
        key = event["decision_id"]
        d = decisions.get(key)
        need(d is not None and key not in seen and set(d["requires"]) <= seen
             and event["evidence_id"] not in evidence, "prerequisite-unresolved", "rejected")
        need(event["evidence_sha256"] == event_pin(pin, event), "fixture-evidence-pin-mismatch")
        need(event["guard_state"] == ("fixture_pass" if d["guard"] else "not_required"),
             "guard-unresolved")
        seen.add(key)
        evidence.add(event["evidence_id"])
    stopped = p["interrupt_before"]
    intr = plan["interruption"]
    if stopped is not None:
        need(stopped == intr["before"] and stopped not in seen
             and set(decisions[stopped]["requires"]) <= seen, "interruption-unresolved")
    req = {"scope": p["scope"], "subject": p["subject"], "operation": q["operation"],
           "request_id": q["request_id"], "payload_sha256": fingerprint(p), "plan_sha256": pin,
           "trace_sha256": fingerprint({"completed": p["completed"], "interrupt_before": stopped}),
           "port_version": VERSION, "simulation_only": True}
    synthetic(ports, "replay-evidence", req)
    remaining = sorted(set(decisions) - seen)
    eligible = [] if stopped else sorted(k for k in remaining if set(decisions[k]["requires"]) <= seen)
    return {"plan_sha256": pin, "completed": [e["decision_id"] for e in p["completed"]],
            "remaining": remaining, "eligible_if_reviewed": eligible,
            "interruption": intr if stopped else None,
            "trace_state": "paused_fixture" if stopped else ("completed_fixture" if not remaining else "partial_fixture"),
            "abi_state": abi_state, "native_qualification": "blocked", "native_run": False}


def execute(q, ports):
    authority(q, ports, "before")
    upstream, caps, lock = load_sources()
    op = q["operation"]
    if op == "resolve_workflow":
        w, pats, _, _, graph_state, frame = resolve(q, ports, upstream, caps, lock)
        data = {"workflow": w, "patterns": pats, "frame": frame, "graph_state": graph_state,
                "native_qualification": "blocked", "native_run": False}
    else:
        plan, pin, state = compile_plan(q, ports, upstream, caps, lock)
        if op == "compile_rehearsal":
            data = {"plan": plan, "plan_sha256": pin, "abi_state": state,
                    "native_qualification": "blocked", "native_run": False}
        else:
            data = replay(q, ports, plan, pin, state)
    authority(q, ports, "after")
    return data


def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    q = request if type(request) is dict else {}
    operation, rid = q.get("operation"), q.get("request_id")
    result = {"format": "orkestra.workstream-result/1.0", "workstream": "workflow-bridge",
              "operation": operation if isinstance(operation, str) and re.fullmatch(r"[a-z][a-z0-9_]{0,63}", operation) else "invalid",
              "request_id": rid if isinstance(rid, str) and 1 <= len(rid) <= 128 else "invalid",
              "simulation_only": True, "native_effect": False, "status": "ok", "data": {}, "issues": []}
    try:
        encode(q)
        try:
            schema("workstream-request", q)
        except (ValidationError, ValueError, TypeError):
            raise Stop("invalid-envelope", "rejected") from None
        need(q["workstream"] == "workflow-bridge", "invalid-envelope", "rejected")
        need(operation in C["operations"], "unknown-operation", "rejected")
        spec = C["operations"][operation]
        need(valid(spec["request_schema"], q["payload"]), "invalid-payload", "rejected")
        data = execute(q, ports)
        need(valid(spec["result_schema"], data), "invalid-local-result", "error")
        result["data"] = data
    except Stop as e:
        result.update(status=e.status, data={}, issues=[{"code": e.code, "message": "Local prerequisite or validation did not pass."}])
    except (TypeError, ValueError, RecursionError, UnicodeError):
        result.update(status="rejected", data={}, issues=[{"code": "invalid-input", "message": "Bounded JSON input required."}])
    except Exception:
        result.update(status="error", data={}, issues=[{"code": "controlled-error", "message": "Local rehearsal operation did not complete."}])
    return result
