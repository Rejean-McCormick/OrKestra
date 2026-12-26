"""P001: isolated, immutable OrKestra candidate registry. No native owner effects."""
from pathlib import Path
from typing import Mapping, Callable
from hashlib import sha256
from threading import RLock
import json
import re
from jsonschema import Draft202012Validator
from orkestra.core import schema, ValidationError, check_pack, no_duplicates, reject_constant
from orkestra.ecosystem import check_bindings

ROOT = Path(__file__).resolve().parents[3]
CONTRACT = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))
SLUG = "registry"
VERSION = "0.1.0"
UPSTREAM = "b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f"
ECOSYSTEM = "e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783"
MAX_REQUEST = 1_000_000
MAX_CONTENT = 512 * 1024
MAX_REVISIONS_PER_PACK = 200
MAX_STORE_REVISIONS = 1000
MAX_STORE_BYTES = 64 * 1024 * 1024
SCOPE_PATTERN = r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}"
PACK_PATTERN = r"[a-z][a-z0-9-]{0,47}"
VERSION_PATTERN = r"(?:0|[1-9][0-9]{0,9})\.(?:0|[1-9][0-9]{0,9})\.(?:0|[1-9][0-9]{0,9})"


class Stop(Exception):
    def __init__(self, status, code):
        self.status, self.code = status, code


def require(condition, code="invalid-payload"):
    if not condition:
        raise Stop("rejected", code)


def need(condition, code="dependency-unavailable"):
    if not condition:
        raise Stop("blocked", code)


def encode(value):
    """Stable local JSON encoding; not RFC 8785 or a signature."""
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def fingerprint(value):
    return sha256(encode(value)).hexdigest()


def raw_digest(value):
    return sha256(value.encode("utf-8")).hexdigest()


def matches(value, pattern):
    return isinstance(value, str) and re.fullmatch(pattern, value) is not None


def hex_digest(value):
    return matches(value, r"[0-9a-f]{64}")


def parse_json(raw):
    return json.loads(raw, object_pairs_hook=no_duplicates, parse_constant=reject_constant)


def load_pins():
    """Parse the exact bytes checked against the two immutable source indexes."""
    values = []
    for relative, pin in (("library/upstream/index.json", UPSTREAM),
                          ("library/ecosystem/catalog.json", ECOSYSTEM)):
        try:
            raw = (ROOT / relative).read_bytes()
        except OSError:
            raise Stop("blocked", "source-index-unavailable") from None
        need(sha256(raw).hexdigest() == pin, "source-index-pin-mismatch")
        values.append(parse_json(raw))
    upstream, catalog = values
    schema("ecosystem-catalog", catalog)
    require(upstream.get("format") == "orkestra.upstream-index/1.0")
    return upstream["entries"], catalog, {c["capability_id"]: c for c in catalog["components"]}


def invoke(ports, name, request):
    need(isinstance(ports, Mapping) and callable(ports.get(name)), "dependency-unavailable")
    # Independent argument object prevents a port mutating trusted local decisions.
    try:
        response = ports[name](parse_json(encode(request)))
    except Exception:
        raise Stop("blocked", "dependency-unavailable") from None
    need(isinstance(response, dict), "invalid-fixture-port")
    return response


def correlated(response, request):
    """A fixture acknowledgement must be exact; it is not a native credential."""
    return (response.get("fixture_only") is True and response.get("version") == VERSION
            and all(response.get(k) == request[k] for k in
                    ("scope", "namespace", "operation", "payload_digest", "revision")))


def authorize(ports, decision):
    response = invoke(ports, "fixture-authority", decision)
    need(correlated(response, decision), "policy-response-mismatch")
    need(response.get("allowed") is True and response.get("revoked") is False, "policy-denied")
    if decision["operation"] == "list_revisions":
        versions = response.get("visible_versions")
        need(isinstance(versions, list) and len(versions) <= MAX_REVISIONS_PER_PACK
             and all(matches(v, VERSION_PATTERN) for v in versions)
             and len(set(versions)) == len(versions), "policy-response-mismatch")
        return sorted(versions, key=version_key)
    return None


def version_key(value):
    return tuple(int(x) for x in value.split("."))


def provenance(ports, rid, operation, payload, expected):
    """Frozen P015 envelope, no sibling import and no P015 storage responsibility."""
    request = {"format": "orkestra.workstream-request/1.0", "workstream": "provenance",
               "operation": operation, "request_id": "p001-" + fingerprint([rid, operation, payload]),
               "simulation_only": True, "payload": payload}
    reply = invoke(ports, "P015", request)
    try:
        schema("workstream-result", reply)
    except ValidationError:
        raise Stop("blocked", "provenance-response-mismatch") from None
    need(reply["workstream"] == "provenance" and reply["operation"] == operation
         and reply["request_id"] == request["request_id"]
         and reply["simulation_only"] is True and reply["native_effect"] is False,
         "provenance-response-mismatch")
    need(reply["status"] == "ok", "provenance-unresolved")
    need(reply["data"] == expected and reply["issues"] == [], "provenance-response-mismatch")


def check_payload_bytes(ports, rid, scope, text, expected):
    require(len(text.encode("utf-8")) <= MAX_CONTENT, "content-too-large")
    require(raw_digest(text) == expected, "digest-mismatch")
    provenance(ports, rid, "verify_digest",
               {"scope": scope, "content": text, "encoding": "utf-8", "expected_digest": expected},
               {"digest": expected, "integrity_only": True})


def row_for(scope, pack_id, version, pack_digest, bindings_digest):
    body = {"scope": scope, "pack_id": pack_id, "version": version,
            "pack_sha256": pack_digest, "bindings_sha256": bindings_digest,
            "upstream_sha256": UPSTREAM, "ecosystem_sha256": ECOSYSTEM,
            "status": "candidate_design_only", "owner_admitted": False, "deployed": False}
    return {**body, "review_receipt": {"format": "orkestra.registry-local-review/1.0",
              "evidence_level": "local_schema_and_reference_checks_only",
              "sha256": fingerprint(body), "native_qualified": False}}


def row_valid(row):
    return (isinstance(row, dict)
            and matches(row.get("scope"), SCOPE_PATTERN)
            and matches(row.get("pack_id"), PACK_PATTERN)
            and matches(row.get("version"), VERSION_PATTERN)
            and hex_digest(row.get("pack_sha256")) and hex_digest(row.get("bindings_sha256"))
            and row == row_for(row["scope"], row["pack_id"], row["version"],
                               row["pack_sha256"], row["bindings_sha256"])
            and row.get("owner_admitted") is False and row.get("deployed") is False
            and row["review_receipt"]["native_qualified"] is False)


class FixtureRegistryStore:
    """Caller-owned in-memory CAS. No disk, global registry, or owner/API state.

    One lock guards one copy-on-write snapshot: immutable row JSON bytes and
    scope-keyed content blobs. Admission commits both blobs plus row together.
    """
    def __init__(self):
        self._lock = RLock()
        self._state = ({}, {})

    def _read(self, rows, blobs, key):
        row = parse_json(rows[key])
        if not row_valid(row) or key != (row["scope"], row["pack_id"], row["version"]):
            raise ValueError("Invalid local registry row")
        pack = blobs[(row["scope"], row["pack_sha256"])]
        sidecar = blobs[(row["scope"], row["bindings_sha256"])]
        if sha256(pack).hexdigest() != row["pack_sha256"] or sha256(sidecar).hexdigest() != row["bindings_sha256"]:
            raise ValueError("Invalid local content blob")
        return row, pack.decode("utf-8"), sidecar.decode("utf-8")

    def __call__(self, request):
        base = {k: request[k] for k in ("scope", "namespace", "operation", "payload_digest", "version", "revision")}
        base["fixture_only"] = True
        def result(state, **extra):
            return {**base, "state": state, **extra}
        scope, namespace, op = request["scope"], request["namespace"], request["operation"]
        if (not matches(scope, SCOPE_PATTERN) or not matches(namespace, PACK_PATTERN)
                or not hex_digest(request["payload_digest"]) or request["version"] != VERSION
                or request.get("simulation_only") is not True):
            return result("invalid")
        with self._lock:
            rows, blobs = self._state
            try:
                if op == "admit_candidate":
                    row = request["record"]
                    if not row_valid(row) or (row["scope"], row["pack_id"], row["version"]) != (scope, namespace, request["revision"]):
                        return result("invalid")
                    key = (scope, namespace, row["version"])
                    pack = request["pack_json"].encode("utf-8")
                    bindings = request["bindings_json"].encode("utf-8")
                    proposed = [(row["pack_sha256"], pack), (row["bindings_sha256"], bindings)]
                    if any(len(raw) > MAX_CONTENT or sha256(raw).hexdigest() != digest for digest, raw in proposed):
                        return result("invalid")
                    if key in rows:
                        previous, old_pack, old_bindings = self._read(rows, blobs, key)
                        if (previous != row or old_pack != request["pack_json"]
                                or old_bindings != request["bindings_json"]):
                            return result("conflict")
                        return result("existing", record=previous)
                    if (len(rows) >= MAX_STORE_REVISIONS or
                            sum(k[:2] == key[:2] for k in rows) >= MAX_REVISIONS_PER_PACK):
                        return result("capacity")
                    next_blobs, next_rows = dict(blobs), dict(rows)
                    for digest, raw in proposed:
                        blob_key = (scope, digest)
                        if blob_key in next_blobs and next_blobs[blob_key] != raw:
                            return result("conflict")
                        next_blobs[blob_key] = raw
                    if sum(len(raw) for raw in next_blobs.values()) > MAX_STORE_BYTES:
                        return result("capacity")
                    next_rows[key] = encode(row)
                    # No mutation above: one publish point for metadata and both immutable blobs.
                    self._state = (next_rows, next_blobs)
                    return result("inserted", record=parse_json(next_rows[key]))
                if op == "resolve_revision":
                    if not matches(request.get("revision"), VERSION_PATTERN):
                        return result("invalid")
                    key = (scope, namespace, request["revision"])
                    if key not in rows:
                        return result("missing")
                    row, pack, sidecar = self._read(rows, blobs, key)
                    if any(row[k] != request[k] for k in ("pack_sha256", "bindings_sha256")):
                        return result("conflict")
                    return result("ok", record=row, pack_json=pack, bindings_json=sidecar)
                if op == "list_revisions":
                    visible = request.get("visible_versions")
                    if (not isinstance(visible, list) or len(visible) > MAX_REVISIONS_PER_PACK
                            or any(not matches(v, VERSION_PATTERN) for v in visible)
                            or len(set(visible)) != len(visible)):
                        return result("invalid")
                    records = []
                    # No hidden count, hidden ID, foreign-scope lookup or raw content return.
                    for revision in sorted(visible, key=version_key):
                        key = (scope, namespace, revision)
                        if key in rows:
                            records.append(self._read(rows, blobs, key)[0])
                    return result("ok", records=records)
            except (KeyError, TypeError, ValueError, UnicodeError):
                return result("invalid")
        return result("invalid")


def store_call(ports, decision, **extra):
    request = {**decision, **extra}
    result = invoke(ports, "registry-store", request)
    need(correlated(result, decision), "store-response-mismatch")
    state = result.get("state")
    require(state != "conflict", "revision-conflict")
    need(state not in ("missing", "capacity"), "revision-unavailable" if state == "missing" else "store-capacity")
    need(state != "invalid", "store-integrity-failed")
    return result


def validate_candidate(p, ports, rid):
    need(isinstance(p.get("bindings_json"), str) and bool(p["bindings_json"].strip()), "missing-sidecar")
    need(isinstance(p.get("bindings_sha256"), str), "missing-sidecar-pin")
    for key, hash_key in (("pack_json", "pack_sha256"), ("bindings_json", "bindings_sha256")):
        require(len(p[key].encode("utf-8")) <= MAX_CONTENT, "content-too-large")
        require(raw_digest(p[key]) == p[hash_key], "digest-mismatch")
    pack, sidecar = parse_json(p["pack_json"]), parse_json(p["bindings_json"])
    require(isinstance(pack, dict) and isinstance(sidecar, dict))
    need(pack.get("upstream_sha256") == UPSTREAM, "upstream-pin-unresolved")
    need(sidecar.get("ecosystem_sha256") == ECOSYSTEM, "ecosystem-pin-unresolved")
    upstream, catalog, caps = load_pins()
    check_pack(pack, upstream, UPSTREAM)
    require(pack["pack_id"] == p["namespace"], "namespace-mismatch")
    require(matches(pack["version"], VERSION_PATTERN) and pack["version"] == p["version"], "invalid-version")
    schema("capability-bindings", sidecar)
    evidence = {}
    for binding in sidecar["bindings"]:
        cap = caps.get(binding["capability_id"])
        need(cap is not None, "owner-reference-unresolved")
        entries = [e for e in cap["evidence"] if e["locator"] == binding["evidence_locator"]]
        need(len(entries) == 1, "owner-reference-unresolved")
        evidence[binding["capability_id"], binding["evidence_locator"]] = entries[0]["sha256"]
    check_bindings(sidecar, {"pack": pack, "sha256": p["pack_sha256"]}, caps, ECOSYSTEM)
    # Reference-mode evidence is not an archive-byte check or native approval.
    check_payload_bytes(ports, rid, p["scope"], p["pack_json"], p["pack_sha256"])
    check_payload_bytes(ports, rid, p["scope"], p["bindings_json"], p["bindings_sha256"])
    for (cap, locator), digest in sorted(evidence.items()):
        ref = {"owner": cap, "id": locator, "version": catalog["source_date"],
               "digest": digest, "scope": p["scope"]}
        provenance(ports, rid, "resolve_ref", {"scope": p["scope"], "reference": ref,
                    "expected_digest": digest, "verification": "catalogue_reference"},
                   {"reference": ref, "evidence_level": "pinned-catalogue-member-reference-only"})
    return row_for(p["scope"], p["namespace"], pack["version"], p["pack_sha256"], p["bindings_sha256"])


def execute(operation, p, ports, rid):
    ns = p["namespace"] if operation == "admit_candidate" else p["pack_id"]
    decision = {"scope": p["scope"], "namespace": ns, "operation": operation,
                "payload_digest": fingerprint(p), "version": VERSION, "simulation_only": True,
                "revision": p.get("version")}
    visible = authorize(ports, decision)
    if operation == "admit_candidate":
        row = validate_candidate(p, ports, rid)
        response = store_call(ports, decision, record=row,
                              pack_json=p["pack_json"], bindings_json=p["bindings_json"])
        need(response.get("state") in ("inserted", "existing")
             and row_valid(response.get("record")) and response["record"] == row,
             "store-response-mismatch")
        return {**row, "idempotent": response["state"] == "existing"}
    # Revalidate the frozen indexes before any successful metadata lookup.
    load_pins()
    if operation == "resolve_revision":
        # Match both exact content pins; never return competing bytes or metadata.
        response = store_call(ports, decision, revision=p["version"],
                              pack_sha256=p["pack_sha256"], bindings_sha256=p["bindings_sha256"])
        row = response.get("record")
        need(response.get("state") == "ok" and row_valid(row), "store-response-mismatch")
        require(all(row.get(k) == p[k] for k in ("scope", "pack_id", "version", "pack_sha256", "bindings_sha256")),
                "revision-conflict")
        for key, digest_key in (("pack_json", "pack_sha256"), ("bindings_json", "bindings_sha256")):
            text = response.get(key)
            need(isinstance(text, str) and len(text.encode("utf-8")) <= MAX_CONTENT
                 and raw_digest(text) == p[digest_key], "store-integrity-failed")
            check_payload_bytes(ports, rid, p["scope"], text, p[digest_key])
        return row
    # Listing is explicitly scoped to the versions acknowledged by policy.
    response = store_call(ports, decision, visible_versions=visible)
    records = response.get("records")
    need(response.get("state") == "ok" and isinstance(records, list)
         and len(records) <= len(visible), "store-response-mismatch")
    seen = set()
    for row in records:
        need(row_valid(row) and row["scope"] == p["scope"] and row["pack_id"] == p["pack_id"]
             and row["version"] in visible and row["version"] not in seen, "store-response-mismatch")
        seen.add(row["version"])
    return {"revisions": sorted(records, key=lambda row: version_key(row["version"]))}


def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    q = request if isinstance(request, dict) else {}
    operation, rid = q.get("operation"), q.get("request_id")
    result = {"format": "orkestra.workstream-result/1.0", "workstream": SLUG,
              "operation": operation if matches(operation, r"[a-z][a-z0-9_]{0,63}") else "invalid",
              "request_id": rid if isinstance(rid, str) and 1 <= len(rid) <= 128 else "invalid",
              "simulation_only": True, "native_effect": False, "status": "ok", "data": {}, "issues": []}
    try:
        require(len(encode(q)) <= MAX_REQUEST, "request-too-large")
        schema("workstream-request", q)
        require(q["workstream"] == SLUG and operation in CONTRACT["operations"], "unknown-operation")
        p = q["payload"]
        require(Draft202012Validator(CONTRACT["operations"][operation]["request"]).is_valid(p))
        data = execute(operation, p, ports, rid)
        require(Draft202012Validator(CONTRACT["operations"][operation]["result"]).is_valid(data),
                "invalid-local-result")
        result["data"] = data
    except Stop as exc:
        result.update(status=exc.status, data={}, issues=[{"code": exc.code,
                       "message": "Local prerequisite or input validation did not pass."}])
    except (ValidationError, ValueError, TypeError, RecursionError, OverflowError):
        result.update(status="rejected", data={}, issues=[{"code": "invalid-input",
                       "message": "Validation failed."}])
    except Exception:
        result.update(status="error", data={}, issues=[{"code": "local-error",
                       "message": "Local operation did not complete."}])
    return result
