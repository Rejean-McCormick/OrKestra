"""Local assembly provenance. No network, native owner operations, or authority inference."""
from base64 import b64decode, b64encode
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from typing import Callable, Mapping
from zipfile import ZipFile, BadZipFile
import json
import re
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[3]
C = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))
SLUG = "provenance"
VERSION = "0.1.0"
CATALOG_PIN = "e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783"
MAX_REQUEST_BYTES = 1_000_000
MAX_ARCHIVE_BYTES = 32 * 1024 * 1024
MAX_MEMBER_BYTES = 2 * 1024 * 1024
MAX_ARCHIVE_ENTRIES = 30_000


class Failure(Exception):
    """Controlled failures expose fixed codes, never input or port details."""
    def __init__(self, status, code):
        self.status, self.code = status, code


def require(condition, code="invalid-payload"):
    if not condition:
        raise Failure("rejected", code)


def block(condition, code="reference-unavailable"):
    if condition:
        raise Failure("blocked", code)


def hd(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def fingerprint(value):
    """Local stable JSON fingerprint, explicitly NOT RFC 8785 JCS or a signature."""
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                             ensure_ascii=True, allow_nan=False).encode("ascii")).hexdigest()


def safe_path(value):
    return (isinstance(value, str) and 0 < len(value) <= 512
            and not any(ord(c) < 32 or ord(c) == 127 for c in value)
            and "\\" not in value and ":" not in value
            and all(part not in ("", ".", "..") for part in value.split("/")))


def load_catalog():
    try:
        raw = (ROOT / "library/ecosystem/catalog.json").read_bytes()
    except OSError:
        raise Failure("blocked", "catalogue-unavailable") from None
    require(sha256(raw).hexdigest() == CATALOG_PIN, "catalogue-pin-mismatch")
    return json.loads(raw)


def decode_base64(value, limit):
    """Require canonical base64 and an exact decoded byte limit."""
    require(isinstance(value, str) and len(value) <= 4 * ((limit + 2) // 3), "invalid-base64")
    try:
        decoded = b64decode(value, validate=True)
    except (ValueError, TypeError):
        raise Failure("rejected", "invalid-base64") from None
    require(len(decoded) <= limit and b64encode(decoded).decode("ascii") == value, "invalid-base64")
    return decoded


def port_response(ports, name, details):
    block(not isinstance(ports, Mapping) or not callable(ports.get(name)), "port-unavailable")
    try:
        result = ports[name](dict(details))
    except Exception:
        raise Failure("blocked", "port-unavailable") from None
    block(not isinstance(result, dict) or result.get("scope") != details["scope"]
          or result.get("version") != VERSION or result.get("simulation_only") is not True,
          "port-denied-or-unqualified")
    # Do not expose existence, contents or reason supplied by an owner/fixture.
    block(result.get("allowed") is False, "policy-denied")
    block(result.get("allowed") is not True, "port-denied-or-unqualified")
    block(result.get("payload_digest") != details["payload_digest"], "policy-request-mismatch")
    return result


def verify_archive_member(raw, archive_digest, locator, member_digest):
    """Verify the entire pinned archive and one exact regular member without extraction."""
    require(hd(archive_digest) and hd(member_digest) and safe_path(locator), "invalid-reference")
    require(isinstance(raw, bytes) and len(raw) <= MAX_ARCHIVE_BYTES, "archive-too-large")
    require(sha256(raw).hexdigest() == archive_digest, "archive-digest-mismatch")
    try:
        with ZipFile(BytesIO(raw), "r") as archive:
            entries = archive.infolist()
            require(len(entries) <= MAX_ARCHIVE_ENTRIES, "archive-too-many-entries")
            matches = [info for info in entries if info.filename == locator]
            require(len(matches) == 1, "archive-member-ambiguous-or-missing")
            entry = matches[0]
            file_type = (entry.external_attr >> 16) & 0o170000
            require(entry.orig_filename == locator and not entry.is_dir()
                    and file_type in (0, 0o100000) and not entry.flag_bits & 1,
                    "unsafe-archive-member")
            require(entry.file_size <= MAX_MEMBER_BYTES, "archive-member-too-large")
            with archive.open(entry, "r") as stream:
                content = stream.read(MAX_MEMBER_BYTES + 1)
            require(len(content) == entry.file_size and len(content) <= MAX_MEMBER_BYTES,
                    "archive-member-size-mismatch")
    except (BadZipFile, OSError, RuntimeError, NotImplementedError, EOFError):
        raise Failure("rejected", "invalid-archive") from None
    require(sha256(content).hexdigest() == member_digest, "member-digest-mismatch")


def resolve_ref(p, ports, decision):
    ref = p["reference"]
    # Cross-scope references are deliberately indistinguishable from unavailable references.
    block(ref["scope"] != p["scope"])
    require(safe_path(ref["id"]), "invalid-reference")
    require(ref["digest"] == p["expected_digest"], "digest-mismatch")
    catalog = load_catalog()
    owners = [o for o in catalog["components"] if o["capability_id"] == ref["owner"]]
    # Only an authorized scope reaches this lookup. Do not include requested locator in errors.
    block(len(owners) != 1, "reference-missing")
    owner = owners[0]
    block(ref["version"] != catalog["source_date"], "source-version-unavailable")
    members = [e for e in owner["evidence"] if e["locator"] == ref["id"]]
    block(len(members) != 1, "reference-missing")
    require(members[0]["sha256"] == ref["digest"], "digest-mismatch")
    mode = p.get("verification", "catalogue_reference")
    level = "pinned-catalogue-member-reference-only"
    if mode == "archive_member":
        details = {**decision, "reference": dict(ref), "archive": owner["archive"],
                   "archive_sha256": owner["archive_sha256"]}
        # Port is explicit, archive content is never read from arbitrary request paths.
        response = port_response(ports, "fixture-archive", details)
        block(response.get("reference") != ref
              or response.get("archive") != details["archive"]
              or response.get("archive_sha256") != details["archive_sha256"],
              "archive-response-mismatch")
        raw = decode_base64(response.get("archive_base64"), MAX_ARCHIVE_BYTES)
        verify_archive_member(raw, owner["archive_sha256"], ref["id"], ref["digest"])
        level = "verified-pinned-archive-member-bytes"
    return {"reference": dict(ref), "evidence_level": level}


def verify_digest(p, ports, decision):
    content = p["content"]
    if p.get("encoding", "utf-8") == "base64":
        raw = decode_base64(content, 512 * 1024)
    else:
        raw = content.encode("utf-8")
        require(len(raw) <= 512 * 1024, "content-too-large")
    actual = sha256(raw).hexdigest()
    require(actual == p["expected_digest"], "digest-mismatch")
    return {"digest": actual, "integrity_only": True}


def trace_origin(p, ports, decision):
    """Topologically traverse only authorized target ancestry; no implied verified bytes."""
    visible = {}
    for node in p["nodes"]:
        if node["scope"] != p["scope"]:
            continue
        require(node["id"] not in visible, "duplicate-node")
        visible[node["id"]] = node
    block(p["target"] not in visible)
    done, active, ordered = set(), set(), []
    # Iterative DFS: supports the documented bounded graph without Python recursion limits.
    stack = [(p["target"], False)]
    while stack:
        key, leaving = stack.pop()
        if leaving:
            active.remove(key)
            done.add(key)
            node = visible[key]
            ordered.append({field: node[field] for field in ("id", "kind", "digest")})
            continue
        if key in done:
            continue
        block(key not in visible)
        require(key not in active, "cycle")
        node = visible[key]
        active.add(key)
        stack.append((key, True))
        for parent in reversed(sorted(node["parents"])):
            stack.append((parent, False))
    return {"trace": ordered, "integrity_only": True,
            "evidence_level": "declared-digests-and-graph-only"}


OPERATIONS = {"resolve_ref": resolve_ref, "verify_digest": verify_digest, "trace_origin": trace_origin}


def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    r = request if isinstance(request, dict) else {}
    op, rid = r.get("operation"), r.get("request_id")
    valid_op = isinstance(op, str) and re.fullmatch(r"[a-z][a-z0-9_]{0,63}", op) is not None
    valid_id = isinstance(rid, str) and 0 < len(rid) <= 128
    result = {"format": "orkestra.workstream-result/1.0", "workstream": SLUG,
              "operation": op if valid_op else "invalid",
              "request_id": rid if valid_id else "invalid", "simulation_only": True,
              "native_effect": False, "status": "ok", "data": {}, "issues": []}
    try:
        require(set(r) == {"format", "workstream", "operation", "request_id",
                           "simulation_only", "payload"}
                and r["format"] == "orkestra.workstream-request/1.0"
                and r["workstream"] == SLUG and r["simulation_only"] is True
                and valid_op and valid_id, "invalid-envelope")
        require(op in OPERATIONS, "unknown-operation")
        require(len(json.dumps(r, allow_nan=False).encode("utf-8")) <= MAX_REQUEST_BYTES,
                "input-too-large")
        p = r["payload"]
        require(Draft202012Validator(C["operations"][op]["request_schema"]).is_valid(p))
        # The entire request payload is authorized before any existence lookup or trace.
        details = {"scope": p["scope"], "version": VERSION, "simulation_only": True,
                   "operation": op, "payload_digest": fingerprint(p)}
        port_response(ports, "fixture-authority", details)
        output = OPERATIONS[op](p, ports, details)
        require(Draft202012Validator(C["operations"][op]["result_schema"]).is_valid(output),
                "invalid-local-result")
        result["data"] = output
    except Failure as exc:
        result.update(status=exc.status, data={}, issues=[{"code": exc.code,
            "message": "Local operation did not proceed; see contract and evidence prerequisites."}])
    except (KeyError, ValueError, TypeError, AttributeError, RecursionError, OverflowError):
        result.update(status="rejected", data={}, issues=[{"code": "invalid-payload",
            "message": "Malformed or unsupported local fixture."}])
    except Exception:
        result.update(status="error", data={}, issues=[{"code": "controlled-error",
            "message": "Local fixture operation failed without disclosing details."}])
    return result
