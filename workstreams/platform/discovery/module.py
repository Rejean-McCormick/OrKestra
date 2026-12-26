"""P002: scoped, incremental, fictional recipe discovery. No native adapter."""
from __future__ import annotations

from collections import defaultdict
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import re
from typing import Callable, Mapping

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[3]
CONTRACT = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))
VERSION = "0.1.0"
UPSTREAM = "b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f"
CATALOG = "e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783"
MAX_ROWS = 512
MAX_BYTES = 2_000_000
MAX_NODES = 100_000
FACETS = ("roles", "contexts", "capabilities")


class Stop(Exception):
    def __init__(self, code, status="blocked"):
        self.code, self.status = code, status


def require(condition, code, status="blocked"):
    if not condition:
        raise Stop(code, status)


def encode(value):
    """Bound plain JSON, including inputs returned by injected fixture ports."""
    stack = [(value, 0)]
    nodes = 0
    while stack:
        item, depth = stack.pop()
        nodes += 1
        if nodes > MAX_NODES or depth > 20:
            raise ValueError("JSON bounds")
        if type(item) is dict:
            if any(type(k) is not str or len(k) > 512 for k in item):
                raise ValueError("JSON keys")
            stack.extend((v, depth + 1) for v in item.values())
        elif type(item) is list:
            stack.extend((v, depth + 1) for v in item)
        elif type(item) is str:
            if len(item) > MAX_BYTES:
                raise ValueError("JSON string bounds")
        elif item is not None and type(item) not in (int, bool):
            raise ValueError("Not plain bounded JSON")
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True,
                     separators=(",", ":"), allow_nan=False).encode("utf-8")
    if len(raw) > MAX_BYTES:
        raise ValueError("JSON bytes")
    return raw


def digest(value):
    return sha256(encode(value)).hexdigest()


def valid(shape, value):
    return Draft202012Validator(shape).is_valid(value)


def exact_id(row):
    return f"{row['pack_id']}@{row['version']}/{row['recipe_id']}/{row['model_id']}"


def fixture_call(ports, name, request, response_schema):
    """No lookup, imports, remote access or caller-supplied adapter selection."""
    spec = CONTRACT["ports"][name if name in CONTRACT["ports"] else "owner-resolver"]
    require(valid(spec["request"], request), "invalid-port-request", "error")
    fn = ports.get(name)
    require(callable(fn), "port-unavailable")
    try:
        response = fn(deepcopy(request))
        encode(response)
    except Exception:
        raise Stop("port-unavailable") from None
    require(valid(response_schema, response), "port-response-invalid")
    return response


def catalogue():
    try:
        raw = (ROOT / "library/ecosystem/catalog.json").read_bytes()
        upstream = (ROOT / "library/upstream/index.json").read_bytes()
        require(sha256(raw).hexdigest() == CATALOG and sha256(upstream).hexdigest() == UPSTREAM,
                "source-pin-mismatch")
        data = json.loads(raw)
        return {o["capability_id"]: o for o in data["components"]}
    except Stop:
        raise
    except Exception:
        raise Stop("source-unavailable") from None


def projection(raw, owners):
    """Validate only visible rows, then return strictly minimized local fields."""
    require(valid(CONTRACT["definitions"]["registry_row"], raw), "source-row-invalid")
    r = raw["row"]
    require(digest(r) == raw["row_sha256"], "source-row-pin-mismatch")
    require(r["id"] == exact_id(r), "source-row-pin-mismatch")
    refs = {}
    for ref in r["capability_refs"]:
        key = ref["capability_id"]
        owner = owners.get(key)
        require(owner is not None and any(
            e["locator"] == ref["evidence_locator"] and e["sha256"] == ref["evidence_sha256"]
            for e in owner["evidence"]
        ), "capability-reference-unresolved")
        require(key not in refs, "source-row-invalid")
        refs[key] = deepcopy(ref)
    # Source locators and owner evidence hashes stay inside this developer boundary.
    out = {k: r[k] for k in ("id", "pack_id", "version", "pack_sha256",
                               "bindings_sha256", "recipe_id", "model_id",
                               "label", "recipe_label")}
    out.update(roles=sorted(r["roles"]), contexts=sorted(r["contexts"]),
               capabilities=sorted(refs))
    return out, refs


def read_snapshot(ports, q, owners):
    p = q["payload"]
    req = dict(scope=p["scope"], subject=p["subject"], operation=q["operation"],
               request_id=q["request_id"], payload_sha256=digest(p), port_version=VERSION,
               ecosystem_sha256=CATALOG, upstream_sha256=UPSTREAM, simulation_only=True)
    res = fixture_call(ports, "P001", req, CONTRACT["ports"]["P001"]["response"])
    require(res["echo"] == req, "port-proof-mismatch")
    if res["allowed"] is not True or res["revoked"] is not False:
        purge(ports, q, res["generation"])
        raise Stop("policy-unresolved")
    rows, references, pack_pins = {}, {}, {}
    for raw in res["rows"]:
        # Never validate or rank denied/out-of-scope content, including its metadata.
        if (raw.get("scope") != p["scope"] or raw.get("subject") != p["subject"]
                or raw.get("visible") is not True or raw.get("revoked") is not False):
            continue
        row, refs = projection(raw, owners)
        require(row["id"] not in rows, "source-row-conflict")
        key = row["pack_id"], row["version"]
        pins = row["pack_sha256"], row["bindings_sha256"]
        require(pack_pins.setdefault(key, pins) == pins, "source-row-conflict")
        rows[row["id"]], references[row["id"]] = row, refs
    return req, res["generation"], dict(sorted(rows.items())), references


def facet_index(rows):
    result = {f: defaultdict(list) for f in FACETS}
    for row in rows:
        for f in FACETS:
            for key in row[f]:
                result[f][key].append(row["id"])
    return {f: {k: sorted(v) for k, v in sorted(values.items())}
            for f, values in result.items()}


class FixtureIndexStore:
    """Caller-owned in-memory, bounded synthetic store. No ambient authorization.

    Incremental posting updates: unchanged rows retain postings; removed/changed
    rows remove old postings before adding new ones. Public results never include
    reuse/change/removal counts. Calls must be serialized by the fixture caller.
    """
    def __init__(self):
        self._entries = {}
        self.recomputations = 0  # test instrumentation; never in a result

    def __call__(self, req):
        key = req["scope"], req["subject"]
        if req["action"] == "purge":
            # Retain only a generation highwater, never prior labels/postings.
            old = self._entries.get(key)
            if req["generation"] is not None:
                gen = max(req["generation"], old[0] if old else 0)
                self._entries[key] = (gen, "denied", {}, {f: {} for f in FACETS})
            elif old is not None:
                self._entries[key] = (old[0], old[1], {}, {f: {} for f in FACETS})
            if len(self._entries) > 32:
                del self._entries[next(iter(self._entries))]
            return {"fixture_only": True, "echo": req, "state": "purged", "facets": {}}
        rows = {r["id"]: r for r in req["rows"]}
        old_gen, old_digest, old_rows, old_facets = self._entries.get(
            key, (0, None, {}, {f: {} for f in FACETS}))
        gen, pin = req["generation"], req["snapshot_sha256"]
        if (gen < old_gen or (gen == old_gen and old_digest is not None and pin != old_digest)
                or digest(req["rows"]) != pin):
            return {"fixture_only": True, "echo": req, "state": "stale", "facets": {}}
        # Immutable revision pairs cannot be silently replaced while visible.
        previously = {(r["pack_id"], r["version"]): (r["pack_sha256"], r["bindings_sha256"])
                      for r in old_rows.values()}
        if any(previously.get((r["pack_id"], r["version"]),
                              (r["pack_sha256"], r["bindings_sha256"]))
               != (r["pack_sha256"], r["bindings_sha256"]) for r in rows.values()):
            # Quarantine this generation. Replaying the same conflicting snapshot
            # after the outer fail-closed purge must not silently admit it.
            self._entries[key] = (gen, "denied", {}, {f: {} for f in FACETS})
            return {"fixture_only": True, "echo": req, "state": "conflict", "facets": {}}
        postings = {f: {k: set(v) for k, v in old_facets[f].items()} for f in FACETS}
        changed = {k for k, r in rows.items() if old_rows.get(k) != r}
        removed = (old_rows.keys() - rows.keys()) | (changed & old_rows.keys())
        for k in removed:
            for f in FACETS:
                for facet in old_rows[k][f]:
                    postings[f][facet].discard(k)
                    if not postings[f][facet]:
                        del postings[f][facet]
        for k in changed:
            for f in FACETS:
                for facet in rows[k][f]:
                    postings[f].setdefault(facet, set()).add(k)
        updated = {f: {k: sorted(v) for k, v in sorted(postings[f].items())} for f in FACETS}
        self.recomputations += len(changed)
        if key not in self._entries and len(self._entries) >= 32:
            del self._entries[next(iter(self._entries))]
        self._entries[key] = (gen, pin, deepcopy(rows), deepcopy(updated))
        return {"fixture_only": True, "echo": req, "state": "ok", "facets": updated}


def store_request(q, rows=None, generation=None):
    p = q["payload"]
    items = list(rows.values()) if rows is not None else []
    return dict(action="sync" if rows is not None else "purge", scope=p["scope"],
                subject=p["subject"], operation=q["operation"], request_id=q["request_id"],
                port_version=VERSION, generation=generation, snapshot_sha256=digest(items),
                rows=items, simulation_only=True)


def purge(ports, q, generation=None):
    """Best effort on blocked reads. Even if purge fails, no cached result is used."""
    try:
        req = store_request(q, generation=generation)
        fixture_call(ports, "index-store", req, CONTRACT["ports"]["index-store"]["response"])
    except Exception:
        pass


def synchronize(ports, q, rows, generation):
    req = store_request(q, rows, generation)
    res = fixture_call(ports, "index-store", req, CONTRACT["ports"]["index-store"]["response"])
    require(res["echo"] == req, "port-proof-mismatch")
    require(res["state"] == "ok", "index-generation-unresolved")
    # Do not trust returned postings to grant visibility. Validate against the current
    # minimized snapshot before any counts or matching, even for alternate stores.
    require(res["facets"] == facet_index(rows.values()), "index-integrity-failed")
    return res["facets"]


def label_for(ports, q, row):
    locale = q["payload"]["locale"]
    if locale is None:
        return row["label"], "source", None
    # P024 is a localized label projection, not an owner resolver or policy authority.
    req = dict(scope=q["payload"]["scope"], subject=q["payload"]["subject"],
               request_id=q["request_id"], port_version=VERSION, simulation_only=True,
               operation="resolve_locale", row_id=row["id"], pack_id=row["pack_id"],
               recipe_id=row["recipe_id"], model_id=row["model_id"], version=row["version"],
               pack_sha256=row["pack_sha256"], bindings_sha256=row["bindings_sha256"],
               locale=locale)
    res = fixture_call(ports, "P024", req, CONTRACT["ports"]["P024"]["response"])
    require(res["echo"] == req, "port-proof-mismatch")
    require(res["allowed"] is True and res["revoked"] is False, "localization-unresolved")
    if res["coverage"] == "missing":
        require(res["label"] is None and res["resolved_locale"] is None, "localization-unresolved")
        return row["label"], "missing", None
    require(res["coverage"] == "exact" and res["resolved_locale"] == locale
            and isinstance(res["label"], str), "localization-unresolved")
    return res["label"], "exact", locale


def rank(row, label, text):
    """Exact stable ID > model/recipe ID > exact facet > exact label > weak label."""
    if not text:
        return 0, ["all-visible"]
    folded = text.casefold()
    if text == row["id"]:
        return 100, ["exact-id"]
    if text in (row["model_id"], row["recipe_id"]):
        return 80, ["exact-local-id"]
    reasons = ["exact-" + {"roles": "role", "contexts": "context", "capabilities": "capability"}[f]
               for f in FACETS if text in row[f]]
    if reasons:
        return 60, reasons
    names = [label.casefold(), row["recipe_label"].casefold()]
    if folded in names:
        return 40, ["exact-label"]
    if any(folded in name for name in names):
        return 20, ["weak-label"]
    if any(folded in value.casefold() for f in FACETS for value in row[f]):
        return 10, ["weak-facet"]
    return -1, []


OWNER_IDS = {o["capability_id"] for o in CONTRACT["owner_references"]}


def hints(ports, q, row, refs):
    result = []
    for cap in row["capabilities"]:
        status = "unsupported" if cap not in OWNER_IDS else "unresolved"
        if cap in OWNER_IDS:
            r = refs[cap]
            req = dict(scope=q["payload"]["scope"], subject=q["payload"]["subject"],
                       request_id=q["request_id"], port_version=VERSION, simulation_only=True,
                       operation="resolve_reference_hint", row_id=row["id"],
                       version=row["version"], pack_sha256=row["pack_sha256"],
                       bindings_sha256=row["bindings_sha256"], capability_id=cap,
                       evidence_sha256=r["evidence_sha256"], evidence_locator=r["evidence_locator"],
                       mode="reference_only", ecosystem_sha256=CATALOG)
            try:
                res = fixture_call(ports, "owner:" + cap, req,
                                   CONTRACT["ports"]["owner-resolver"]["response"])
                if res["echo"] == req and res["allowed"] is True and res["revoked"] is False:
                    if res["state"] == "unavailable":
                        status = "unavailable"
                    elif res["state"] == "unsupported":
                        status = "unsupported"
                    elif res["state"] == "reference_only" and res["allowed"] is True and res["revoked"] is False:
                        status = "fixture-reference-only"
            except Stop:
                pass
        result.append(dict(capability_id=cap, state=status, live_available=None,
                           native_qualification="blocked", destination=None))
    return result


def execute(q, ports):
    owners = catalogue()
    p, op = q["payload"], q["operation"]
    _, generation, rows, refs = read_snapshot(ports, q, owners)
    facets = synchronize(ports, q, rows, generation)
    common = dict(native_qualification="blocked")
    if op == "build_index":
        counts = {f: {v: len(ids) for v, ids in values.items()} for f, values in facets.items()}
        return dict(common, index=list(rows.values()), count=len(rows), facets=counts)
    selected = set(rows)
    for f, value in p["filters"].items():
        if value is not None:
            selected.intersection_update(facets[f].get(value, []))
    if op == "explain_match":
        selected.intersection_update([p["target_id"]])
    ranked = []
    for key in sorted(selected):
        row = rows[key]
        label, coverage, resolved = label_for(ports, q, row)
        score, reasons = rank(row, label, p["query"].strip())
        if score >= 0:
            ranked.append((score, key, label, coverage, resolved, reasons))
    ranked.sort(key=lambda v: (-v[0], v[1]))

    def render(item):
        score, key, label, coverage, resolved, reasons = item
        row = rows[key]
        return dict(row, label=label, source_label=row["label"], score=score, reasons=reasons,
                    localization=coverage, resolved_locale=resolved,
                    owner_hints=hints(ports, q, row, refs[key]))
    if op == "explain_match":
        return dict(common, match=render(ranked[0]) if ranked else None)
    limit = p["limit"]
    return dict(common, matches=[render(x) for x in ranked[:limit]],
                count=len(ranked), truncated=len(ranked) > limit)


def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    q = request if isinstance(request, dict) else {}
    op, rid = q.get("operation"), q.get("request_id")
    result = dict(format="orkestra.workstream-result/1.0", workstream="discovery",
                  operation=op if isinstance(op, str) and re.fullmatch(r"[a-z][a-z0-9_]{0,63}", op) else "invalid",
                  request_id=rid if isinstance(rid, str) and 1 <= len(rid) <= 128 else "invalid",
                  simulation_only=True, native_effect=False, status="ok", data={}, issues=[])
    accepted = False
    try:
        encode(q)
        envelope = json.loads((ROOT / "schemas/workstream-request.schema.json").read_text(encoding="utf-8"))
        require(valid(envelope, q) and q["workstream"] == "discovery",
                "invalid-envelope", "rejected")
        require(op in CONTRACT["operations"], "unknown-operation", "rejected")
        spec = CONTRACT["operations"][op]
        require(valid(spec["request"], q["payload"]), "invalid-payload", "rejected")
        accepted = True
        data = execute(q, ports)
        require(valid(spec["result"], data), "invalid-local-result", "error")
        result["data"] = data
    except Stop as e:
        result.update(status=e.status, issues=[{"code": e.code, "message": "Local prerequisite or validation failed."}])
    except (TypeError, ValueError, RecursionError, UnicodeError):
        result.update(status="rejected", issues=[{"code": "invalid-input", "message": "Bounded JSON input required."}])
    except Exception:
        result.update(status="error", issues=[{"code": "local-error", "message": "Local discovery did not complete."}])
    if accepted and result["status"] != "ok":
        purge(ports, q)
    return result
