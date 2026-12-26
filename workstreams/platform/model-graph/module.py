"""P003 scoped, read-only recipe graph candidate. No sibling imports or native I/O."""
from pathlib import Path
from typing import Mapping, Callable
from hashlib import sha256
import json
import re

from jsonschema import Draft202012Validator
from orkestra.core import (schema, check_pack, no_duplicates, reject_constant,
                           ValidationError)
from orkestra.ecosystem import check_bindings

ROOT = Path(__file__).resolve().parents[3]
CONTRACT = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))
SLUG = "model-graph"
VERSION = "0.1.0"
UPSTREAM = "b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f"
ECOSYSTEM = "e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783"
PIN_KEYS = ("pack_id", "version", "pack_sha256", "bindings_sha256")
MAX_REQUEST = 1_000_000
MAX_ARTIFACT = 524288
MAX_GRAPH_ITEMS = 2000


class Halt(Exception):
    def __init__(self, status, code):
        self.status, self.code = status, code


def require(test, code="invalid-payload"):
    if not test:
        raise Halt("rejected", code)


def need(test, code="dependency-unresolved"):
    if not test:
        raise Halt("blocked", code)


def encode(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def fingerprint(value):
    return sha256(encode(value)).hexdigest()


def strict_json(text):
    return json.loads(text, object_pairs_hook=no_duplicates, parse_constant=reject_constant)


def pin(row):
    return {k: row[k] for k in PIN_KEYS}


def key(row):
    return tuple(row[k] for k in PIN_KEYS)


def recipe_key(row):
    return (*key(row), row["recipe_id"])


def validate_local(shape, obj):
    return Draft202012Validator(shape).is_valid(obj)


def call(ports, name, request):
    fn = ports.get(name) if isinstance(ports, Mapping) else None
    need(callable(fn), "dependency-unavailable")
    try:
        # Isolate request objects from mutation by an injected callable.
        reply = fn(json.loads(encode(request)))
        raw = encode(reply)
        need(len(raw) <= MAX_REQUEST, "dependency-response-mismatch")
        return json.loads(raw)
    except Halt:
        raise
    except Exception:
        raise Halt("blocked", "dependency-unresolved") from None


def authorize(ports, request):
    q = {"format": "orkestra.model-graph-fixture-policy/1.0",
         "scope": request["payload"]["scope"], "operation": request["operation"],
         "request_id": request["request_id"], "version": VERSION,
         "payload_sha256": fingerprint(request["payload"]), "simulation_only": True}
    reply = call(ports, "fixture-authority", q)
    expected = {**q, "fixture_only": True, "allowed": True, "revoked": False}
    # Canonical comparison avoids bool/int equality or ignored extra fields.
    need(encode(reply) == encode(expected), "scope-policy-unresolved")


def dependency(ports, name, rid, operation, payload, expected):
    slug = {"P001": "registry", "P015": "provenance"}[name]
    q = {"format": "orkestra.workstream-request/1.0", "workstream": slug,
         "operation": operation, "request_id": "p003-" + fingerprint([rid, name, operation, payload]),
         "simulation_only": True, "payload": payload}
    reply = call(ports, name, q)
    try:
        schema("workstream-result", reply)
    except ValidationError:
        raise Halt("blocked", "dependency-response-mismatch") from None
    need(all(reply[k] == q[k] for k in ("workstream", "operation", "request_id")),
         "dependency-response-mismatch")
    need(reply["status"] == "ok", "dependency-unresolved")
    need(encode(reply["data"]) == encode(expected) and reply["issues"] == [],
         "dependency-response-mismatch")


def registry_expected(scope, ref):
    body = {"scope": scope, **pin(ref), "upstream_sha256": UPSTREAM,
            "ecosystem_sha256": ECOSYSTEM, "status": "candidate_design_only",
            "owner_admitted": False, "deployed": False}
    return {**body, "review_receipt": {"format": "orkestra.registry-local-review/1.0",
            "evidence_level": "local_schema_and_reference_checks_only",
            "sha256": fingerprint(body), "native_qualified": False}}


def load_frozen():
    try:
        raws = [(ROOT / p).read_bytes() for p in
                ("library/upstream/index.json", "library/ecosystem/catalog.json")]
    except OSError:
        raise Halt("blocked", "frozen-source-unavailable") from None
    need([sha256(r).hexdigest() for r in raws] == [UPSTREAM, ECOSYSTEM],
         "frozen-source-pin-mismatch")
    upstream, catalogue = (strict_json(r.decode("utf-8")) for r in raws)
    return upstream["entries"], {c["capability_id"]: c for c in catalogue["components"]}


def order_graph(ids, pairs):
    """Dependent -> prerequisite. Stable lexical topological order; no recursion."""
    pending = {i: set() for i in ids}
    for a, b in pairs:
        require(a in pending and b in pending and a != b, "invalid-edge")
        pending[a].add(b)
    order = []
    while pending:
        ready = sorted(i for i, deps in pending.items() if not deps)
        require(ready, "dependency-cycle")
        order.extend(ready)
        ready_set = set(ready)
        pending = {i: deps - ready_set for i, deps in pending.items() if i not in ready_set}
    return order


def input_graph(p):
    nodes = {n["id"]: n["pin"] for n in p["nodes"]}
    require(len(nodes) == len(p["nodes"]), "duplicate-node")
    require(len({recipe_key(n) for n in nodes.values()}) == len(nodes), "duplicate-recipe")
    artifacts = {key(a): a for a in p["artifacts"]}
    require(len(artifacts) == len(p["artifacts"]), "duplicate-artifact")
    require(len({(a["pack_id"], a["version"]) for a in artifacts.values()}) == len(artifacts),
            "immutable-revision-conflict")
    active = {key(n) for n in nodes.values()}
    if "change" in p:
        change = p["change"]
        require(change["node"] in nodes, "unknown-change-node")
        before, replacement = nodes[change["node"]], change["replacement"]
        require((before["pack_id"], before["recipe_id"]) ==
                (replacement["pack_id"], replacement["recipe_id"]), "different-recipe-identity")
        require(before["version"] != replacement["version"], "immutable-revision-conflict")
        require(recipe_key(replacement) not in {recipe_key(n) for n in nodes.values()},
                "duplicate-recipe")
        active.add(key(replacement))
    require(set(artifacts) == active, "artifact-set-mismatch")
    edges = sorted(p["edges"], key=lambda e: (e["source"], e["target"], e["kind"]))
    require(len({(e["source"], e["target"], e["kind"]) for e in edges}) == len(edges),
            "duplicate-edge")
    # Conservative local rule: even reference-only recipe links must be acyclic.
    order = order_graph(nodes, [(e["source"], e["target"]) for e in edges])
    return nodes, artifacts, edges, order


def resolve_artifact(a, upstream, caps, ports, scope, rid):
    for field, digest_field in (("pack_json", "pack_sha256"), ("bindings_json", "bindings_sha256")):
        text = a[field]
        raw = text.encode("utf-8")
        require(len(raw) <= MAX_ARTIFACT, "artifact-too-large")
        require(sha256(raw).hexdigest() == a[digest_field], "artifact-pin-mismatch")
    # Registry resolves the exact scoped candidate, returning metadata only.
    dependency(ports, "P001", rid, "resolve_revision", {"scope": scope, **pin(a)},
               registry_expected(scope, a))
    for field, digest_field in (("pack_json", "pack_sha256"), ("bindings_json", "bindings_sha256")):
        dependency(ports, "P015", rid, "verify_digest",
                   {"scope": scope, "content": a[field], "encoding": "utf-8",
                    "expected_digest": a[digest_field]},
                   {"digest": a[digest_field], "integrity_only": True})
    try:
        pack = strict_json(a["pack_json"])
        overlay = strict_json(a["bindings_json"])
        check_pack(pack, upstream, UPSTREAM)
        require((pack["pack_id"], pack["version"]) == (a["pack_id"], a["version"]),
                "artifact-identity-mismatch")
        bindings = check_bindings(overlay, {"pack": pack, "sha256": a["pack_sha256"]},
                                  caps, ECOSYSTEM)
    except (ValidationError, ValueError, TypeError):
        raise Halt("rejected", "invalid-artifact") from None
    require(len(pack["models"]) + len(pack["recipes"]) + len(bindings) <= MAX_GRAPH_ITEMS,
            "graph-budget-exceeded")
    return {r["id"]: r for r in pack["recipes"]}, bindings


def recipe_projection(ref, artifact, caps, ports, scope, rid, checked_refs):
    recipes, bindings = artifact
    require(ref["recipe_id"] in recipes, "unknown-recipe")
    r = recipes[ref["recipe_id"]]
    worlds = sorted(({"key": w["key"], "model": w["model"]} for w in r["worlds"]),
                    key=lambda w: w["key"])
    models = sorted({w["model"] for w in worlds})
    rel = sorted(({"from": e["from"], "to": e["to"], "type": e["type"]}
                  for e in r["relations"]), key=lambda e: (e["from"], e["to"], e["type"]))
    # World dependency order and binding dependency closure match the baseline planner.
    w_order = order_graph([w["key"] for w in worlds],
                          [(e["from"], e["to"]) for e in rel if e["type"] == "depends_on"])
    active = {i: b for i, b in bindings.items() if b["model"] in models}
    need(all(d in active for b in active.values() for d in b["depends_on"]),
         "selected-binding-dependency-unresolved")
    b_order = order_graph(active, [(i, d) for i, b in active.items() for d in b["depends_on"]])
    rows = {}
    for i in b_order:
        b = active[i]
        ev = next(e for e in caps[b["capability_id"]]["evidence"] if e["locator"] == b["evidence_locator"])
        reference = {"owner": b["capability_id"], "id": ev["locator"], "version": "2026-12-23",
                     "digest": ev["sha256"], "scope": scope}
        k = (b["capability_id"], ev["locator"], ev["sha256"])
        if k not in checked_refs:
            dependency(ports, "P015", rid, "resolve_ref",
                       {"scope": scope, "reference": reference, "expected_digest": ev["sha256"],
                        "verification": "catalogue_reference"},
                       {"reference": reference, "evidence_level": "pinned-catalogue-member-reference-only"})
            checked_refs.add(k)
        state = ("dependency_unresolved" if any(rows[d]["state"] != "design_reference_only"
                                                for d in b["depends_on"])
                 else "owner_contract_unresolved" if b["mode"] == "handoff_proposal"
                 else "design_reference_only")
        rows[i] = {"id": i, "model": b["model"], "capability_id": b["capability_id"],
                   "need": b["need"], "mode": b["mode"], "state": state,
                   "depends_on": sorted(b["depends_on"]), "evidence_locator": ev["locator"],
                   "evidence_sha256": ev["sha256"], "native_contract": None,
                   "permission_granted": False}
    required = sorted(i for i, b in rows.items() if b["need"] == "required"
                      and b["state"] != "design_reference_only")
    optional = sorted(i for i, b in rows.items() if b["need"] == "optional"
                      and b["state"] != "design_reference_only")
    return {"pin": ref, "models": models, "worlds": worlds, "world_relations": rel,
            "world_order": w_order, "bindings": [rows[i] for i in sorted(rows)],
            "binding_order": b_order, "required_unresolved": required, "optional_unresolved": optional,
            "required_recipe_dependencies_unresolved": [],
            "handoff_state": "blocked" if required else "reference_plan_only"}


def model_matches(edge, projection):
    if edge["kind"] != "requires_model":
        return True
    model = edge["model"]
    # Exact selected model and binding; names/facets/labels never establish identity.
    return any(b["id"] == model["binding_id"] and b["model"] == model["model_id"]
               and b["capability_id"] == model["capability_id"] and b["mode"] == model["mode"]
               and b["need"] == model["need"] for b in projection["bindings"])


def propagate_recipe_blocks(order, edges, projections):
    """Required recipe/model links conservatively inherit target plan blockers.
    Reference-only edges are reviewed for pin compatibility, never grants.
    """
    for i in order:
        blocked = sorted({e["target"] for e in edges if e["source"] == i
                          and e["kind"] != "references_recipe"
                          and projections[e["target"]]["handoff_state"] == "blocked"})
        projections[i]["required_recipe_dependencies_unresolved"] = blocked
        if blocked:
            projections[i]["handoff_state"] = "blocked"


def edge_conflicts(edges, projections):
    conflicts = []
    for e in edges:
        target = projections[e["target"]]
        if e["target_pin"] != target["pin"]:
            conflicts.append({"source": e["source"], "target": e["target"],
                              "kind": e["kind"], "code": "target-pin-mismatch"})
        elif not model_matches(e, target):
            conflicts.append({"source": e["source"], "target": e["target"],
                              "kind": e["kind"], "code": "model-contract-mismatch"})
    return conflicts


def impact(change, nodes, edges, projection, replacement):
    root = change["node"]
    affected = {root}
    while True:
        expanded = affected | {e["source"] for e in edges if e["target"] in affected}
        if expanded == affected:
            break
        affected = expanded
    old = projection[root]
    old_bindings = {b["id"]: b for b in old["bindings"]}
    new_bindings = {b["id"]: b for b in replacement["bindings"]}
    direct = [{"source": e["source"], "target": e["target"], "kind": e["kind"],
               "pin_update_required": True, "model_contract_matches": model_matches(e, replacement)}
              for e in edges if e["target"] == root]
    return {"changed": root, "before_pin": nodes[root], "replacement_pin": change["replacement"],
            "affected": sorted(affected), "direct_dependents": direct,
            "transitive_dependents": sorted(affected - {root} - {e["source"] for e in direct}),
            "removed_models": sorted(set(old["models"]) - set(replacement["models"])),
            "added_models": sorted(set(replacement["models"]) - set(old["models"])),
            "changed_bindings": sorted(i for i in set(old_bindings) | set(new_bindings)
                                       if old_bindings.get(i) != new_bindings.get(i)),
            "replacement_handoff_state": replacement["handoff_state"], "requires_review": True,
            "applied": False}


def execute(request, ports):
    p, op, rid = request["payload"], request["operation"], request["request_id"]
    authorize(ports, request)
    nodes, artifacts, edges, order = input_graph(p)
    upstream, caps = load_frozen()
    scope = p["scope"]
    resolved = {k: resolve_artifact(artifacts[k], upstream, caps, ports, scope, rid)
                for k in sorted(artifacts)}
    refs = set()
    projections = {i: recipe_projection(nodes[i], resolved[key(nodes[i])], caps, ports, scope, rid, refs)
                   for i in sorted(nodes)}
    require(sum(len(v["worlds"]) + len(v["bindings"]) + len(v["world_relations"])
                for v in projections.values()) <= MAX_GRAPH_ITEMS, "graph-budget-exceeded")
    conflicts = edge_conflicts(edges, projections)
    propagate_recipe_blocks(order, edges, projections)
    common = {"scope": scope, "evidence_level": "local-candidate-design-only",
              "native_qualified": False, "permission_granted": False}
    if op == "check_compatibility":
        return {**common, "compatible": not conflicts, "conflicts": conflicts,
                "handoff_blocked_nodes": sorted(i for i, v in projections.items()
                                                if v["handoff_state"] == "blocked")}
    need(not conflicts, "incompatible-graph")
    if op == "impact_preview":
        ref = p["change"]["replacement"]
        replacement = recipe_projection(ref, resolved[key(ref)], caps, ports, scope, rid, refs)
        return {**common, **impact(p["change"], nodes, edges, projections, replacement)}
    body = {**common, "order": order, "nodes": [{"id": i, **v} for i, v in projections.items()],
            "edges": edges, "upstream_sha256": UPSTREAM, "ecosystem_sha256": ECOSYSTEM}
    return {**body, "graph_sha256": fingerprint(body)}


MESSAGES = {
    "invalid-input": "Invalid request or JSON input.",
    "invalid-payload": "Request does not match the operation contract.",
    "unknown-operation": "Unsupported local operation.",
    "request-too-large": "Request exceeds the local budget.",
    "scope-policy-unresolved": "Scoped fixture authorization unavailable.",
    "dependency-unavailable": "A required dependency port is unavailable.",
    "dependency-unresolved": "A required dependency did not resolve.",
    "dependency-response-mismatch": "Dependency acknowledgement did not match the contract.",
    "frozen-source-unavailable": "Required frozen source index unavailable.",
    "frozen-source-pin-mismatch": "Frozen source index failed exact pin verification.",
    "incompatible-graph": "Graph has incompatible exact pins or model contracts; run check_compatibility.",
    "selected-binding-dependency-unresolved": "Selected recipe lacks required binding closure.",
    "local-error": "Local operation did not complete.",
}


def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    q = request if type(request) is dict else {}
    op, rid = q.get("operation"), q.get("request_id")
    res = {"format": "orkestra.workstream-result/1.0", "workstream": SLUG,
           "operation": op if isinstance(op, str) and re.fullmatch(r"[a-z][a-z0-9_]{0,63}", op) else "invalid",
           "request_id": rid if isinstance(rid, str) and 1 <= len(rid) <= 128 else "invalid",
           "simulation_only": True, "native_effect": False, "status": "ok", "data": {}, "issues": []}
    try:
        require(len(encode(q)) <= MAX_REQUEST, "request-too-large")
        schema("workstream-request", q)
        require(q["simulation_only"] is True and q["workstream"] == SLUG
                and op in CONTRACT["operations"], "unknown-operation")
        require(validate_local(CONTRACT["operations"][op]["request"], q["payload"]))
        data = execute(q, ports)
        if not validate_local(CONTRACT["operations"][op]["result"], data):
            raise Halt("error", "invalid-local-result")
        res["data"] = data
    except Halt as e:
        res.update(status=e.status, issues=[{"code": e.code,
                    "message": MESSAGES.get(e.code, "Local graph or artifact validation failed.")}])
    except (ValidationError, ValueError, TypeError, RecursionError, UnicodeError):
        res.update(status="rejected", issues=[{"code": "invalid-input", "message": MESSAGES["invalid-input"]}])
    except Exception:
        res.update(status="error", issues=[{"code": "local-error", "message": MESSAGES["local-error"]}])
    return res
