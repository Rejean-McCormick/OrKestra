"""P024: offline recipe-label candidate operations, no native realization or writes."""
from copy import deepcopy
from pathlib import Path
from typing import Callable, Mapping
import hashlib
import json
import re

from jsonschema import Draft202012Validator

C = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))
SLUG = C["workstream"]
VERSION = C["version"]
PINS = {x["capability_id"]: x for x in C["owner_dependencies"]}


class Failure(Exception):
    def __init__(self, status, code):
        self.status, self.code = status, code


def reject(condition, code="invalid-payload"):
    if condition:
        raise Failure("rejected", code)


def block(condition, code):
    if condition:
        raise Failure("blocked", code)


def fingerprint(value):
    """Local deterministic JSON digest, not a signature/native canonicalization."""
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=True, allow_nan=False).encode()).hexdigest()


def record_digest(record):
    return fingerprint({k: v for k, v in record.items() if k != "digest"})


def validate_record(record, payload):
    block(record["scope"] != payload["scope"], "reference-unavailable")
    block(record["source"] != payload["source"], "source-pin-mismatch")
    reject(record_digest(record) != record["digest"], "record-digest-mismatch")
    reject(not record["label"].strip() or any(ord(c) < 32 or ord(c) == 127 for c in record["label"]),
           "invalid-label")
    reject((record["revision"] == 1) != (record["previous_digest"] is None), "invalid-successor")
    ref = record["projection"]
    if ref is not None:
        owner = PINS.get(ref["capability_id"])
        block(owner is None or owner["purpose"] != "projection-reference", "projection-unsupported")
        block(not any(e["locator"] == ref["locator"] and e["sha256"] == ref["evidence_sha256"]
                      for e in owner["evidence"]), "projection-pin-mismatch")


def preflight(ports, name, request, extra=None):
    block(not isinstance(ports, Mapping) or not callable(ports.get(name)), "port-unavailable")
    # Isolate mutable fixture arguments from the algorithm's validated payload.
    query = deepcopy(request)
    if extra:
        query.update(deepcopy(extra))
    response = ports[name](deepcopy(query))
    block(not isinstance(response, dict)
          or response.get("simulation_only") is not True
          or response.get("allowed") is not True
          or response.get("native_effect") is not False,
          "port-denied-or-unqualified")
    block(any(response.get(k) != v for k, v in query.items()), "port-proof-mismatch")
    block(response.get("qualification") != "fixture_only", "port-denied-or-unqualified")
    block(not Draft202012Validator(C["ports"][name]["response_schema"]).is_valid(response),
          "port-denied-or-unqualified")


def validate_projection(ports, proof, record):
    if record["projection"] is not None:
        preflight(ports, "owner-projection", proof, {
            "record_digest": record["digest"],
            "projection": record["projection"],
            "mode": "reference_only"
        })


def register_translation(p, ports, proof):
    candidate, current = p["translation"], p["current"]
    validate_record(candidate, p)
    validate_projection(ports, proof, candidate)
    if current is None:
        reject(p["expected_digest"] is not None or candidate["revision"] != 1, "invalid-initial-revision")
        state = "created"
    else:
        validate_record(current, p)
        validate_projection(ports, proof, current)
        reject((current["id"], current["locale"]) != (candidate["id"], candidate["locale"]),
               "identity-change")
        # Exact retry is a no-op even if the caller retained its original predecessor pin.
        if candidate == current:
            block(p["expected_digest"] not in (current["digest"], current["previous_digest"]),
                  "revision-conflict")
            state = "unchanged"
        else:
            block(p["expected_digest"] != current["digest"], "revision-conflict")
            reject(candidate["revision"] != current["revision"] + 1
                   or candidate["previous_digest"] != current["digest"], "invalid-successor")
            state = "revised"
    reject(candidate["revision"] == 1 and candidate["previous_digest"] is not None, "invalid-initial-revision")
    reject(candidate["revision"] > 1 and candidate["previous_digest"] is None, "invalid-successor")
    return {"translation": deepcopy(candidate), "stable_id": candidate["id"],
            "state": state, "authority_changed": False}


def resolve_locale(p, ports, proof):
    rows = {}
    for row in p["records"]:
        validate_record(row, p)
        # The request contains an explicitly authorized fixture set only.
        key = row["id"], row["locale"]
        reject(key in rows, "ambiguous-translation")
        rows[key] = row
    match = rows.get((p["id"], p["locale"]))
    fallback = rows.get((p["id"], p["fallback"])) if p["fallback"] is not None else None
    selected = match or fallback
    if selected is not None:
        validate_projection(ports, proof, selected)
    return {
        "stable_id": p["id"],
        "requested_locale": p["locale"],
        "resolved_locale": selected["locale"] if selected else None,
        "coverage": "exact" if match else "fallback" if fallback else "missing",
        "label": selected["label"] if selected else None,
        "record_digest": selected["digest"] if selected else None,
        "authority_changed": False,
    }


def diff_translation(p, ports, proof):
    a, b = p["old"], p["new"]
    for row in (a, b):
        validate_record(row, p)
        validate_projection(ports, proof, row)
    reject((a["id"], a["locale"]) != (b["id"], b["locale"]), "identity-change")
    # Compare exact adjacent revisions or the same immutable record.
    reject(a != b and (b["revision"] != a["revision"] + 1
                       or b["previous_digest"] != a["digest"]), "invalid-successor")
    return {"stable_id": a["id"], "changed": a["label"] != b["label"],
            "projection_changed": a["projection"] != b["projection"],
            "before_digest": a["digest"], "after_digest": b["digest"],
            "authority_changed": False}


OPERATIONS = {"register_translation": register_translation,
              "resolve_locale": resolve_locale, "diff_translation": diff_translation}


def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    r = request if isinstance(request, dict) else {}
    operation = r.get("operation")
    request_id = r.get("request_id")
    result = {"format": "orkestra.workstream-result/1.0", "workstream": SLUG,
              "operation": operation if isinstance(operation, str) and re.fullmatch(r"[a-z][a-z0-9_]{0,63}", operation) else "invalid",
              "request_id": request_id if isinstance(request_id, str) and 0 < len(request_id) <= 128 else "invalid",
              "status": "ok", "data": {}, "issues": [], "simulation_only": True,
              "native_effect": False}
    try:
        reject(set(r) != {"format", "workstream", "operation", "request_id", "simulation_only", "payload"}
               or r.get("format") != "orkestra.workstream-request/1.0"
               or r.get("workstream") != SLUG or r.get("simulation_only") is not True
               or result["request_id"] == "invalid", "invalid-envelope")
        reject(not isinstance(operation, str) or operation not in OPERATIONS, "unknown-operation")
        reject(len(json.dumps(r, allow_nan=False)) > 1_000_000, "input-too-large")
        p = deepcopy(r["payload"])
        schema = C["operations"][operation]["request_schema"]
        reject(not Draft202012Validator(schema).is_valid(p))
        # Policy is checked before examining domain records or returning any metadata.
        proof = {"scope": p["scope"], "version": VERSION, "operation": operation,
                 "request_id": request_id, "simulation_only": True,
                 "payload_digest": fingerprint(p), "source": p["source"]}
        for name in ("fixture-authority", "P009", "P015"):
            preflight(ports, name, proof)
        data = OPERATIONS[operation](p, ports, proof)
        if not Draft202012Validator(C["operations"][operation]["result_schema"]).is_valid(data):
            raise Failure("error", "invalid-local-result")
        result["data"] = data
    except Failure as exc:
        result.update(status=exc.status, data={}, issues=[{
            "code": exc.code, "message": "Local operation did not proceed; see contract and evidence prerequisites."}])
    except (TypeError, ValueError, RecursionError, OverflowError):
        result.update(status="rejected", data={}, issues=[{
            "code": "invalid-payload", "message": "Malformed or unsupported local fixture."}])
    except Exception:
        result.update(status="error", data={}, issues=[{
            "code": "controlled-error", "message": "Local fixture operation failed without disclosing details."}])
    return result
