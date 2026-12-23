"""Read-only, offline planning. No native service adapters are implemented."""
from __future__ import annotations
from pathlib import Path
from hashlib import sha256
from itertools import combinations
import json
from jsonschema import Draft202012Validator, FormatChecker
ROOT=Path(__file__).resolve().parent.parent

class ValidationError(ValueError):
    pass

def reject_constant(value):
    raise ValidationError(f"Non-JSON number: {value}")

def no_duplicates(pairs):
    d={}
    for k,v in pairs:
        if k in d: raise ValidationError(f"Duplicate JSON property: {k}")
        d[k]=v
    return d

def read(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=no_duplicates, parse_constant=reject_constant)
    except (OSError, UnicodeError, json.JSONDecodeError) as e:
        raise ValidationError(f"Cannot read {path}: {e}") from e

def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()

def schema(name, value):
    validator=Draft202012Validator(read(ROOT/"schemas"/f"{name}.schema.json"),format_checker=FormatChecker())
    errors=sorted(validator.iter_errors(value),key=lambda e: tuple(map(str,e.absolute_path)))
    if errors:
        e=errors[0]
        raise ValidationError(f"{name} /{'/'.join(map(str,e.absolute_path))}: {e.message}")

def keyed(rows, field, label):
    out={}
    for row in rows:
        k=row[field]
        if k in out: raise ValidationError(f"Duplicate {label}: {k}")
        out[k]=row
    return out

def graph_check(nodes, deps, label):
    # dependencies oriented dependent -> prerequisite; validate all endpoints and detect cycles
    todo={k:set() for k in nodes}
    for a,b in deps:
        if a not in todo or b not in todo:
            raise ValidationError(f"{label}: unresolved edge {a} -> {b}")
        if a==b: raise ValidationError(f"{label}: self edge {a}")
        todo[a].add(b)
    while todo:
        ready={key for key, outgoing in todo.items() if not outgoing}
        if not ready: raise ValidationError(f"{label}: dependency cycle")
        todo={key:outgoing-ready for key,outgoing in todo.items() if key not in ready}

def check_pack(pack, upstream, upstream_digest):
    schema("library-pack",pack)
    if pack["upstream_sha256"]!=upstream_digest:
        raise ValidationError("Pack does not pin this upstream snapshot index")
    records=keyed(pack["source_records"],"id","external source")
    def refs(rows):
        for r in rows:
            if r.startswith("source:"):
                if r[7:] not in records: raise ValidationError(f"Unknown external reference {r}")
            elif r not in upstream: raise ValidationError(f"Unknown upstream reference {r}")
    refs(pack["source_refs"])
    for r in records.values():
        if r["rights"]=="licensed_for_reuse" and r["license_ref"] is None:
            raise ValidationError("Reuse license evidence required")
        if r["published_on"] is not None and r["published_on"]>r["retrieved_on"]:
            raise ValidationError("Publication date after retrieval date")
    models=keyed(pack["models"],"id","model")
    for m in models.values():
        refs(m["source_refs"])
        roles=keyed(m["roles"],"id","role")
        for r in roles.values(): refs(r["workflow_refs"])
        for d in keyed(m["dossiers"],"id","dossier").values():
            refs(d["source_refs"])
            expected={"fictional":"not_applicable","archival_snapshot":"snapshot_only","public_source_candidate":"review_required"}[d["classification"]]
            if expected!=d["freshness"]: raise ValidationError(f"Dossier freshness/classification mismatch {d['id']}")
            if d["classification"]!="fictional" and not d["source_refs"]:
                raise ValidationError(f"Dossier needs source references: {d['id']}")
            if d["classification"]=="public_source_candidate":
                if not any(r.startswith("source:") for r in d["source_refs"]) or d["review_on"] is None:
                    raise ValidationError("Public source candidate requires external source and review date")
        for sc in keyed(m["scenarios"],"id","scenario").values():
            steps=keyed(sc["steps"],"id","step")
            ds=[]
            for st in steps.values():
                if st["role"] not in roles: raise ValidationError(f"Unresolved scenario role {st['role']}")
                refs([st["pattern_ref"]])
                ds.extend((st["id"],dep) for dep in st["needs"])
            graph_check(steps,ds,sc["id"])
            it=sc["interruption"]
            if it["before"] not in steps or it["owner"] not in roles:
                raise ValidationError("Unresolved interruption step or owner")
    for r in keyed(pack["recipes"],"id","recipe").values():
        worlds=keyed(r["worlds"],"key","recipe world")
        if r["default_world"] not in worlds: raise ValidationError("Default world missing")
        for item in worlds.values():
            if item["model"] not in models: raise ValidationError(f"Unresolved model {item['model']}")
        seen=set()
        deps=[]
        for edge in r["relations"]:
            a,b,e=edge["from"],edge["to"],edge["type"]
            if a not in worlds or b not in worlds or a==b: raise ValidationError("Invalid recipe edge")
            if (a,b,e) in seen: raise ValidationError("Duplicate recipe edge")
            seen.add((a,b,e))
            if e=="depends_on": deps.append((a,b))
        graph_check(worlds,deps,"recipe "+r["id"])
    return pack

def load_catalog(root=ROOT):
    root=Path(root)
    upstream_path=root/"library/upstream/index.json"
    upstream=read(upstream_path)
    if upstream.get("format")!="orkestra.upstream-index/1.0":
        raise ValidationError("Unknown upstream index format")
    upstream_digest=digest(upstream_path)
    packs={}
    for path in sorted((root/"library/packs").glob("*/*/pack.json")):
        if path.is_symlink() or path.parent.is_symlink() or path.parent.parent.is_symlink():
            raise ValidationError("Symbolic links are not accepted for packs")
        p=check_pack(read(path),upstream["entries"],upstream_digest)
        identity=(p["pack_id"],p["version"])
        if (path.parent.parent.name,path.parent.name)!=identity:
            raise ValidationError(f"Pack path does not match identity: {path}")
        if identity in packs: raise ValidationError(f"Duplicate pack revision {identity}")
        packs[identity]={"pack":p,"sha256":digest(path),"path":path.relative_to(root).as_posix()}
    return packs, upstream

def build_index(packs, upstream, *, query=None, domain=None, workflow=None):
    out=[]
    for (pid,ver),entry in sorted(packs.items()):
        p=entry["pack"]
        for m in p["models"]:
            if domain and domain.casefold() not in [i.casefold() for i in m["facets"]["domains"]]: continue
            if workflow and workflow not in {v for role in m["roles"] for v in role["workflow_refs"]}:continue
            hay=json.dumps(m,ensure_ascii=False).casefold()
            if query and query.casefold() not in hay: continue
            out.append({"pack_id":pid,"version":ver,"sha256":entry["sha256"],"model":m["id"],"title":m["title"],"facets":m["facets"],"path":entry["path"]})
    return {"format":"orkestra.index-preview/1.0","candidate_only":True,"upstream_refs":len(upstream["entries"]),"models":out}

def preview(request,packs):
    schema("composition-request",request)
    selection=keyed(request["selections"],"alias","selection")
    if request["default_selection"] not in selection: raise ValidationError("Default selection not found")
    worlds=[]; relations=[]; selected=[]; default=None
    uni=request["universe_key"]
    used=set()
    for alias,item in sorted(selection.items()):
        key=(item["pack_id"],item["version"])
        entry=packs.get(key)
        if entry is None or entry["sha256"]!=item["sha256"]: raise ValidationError(f"Missing pack or digest mismatch: {key}")
        p=entry["pack"]
        recipe=keyed(p["recipes"],"id","recipe").get(item["recipe"])
        if recipe is None: raise ValidationError(f"Unresolved recipe {item['recipe']}")
        model=keyed(p["models"],"id","model")
        selected.append({**item,"path":entry["path"]})
        def world_key(local):
            # double hyphen separation is for display; explicit collision check is still required.
            k=f"{uni}--{alias}--{local}"
            if len(k)>120: raise ValidationError("Preview world key exceeds 120 characters; shorten aliases")
            return k
        for w in sorted(recipe["worlds"],key=lambda x:x["key"]):
            k=world_key(w["key"])
            if k in used: raise ValidationError(f"Generated World key collision {k}")
            used.add(k)
            m=model[w["model"]]
            worlds.append({"candidate_world_key":k,"selection":alias,"model":m["id"],"title":m["title"],"source_pack":{"id":key[0],"version":key[1],"sha256":entry["sha256"]},"role_ids":sorted(r["id"] for r in m["roles"]),"dossier_ids":sorted(d["id"] for d in m["dossiers"]),"scenario_ids":sorted(s["id"] for s in m["scenarios"]),"status":"design_only"})
        for e in sorted(recipe["relations"],key=lambda x:(x["from"],x["to"],x["type"])):
            relations.append({"from":world_key(e["from"]),"to":world_key(e["to"]),"type":e["type"],"purpose":e["purpose"]})
        if alias==request["default_selection"]: default=world_key(recipe["default_world"])
    plan={"format":"orkestra.composition-preview/1.0","candidate_only":True,"native_importable":False,"universe_key":uni,"simulation_only":True,"parameters":request["parameters"],"selections":selected,"worlds":worlds,"relations":relations,"default_world":default,"requires_review":["native key availability","real authority and permissions","native manifest and scenario conversion","rights and external references","deployment resources and lifecycle approval"]}
    # This is an OrKestra preview fingerprint, not a Kristal canonicalization or signature.
    plan["preview_sha256"]=sha256(json.dumps(plan,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
    return plan

def origin_key(origin):
    return tuple(origin[x] for x in ("universe","world","release","publication","version"))

def personal_view(fixture):
    schema("view-fixture",fixture)
    pub=fixture["publications"]
    seen=set()
    for p in pub:
        key=origin_key(p["origin"])
        if key in seen: raise ValidationError("Duplicate publication identity in fixture")
        seen.add(key)
    allow=set(); deny=set()
    for grant in fixture["grants"]:
        if grant["subject"]!=fixture["subject"]:continue
        (allow if grant["may_read"] else deny).add(origin_key(grant["origin"]))
    projected=[]
    for p in pub:
        key=origin_key(p["origin"])
        if key not in allow or key in deny or p["revoked"]:continue
        projected.append({k:p[k] for k in ("origin","title","summary","topic")})
    # no denied counts, names or metadata
    return {"format":"orkestra.view-preview/1.0","simulation_only":True,"items":sorted(projected,key=lambda p:origin_key(p["origin"]))}

def compare(fixture):
    schema("comparison-fixture",fixture)
    assertions=keyed(fixture["assertions"],"id","assertion")
    results=[]
    for a,b in combinations(sorted(assertions),2):
        x,y=assertions[a],assertions[b]
        if x["subject"]!=y["subject"]:
            classification="different_subject"
        elif x["context"]!=y["context"]:
            classification="different_context_or_period"
        elif x["kind"]!=y["kind"] or x["value"] is None or y["value"] is None:
            classification="not_directly_comparable"
        elif type(x["value"])==type(y["value"]) and x["value"]==y["value"]:
            classification="candidate_equivalent_value"
        elif x["kind"]=="opinion":
            classification="divergent_opinion"
        elif x["kind"] in ("estimate","hypothesis"):
            classification="different_estimate_or_hypothesis"
        elif type(x["value"])!=type(y["value"]):
            classification="not_directly_comparable"
        else:
            classification="candidate_factual_conflict"
        results.append({"left":a,"right":b,"classification":classification,"review_required":True})
    return {"format":"orkestra.comparison-preview/1.0","simulation_only":True,"assertions":fixture["assertions"],"pairs":results,"truth_verdict":None}
