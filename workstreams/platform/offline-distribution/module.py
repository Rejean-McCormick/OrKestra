"""P023 deterministic, fictional, data-only offline recipe bundle and cache plan."""
from typing import Mapping, Callable
from pathlib import Path
from datetime import date
import hashlib
import json
import re
import base64
import io
import zipfile
from jsonschema import Draft202012Validator

C = json.loads(Path(__file__).with_name("contract.json").read_text(encoding="utf-8"))
SLUG = C["workstream"]
PINS = C["source_pins"]
MAX_ARCHIVE = 393216
MAX_MEMBER = 65536
MAX_INPUT = 1000000
RIGHTS = {"reference_only", "licensed_for_reuse"}
NAME = re.compile(r"[a-z][a-z0-9-]{0,47}\Z")
VERSION = re.compile(r"[0-9]{1,5}\.[0-9]{1,5}\.[0-9]{1,5}\Z")
HEX = re.compile(r"[0-9a-f]{64}\Z")
SCOPE = re.compile(r"fictional-[a-z0-9-]{1,48}\Z")
DEPS = ("fixture-authority", "P001", "P015", "P009", "P010")


class Failure(Exception):
    def __init__(self, status, code):
        self.status, self.code = status, code


def require(condition, code="invalid-payload"):
    if not condition:
        raise Failure("rejected", code)


def block(condition, code="reference-unavailable"):
    if condition:
        raise Failure("blocked", code)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False).encode("ascii")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(value):
    return sha(canonical(value))


def clone(value):
    return json.loads(canonical(value))


def exact(value, *fields):
    require(type(value) is dict and set(value) == set(fields), "invalid-payload")


def bounded(value):
    """Reject cycles, non-JSON values, excessive nesting, nodes or aggregate lengths before serializing."""
    stack = [(value, 0)]
    count = size = 0
    while stack:
        obj, depth = stack.pop()
        count += 1
        require(count <= 25000 and depth <= 24, "input-too-large")
        if type(obj) is dict:
            require(len(obj) <= 256, "input-too-large")
            for k, v in obj.items():
                require(type(k) is str and len(k) <= 128)
                size += len(k)
                stack.append((v, depth + 1))
        elif type(obj) is list:
            require(len(obj) <= 256, "input-too-large")
            stack.extend((v, depth + 1) for v in obj)
        elif type(obj) is str:
            size += len(obj)
        elif obj is None or type(obj) is bool:
            pass
        elif type(obj) is int:
            require(abs(obj) <= 10**12)
        else:
            raise Failure("rejected", "invalid-payload")
        require(size <= MAX_INPUT, "input-too-large")
    require(len(canonical(value)) <= MAX_INPUT, "input-too-large")


def strict_json(raw):
    def pairs(items):
        result = {}
        for k, v in items:
            require(k not in result, "source-pin-mismatch")
            result[k] = v
        return result
    value = json.loads(raw.decode("utf-8"), object_pairs_hook=pairs,
                       parse_constant=lambda _: (_ for _ in ()).throw(ValueError("nonfinite")))
    bounded(value)
    return value


def iso(value):
    require(type(value) is str and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) is not None)
    result = date.fromisoformat(value)
    require(result.isoformat() == value)
    return result


def is_slug(s):
    return type(s) is str and NAME.fullmatch(s) is not None


def is_version(s):
    return type(s) is str and VERSION.fullmatch(s) is not None


def is_digest(s):
    return type(s) is str and HEX.fullmatch(s) is not None


def selector_key(s):
    return s["pack_id"], s["version"], s["recipe"]


def selector_valid(s):
    exact(s, "pack_id", "version", "pack_sha256", "bindings_sha256", "recipe")
    require(is_slug(s["pack_id"]) and is_version(s["version"]) and is_slug(s["recipe"])
            and is_digest(s["pack_sha256"]) and is_digest(s["bindings_sha256"]))


def policy_valid(p):
    exact(p, "version", "digest")
    require(is_version(p["version"]) and is_digest(p["digest"]))


def port(ports, name, p, operation, purpose, **extra):
    query = {"scope": p["scope"], "subject": p["subject"], "version": C["version"],
             "simulation_only": True, "operation": operation, "as_of": p["as_of"],
             "policy": clone(p["policy"]), "payload_digest": fingerprint(p), "purpose": purpose, **clone(extra)}
    expected = fingerprint(query)
    try:
        result = ports[name](clone(query))
    except Exception:
        raise Failure("blocked", "port-unavailable") from None
    # The adapter must independently authorize the scope and echo the exact query binding.
    block(type(result) is not dict or set(result) != {"scope","subject","version","simulation_only","request_digest","allowed","data"},
          "port-denied-or-unqualified")
    block(result["scope"] != p["scope"] or result["subject"] != p["subject"] or result["version"] != C["version"]
          or result["simulation_only"] is not True or result["request_digest"] != expected, "port-denied-or-unqualified")
    block(result["allowed"] is not True, "reference-unavailable")
    block(type(result["data"]) is not dict, "port-denied-or-unqualified")
    bounded(result["data"])
    return clone(result["data"])


def authority(ports, p, op):
    for name in DEPS + (("cache-inventory",) if op == "invalidate_cache" else ()):
        block(name not in ports or not callable(ports[name]), "port-unavailable")
    a = port(ports, "fixture-authority", p, op, "authority")
    block(set(a) != {"as_of","policy"} or a["as_of"] != p["as_of"], "reference-unavailable")
    require(a["policy"] == p["policy"], "stale-policy")
    now = iso(p["as_of"])
    pol = port(ports, "P009", p, op, "policy")
    block(set(pol) != {"policy","expires"}, "port-denied-or-unqualified")
    require(pol["policy"] == p["policy"] and now < iso(pol["expires"]), "stale-policy")
    return now, iso(pol["expires"])


def access(ports, p, op, s, now, policy_exp):
    # No registry/source bytes fetched until permission and exact publication availability checked.
    v = port(ports, "P009", p, op, "rights", selector=s)
    block(set(v) != {"selector","policy","rights","expires","may_export","may_cache"}, "port-denied-or-unqualified")
    block(v["selector"] != s or v["policy"] != p["policy"] or v["rights"] not in RIGHTS
          or v["may_export"] is not True or v["may_cache"] is not True, "reference-unavailable")
    exp = min(policy_exp, iso(v["expires"]))
    block(exp <= now)
    pub = port(ports, "P010", p, op, "publication", selector=s)
    block(set(pub) != {"selector","available","expires"} or pub["selector"] != s
          or pub["available"] is not True)
    exp = min(exp, iso(pub["expires"]))
    block(exp <= now)
    return v["rights"], exp


def pinned_sources(ports, p, op, s):
    # P015 independently resolves the exact pinned source identity before P001 provides bytes.
    ev = port(ports, "P015", p, op, "provenance", selector=s)
    require(ev == {"selector":s, **PINS, "integrity_only":True}, "source-pin-mismatch")
    reg = port(ports, "P001", p, op, "registry", selector=s)
    require(set(reg) == {"selector","pack_text","bindings_text","candidate_only"}
            and reg["selector"] == s and reg["candidate_only"] is True, "source-pin-mismatch")
    require(type(reg["pack_text"]) is str and type(reg["bindings_text"]) is str, "source-pin-mismatch")
    raw, overlay_raw = reg["pack_text"].encode("utf-8"), reg["bindings_text"].encode("utf-8")
    require(0 < len(raw) <= MAX_MEMBER and 0 < len(overlay_raw) <= MAX_MEMBER, "input-too-large")
    require(sha(raw) == s["pack_sha256"] and sha(overlay_raw) == s["bindings_sha256"], "source-pin-mismatch")
    pack, overlay = strict_json(raw), strict_json(overlay_raw)
    require(type(pack) is dict and type(overlay) is dict, "source-pin-mismatch")
    require(pack.get("format") == "orkestra.library-pack/1.0" and pack.get("status") == "candidate_design_only"
            and pack.get("pack_id") == s["pack_id"] and pack.get("version") == s["version"]
            and pack.get("upstream_sha256") == PINS["upstream_sha256"], "source-pin-mismatch")
    require(overlay.get("format") == "orkestra.capability-bindings/1.0" and overlay.get("status") == "candidate_design_only"
            and overlay.get("pack_id") == s["pack_id"] and overlay.get("version") == s["version"]
            and overlay.get("pack_sha256") == s["pack_sha256"]
            and overlay.get("ecosystem_sha256") == PINS["ecosystem_sha256"], "source-pin-mismatch")
    return pack, overlay


def recipe_projection(pack, overlay, sid):
    """Only stable design identifiers, parameter slot names and typed local edges; no owner data."""
    require(type(pack.get("models")) is list and type(pack.get("recipes")) is list
            and type(overlay.get("bindings")) is list, "source-pin-mismatch")
    models = [m["id"] for m in pack["models"]]
    require(0 < len(models) <= 32 and all(is_slug(x) for x in models) and len(set(models)) == len(models), "source-pin-mismatch")
    recipes = [r for r in pack["recipes"] if r.get("id") == sid]
    require(len(recipes) == 1, "source-pin-mismatch")
    recipe = recipes[0]
    worlds = recipe["worlds"]
    require(type(worlds) is list and 0 < len(worlds) <= 32, "source-pin-mismatch")
    local_ids = set()
    selected = set()
    out_worlds = []
    for w in worlds:
        exact(w,"key","model")
        require(is_slug(w["key"]) and w["key"] not in local_ids and w["model"] in models, "source-pin-mismatch")
        local_ids.add(w["key"]); selected.add(w["model"])
        out_worlds.append({"key":w["key"],"model":w["model"]})
    require(recipe["default_world"] in local_ids, "source-pin-mismatch")
    params = recipe["parameters"]
    require(type(params) is list and len(params) <= 3 and all(x in {"organization","territory","language"} for x in params)
            and len(set(params)) == len(params), "source-pin-mismatch")
    rels = []
    relations = recipe["relations"]
    require(type(relations) is list and len(relations) <= 128, "source-pin-mismatch")
    edges = set(); deps = {n:set() for n in local_ids}
    for e in relations:
        edge = (e["from"],e["to"],e["type"])
        require(edge[0] in local_ids and edge[1] in local_ids and edge[0] != edge[1]
                and edge[2] in {"references","depends_on","coordinates","publishes_to"}
                and edge not in edges, "source-pin-mismatch")
        edges.add(edge)
        if edge[2] == "depends_on":
            deps[edge[0]].add(edge[1])
        rels.append({"from":edge[0],"to":edge[1],"type":edge[2]})
    while deps:
        ready = {n for n,d in deps.items() if not d}
        require(bool(ready), "source-pin-mismatch")
        deps = {n:d-ready for n,d in deps.items() if n not in ready}
    bindings = overlay["bindings"]; bmap = {}
    for b in bindings:
        require(is_slug(b["id"]) and b["id"] not in bmap and b["model"] in models, "source-pin-mismatch")
        bmap[b["id"]] = b
    require(selected <= {b["model"] for b in bindings}, "source-pin-mismatch")
    for b in bindings:
        if b["model"] in selected:
            require(type(b.get("depends_on")) is list and all(d in bmap and bmap[d]["model"] in selected for d in b["depends_on"]), "source-pin-mismatch")
    return {"worlds":sorted(out_worlds,key=lambda w:w["key"]),"default_world":recipe["default_world"],
            "parameters":sorted(params),"relations":sorted(rels,key=lambda e:(e["from"],e["to"],e["type"]))}


def member_path(s):
    return "recipes/"+s["pack_id"]+"/"+s["version"]+"/"+s["recipe"]+".json"


def zip_bytes(files):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf,"w",compression=zipfile.ZIP_STORED,allowZip64=False) as z:
        for path,raw in sorted(files.items()):
            require(path == "manifest.json" or re.fullmatch(r"recipes/[a-z][a-z0-9-]{0,47}/[0-9]{1,5}\.[0-9]{1,5}\.[0-9]{1,5}/[a-z][a-z0-9-]{0,47}\.json",path) is not None,"unsafe-entry")
            require(0 < len(raw) <= MAX_MEMBER,"input-too-large")
            info = zipfile.ZipInfo(path,(1980,1,1,0,0,0))
            info.create_system = 3; info.external_attr = 0o100644 << 16
            info.compress_type = zipfile.ZIP_STORED
            z.writestr(info,raw)
    raw = buf.getvalue()
    require(len(raw) <= MAX_ARCHIVE,"input-too-large")
    return raw


def make_bundle(p, ports, op, now, policy_exp, issued_on=None):
    entries = p["entries"]
    require(len({selector_key(s) for s in entries}) == len(entries),"unsafe-entry")
    rows, files = [], {}
    # All or nothing; a denied entry causes an empty, generic blocked result.
    for s in sorted(entries,key=selector_key):
        selector_valid(s)
        rights, exp = access(ports,p,op,s,now,policy_exp)
        pack, overlay = pinned_sources(ports,p,op,s)
        projection = recipe_projection(pack,overlay,s["recipe"])
        path = member_path(s)
        item = {"format":"orkestra.offline-recipe-descriptor/1.0","classification":"fictional_simulation",
                "selector":s,"rights":rights,"recipe":projection if rights == "licensed_for_reuse" else None,
                "activation":False}
        raw = canonical(item)
        files[path] = raw
        rows.append({"selector":s,"path":path,"sha256":sha(raw),"size":len(raw),"rights":rights,"expires":exp.isoformat()})
    manifest = {"format":"orkestra.offline-recipe-bundle/1.0","classification":"fictional_simulation",
                "scope":p["scope"],"subject":p["subject"],"as_of":issued_on or p["as_of"],"policy":p["policy"],**PINS,
                "entries":rows,"activation":False,"native_qualification":"unresolved"}
    files["manifest.json"] = canonical(manifest)
    raw = zip_bytes(files)
    return manifest,files,raw


def inspect_archive(encoded, expected_digest, files, expected_raw):
    try:
        raw = base64.b64decode(encoded,validate=True)
        require(base64.b64encode(raw).decode("ascii")==encoded,"unsafe-archive")
        require(0 < len(raw) <= MAX_ARCHIVE,"unsafe-archive")
        require(sha(raw)==expected_digest,"bundle-digest-mismatch")
        with zipfile.ZipFile(io.BytesIO(raw),"r") as z:
            infos=z.infolist()
            require(1 <= len(infos) <= 17 and not z.comment,"unsafe-archive")
            seen=set();total=0
            for info in infos:
                name=info.filename
                # Reject original NUL-truncated name, symlinks, dirs, path aliases, unknown entries,
                # encryption, compressed bombs and noncanonical metadata before reading any bytes.
                require(name==info.orig_filename and name in files and name.casefold() not in seen
                        and not info.is_dir() and info.create_system==3 and (info.external_attr>>16)==0o100644
                        and info.compress_type==zipfile.ZIP_STORED and info.flag_bits==0
                        and not info.extra and not info.comment and 0<info.file_size<=MAX_MEMBER
                        and info.compress_size==info.file_size,"unsafe-archive")
                seen.add(name.casefold());total+=info.file_size
                require(total<=MAX_ARCHIVE,"unsafe-archive")
                b=z.read(info)
                require(len(b)==info.file_size and b==files[name],"bundle-content-mismatch")
            require(seen=={n.casefold() for n in files},"bundle-content-mismatch")
        # Exact reserialization rejects trailing bytes, alternate local headers, metadata and order.
        require(raw==expected_raw,"bundle-content-mismatch")
        return raw
    except (zipfile.BadZipFile, RuntimeError, ValueError, EOFError, NotImplementedError, OSError):
        raise Failure("rejected","unsafe-archive") from None


def build_export_plan(p,ports,op,now,exp):
    manifest,_,raw=make_bundle(p,ports,op,now,exp)
    return {"manifest":manifest,"manifest_digest":fingerprint(manifest),"archive_b64":base64.b64encode(raw).decode("ascii"),
            "archive_sha256":sha(raw),"activation":False,"native_qualification":"unresolved"}


def validate_bundle(p,ports,op,now,exp):
    require(iso(p["issued_on"])<=now,"invalid-payload")
    manifest,files,expected=make_bundle(p,ports,op,now,exp,p["issued_on"])
    require(fingerprint(manifest)==p["manifest_digest"],"bundle-digest-mismatch")
    inspect_archive(p["archive_b64"],p["archive_sha256"],files,expected)
    return {"manifest_digest":p["manifest_digest"],"archive_sha256":p["archive_sha256"],"valid":True,
            "activation":False,"native_qualification":"unresolved"}


def invalidate_cache(p,ports,op,now,exp):
    ids=p["cache_ids"];require(len(ids)==len(set(ids)),"invalid-cache-inventory")
    cache=port(ports,"cache-inventory",p,op,"inventory",cache_ids=sorted(ids))
    require(set(cache)=={"entries","inventory_digest"} and type(cache["entries"]) is list,"invalid-cache-inventory")
    rows=cache["entries"]
    block(len(rows)!=len(ids),"reference-unavailable")
    for row in rows:
        exact(row,"cache_id","scope","subject","selector","policy","rights","expires","archive_sha256")
        block(row["scope"]!=p["scope"] or row["subject"]!=p["subject"] or row["cache_id"] not in ids)
        require(is_slug(row["cache_id"]) and is_digest(row["archive_sha256"]) and row["rights"] in RIGHTS,"invalid-cache-inventory")
        selector_valid(row["selector"]);policy_valid(row["policy"]);iso(row["expires"])
    rows=sorted(rows,key=lambda row:row["cache_id"])
    require([row["cache_id"] for row in rows]==sorted(ids) and cache["inventory_digest"]==fingerprint(rows),"invalid-cache-inventory")
    invalidated=[];remaining=[]
    for row in rows:
        # Only caller-owned, previously authorized opaque handles can appear in results.
        stale = iso(row["expires"])<=now or row["policy"]!=p["policy"]
        if not stale:
            try:
                rights,effective_exp=access(ports,p,op,row["selector"],now,exp)
                pack,overlay=pinned_sources(ports,p,op,row["selector"])
                recipe_projection(pack,overlay,row["selector"]["recipe"])
                stale=iso(row["expires"])>effective_exp or row["rights"]!=rights
            except Failure as err:
                if err.code in {"port-unavailable","port-denied-or-unqualified"}:
                    raise
                stale=True
        if stale:
            invalidated.append(row["cache_id"])
        else:
            remaining.append(row)
    return {"invalidated":invalidated,"retained":[r["cache_id"] for r in remaining],
            "inventory_digest":cache["inventory_digest"],"remaining_digest":fingerprint(remaining),
            "cache_update_mode":"plan-only","activation":False,"native_qualification":"unresolved"}


OPS={"build_export_plan":build_export_plan,"validate_bundle":validate_bundle,"invalidate_cache":invalidate_cache}


def run(request:dict, ports:Mapping[str,Callable[[dict],dict]])->dict:
    r=request if type(request) is dict else {}
    operation=r.get("operation")
    corr=r.get("request_id")
    res={"format":"orkestra.workstream-result/1.0","workstream":SLUG,
         "operation":operation if type(operation) is str and re.fullmatch(r"[a-z][a-z0-9_]{0,63}",operation) else "invalid",
         "request_id":corr if type(corr) is str and 0<len(corr)<=128 else "invalid",
         "simulation_only":True,"native_effect":False,"status":"ok","data":{},"issues":[]}
    try:
        bounded(r)
        exact(r,"format","workstream","operation","request_id","simulation_only","payload")
        require(r["format"]=="orkestra.workstream-request/1.0" and r["workstream"]==SLUG and r["simulation_only"] is True
                and type(corr) is str and 0<len(corr)<=128,"invalid-envelope")
        require(type(operation) is str and operation in OPS,"unknown-operation")
        schema=C["operations"][operation]
        require(Draft202012Validator(schema["request_schema"]).is_valid(r["payload"]))
        p=clone(r["payload"])
        require(Mapping is not None and isinstance(ports,Mapping),"invalid-payload")
        now,exp=authority(ports,p,operation)
        data=OPS[operation](p,ports,operation,now,exp)
        require(Draft202012Validator(schema["result_schema"]).is_valid(data),"invalid-local-result")
        res["data"]=data
    except Failure as e:
        res.update(status=e.status,data={},issues=[{"code":e.code,"message":"Local fixture operation did not proceed."}])
    except (KeyError,ValueError,TypeError,AttributeError,RecursionError,OverflowError,UnicodeError):
        res.update(status="rejected",data={},issues=[{"code":"invalid-payload","message":"Malformed or unsupported local fixture."}])
    except Exception:
        res.update(status="error",data={},issues=[{"code":"controlled-error","message":"Local fixture operation failed without disclosing details."}])
    return res
