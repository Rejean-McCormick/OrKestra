"""P021 local profile preflight. No native envelope, dispatch, receipt or retry."""
from pathlib import Path
from typing import Mapping, Callable
from hashlib import sha256
import json
import re
from jsonschema import Draft202012Validator, FormatChecker

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = json.loads((HERE / "contract.json").read_text(encoding="utf-8"))
REQUEST = json.loads((ROOT / "schemas/workstream-request.schema.json").read_text(encoding="utf-8"))
RESULT = json.loads((ROOT / "schemas/workstream-result.schema.json").read_text(encoding="utf-8"))
OWNERS = {item["capability_id"]: item for item in CONTRACT["owner_dependencies"]}
DIRECT = {"orgo": "orgo.operational-work", "konnaxion": "konnaxion.civic-context"}
SLUG = "kernel-delivery"


class Stop(Exception):
    def __init__(self, code, status="blocked"):
        self.code, self.status = code, status


def check(condition, code="prerequisite-unavailable", status="blocked"):
    if not condition:
        raise Stop(code, status)


def encoded(value, limit=65536):
    """Bound work before serialization; accept only finite, ordinary JSON."""
    budget = [limit]

    def walk(v, depth):
        budget[0] -= 1
        if budget[0] < 0 or depth > 12:
            raise ValueError("bound")
        if type(v) is dict:
            if len(v) > 128 or any(type(k) is not str or len(k) > 512 for k in v):
                raise ValueError("object")
            for k, x in v.items():
                budget[0] -= len(k.encode("utf-8"))
                walk(x, depth + 1)
        elif type(v) is list:
            if len(v) > 128:
                raise ValueError("array")
            for x in v:
                walk(x, depth + 1)
        elif type(v) is str:
            if len(v) > limit:
                raise ValueError("string")
            budget[0] -= len(v.encode("utf-8"))
        elif type(v) is int:
            if abs(v) > 2**53-1:
                raise ValueError("integer")
        elif v is not None and type(v) not in (bool, float):
            raise ValueError("type")
        if budget[0] < 0:
            raise ValueError("budget")

    walk(value, 0)
    out = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                     allow_nan=False).encode("utf-8")
    if len(out) > limit:
        raise ValueError("size")
    return out


def clone(value, limit=65536):
    return json.loads(encoded(value, limit))


def fingerprint(value):
    """Local JSON fingerprint, explicitly NOT IK semantic RFC 8785 JCS."""
    return sha256(encoded(value)).hexdigest()


def exact(a, b):
    return encoded(a) == encoded(b)


def valid(schema, value):
    return Draft202012Validator(schema, format_checker=FormatChecker()).is_valid(value)


def invoke(ports, name, query):
    try:
        fn = ports.get(name)
    except Exception:
        raise Stop("prerequisite-unavailable") from None
    check(callable(fn), "port-unavailable")
    try:
        return clone(fn(clone(query)))
    except Exception:
        raise Stop("prerequisite-unavailable") from None


def verify_pins():
    for file, expected in CONTRACT["frozen_pins"].items():
        try:
            actual = sha256((ROOT / file).read_bytes()).hexdigest()
        except OSError:
            actual = None
        check(actual == expected, "source-pin-mismatch")
    for pin in CONTRACT["predecessor_pins"].values():
        for filename, key in (("contract.json", "contract_sha256"), ("module.py", "module_sha256")):
            try:
                actual = sha256((ROOT / pin["path"] / filename).read_bytes()).hexdigest()
            except OSError:
                actual = None
            check(actual == pin[key], "predecessor-pin-mismatch")


def load_schema(pin, digest):
    try:
        raw = (HERE / pin).read_bytes()
    except OSError:
        raise Stop("schema-pin-mismatch") from None
    check(sha256(raw).hexdigest() == digest, "schema-pin-mismatch")
    schema = json.loads(raw)
    Draft202012Validator.check_schema(schema)
    return schema


def dependency(ports, name, payload, rid):
    spec = CONTRACT["ports"][name]
    check(valid(spec["request_payload"], payload), "unsupported-dependency")
    q = {"format": "orkestra.workstream-request/1.0", "workstream": spec["workstream"],
         "operation": spec["operation"], "request_id": rid, "simulation_only": True, "payload": payload}
    a = invoke(ports, name, q)
    check(valid(RESULT, a) and a["status"] == "ok" and a["issues"] == [] and
          a["simulation_only"] is True and a["native_effect"] is False and
          all(a[k] == q[k] for k in ("workstream", "operation", "request_id")) and
          valid(spec["result_payload"], a["data"]), "prerequisite-unavailable")
    return a["data"]


def fixture(ports, name, query):
    spec = CONTRACT["ports"][name]
    check(valid(spec["request"], query), "unsupported-dependency")
    a = invoke(ports, name, query)
    check(valid(spec["response"], a), "prerequisite-unavailable")
    binding = query["binding"] if name == "fixture-receipt" else query
    check(exact(a["binding"], binding) and a["fixture_only"] is True,
          "prerequisite-unavailable")
    return a


def select(p):
    q = p["profile"]
    if q["external"] or "daat" in (q["sender"], q["receiver"]):
        raise Stop("external-connection-unavailable")
    spec = CONTRACT["known_profiles"].get(q["id"])
    check(spec is not None, "profile-unavailable")
    check(q["version"] == spec["version"] and q["digest"] == spec["descriptor_sha256"] and
          q["payload_schema_digest"] == spec["payload_sha256"] and
          q["sender"] == spec["sender"] and q["receiver"] == spec["receiver"], "profile-pin-mismatch")
    schema = load_schema(spec["local_schema"], spec["payload_sha256"])
    check(valid(schema, p["data"]), "profile-payload-invalid", "rejected")
    if q["id"] == "governance.decision.execute":
        # Owner schema permits an open execution_scope object. Do not infer, expand
        # or merge scopes from that object in the local design preflight.
        execution_scope = p["data"].get("execution_scope")
        check(execution_scope is None or exact(execution_scope, {"scope": p["scope"]}),
              "scope-unavailable")
    # The historical tandem lock covers exactly these profile bytes, not OrKestra adoption.
    check(spec["active_in_capture"] and spec["tandem_lock_present"], "profile-unadopted")
    check(q["sender"] in DIRECT and q["receiver"] in DIRECT and q["sender"] != q["receiver"],
          "profile-unavailable")
    return spec


def proposed(p, op, rid):
    """Key binds profile/participants/scope/intent; content fingerprint detects key reuse."""
    q, i = p["profile"], p["intent"]
    check(p["scope"] == i["scope"], "scope-unavailable")
    check(fingerprint(p["data"]) == i["data_digest"], "intent-digest-mismatch", "rejected")
    semantic = {k: p[k] for k in ("scope", "profile", "intent", "source_version", "identity_version")}
    pd = fingerprint(semantic)
    key = fingerprint({"namespace": "p021-local-intent/1", "scope": p["scope"],
                       "profile": q, "intent_id": i["id"], "subject": i["subject"]})
    return {"scope": p["scope"], "operation": op, "request_id": rid, "proposal_digest": pd,
            "idempotency_key": key, "interaction_id": "fictional-ik-" + key[:40],
            "correlation_id": i["correlation_id"], "profile_id": q["id"], "profile_version": q["version"],
            "profile_digest": q["digest"], "payload_schema_digest": q["payload_schema_digest"],
            "sender": q["sender"], "receiver": q["receiver"], "identity_version": p["identity_version"],
            "source_version": p["source_version"]}


def prerequisites(p, b, ports):
    check(p["source_version"] == CONTRACT["capture_date"], "source-version-unavailable")
    check(p["identity_version"] == CONTRACT["predecessor_pins"]["P008"]["version"], "source-version-unavailable")
    sc, q, i = p["scope"], p["profile"], p["intent"]
    targets = [DIRECT[q["sender"]], DIRECT[q["receiver"]]]
    # Design-catalogue member provenance (never access private source content).
    for n, owner in enumerate(["interaction-kernel.adopted-profile", "konfid.policy-binding", *targets]):
        source = OWNERS[owner]["evidence"][0]
        ref = {"owner": owner, "id": source["locator"], "version": p["source_version"],
               "digest": source["sha256"], "scope": sc}
        a = dependency(ports, "P015", {"scope": sc, "reference": ref,
                       "expected_digest": ref["digest"], "verification": "catalogue_reference"}, f"p021-source-{n}-{fingerprint(b)[:24]}")
        check(exact(a["reference"], ref) and a["evidence_level"] == "pinned-catalogue-member-reference-only")
    # Independently resolve each endpoint's proposed identity and evaluate its local policy.
    for n, target in enumerate(targets):
        identity = {"scope": sc, "subject": i["subject"], "owner": target,
                    "version": p["identity_version"], "source_version": p["source_version"], "role": i["role"]}
        a = dependency(ports, "P008", identity, f"p021-identity-{n}-{fingerprint(b)[:24]}")
        check(a["scope"] == sc and a["owner"] == target and a["proposal"]["functional_role"] == i["role"] and
              a["authority_granted"] is False and a["native_handoff_state"] == "blocked" and
              a["native_qualification"] == "unresolved")
        policy = {**identity, "version": i["version"], "identity_version": p["identity_version"],
                  "resource": i["id"], "resource_digest": b["proposal_digest"], "projection": {},
                  "intent": "p021-" + b["operation"].replace("_", "-")}
        a = dependency(ports, "P009", policy, f"p021-policy-{n}-{fingerprint(b)[:24]}")
        check(a["fixture_allow"] is True and a["native_action_approved"] is False and
              a["native_handoff_state"] == "blocked" and a["native_qualification"] == "unresolved" and a["view"] == {})
    bilateral = fixture(ports, "fixture-bilateral", b)
    check(bilateral["decision"] == "allow" and bilateral["scope_enabled"] is True and
          bilateral["sender_fixture_confirmed"] is True and bilateral["receiver_fixture_confirmed"] is True,
          "profile-unadopted")
    history = fixture(ports, "fixture-intent-history", b)
    known = history["known_proposal_digest"]
    check(known is None or known == b["proposal_digest"], "intent-conflict")
    # Historical receipt checks must be tied to an already recorded proposal.
    if b["operation"] != "prepare_envelope":
        check(known == b["proposal_digest"], "receipt-unavailable")


def receipt(p, b, ports, spec):
    r = fixture(ports, "fixture-receipt", {"binding": b, "receipt_ref": p["receipt_ref"]})
    rec, state = r["receipt"], r["effect_state"]
    pin = CONTRACT["receipt_schema"]
    schema = load_schema(pin["local_schema"], pin["sha256"])
    check(valid(schema, rec) and exact(r["receipt_ref"], p["receipt_ref"]), "receipt-mismatch")
    check(rec["id"] == p["receipt_ref"]["id"] and fingerprint(rec) == p["receipt_ref"]["digest"] and
          rec["interaction_id"] == b["interaction_id"] and rec.get("correlation_id") == b["correlation_id"] and
          rec["source"] == {"system": b["receiver"], "organization": b["scope"]} and
          rec.get("target") == {"system": b["sender"], "organization": b["scope"]},
          "receipt-mismatch")
    # Closed fictional digest binding inside the owner's generic data object.
    check(exact(rec["data"], {"fixture_only": True, "proposal_digest": b["proposal_digest"],
                              "idempotency_key": b["idempotency_key"], "effect_state": state}), "receipt-mismatch")
    if rec["status"] in ("succeeded", "failed"):
        check(spec["receipt_expectations"]["final_receipt"] != "forbidden", "receipt-mismatch")
    if state == "not-executed":
        check(rec["status"] in ("rejected", "blocked"), "receipt-mismatch")
    if state == "recorded":
        check(rec["status"] == "succeeded", "receipt-mismatch")
    return {"state": rec["status"], "effect_state": state, "native_verified": False,
            "native_handoff_state": "blocked", "qualification": "unresolved", "reconcile_with_owner": True}


def result_for(request):
    r = request if type(request) is dict else {}
    op, rid = r.get("operation"), r.get("request_id")
    return {"format": "orkestra.workstream-result/1.0", "workstream": SLUG,
            "operation": op if type(op) is str and re.fullmatch(r"[a-z][a-z0-9_]{0,63}", op) else "invalid",
            "request_id": rid if type(rid) is str and 0 < len(rid) <= 128 else "invalid",
            "simulation_only": True, "native_effect": False, "status": "ok", "data": {}, "issues": []}


def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    result = result_for(request)
    try:
        r = clone(request, CONTRACT["limits"]["request_bytes"])
        check(valid(REQUEST, r) and r["workstream"] == SLUG and r["simulation_only"] is True,
              "invalid-envelope", "rejected")
        op = r["operation"]
        check(op in CONTRACT["operations"], "unknown-operation", "rejected")
        p = r["payload"]
        check(valid(CONTRACT["operations"][op]["request_schema"], p), "invalid-payload", "rejected")
        verify_pins()
        spec = select(p)
        b = proposed(p, op, r["request_id"])
        prerequisites(p, b, ports)
        if op == "prepare_envelope":
            data = {"candidate_envelope": {"kind": "local-non-dispatchable-profile-proposal",
                    "profile": p["profile"], "route": {"sender": b["sender"], "receiver": b["receiver"],
                          "mode": "direct-owner-exchange-reference", "relay": None, "external_connector_active": False},
                    "intent_id": p["intent"]["id"], "scope": p["scope"],
                    **{k: b[k] for k in ("proposal_digest", "idempotency_key", "interaction_id", "correlation_id")},
                    "payload_schema_valid": True, "tandem_lock_observed": True,
                    "authority_required": spec["authority_required"], "required_artifact_keys": spec["required_artifact_keys"],
                    "native_handoff_state": "blocked", "qualification": "unresolved", "sent": False}, "sent": False}
        else:
            data = receipt(p, b, ports, spec)
            if op == "retry_intent":
                data.update(retry_allowed=False, dispatch_performed=False)
        check(valid(CONTRACT["operations"][op]["result_schema"], data), "invalid-local-result", "error")
        result["data"] = data
    except Stop as e:
        result.update(status=e.status, data={}, issues=[{"code":e.code,"message":"Fictional preflight did not proceed; no native handoff or effect."}])
    except (ValueError, TypeError, RecursionError, OverflowError):
        result.update(status="rejected", data={}, issues=[{"code":"invalid-payload","message":"Malformed or over-limit local request."}])
    except Exception:
        result.update(status="error", data={}, issues=[{"code":"controlled-error","message":"Local preflight failed without disclosing details."}])
    return result
