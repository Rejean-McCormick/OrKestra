"""P008 scoped identity-reference planner; fixture-only, no authentication or native effects."""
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
CATALOG_PIN = "e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783"
UPSTREAM_PIN = "b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f"
CAPTURE_DATE = "2026-12-23"
POLICY_OWNER = "konfid.policy-binding"
MAX_REQUEST = 16_384
MAX_RESPONSE = 262_144
MAX_ROWS = 128
MAX_TTL = 60

class Stop(Exception):
    def __init__(self, status, code):
        self.status, self.code = status, code

def block(code="identity-unavailable"):
    raise Stop("blocked", code)

def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")

def valid(s, value):
    return Draft202012Validator(s).is_valid(value)

def ref_id(x):
    return isinstance(x, str) and re.fullmatch(r"[a-z][a-z0-9-]{0,63}", x) is not None

def clean_json(value, budget):
    # Enforce an ingress budget before serialization, even for deeply nested or huge values.
    # Exact JSON types only: no Python object hooks, no tuple coercion, no NaN.
    todo = [(value, 0)]
    size = 0
    while todo:
        node, depth = todo.pop()
        size += 8
        if size > budget or depth > 12:
            raise ValueError("JSON budget")
        if type(node) is dict:
            if len(node) > MAX_ROWS:
                raise ValueError("JSON width")
            for key, item in node.items():
                if type(key) is not str or len(key) > 512:
                    raise ValueError("JSON key")
                size += len(key)
                todo.append((item, depth + 1))
        elif type(node) is list:
            if len(node) > MAX_ROWS:
                raise ValueError("JSON width")
            todo.extend((item, depth + 1) for item in node)
        elif type(node) is str:
            size += len(node)
        elif type(node) is int:
            if node.bit_length() > 64:
                raise ValueError("integer budget")
        elif node is not None and type(node) is not bool:
            raise ValueError("non-JSON or unsupported number")
        if size > budget:
            raise ValueError("JSON budget")
    raw = encode(value)
    if len(raw) > budget:
        raise ValueError("JSON byte budget")
    return json.loads(raw)

def invoke(ports, name, query):
    try:
        fn = ports.get(name)
        if not callable(fn):
            block("dependency-unavailable")
        # Isolate the caller and the expected binding from port-side mutations.
        answer = fn(clean_json(query, MAX_REQUEST))
        answer = clean_json(answer, MAX_RESPONSE)
        if type(answer) is not dict:
            block()
        return answer
    except Stop:
        raise
    except Exception:
        block()

def fixture(ports, name, query):
    answer = invoke(ports, name, query)
    spec = CONTRACT["ports"][name]
    if not valid(spec["response"], answer) or answer["binding"] != query:
        block()
    return answer

def clock(ports, query):
    return fixture(ports, "fixture-clock", query)["now"]

def check_sources(ports, query):
    # P015 owns provenance, not identity or policy. Resolve exact documentary
    # references through its existing resolve_ref port, never import sibling code.
    try:
        raw = (ROOT / "library/ecosystem/catalog.json").read_bytes()
        upstream = (ROOT / "library/upstream/index.json").read_bytes()
        if sha256(raw).hexdigest() != CATALOG_PIN or sha256(upstream).hexdigest() != UPSTREAM_PIN:
            block("source-unresolved")
        catalog = json.loads(raw)
        if catalog["source_date"] != query["source_version"]:
            block("source-unresolved")
        records = {c["capability_id"]: c for c in catalog["components"]}
        for owner in (POLICY_OWNER, query["owner"]):
            record = records[owner]
            if record["availability"] != "snapshot_reference_only" or record["adopted_contract"] is not None:
                block("source-unresolved")
            for item in record["evidence"]:
                ref = {"owner": owner, "id": item["locator"], "digest": item["sha256"],
                       "version": CAPTURE_DATE, "scope": query["scope"]}
                rid = "p008-" + sha256(encode([query, ref])).hexdigest()
                req = {"format": "orkestra.workstream-request/1.0", "workstream": "provenance",
                       "operation": "resolve_ref", "request_id": rid, "simulation_only": True,
                       "payload": {"scope": query["scope"], "reference": ref,
                                   "expected_digest": ref["digest"], "verification": "catalogue_reference"}}
                answer = invoke(ports, "P015", req)
                try:
                    schema("workstream-result", answer)
                except ValidationError:
                    block("source-unresolved")
                expected = {"format": "orkestra.workstream-result/1.0", "workstream": "provenance",
                            "operation": "resolve_ref", "request_id": rid, "simulation_only": True,
                            "native_effect": False, "status": "ok", "issues": [],
                            "data": {"reference": ref, "evidence_level": "pinned-catalogue-member-reference-only"}}
                if answer != expected:
                    block("source-unresolved")
    except Stop:
        raise
    except (OSError, ValueError, TypeError, KeyError):
        block("source-unresolved")

def check_policy(policy, now):
    if (policy["allowed"] is not True or policy["revoked"] is not False
            or policy["ambiguous"] is not False or not ref_id(policy["account_ref"])
            or not policy["issued_at"] <= now < policy["expires_at"]
            or not 0 < policy["expires_at"] - policy["issued_at"] <= MAX_TTL):
        block()

def execute(op, p, request_id, ports):
    query = {"request_id": request_id, "operation": op, **p, "simulation_only": True}
    # An untrusted scope/subject only asks a question. The trusted fixture
    # policy is configured independently with its caller/account/scope.
    now = clock(ports, query)
    policy = fixture(ports, "fixture-policy", query)
    check_policy(policy, now)
    check_sources(ports, query)
    accounts = fixture(ports, "fixture-account", query)
    if (accounts["ambiguous"] is not False or accounts["revoked"] is not False
            or accounts["account_ref"] != policy["account_ref"]):
        block()
    # Filter before interpreting any hidden row. Only policy-approved affiliation
    # refs at the exact owner, organization and account are allowed to contribute.
    allowed = set(policy["allowed_affiliations"])
    visible = {}
    seen = set()
    for row in accounts["affiliations"]:
        if not isinstance(row, dict):
            continue
        aid = row.get("affiliation_ref")
        if (not ref_id(aid) or aid not in allowed
                or row.get("scope") != p["scope"] or row.get("subject") != p["subject"]
                or row.get("owner") != p["owner"] or row.get("account_ref") != policy["account_ref"]):
            continue
        # Contradictory rows for an approved reference fail closed, even if
        # one row is denied, hidden or revoked. Never return either row.
        if aid in seen:
            block()
        seen.add(aid)
        if row.get("visible") is not True or row.get("active") is not True or row.get("revoked") is not False:
            continue
        if not valid(CONTRACT["visible_affiliation_schema"], row):
            block()
        if row["version"] != p["version"]:
            block()
        roles = [m["functional_role"] for m in row["role_mappings"]]
        if len(roles) != len(set(roles)):
            block()
        visible[aid] = row
    # Recheck policy and time immediately before output. Changed bindings or
    # a narrowed/widened affiliation set force a new request, never reuse.
    final_policy = fixture(ports, "fixture-policy", query)
    end = clock(ports, query)
    check_policy(final_policy, end)
    if (not now <= end < policy["expires_at"]
            or final_policy["account_ref"] != policy["account_ref"]
            or set(final_policy["allowed_affiliations"]) != allowed):
        block()

    base = {"scope": p["scope"], "owner": p["owner"], "authority_granted": False,
            "native_handoff_state": "blocked", "native_qualification": "unresolved"}
    if op == "list_affiliations":
        # Empty/hidden/missing yield only an empty authorized projection, no hidden counts.
        return {**base, "affiliations": [{"affiliation_ref": aid} for aid in sorted(visible)]}
    proposals = []
    for aid, row in visible.items():
        for mapping in row["role_mappings"]:
            if mapping["functional_role"] == p["role"] and mapping["allowed"] is True:
                proposals.append({"affiliation_ref": aid, "functional_role": p["role"],
                                  "native_role_proposal": mapping["native_role"]})
    if len(proposals) != 1:
        block()
    if op == "resolve_context":
        return {**base, "account_ref": policy["account_ref"], "proposal": proposals[0]}
    return {**base, "proposal": proposals[0], "explanation": "owner-local-mapping-proposal-only"}

MESSAGES = {
    "invalid-input": "The local request is not supported.",
    "invalid-payload": "The local operation payload is invalid.",
    "identity-unavailable": "No authorized, unambiguous local identity projection is available.",
    "dependency-unavailable": "A required reviewed fixture port is unavailable.",
    "source-unresolved": "A required documentary reference is unresolved.",
    "local-error": "The local operation did not complete."
}

def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    q = request if type(request) is dict else {}
    op, rid = q.get("operation"), q.get("request_id")
    result = {"format": "orkestra.workstream-result/1.0", "workstream": "identity",
              "operation": op if isinstance(op, str) and re.fullmatch(r"[a-z][a-z0-9_]{0,63}", op) else "invalid",
              "request_id": rid if isinstance(rid, str) and 1 <= len(rid) <= 128 else "invalid",
              "status": "ok", "data": {}, "issues": [], "simulation_only": True, "native_effect": False}
    try:
        q = clean_json(q, MAX_REQUEST)
        schema("workstream-request", q)
        if q["workstream"] != "identity" or op not in CONTRACT["operations"]:
            raise Stop("rejected", "invalid-input")
        if not valid(CONTRACT["operations"][op]["request"], q["payload"]):
            raise Stop("rejected", "invalid-payload")
        if q["payload"]["source_version"] != CAPTURE_DATE:
            block("source-unresolved")
        data = execute(op, q["payload"], rid, ports)
        if not valid(CONTRACT["operations"][op]["result"], data):
            raise Stop("error", "local-error")
        result["data"] = data
    except Stop as e:
        result.update(status=e.status, data={}, issues=[{"code": e.code, "message": MESSAGES[e.code]}])
    except (ValidationError, ValueError, TypeError, RecursionError):
        result.update(status="rejected", data={}, issues=[{"code": "invalid-input", "message": MESSAGES["invalid-input"]}])
    except Exception:
        result.update(status="error", data={}, issues=[{"code": "local-error", "message": MESSAGES["local-error"]}])
    return result
