"""P004: scoped, read-only candidate assembly. No sibling imports or owner effects."""
from pathlib import Path
from typing import Mapping, Callable
from hashlib import sha256
from copy import deepcopy
import json
import re
from jsonschema import Draft202012Validator
from orkestra.core import schema, check_pack, preview, ValidationError
from orkestra.ecosystem import check_bindings, load_ecosystem

ROOT = Path(__file__).resolve().parents[3]
CONTRACT = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))
UPSTREAM = "b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f"
ECOSYSTEM = "e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783"
PARAMS = {"organization", "territory", "language"}
VERSION = "0.1.0"


class Stop(Exception):
    def __init__(self, status, code, details=None):
        self.status, self.code, self.details = status, code, details


def require(test, code="invalid-payload"):
    if not test:
        raise Stop("rejected", code)


def need(test, code="dependency-unresolved"):
    if not test:
        raise Stop("blocked", code)


def conflict(code, details):
    raise Stop("rejected", code, details)


def encode(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")


def fingerprint(value):
    return sha256(encode(value)).hexdigest()


def strict_json(raw):
    def pairs(items):
        require(len({k for k, _ in items}) == len(items), "duplicate-json-key")
        return dict(items)
    return json.loads(raw.decode("utf-8"), object_pairs_hook=pairs,
                      parse_constant=lambda _: require(False, "invalid-json-number"))


def valid(shape, value):
    return Draft202012Validator(shape).is_valid(value)


def raw_file(path, limit=524288):
    # Exact paths constructed only from closed identifiers, not arbitrary client paths.
    need(not path.is_symlink() and all(not parent.is_symlink() for parent in path.parents if parent != ROOT.parent),
         "unsafe-source-path")
    need(path.is_file() and path.stat().st_size <= limit, "source-unavailable")
    raw = path.read_bytes()
    need(len(raw) <= limit, "source-unavailable")
    return raw


def call(ports, name, request):
    fn = ports.get(name)
    need(callable(fn), "port-unavailable")
    try:
        result = fn(deepcopy(request))
        need(isinstance(result, dict) and len(encode(result)) <= 2_000_000, "invalid-port-result")
        return deepcopy(result)
    except Stop:
        raise
    except Exception:
        raise Stop("blocked", "port-unavailable") from None


def gate(ports, request, side, ctx):
    # Bind approval to exact request, side, scope, subject and payload; no ambient grant.
    q = {"scope": ctx["scope"], "subject": ctx["subject"], "operation": request["operation"],
         "request_id": request["request_id"], "side": side, "payload_sha256": fingerprint(ctx),
         "version": VERSION, "simulation_only": True}
    r = call(ports, "fixture-authority", q)
    need(r == {**q, "fixture_only": True, "allowed": True, "revoked": False}, "policy-unresolved")
    # Python bool equality with ints is not sufficient for the acknowledgement.
    need(r["fixture_only"] is True and r["allowed"] is True and r["revoked"] is False
         and r["simulation_only"] is True, "policy-unresolved")


def dep(ports, name, rid, payload):
    spec = CONTRACT["ports"][name]
    # Contract bytes, not sibling execution. Rebase requires explicit I003 review.
    raw = raw_file(ROOT / spec["contract_path"])
    need(sha256(raw).hexdigest() == spec["contract_sha256"], "predecessor-contract-drift")
    need(valid(spec["request_schema"], payload), "unsupported-predecessor-payload")
    q = {"format": "orkestra.workstream-request/1.0", "workstream": spec["workstream"],
         "operation": spec["operation"], "request_id": "p004-" + fingerprint([rid, name, payload]),
         "simulation_only": True, "payload": payload}
    r = call(ports, name, q)
    try:
        schema("workstream-result", r)
    except ValidationError:
        raise Stop("blocked", "invalid-port-result") from None
    need(r["workstream"] == q["workstream"] and r["operation"] == q["operation"]
         and r["request_id"] == q["request_id"] and r["simulation_only"] is True
         and r["native_effect"] is False and r["status"] == "ok" and r["issues"] == []
         and valid(spec["result_schema"], r["data"]), "dependency-unresolved")
    return r["data"]


def order_graph(ids, edges):
    ids = list(ids)
    require(len(set(ids)) == len(ids), "duplicate-graph-node")
    links = list(edges)
    require(len(set(links)) == len(links), "duplicate-graph-edge")
    deps = {i: set() for i in ids}
    for source, target in links:
        require(source in deps and target in deps and source != target, "invalid-graph-edge")
        deps[source].add(target)
    out = []
    while deps:
        ready = sorted(i for i, dependencies in deps.items() if not dependencies)
        require(bool(ready), "cyclic-graph")
        # deterministic Kahn layers; prerequisite before dependent
        out.extend(ready)
        for i in ready:
            del deps[i]
        for remaining in deps.values():
            remaining.difference_update(ready)
    return out


def structure(assembly):
    require(assembly["ecosystem_sha256"] == ECOSYSTEM, "ecosystem-pin-mismatch")
    contexts = assembly["contexts"]
    require(len({c["scope"] for c in contexts}) == len(contexts), "duplicate-scope")
    for ctx in contexts:
        ids = [n["id"] for n in ctx["selections"]]
        require(len(set(ids)) == len(ids), "duplicate-graph-node")
        # Prevent delimiter ambiguity across independent scope/selection keys.
        require("--" not in ctx["scope"] and all("--" not in i for i in ids), "ambiguous-scope-key")
        pins = [n["pin"] for n in ctx["selections"]]
        require(ctx["default_selection"] in ids, "invalid-default")
        require(len({fingerprint(p) for p in pins}) == len(pins), "duplicate-recipe")
        versions = {}
        for p in pins:
            require(re.fullmatch(r"[a-z][a-z0-9-]{0,47}", p["pack_id"]) and
                    re.fullmatch(r"[a-z][a-z0-9-]{0,47}", p["recipe_id"]) and
                    re.fullmatch(r"(?:0|[1-9][0-9]{0,9})\.(?:0|[1-9][0-9]{0,9})\.(?:0|[1-9][0-9]{0,9})", p["version"]) and
                    all(re.fullmatch(r"[0-9a-f]{64}", p[k]) for k in ("pack_sha256", "bindings_sha256")), "invalid-pin")
            k = p["pack_id"]
            v = (p["version"], p["pack_sha256"], p["bindings_sha256"])
            require(k not in versions or versions[k] == v, "competing-pack-revision")
            versions[k] = v
        require(set(ctx["forms"]) == set(ids), "missing-form-pin")
        edges = ctx["edges"]
        require(len({(e["source"], e["target"], e["kind"]) for e in edges}) == len(edges), "duplicate-graph-edge")
        order_graph(ids, sorted({(e["source"], e["target"]) for e in edges}))


def frozen():
    upstream_raw = raw_file(ROOT / "library/upstream/index.json", 4_000_000)
    need(sha256(upstream_raw).hexdigest() == UPSTREAM, "upstream-pin-mismatch")
    raw = raw_file(ROOT / "library/ecosystem/catalog.json", 4_000_000)
    need(sha256(raw).hexdigest() == ECOSYSTEM, "ecosystem-pin-mismatch")
    _, caps, cat_sha = load_ecosystem(ROOT)
    need(cat_sha == ECOSYSTEM, "ecosystem-pin-mismatch")
    return strict_json(upstream_raw)["entries"], caps


def registry_row(scope, pin):
    p = {k: pin[k] for k in ("pack_id", "version", "pack_sha256", "bindings_sha256")}
    body = {"scope": scope, **p, "upstream_sha256": UPSTREAM, "ecosystem_sha256": ECOSYSTEM,
            "status": "candidate_design_only", "owner_admitted": False, "deployed": False}
    return {**body, "review_receipt": {"format": "orkestra.registry-local-review/1.0",
            "evidence_level": "local_schema_and_reference_checks_only",
            "native_qualified": False, "sha256": fingerprint(body)}}


def artifact(ports, rid, scope, pin, upstream, caps):
    p = {k: pin[k] for k in ("pack_id", "version", "pack_sha256", "bindings_sha256")}
    r = dep(ports, "P001", rid, {"scope": scope, **p})
    need(r == registry_row(scope, pin), "registry-pin-mismatch")
    directory = ROOT / "library/packs" / p["pack_id"] / p["version"]
    raw, overlay = raw_file(directory / "pack.json"), raw_file(directory / "bindings.json")
    need(sha256(raw).hexdigest() == p["pack_sha256"] and
         sha256(overlay).hexdigest() == p["bindings_sha256"], "artifact-pin-mismatch")
    pack = check_pack(strict_json(raw), upstream, UPSTREAM)
    require((pack["pack_id"], pack["version"]) == (p["pack_id"], p["version"]), "artifact-identity-mismatch")
    entry = {"pack": pack, "sha256": p["pack_sha256"],
             "path": (directory / "pack.json").relative_to(ROOT).as_posix()}
    rows = check_bindings(strict_json(overlay), entry, caps, ECOSYSTEM)
    return entry, rows, {**p, "pack_json": raw.decode("utf-8"), "bindings_json": overlay.decode("utf-8")}


def parameters(ports, rid, ctx, node):
    form = ctx["forms"][node["id"]]
    p = {"scope": ctx["scope"], "subject": ctx["subject"], "recipe_id": node["pin"]["recipe_id"], **form}
    r = dep(ports, "P005", rid, p)
    need(r["version"] == form["version"] and r["schema_digest"] == form["schema_digest"],
         "parameter-pin-mismatch")
    need(r["complete"] is True and r["owner_input_required"] is False, "parameter-input-unresolved")
    vals = r["values"]
    # Only the baseline three fields enter composition, never owner-only answers or labels.
    need(set(vals) == PARAMS, "unsupported-parameter-projection")
    need(all(k in vals and type(vals[k]) is type(v) and vals[k] == v for k, v in form["values"].items()),
         "parameter-overlay-mismatch")
    require(all(isinstance(v, str) and 1 <= len(v) <= 150 for v in vals.values())
            and re.fullmatch(r"[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})*", vals["language"]), "invalid-parameter")
    return vals


def binding_plan(rows, models, caps):
    active = {bid: b for bid, b in rows.items() if b["model"] in models}
    need(all(d in active for b in active.values() for d in b["depends_on"]), "selected-binding-dependency-unresolved")
    order = order_graph(active, [(i, d) for i, b in active.items() for d in b["depends_on"]])
    done = {}
    for i in order:
        b = active[i]
        owner = caps[b["capability_id"]]
        ev = next(e for e in owner["evidence"] if e["locator"] == b["evidence_locator"])
        state = ("dependency_unresolved" if any(done[d]["state"] != "design_reference_only" for d in b["depends_on"])
                 else "owner_contract_unresolved" if b["mode"] == "handoff_proposal" else "design_reference_only")
        done[i] = {"id": i, "model": b["model"], "capability_id": b["capability_id"], "need": b["need"],
                   "mode": b["mode"], "state": state, "depends_on": sorted(b["depends_on"]),
                   "evidence_locator": ev["locator"], "evidence_sha256": ev["sha256"],
                   "native_contract": None, "live_available": None, "permission_granted": False}
    by_need = lambda need_: sorted(i for i, b in done.items() if b["need"] == need_ and b["state"] != "design_reference_only")
    return order, [done[i] for i in sorted(done)], by_need("required"), by_need("optional")


def scope_plan(ctx, ports, rid, upstream, caps):
    scope = ctx["scope"]
    nodes = {n["id"]: n for n in ctx["selections"]}
    edges = sorted(ctx["edges"], key=lambda e: (e["source"], e["target"], e["kind"]))
    order = order_graph(nodes, sorted({(e["source"], e["target"]) for e in edges}))
    artifacts, packs, projections, values = {}, {}, {}, {}
    for alias in sorted(nodes):
        node, pin = nodes[alias], nodes[alias]["pin"]
        key = (pin["pack_id"], pin["version"])
        if key not in artifacts:
            entry, rows, art = artifact(ports, rid, scope, pin, upstream, caps)
            packs[key] = entry
            artifacts[key] = (rows, art)
        recipe = next((r for r in packs[key]["pack"]["recipes"] if r["id"] == pin["recipe_id"]), None)
        need(recipe is not None, "recipe-unresolved")
        model_ids = sorted({w["model"] for w in recipe["worlds"]})
        bo, bindings, req, opt = binding_plan(artifacts[key][0], set(model_ids), caps)
        world_order = order_graph([w["key"] for w in recipe["worlds"]],
                                  [(e["from"], e["to"]) for e in recipe["relations"] if e["type"] == "depends_on"])
        projections[alias] = {"id": alias, "pin": pin, "models": model_ids, "world_order": world_order, "binding_order": bo,
                              "bindings": bindings, "required_unresolved": req, "optional_unresolved": opt,
                              "required_recipe_dependencies_unresolved": [], "handoff_state": "blocked" if req else "reference_plan_only"}
        values[alias] = parameters(ports, rid, ctx, node)
    need(sum(len(p["world_order"]) + len(p["bindings"]) for p in projections.values()) <= 2000, "graph-budget-exceeded")
    # None of the request's edges authorizes reading another scope or native objects.
    errors = []
    for e in edges:
        pr = projections[e["target"]]
        if e["target_pin"] != pr["pin"]:
            code = "target-pin-mismatch"
        elif e["kind"] == "requires_model" and not any(
                b["id"] == e["model"]["binding_id"] and b["model"] == e["model"]["model_id"]
                and all(b[k] == e["model"][k] for k in ("capability_id", "mode", "need")) for b in pr["bindings"]):
            code = "model-contract-mismatch"
        else:
            continue
        errors.append({"source": e["source"], "target": e["target"], "kind": e["kind"], "code": code})
    for alias in order:
        pr = projections[alias]
        deps = sorted({e["target"] for e in edges if e["source"] == alias and
                       e["kind"] != "references_recipe" and projections[e["target"]]["handoff_state"] == "blocked"})
        pr["required_recipe_dependencies_unresolved"] = deps
        if deps:
            pr["handoff_state"] = "blocked"
    graph_payload = {"scope": scope, "artifacts": [artifacts[k][1] for k in sorted(artifacts)],
                     "nodes": [nodes[a] for a in sorted(nodes)], "edges": edges}
    need(len(encode(graph_payload)) <= 2_000_000, "graph-too-large")
    reviewed = dep(ports, "P003", rid, graph_payload)
    expected = {"scope": scope, "evidence_level": "local-candidate-design-only",
                "native_qualified": False, "permission_granted": False, "compatible": not errors,
                "conflicts": errors, "handoff_blocked_nodes": sorted(a for a, p in projections.items() if p["handoff_state"] == "blocked")}
    need(reviewed == expected, "graph-review-mismatch")
    if errors:
        conflict("graph-contract-conflict", {"scope": scope, "edges": errors})
    merged = {}
    for k in sorted(PARAMS):
        by_alias = {a: vals[k] for a, vals in values.items()}
        if len(set(by_alias.values())) != 1:
            conflict("overlay-conflict", {"scope": scope, "field": k, "selections": sorted(by_alias)})
        merged[k] = next(iter(by_alias.values()))
    selections = [{"alias": a, "pack_id": p["pin"]["pack_id"], "version": p["pin"]["version"],
                   "sha256": p["pin"]["pack_sha256"], "recipe": p["pin"]["recipe_id"]} for a, p in sorted(projections.items())]
    model_preview = preview({"format": "orkestra.composition-request/1.0", "mode": "simulation",
                             "universe_key": scope, "parameters": merged, "selections": selections,
                             "default_selection": ctx["default_selection"]}, packs)
    # The frozen preview output contains only local design metadata, no app data.
    # Keep parameter pin evidence and avoid retaining raw artifact blobs or form labels.
    return {"scope": scope, "subject": ctx["subject"], "recipe_order": order,
            "selections": [projections[a] for a in sorted(projections)], "edges": edges,
            "parameter_pins": {a: {k: v for k, v in ctx["forms"][a].items() if k != "values"} for a in sorted(nodes)},
            "model_preview": model_preview, "handoff_state": "blocked" if expected["handoff_blocked_nodes"] else "reference_plan_only",
            "native_importable": False, "owner_approval": False, "cross_scope_data_access": False}


def plan(assembly, ports, rid, upstream, caps):
    scopes = [scope_plan(ctx, ports, rid, upstream, caps) for ctx in sorted(assembly["contexts"], key=lambda c: c["scope"])]
    keys = [w["candidate_world_key"] for c in scopes for w in c["model_preview"]["worlds"]]
    require(len(keys) == len(set(keys)), "world-key-collision")
    result = {"format": "orkestra.composer-preview/0.1", "ecosystem_sha256": ECOSYSTEM, "upstream_sha256": UPSTREAM,
              "contexts": scopes, "simulation_only": True, "native_effect": False,
              "native_importable": False, "cross_scope_data_access": False}
    need(len(encode(result)) <= 2_000_000, "preview-too-large")
    return {**result, "sha256": fingerprint(result)}


def diff(before, after):
    a, b = ({c["scope"]: c for c in p["contexts"]} for p in (before, after))
    changed = []
    for s in sorted(a.keys() & b.keys()):
        if a[s] == b[s]:
            continue
        old, new = ({r["id"]: r for r in c["selections"]} for c in (a[s], b[s]))
        changed.append({"scope": s, "before_sha256": fingerprint(a[s]), "after_sha256": fingerprint(b[s]),
                        "added_selections": sorted(new.keys()-old.keys()), "removed_selections": sorted(old.keys()-new.keys()),
                        "changed_selections": sorted(k for k in old.keys() & new.keys() if old[k] != new[k]),
                        "parameters_changed": a[s]["model_preview"]["parameters"] != b[s]["model_preview"]["parameters"],
                        "parameter_pins_changed": a[s]["parameter_pins"] != b[s]["parameter_pins"],
                        "default_changed": a[s]["model_preview"]["default_world"] != b[s]["model_preview"]["default_world"],
                        "edges_changed": a[s]["edges"] != b[s]["edges"], "handoff_changed": a[s]["handoff_state"] != b[s]["handoff_state"]})
    return {"added": sorted(b.keys()-a.keys()), "removed": sorted(a.keys()-b.keys()), "changed": changed,
            "before_sha256": before["sha256"], "after_sha256": after["sha256"], "applied": False}


def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    q = request if isinstance(request, dict) else {}
    op, rid = q.get("operation"), q.get("request_id")
    result = {"format": "orkestra.workstream-result/1.0", "workstream": "composer",
              "operation": op if isinstance(op, str) and re.fullmatch("[a-z][a-z0-9_]{0,63}", op) else "invalid",
              "request_id": rid if isinstance(rid, str) and 1 <= len(rid) <= 128 else "invalid",
              "simulation_only": True, "native_effect": False, "status": "ok", "data": {}, "issues": []}
    try:
        require(len(encode(q)) <= 262144, "request-too-large")
        schema("workstream-request", q)
        require(q["workstream"] == "composer" and op in CONTRACT["operations"], "unknown-operation")
        p = q["payload"]
        require(valid(CONTRACT["operations"][op]["request"], p))
        inputs = [("before", p["before"]), ("after", p["after"])] if op == "diff_preview" else [("assembly", p["assembly"])]
        # All scopes, including both versions in a diff, are authorized before any source access.
        for side, assembly in inputs:
            structure(assembly)
            for ctx in sorted(assembly["contexts"], key=lambda c: c["scope"]):
                gate(ports, q, side, ctx)
        if op == "diff_preview":
            old = {c["scope"]: c["subject"] for c in inputs[0][1]["contexts"]}
            new = {c["scope"]: c["subject"] for c in inputs[1][1]["contexts"]}
            require(all(old[k] == new[k] for k in old.keys() & new.keys()), "scope-subject-conflict")
        upstream, caps = frozen()
        try:
            plans = [plan(assembly, ports, rid, upstream, caps) for _, assembly in inputs]
        except Stop as e:
            if op == "explain_conflict" and e.details is not None and e.status == "rejected":
                data = {"conflict": True, "code": e.code, "details": e.details}
            else:
                raise
        else:
            data = ({"plan": plans[0]} if op == "compose" else diff(*plans) if op == "diff_preview"
                    else {"conflict": False, "code": "no-local-conflict", "details": {}})
        require(valid(CONTRACT["operations"][op]["result"], data), "invalid-local-result")
        result["data"] = data
    except Stop as e:
        result.update(status=e.status, issues=[{"code": e.code, "message": "Local composition input or prerequisite did not pass."}])
    except (ValidationError, ValueError, TypeError, RecursionError, KeyError):
        result.update(status="rejected", issues=[{"code": "invalid-input", "message": "Local validation failed."}])
    except Exception:
        result.update(status="error", issues=[{"code": "local-error", "message": "Local operation did not complete."}])
    return result
