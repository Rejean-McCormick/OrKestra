"""P005 local parameter-overlay candidate. No form engine, submission or native effect."""
from collections.abc import Mapping, Callable
from pathlib import Path
from hashlib import sha256
import json
import re

from jsonschema import Draft202012Validator
from orkestra.core import schema, ValidationError

CONTRACT = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))
SLUG = "parameters"
MAX_BYTES = 262_144
MAX_NODES = 8_192
MAX_DEPTH = 16
BAD_IDS = {"constructor", "prototype", "__proto__"}


class Stop(Exception):
    def __init__(self, status, code):
        self.status, self.code = status, code


def require(condition, code, status="rejected"):
    if not condition:
        raise Stop(status, code)


def bounded(value):
    """Accept only bounded plain JSON objects, not arbitrary Python containers."""
    pending = [(value, 0)]
    nodes = 0
    while pending:
        current, depth = pending.pop()
        nodes += 1
        if nodes > MAX_NODES or depth > MAX_DEPTH:
            return False
        if type(current) is dict:
            if len(current) > 200 or any(type(k) is not str or len(k) > 128 for k in current):
                return False
            pending.extend((item, depth + 1) for item in current.values())
        elif type(current) is list:
            if len(current) > 200:
                return False
            pending.extend((item, depth + 1) for item in current)
        elif type(current) is str:
            if len(current) > 4096:
                return False
        elif type(current) is int:
            if abs(current) > 1_000_000_000:
                return False
        elif type(current) not in (bool, type(None)):
            return False
    try:
        return len(canonical(value)) <= MAX_BYTES
    except (TypeError, ValueError, UnicodeError, RecursionError):
        return False


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")


def fingerprint(value):
    """Local canonical draft JSON hash, not native canonicalization or a receipt."""
    return sha256(canonical(value)).hexdigest()


def valid(value, shape):
    return bounded(value) and Draft202012Validator(shape).is_valid(value)


def call_port(ports, name, query):
    spec = CONTRACT["ports"][name]
    require(valid(query, spec["request"]), "invalid-local-port-query", "error")
    fn = ports.get(name)
    require(callable(fn), "port-unavailable", "blocked")
    try:
        # Isolate mutable dictionaries; no overlay values or native credentials passed.
        reply = fn(json.loads(canonical(query)))
    except Exception:
        raise Stop("blocked", "port-failed") from None
    require(valid(reply, spec["response"]), "invalid-fixture-response", "blocked")
    require(reply["query"] == query, "port-correlation-mismatch", "blocked")
    require(reply["allowed"] is True and reply["revoked"] is False,
            "scope-denied", "blocked")
    return reply


def field_value(field, value):
    kind = field["type"]
    if kind == "text":
        return (type(value) is str and bool(value.strip())
                and field.get("min_length", 1) <= len(value) <= field.get("max_length", 256)
                and not any(ord(c) < 32 or 127 <= ord(c) <= 159 for c in value))
    if kind == "integer":
        return (type(value) is int
                and field.get("min_value", -1_000_000) <= value <= field.get("max_value", 1_000_000))
    if kind == "boolean":
        return type(value) is bool
    if kind == "select":
        return type(value) is str and value in field["options"]
    return False


def check_mapping(mapping, expected):
    require(fingerprint(mapping) == expected, "mapping-integrity-mismatch", "blocked")
    fields = mapping["fields"]
    by_id = {f["field_id"]: f for f in fields}
    require(len(by_id) == len(fields), "duplicate-field-id", "blocked")
    require(not (set(by_id) & BAD_IDS), "invalid-field-descriptor", "blocked")
    # A key is presentation metadata, never identity; require unique keys for this slice.
    require(len({f["label_key"] for f in fields}) == len(fields),
            "duplicate-label-key", "blocked")
    for f in fields:
        require(f["label_key"] == f'field.{f["field_id"]}.label',
                "invalid-field-descriptor", "blocked")
        require(f.get("min_length", 1) <= f.get("max_length", 256)
                and f.get("min_value", -1_000_000) <= f.get("max_value", 1_000_000),
                "invalid-field-bounds", "blocked")
        if f["sensitivity"] != "normal":
            require("default_value" not in f, "owner-only-default", "blocked")
        if "default_value" in f:
            require(field_value(f, f["default_value"]), "invalid-field-default", "blocked")
    return by_id


def execute(op, p, ports, request_id):
    identity = {k: p[k] for k in ("scope", "subject", "recipe_id", "form_id")}
    context = dict(identity, operation=op, request_id=request_id)
    pins = {"version": p["version"], "schema_digest": p["schema_digest"]}
    # Policy is configured by the injected test harness, not granted by request fields.
    authority = call_port(ports, "fixture-authority", dict(context, **pins))
    mapping_reply = call_port(ports, "P001", dict(context, **pins))
    mapping = mapping_reply["mapping"]
    by_id = check_mapping(mapping, mapping_reply["mapping_digest"])
    require(mapping["recipe_id"] == p["recipe_id"] and mapping["form_id"] == p["form_id"],
            "mapping-identity-mismatch", "blocked")
    require(set(by_id) <= set(authority["allowed_field_ids"]), "scope-denied", "blocked")
    require(authority["mapping_version"] == mapping["version"]
            and authority["mapping_digest"] == mapping_reply["mapping_digest"],
            "policy-pin-mismatch", "blocked")
    require(mapping["version"] == p["version"], "wrong-field-version")
    require(mapping_reply["mapping_digest"] == p["schema_digest"], "wrong-field-digest")
    # Unknown and owner-only supplied fields receive the same non-revealing error.
    values = p["values"]
    public = {i: f for i, f in by_id.items() if f["sensitivity"] == "normal"}
    require(set(values) <= set(public), "invalid-overlay-field")
    # Locale has no role in determining policy, field IDs, values, defaults or types.
    labels = {i: f["label_key"] for i, f in sorted(public.items())}
    projection_query = dict(context, **pins, locale=p["locale"],
                            translation_version=p["translation_version"],
                            translation_digest=p["translation_digest"], label_keys=labels)
    projection = call_port(ports, "P024", projection_query)["projection"]
    require(projection["locale"] == p["locale"]
            and projection["version"] == p["translation_version"]
            and projection["schema_digest"] == p["schema_digest"]
            and fingerprint(projection) == p["translation_digest"],
            "translation-pin-mismatch", "blocked")
    require(set(projection["labels"]) == set(labels)
            and all(projection["labels"][i]["label_key"] == k for i, k in labels.items()),
            "translation-identity-mismatch", "blocked")
    # Only exact locale labels, no owner or scope decision in a translation.
    require(all(v["text"].strip() and not any(ord(c) < 32 or 127 <= ord(c) <= 159
                for c in v["text"]) for v in projection["labels"].values()),
            "invalid-translation", "blocked")

    resolved, missing = {}, []
    for ident, f in sorted(public.items()):
        if ident in values:
            v = values[ident]
            require(field_value(f, v), "invalid-field-value")
            resolved[ident] = v
        elif "default_value" in f:
            resolved[ident] = f["default_value"]
        elif f["required"]:
            missing.append(ident)
    owner_input_required = any(f["required"] and f["sensitivity"] != "normal"
                               for f in by_id.values())
    complete = not missing and not owner_input_required
    if op != "check_required":
        require(not owner_input_required, "owner-input-unresolved", "blocked")
        require(not missing, "required-field-missing")
    result = {"schema_digest": p["schema_digest"], "version": p["version"],
              "complete": complete, "owner_input_required": owner_input_required,
              "native_handoff": "blocked-owner-contract-unresolved"}
    if op == "check_required":
        result["missing"] = missing
    else:
        result["values"] = resolved
        if op == "resolve_parameters":
            result["presentation"] = {"locale": p["locale"],
                                      "translation_version": p["translation_version"],
                                      "translation_digest": p["translation_digest"],
                                      "labels": projection["labels"]}
    return result


def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    """Return a correlated frozen envelope, including on malformed/denied inputs."""
    q = request if type(request) is dict else {}
    operation, rid = q.get("operation"), q.get("request_id")
    response = {
        "format": "orkestra.workstream-result/1.0", "workstream": SLUG,
        "operation": operation if isinstance(operation, str) and re.fullmatch(r"[a-z][a-z0-9_]{0,63}", operation) else "invalid",
        "request_id": rid if isinstance(rid, str) and 1 <= len(rid) <= 128 else "invalid",
        "status": "ok", "data": {}, "issues": [], "simulation_only": True, "native_effect": False,
    }
    try:
        require(bounded(q), "invalid-or-oversized-input")
        schema("workstream-request", q)
        require(q["workstream"] == SLUG and operation in CONTRACT["operations"],
                "unknown-operation")
        require(isinstance(ports, Mapping), "invalid-port-map", "blocked")
        op_spec = CONTRACT["operations"][operation]
        require(valid(q["payload"], op_spec["request"]), "invalid-payload")
        data = execute(operation, q["payload"], ports, q["request_id"])
        require(valid(data, op_spec["result"]), "invalid-local-result", "error")
        response["data"] = data
    except Stop as exc:
        response.update(status=exc.status, issues=[{"code": exc.code,
                         "message": "Local prerequisite or input validation did not pass."}])
    except (ValidationError, TypeError, ValueError, RecursionError):
        response.update(status="rejected", issues=[{"code": "invalid-input", "message": "Validation failed."}])
    except Exception:
        response.update(status="error", issues=[{"code": "local-error", "message": "Local operation did not complete."}])
    return response
