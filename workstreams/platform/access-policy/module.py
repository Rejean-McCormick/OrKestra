"""P009: fixture-only, fail-closed policy prerequisite and disclosure preflight."""
from pathlib import Path
from typing import Mapping, Callable
from hashlib import sha256
import json
import re
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[3]
CONTRACT = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))
SLUG = "access-policy"
REQUEST = json.loads((ROOT / "schemas/workstream-request.schema.json").read_text(encoding="utf-8"))
RESULT = json.loads((ROOT / "schemas/workstream-result.schema.json").read_text(encoding="utf-8"))
OWNERS = {item["capability_id"]: item for item in CONTRACT["owner_references"]}
TARGETS = set(CONTRACT["ports"]["P008"]["request_payload"]["properties"]["owner"]["enum"])
SAFE = CONTRACT["operations"]["authorize_read"]["result"]["properties"]["view"]["properties"]


class Stop(Exception):
    def __init__(self, status, code):
        self.status, self.code = status, code


def check(ok, code="prerequisite-unavailable", status="blocked"):
    if not ok:
        raise Stop(status, code)


def encoded(value, limit):
    """Strict bounded plain JSON; reject non-JSON, excessive depth and cyclic objects."""
    budget = [limit]
    def walk(x, depth):
        # Aggregate pre-serialization work bound in addition to per-node limits.
        budget[0] -= 1
        if budget[0] < 0 or depth > 12:
            raise ValueError("depth")
        if type(x) is dict:
            if len(x) > 128 or any(type(k) is not str or len(k) > 512 for k in x):
                raise ValueError("object")
            for k, v in x.items():
                budget[0] -= len(k.encode("utf-8"))
                walk(v, depth + 1)
        elif type(x) is list:
            if len(x) > 128:
                raise ValueError("array")
            for v in x:
                walk(v, depth + 1)
        elif type(x) is str:
            if len(x) > limit:
                raise ValueError("string")
            budget[0] -= len(x.encode("utf-8"))
            if budget[0] < 0:
                raise ValueError("bytes")
        elif type(x) is int:
            if abs(x) > 10**15:
                raise ValueError("integer")
        elif x is not None and type(x) not in (bool, float):
            raise ValueError("type")
    walk(value, 0)
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True,
                     separators=(",", ":"), allow_nan=False).encode("utf-8")
    if len(raw) > limit:
        raise ValueError("bytes")
    return raw


def clone(value, limit=65536):
    return json.loads(encoded(value, limit))


def valid(shape, value):
    return Draft202012Validator(shape).is_valid(value)


def exact(a, b):
    return encoded(a, 65536) == encoded(b, 65536)


def invoke(ports, name, query):
    """No endpoint lookup; strip port exceptions and isolate mutable callback values."""
    try:
        fn = ports.get(name)
    except Exception:
        raise Stop("blocked", "prerequisite-unavailable") from None
    check(callable(fn), "port-unavailable")
    try:
        return clone(fn(clone(query)))
    except Exception:
        raise Stop("blocked", "prerequisite-unavailable") from None


def verify_pins():
    for name, expected in CONTRACT["frozen_pins"].items():
        check(sha256((ROOT / name).read_bytes()).hexdigest() == expected, "source-pin-mismatch")
    for pinned in CONTRACT["predecessor_pins"].values():
        for name in ("contract", "module"):
            path = ROOT / pinned["path"] / (name + (".json" if name == "contract" else ".py"))
            check(sha256(path.read_bytes()).hexdigest() == pinned[name + "_sha256"],
                  "predecessor-pin-mismatch")


def envelope(workstream, operation, rid, payload):
    return {"format": "orkestra.workstream-request/1.0", "workstream": workstream,
            "operation": operation, "request_id": rid, "simulation_only": True,
            "payload": payload}


def dependency(ports, name, query):
    spec = CONTRACT["ports"][name]
    check(valid(spec["request_payload"], query["payload"]), "unsupported-dependency")
    r = invoke(ports, name, query)
    check(valid(RESULT, r) and all(r[k] == query[k] for k in
          ("workstream", "operation", "request_id")) and r["status"] == "ok"
          and r["issues"] == [] and r["simulation_only"] is True and r["native_effect"] is False,
          "prerequisite-unavailable")
    check(valid(spec["success_payload"], r["data"]), "prerequisite-unavailable")
    return r["data"]


def resolve_source(ports, owner, scope, rid, date):
    # Use exact design locators from the reviewed immutable catalogue; never a user path.
    e = OWNERS[owner]["evidence"][0]
    ref = {"owner": owner, "id": e["locator"], "version": date,
           "digest": e["sha256"], "scope": scope}
    q = envelope("provenance", "resolve_ref", rid, {"scope": scope, "reference": ref,
                 "expected_digest": e["sha256"], "verification": "catalogue_reference"})
    r = dependency(ports, "P015", q)
    check(exact(r["reference"], ref) and r["evidence_level"] ==
          "pinned-catalogue-member-reference-only", "source-unresolved")


def policy_state(ports, binding):
    s = invoke(ports, "fixture-policy-state", binding)
    check(valid(CONTRACT["ports"]["fixture-policy-state"]["response"], s)
          and exact(s["binding"], binding) and s["revoked"] is False
          and type(s["now"]) is int and type(s["grant_epoch"]) is int, "policy-unavailable")
    return s


def execute(q, ports):
    p, op, rid = q["payload"], q["operation"], q["request_id"]
    check(p["owner"] in TARGETS, "unsupported-owner-context")
    check(p["source_version"] == CONTRACT["source_date"], "source-unresolved")
    try:
        verify_pins()
    except OSError:
        raise Stop("blocked", "source-unresolved") from None
    # No identity is granted by a recipe. P008 provides an owner-local mapping proposal.
    identity = {k: p[k] for k in ("scope", "subject", "owner", "source_version", "role")}
    identity["version"] = p["identity_version"]
    r = dependency(ports, "P008", envelope("identity", "resolve_context", rid, identity))
    check(r["scope"] == p["scope"] and r["owner"] == p["owner"]
          and r["proposal"]["functional_role"] == p["role"]
          and r["authority_granted"] is False, "prerequisite-unavailable")
    for owner in (p["owner"], "konfid.policy-binding"):
        resolve_source(ports, owner, p["scope"], rid, p["source_version"])

    # No raw proposed projection goes to dependency or policy ports.
    binding = {k: p[k] for k in ("scope", "subject", "owner", "resource", "version",
                               "resource_digest", "identity_version", "source_version", "role")}
    binding.update(account_ref=r["account_ref"], affiliation_ref=r["proposal"]["affiliation_ref"],
                   request_id=rid, operation=op, simulation_only=True,
                   payload_sha256=sha256(encoded(p, 16384)).hexdigest())
    first = policy_state(ports, binding)
    receipt = invoke(ports, "fixture-policy", binding)
    check(valid(CONTRACT["ports"]["fixture-policy"]["response"], receipt)
          and exact(receipt["binding"], binding)
          and all(type(receipt[k]) is int for k in ("issued_at", "expires_at", "grant_epoch")),
          "policy-unavailable")
    # Re-read current clock and policy/grant generation before any disclosure.
    last = policy_state(ports, binding)
    keys = ("policy_revision", "policy_digest", "grant_epoch", "revoked")
    check(all(exact(first[k], last[k]) and exact(last[k], receipt[k]) for k in keys)
          and receipt["decision"] == "allow" and receipt["revoked"] is False
          and receipt["obligations"] == []
          and receipt["issued_at"] <= first["now"] <= last["now"] < receipt["expires_at"]
          and 0 < receipt["expires_at"] - receipt["issued_at"] <= 60,
          "policy-unavailable")

    view = {}
    if op != "authorize_action_intent":
        for key in sorted(receipt["allowed_fields"]):
            if key in p["projection"]:
                value = p["projection"][key]
                check(valid(SAFE[key], value), "projection-unavailable")
                view[key] = value
    else:
        check(receipt["allowed_fields"] == [], "policy-unavailable")
    return {"view": view, "fixture_allow": True, "native_action_approved": False,
            "native_handoff_state": "blocked", "native_qualification": "unresolved"}


def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    q = request if type(request) is dict else {}
    op, rid = q.get("operation"), q.get("request_id")
    out = {"format": "orkestra.workstream-result/1.0", "workstream": SLUG,
           "operation": op if type(op) is str and re.fullmatch(r"[a-z][a-z0-9_]{0,63}", op) else "invalid",
           "request_id": rid if type(rid) is str and 1 <= len(rid) <= 128 else "invalid",
           "simulation_only": True, "native_effect": False, "status": "ok", "data": {}, "issues": []}
    try:
        try:
            q = clone(q, 16384)
        except (ValueError, TypeError, RecursionError, UnicodeError):
            raise Stop("rejected", "invalid-input") from None
        check(valid(REQUEST, q) and q["workstream"] == SLUG and
              q["operation"] in CONTRACT["operations"], "invalid-envelope", "rejected")
        check(valid(CONTRACT["operations"][op]["request"], q["payload"]),
              "invalid-payload", "rejected")
        data = execute(q, ports)
        check(valid(CONTRACT["operations"][op]["result"], data), "invalid-local-result", "error")
        out["data"] = data
    except Stop as exc:
        out.update(status=exc.status, data={}, issues=[{"code": exc.code,
                   "message": "Local simulation prerequisite or input validation did not pass."}])
    except Exception:
        out.update(status="error", data={}, issues=[{"code": "controlled-error",
                   "message": "Local simulation did not complete."}])
    return out
