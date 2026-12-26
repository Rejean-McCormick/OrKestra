"""P010: local immutable publication pointers; no content, native read or effects."""
from pathlib import Path
from typing import Mapping, Callable
from hashlib import sha256
import json
import re
from jsonschema import Draft202012Validator
from orkestra.core import schema, ValidationError

DIR = Path(__file__).resolve().parent
ROOT = DIR.parents[2]
CONTRACT = json.loads((DIR / "contract.json").read_text(encoding="utf-8"))
FLAGS = {"native_handoff_state": "blocked", "native_qualification": "unresolved"}
SLUG = "publications"


class Stop(Exception):
    def __init__(self, status, code):
        self.status, self.code = status, code


def reject(code="invalid-payload"):
    raise Stop("rejected", code)


def block(code="publication-unavailable"):
    raise Stop("blocked", code)


def check(condition, code="invalid-payload"):
    if not condition:
        reject(code)


def confirm(condition, code="publication-unavailable"):
    if not condition:
        block(code)


def encode(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")


def fingerprint(value):
    return sha256(encode(value)).hexdigest()


def plain(value, limit):
    """Bound ordinary JSON before serializing; reject non-JSON types and cycles."""
    stack = [(value, 0)]
    count = 0
    while stack:
        node, depth = stack.pop()
        count += 1
        if depth > 16 or count > 20000:
            raise ValueError("JSON budget")
        if type(node) is dict:
            if len(node) > 512 or any(type(k) is not str or len(k) > 512 for k in node):
                raise ValueError("JSON object")
            stack.extend((v, depth + 1) for v in node.values())
        elif type(node) is list:
            if len(node) > 512:
                raise ValueError("JSON array")
            stack.extend((v, depth + 1) for v in node)
        elif type(node) not in (str, int, bool, float, type(None)):
            raise ValueError("JSON type")
        elif type(node) is str and len(node) > limit:
            raise ValueError("JSON string")
    b = encode(value)
    if len(b) > limit:
        raise ValueError("JSON bytes")
    return json.loads(b)


def valid(spec, value):
    return Draft202012Validator(spec).is_valid(value)


def call(ports, name, request):
    f = ports.get(name)
    confirm(callable(f), "dependency-unavailable")
    try:
        answer = f(plain(request, 262144))
        return plain(answer, 262144)
    except Exception:
        block("dependency-unavailable")


def envelope(workstream, op, rid, payload):
    return {"format": "orkestra.workstream-request/1.0", "workstream": workstream,
            "operation": op, "request_id": rid, "simulation_only": True, "payload": payload}


def check_pins():
    for path, digest in CONTRACT["frozen_pins"].items():
        confirm(sha256((ROOT / path).read_bytes()).hexdigest() == digest, "source-pin-unresolved")
    for pin in CONTRACT["predecessor_pins"].values():
        d = ROOT / "workstreams/platform" / pin["workstream"]
        for name, field in (("module.py", "module_sha256"), ("contract.json", "contract_sha256")):
            confirm(sha256((d / name).read_bytes()).hexdigest() == pin[field], "dependency-pin-unresolved")


def dependency(ports, name, op, rid, payload):
    spec = CONTRACT["ports"][name]["operations"][op]
    confirm(valid(spec["request"], payload), "dependency-contract-unresolved")
    # Correlation is deterministic and bound to each full child request, not an owner receipt.
    child = "p010-" + fingerprint([rid, name, op, payload])
    q = envelope(CONTRACT["predecessor_pins"][name]["workstream"], op, child, payload)
    r = call(ports, name, q)
    try:
        schema("workstream-result", r)
    except (ValidationError, ValueError, TypeError):
        block("dependency-contract-unresolved")
    confirm(all(r[k] == q[k] for k in ("workstream", "operation", "request_id"))
            and r["simulation_only"] is True and r["native_effect"] is False
            and r["status"] == "ok" and r["issues"] == []
            and valid(spec["result"], r["data"]), "dependency-unresolved")
    return r["data"]


def provenance(ports, p, rid):
    for owner in CONTRACT["owner_references"]:
        if owner["capability_id"] != p["owner"]:
            continue
        for e in owner["evidence"]:
            ref = {"owner": p["owner"], "id": e["locator"], "version": p["source_version"],
                   "digest": e["sha256"], "scope": p["scope"]}
            query = {"scope": p["scope"], "reference": ref, "expected_digest": e["sha256"],
                     "verification": "catalogue_reference"}
            answer = dependency(ports, "P015", "resolve_ref", rid, query)
            confirm(answer == {"reference": ref, "evidence_level": "pinned-catalogue-member-reference-only"},
                    "source-pin-unresolved")
        return
    block("source-pin-unresolved")


def revision(p):
    return {k: p[k] for k in ("version", "digest")}


def pointer(p):
    return {k: p[k] for k in ("scope", "owner", "ref", "version", "digest")}


def policy(ports, p, operation, rid):
    """Installed P009 only preflights empty projection. Pointer consent is separate."""
    op = "authorize_read" if operation == "get_revision" else "authorize_action_intent"
    query = {k: p[k] for k in ("scope", "subject", "owner", "version",
                                "identity_version", "source_version", "role")}
    query.update(resource=p["ref"], resource_digest=p["digest"], projection={})
    if op == "authorize_action_intent":
        query["intent"] = operation.replace("_", "-")
    r = dependency(ports, "P009", op, rid, query)
    confirm(r == {"view": {}, "fixture_allow": True, "native_action_approved": False,
                   **FLAGS}, "policy-unresolved")


def publication(ports, p, operation, rid):
    policy(ports, p, operation, rid)
    binding = {"request_id": rid, "operation": operation, "payload": p, "simulation_only": True}
    spec = CONTRACT["ports"]["fixture-publication"]
    confirm(valid(spec["request"], binding), "dependency-contract-unresolved")
    r = call(ports, "fixture-publication", binding)
    confirm(valid(spec["response"], r) and r["fixture_only"] is True and r["binding"] == binding,
            "publication-unavailable")
    confirm(r["decision"] == "allow" and r["record"] is not None
            and revision(r["record"]) == revision(p), "publication-unavailable")
    confirm(r["state"] == "available" or
            (operation == "revoke_projection" and r["state"] == "withdrawn"),
            "publication-unavailable")
    if operation == "register_reference":
        confirm(r["record"]["supersedes"] == p["supersedes"], "publication-unavailable")
    return r


def verify_current(ports, p, op, rid, previous):
    confirm(publication(ports, p, op, rid) == previous, "publication-unavailable")


def check_graph(state):
    """Validate all records in the scoped partition: a single immutable chain."""
    rows = {}
    children = {}
    roots = []
    for row in state["records"]:
        ver = row["version"]
        confirm(ver not in rows, "invalid-lineage")
        rows[ver] = row
    for ver, row in rows.items():
        parent = row["supersedes"]
        if parent is None:
            roots.append(ver)
            continue
        pv = parent["version"]
        confirm(pv != ver and pv in rows and revision(rows[pv]) == parent and pv not in children,
                "invalid-lineage")
        children[pv] = ver
    confirm(not rows or len(roots) == 1, "invalid-lineage")
    visited = set()
    v = roots[0] if roots else None
    while v is not None:
        confirm(v not in visited, "invalid-lineage")
        visited.add(v)
        v = children.get(v)
    confirm(len(visited) == len(rows) and set(state["revoked"]) <= set(rows), "invalid-lineage")
    return rows, children


def snapshot(ports, key, rid):
    q = {"action": "snapshot", "key": key, "simulation_only": True, "request_id": rid}
    spec = CONTRACT["ports"]["fixture-store"]
    out = call(ports, "fixture-store", q)
    confirm(valid(spec["snapshot_response"], out) and out["fixture_only"] is True
            and out["binding"] == q and out["token"] == fingerprint(out["state"]),
            "store-unresolved")
    check_graph(out["state"])
    return out["state"], out["token"]


def commit(ports, key, rid, token, state):
    q = {"action": "compare_and_swap", "key": key, "simulation_only": True,
         "request_id": rid, "expected": token, "state": state}
    spec = CONTRACT["ports"]["fixture-store"]
    confirm(valid(spec["request"], q), "store-unresolved")
    check_graph(state)
    r = call(ports, "fixture-store", q)
    confirm(valid(spec["commit_response"], r) and r["fixture_only"] is True
            and r["binding"] == q and r["committed"] is True, "store-conflict")


def read_payload(p, row):
    return {k: v for k, v in p.items() if k != "supersedes"} | revision(row)


def visible_link(ports, p, row, state, rid, epoch):
    """No indication of a denied, missing, withdrawn or locally revoked edge."""
    if row["version"] in state["revoked"]:
        return None
    q = read_payload(p, row)
    try:
        a = publication(ports, q, "get_revision", rid)
        if a["record"] != row or a["epoch"] != epoch:
            return None
        verify_current(ports, q, "get_revision", rid, a)
    except Stop:
        return None
    return revision(row)


def execute(op, p, ports, rid):
    check_pins()
    # Only one of the assigned owner capability IDs is directly supported by the installed
    # P009/P008 contract chain. Never route other owners through this identity.
    confirm(p["owner"] == "konnaxion.civic-context", "owner-policy-unsupported")
    provenance(ports, p, rid)
    proof = publication(ports, p, op, rid)
    record = proof["record"]
    key = {k: p[k] for k in ("scope", "owner", "ref")}
    state, token = snapshot(ports, key, rid)
    rows, children = check_graph(state)
    existing = rows.get(p["version"])

    if op == "register_reference":
        # Local register permission does not imply pointer disclosure.
        rp = read_payload(p, record)
        read_proof = publication(ports, rp, "get_revision", rid)
        confirm(read_proof["record"] == record and read_proof["epoch"] == proof["epoch"],
                "publication-unavailable")
        confirm(p["version"] not in state["revoked"], "publication-unavailable")
        if existing is not None:
            check(existing == record, "revision-conflict")
            idempotent = True
        else:
            parent = record["supersedes"]
            if parent is None:
                check(not rows, "lineage-conflict")
            else:
                check(parent["version"] != p["version"], "lineage-conflict")
                previous = rows.get(parent["version"])
                confirm(previous is not None and revision(previous) == parent, "publication-unavailable")
                check(parent["version"] not in children, "lineage-conflict")
            confirm(len(rows) < 128, "store-limit")
            state["records"].append(record)
            state["records"].sort(key=lambda r: r["version"])
            idempotent = False
        verify_current(ports, p, op, rid, proof)
        verify_current(ports, rp, "get_revision", rid, read_proof)
        if not idempotent:
            commit(ports, key, rid, token, state)
        else:
            confirm(snapshot(ports, key, rid)[1] == token, "store-conflict")
        return {"reference": pointer(p), "idempotent": idempotent, **FLAGS}

    confirm(existing is not None and existing == record, "publication-unavailable")
    if op == "revoke_projection":
        idempotent = p["version"] in state["revoked"]
        verify_current(ports, p, op, rid, proof)
        if not idempotent:
            state["revoked"].append(p["version"])
            state["revoked"].sort()
            commit(ports, key, rid, token, state)
        else:
            confirm(snapshot(ports, key, rid)[1] == token, "store-conflict")
        return {"revoked": True, "idempotent": idempotent, **FLAGS}

    confirm(p["version"] not in state["revoked"], "publication-unavailable")
    out = {"reference": pointer(p), **FLAGS}
    if existing["supersedes"] is not None:
        parent = rows[existing["supersedes"]["version"]]
        link = visible_link(ports, p, parent, state, rid, proof["epoch"])
        if link is not None:
            out["supersedes"] = link
    if p["version"] in children:
        child = rows[children[p["version"]]]
        link = visible_link(ports, p, child, state, rid, proof["epoch"])
        if link is not None:
            out["superseded_by"] = link
    verify_current(ports, p, op, rid, proof)
    confirm(snapshot(ports, key, rid)[1] == token, "store-conflict")
    return out


def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    q = request if type(request) is dict else {}
    op, rid = q.get("operation"), q.get("request_id")
    result = {"format": "orkestra.workstream-result/1.0", "workstream": SLUG,
              "operation": op if isinstance(op, str) and re.fullmatch(r"[a-z][a-z0-9_]{0,63}", op) else "invalid",
              "request_id": rid if isinstance(rid, str) and 1 <= len(rid) <= 128 else "invalid",
              "status": "ok", "data": {}, "issues": [], "simulation_only": True, "native_effect": False}
    try:
        q = plain(request, 32768)
        schema("workstream-request", q)
        check(q["workstream"] == SLUG and op in CONTRACT["operations"], "unknown-operation")
        p = q["payload"]
        check(valid(CONTRACT["operations"][op]["request"], p))
        data = execute(op, p, ports, rid)
        confirm(valid(CONTRACT["operations"][op]["result"], data), "local-result-unresolved")
        result["data"] = data
    except Stop as exc:
        result.update(status=exc.status, issues=[{"code": exc.code,
                      "message": "Local reference prerequisite or validation did not pass."}])
    except (ValidationError, ValueError, TypeError, RecursionError, UnicodeError):
        result.update(status="rejected", issues=[{"code": "invalid-input", "message": "Validation failed."}])
    except OSError:
        result.update(status="blocked", issues=[{"code": "dependency-pin-unresolved", "message": "Local prerequisite unavailable."}])
    except Exception:
        result.update(status="error", issues=[{"code": "local-error", "message": "Local operation did not complete."}])
    return result
