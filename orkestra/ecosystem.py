"""Offline, scope-preserving library capability binding planner.

The catalogue is evidence of a supplied source capture, not a deployment registry.
No adopted owner contracts, grants, credentials, service calls or native effects.
"""
from pathlib import Path
from hashlib import sha256
import json
from .core import ROOT, ValidationError, schema, keyed, read, digest, graph_check, load_catalog, preview

CATALOG = "library/ecosystem/catalog.json"

def load_ecosystem(root=ROOT):
    path=Path(root)/CATALOG
    value=read(path)
    schema("ecosystem-catalog",value)
    owners=keyed(value["components"],"id","ecosystem owner")
    caps=keyed(value["components"],"capability_id","capability")
    for owner in owners.values():
        if not owner["capability_id"].startswith(owner["id"]+"."):
            raise ValidationError("Capability namespace does not match owner")
        keyed(owner["evidence"],"locator","evidence locator")
        if owner["archive"] != owner["repository"]+"_Code_snapshot.zip":
            raise ValidationError("Unexpected snapshot archive identity")
    return value,caps,digest(path)

def check_bindings(value,entry,caps,ecosystem_sha):
    schema("capability-bindings",value)
    pack=entry["pack"]
    if (value["pack_id"],value["version"],value["pack_sha256"])!=(pack["pack_id"],pack["version"],entry["sha256"]):
        raise ValidationError("Binding overlay pack identity/digest mismatch")
    if value["ecosystem_sha256"]!=ecosystem_sha:
        raise ValidationError("Binding overlay ecosystem digest mismatch")
    models=keyed(pack["models"],"id","pack model")
    rows=keyed(value["bindings"],"id","binding")
    bound_models=set()
    for b in rows.values():
        if b["model"] not in models:
            raise ValidationError("Binding references unknown local model")
        bound_models.add(b["model"])
        c=caps.get(b["capability_id"])
        if c is None or b["evidence_locator"] not in {e["locator"] for e in c["evidence"]}:
            raise ValidationError("Unknown capability or exact owner evidence locator")
        # Separate reference planning from effects; a binding never conveys identity or permission.
    if bound_models!=set(models):
        raise ValidationError("Every local model requires an explicit capability binding")
    graph_check(rows,[(b["id"],d) for b in rows.values() for d in b["depends_on"]],"capability bindings")
    return rows

def load_bindings(root=ROOT,packs=None):
    root=Path(root)
    if packs is None: packs,_=load_catalog(root)
    cat,caps,cat_sha=load_ecosystem(root)
    overlays={}
    for key,entry in packs.items():
        path=(root/entry["path"]).with_name("bindings.json")
        if not path.exists(): continue
        if path.is_symlink():
            raise ValidationError("Symbolic binding overlays are not accepted")
        value=read(path)
        rows=check_bindings(value,entry,caps,cat_sha)
        overlays[key]={"rows":rows,"sha256":digest(path)}
    return cat,caps,cat_sha,overlays

def assembly(request,root=ROOT):
    """Produce independent per-scope plans. Never resolve credentials or live state."""
    schema("assembly-request",request)
    packs,_=load_catalog(root)
    _,caps,cat_sha,overlays=load_bindings(root,packs)
    if request["ecosystem_sha256"]!=cat_sha: raise ValidationError("Assembly ecosystem pin mismatch")
    scopes=keyed(request["contexts"],"scope","assembly scope")
    results=[]
    for scope,ctx in sorted(scopes.items()):
        identity=(ctx["pack_id"],ctx["version"])
        item=packs.get(identity)
        overlay=overlays.get(identity)
        if item is None or item["sha256"]!=ctx["pack_sha256"] or overlay is None or overlay["sha256"]!=ctx["bindings_sha256"]:
            raise ValidationError("Missing pack/binding overlay or digest mismatch")
        if len(scope)>48: raise ValidationError("Scope key too long for local candidate World preview")
        model_plan=preview({"format":"orkestra.composition-request/1.0","universe_key":scope,"mode":"simulation","parameters":ctx["parameters"],"selections":[{"alias":"recipe","pack_id":ctx["pack_id"],"version":ctx["version"],"sha256":ctx["pack_sha256"],"recipe":ctx["recipe"]}],"default_selection":"recipe"},packs)
        models={w["model"] for w in model_plan["worlds"]}
        active={bid:b for bid,b in overlay["rows"].items() if b["model"] in models}
        graph_check(active,[(bid,d) for bid,b in active.items() for d in b["depends_on"]],"selected binding dependencies")
        # Evaluate only within this scope, no cross-context dependency or inherited grants.
        pending=set(active); done={}
        while pending:
            ready=sorted(bid for bid in pending if all(d in done for d in active[bid]["depends_on"]))
            if not ready: raise ValidationError("Unresolved capability graph")
            for bid in ready:
                b=active[bid]; owner=caps[b["capability_id"]]
                blocked_deps=[d for d in b["depends_on"] if done[d]["state"]!="design_reference_only"]
                if blocked_deps: state="dependency_unresolved"
                elif b["mode"]=="handoff_proposal": state="owner_contract_unresolved"
                else: state="design_reference_only"
                ev=next(e for e in owner["evidence"] if e["locator"]==b["evidence_locator"])
                done[bid]={"binding_id":bid,"model":b["model"],"capability_id":b["capability_id"],"owner":owner["repository"],"need":b["need"],"mode":b["mode"],"state":state,"purpose":b["purpose"],"boundary":owner["boundary"],"evidence":{"archive":owner["archive"],**ev},"depends_on":b["depends_on"],"native_contract":None,"live_available":None,"permission_granted":False,"native_effect":False}
                pending.remove(bid)
        required=sorted(bid for bid,b in done.items() if b["need"]=="required" and b["state"]!="design_reference_only")
        optional=sorted(bid for bid,b in done.items() if b["need"]=="optional" and b["state"]!="design_reference_only")
        results.append({"scope":scope,"pack":{"id":ctx["pack_id"],"version":ctx["version"],"sha256":ctx["pack_sha256"],"bindings_sha256":ctx["bindings_sha256"],"recipe":ctx["recipe"]},"model_preview":model_plan,"bindings":[done[b] for b in sorted(done)],"required_unresolved":required,"optional_unresolved":optional,"handoff_state":"blocked" if required else "reference_plan_only","owner_approval":False,"native_importable":False})
    plan={"format":"orkestra.assembly-preview/1.0","ecosystem_sha256":cat_sha,"simulation_only":True,"native_effect":False,"native_importable":False,"cross_scope_data_access":False,"contexts":results}
    plan["sha256"]=sha256(json.dumps(plan,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
    return plan
