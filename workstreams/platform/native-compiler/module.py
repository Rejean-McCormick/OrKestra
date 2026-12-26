"""P006: inspectable fictional manifest field projection; never a native pack or importer."""
from pathlib import Path
from typing import Mapping, Callable
from hashlib import sha256
from copy import deepcopy
import json
import re
from jsonschema import Draft202012Validator
from orkestra.core import read, schema, load_catalog, preview, ValidationError
from orkestra.ecosystem import load_bindings

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = json.loads((HERE / "contract.json").read_text(encoding="utf-8"))
SLUG = CONTRACT["slug"]
PINS = CONTRACT["frozen_source_pins"]

class Stop(Exception):
    def __init__(self, code, status="blocked"):
        self.code, self.status = code, status

def need(test, code, status="blocked"):
    if not test:
        raise Stop(code, status)

def encode(value):
    pending = [(value, 0)]
    count = 0
    while pending:
        v, depth = pending.pop()
        count += 1
        if count > 100000 or depth > 28:
            raise ValueError("JSON bound")
        if type(v) is dict:
            if any(type(k) is not str or len(k) > 512 for k in v):
                raise ValueError("JSON key")
            pending.extend((item, depth+1) for item in v.values())
        elif type(v) is list:
            pending.extend((item, depth+1) for item in v)
        elif type(v) is str:
            if len(v) > 524288:
                raise ValueError("JSON string bound")
        elif v is not None and type(v) not in (int, bool):
            raise ValueError("plain JSON")
    raw = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
    if len(raw) > 2_000_000:
        raise ValueError("JSON size")
    return raw

def digest(value):
    return sha256(encode(value)).hexdigest()

def shape(s, v):
    return Draft202012Validator(s).is_valid(v)

def unique(items, key):
    result = {}
    for item in items:
        k = key(item)
        need(k not in result, "duplicate-reference", "rejected")
        result[k] = item
    return result

def call(ports, name, request):
    fn = ports.get(name)
    need(callable(fn), "port-unavailable")
    try:
        response = fn(deepcopy(request))
        encode(response)
    except Exception:
        raise Stop("port-unavailable") from None
    need(type(response) is dict, "invalid-port-response")
    return response

def policy(q, ctx, ports):
    req = {"scope": ctx["scope"], "subject": ctx["subject"], "operation": q["operation"],
           "request_id": q["request_id"], "payload_sha256": digest(q["payload"]), "simulation_only": True}
    r = call(ports, "policy-fixture", req)
    need(r == {**req,"fixture_only":True,"allowed":True,"revoked":False} and
         r.get("allowed") is True and r.get("revoked") is False and r.get("fixture_only") is True,
         "policy-unresolved")

def dep(ports, name, payload, rid):
    spec = CONTRACT["ports"][name]
    path = ROOT / spec["contract_path"]
    need(path.is_file() and not path.is_symlink() and
         sha256(path.read_bytes()).hexdigest() == spec["contract_sha256"], "predecessor-contract-drift")
    mod = path.with_name("module.py")
    need(mod.is_file() and not mod.is_symlink() and sha256(mod.read_bytes()).hexdigest() == spec["module_sha256"],
         "predecessor-module-drift")
    need(shape(spec["request_schema"], payload), "invalid-dependency-request", "rejected")
    q = {"format":"orkestra.workstream-request/1.0","workstream":spec["workstream"],
         "operation":spec["operation"],"request_id":"p006-"+name.lower()+"-"+digest({"outer":rid,"payload":payload}),"simulation_only":True,"payload":payload}
    # Integration must configure this map as fixture-only; no auto-discovery or sibling execution.
    r = call(ports, name, q)
    try:
        schema("workstream-result", r)
    except ValidationError:
        raise Stop("invalid-port-response") from None
    need(all(r[k] == q[k] for k in ("workstream","operation","request_id")) and r["status"] == "ok"
         and r["simulation_only"] is True and r["native_effect"] is False and r["issues"] == [],
         "dependency-unresolved")
    need(shape(spec["result_schema"], r["data"]), "invalid-dependency-result")
    return r["data"]

def frozen():
    for k,path in (("upstream","library/upstream/index.json"),("ecosystem","library/ecosystem/catalog.json")):
        need(sha256((ROOT/path).read_bytes()).hexdigest()==PINS[k],"source-pin-mismatch")

def references(ctx, ports, rid):
    rows=[]
    for owner in sorted(CONTRACT["owner_references"],key=lambda a:a["capability_id"]):
        for ev in sorted(owner["evidence"],key=lambda a:a["locator"]):
            ref={"owner":owner["capability_id"],"id":ev["locator"],"version":"2026-12-23",
                 "digest":ev["sha256"],"scope":ctx["scope"]}
            result=dep(ports,"P015",{"scope":ctx["scope"],"reference":ref,
                "expected_digest":ev["sha256"],"verification":"catalogue_reference"},rid)
            need(result=={"reference":ref,"evidence_level":"pinned-catalogue-member-reference-only"},
                 "source-reference-unresolved")
            rows.append({"capability_id":ref["owner"],"locator":ref["id"],"sha256":ref["digest"],
                         "evidence_level":result["evidence_level"]})
    return rows

def composition(ctx, p, ports, rid):
    plan=dep(ports,"P004",p["composition"],rid)["plan"]
    need(plan["sha256"]==p["expected_plan_sha256"] and
         digest({k:v for k,v in plan.items() if k!="sha256"})==plan["sha256"],"composition-pin-mismatch")
    need(len(plan["contexts"])==1 and plan["ecosystem_sha256"]==PINS["ecosystem"]
         and plan["upstream_sha256"]==PINS["upstream"],"composition-scope-mismatch")
    c=plan["contexts"][0]
    need((c["scope"],c["subject"])==(ctx["scope"],ctx["subject"]),"composition-scope-mismatch")
    need(c["edges"]==sorted(ctx["edges"],key=lambda e:(e["source"],e["target"],e["kind"]))
         and c["parameter_pins"]=={k:{x:v for x,v in form.items() if x!="values"}
                                      for k,form in ctx["forms"].items()},"composition-request-mismatch")
    selections=unique(ctx["selections"],lambda s:s["id"])
    resolved=unique(c["selections"],lambda s:s["id"])
    need({k:s["pin"] for k,s in selections.items()}=={k:s["pin"] for k,s in resolved.items()},
         "composition-selection-mismatch")
    # Independent reference-core check: only exact installed pack/binding bytes, no owner API.
    packs,_=load_catalog(ROOT)
    _,_,_,overlays=load_bindings(ROOT,packs)
    for n in selections.values():
        pin=n["pin"]; k=(pin["pack_id"],pin["version"])
        need(k in packs and k in overlays and packs[k]["sha256"]==pin["pack_sha256"]
             and overlays[k]["sha256"]==pin["bindings_sha256"],"pack-pin-unresolved")
    mp=c["model_preview"]
    expected=preview({"format":"orkestra.composition-request/1.0","mode":"simulation",
        "universe_key":ctx["scope"],"parameters":mp["parameters"],"default_selection":ctx["default_selection"],
        "selections":[{"alias":k,"pack_id":v["pin"]["pack_id"],"version":v["pin"]["version"],
          "sha256":v["pin"]["pack_sha256"],"recipe":v["pin"]["recipe_id"]} for k,v in selections.items()]},packs)
    need(mp==expected,"composition-preview-mismatch")
    need(0<len(mp["worlds"])<=200,"world-limit","rejected")
    need(all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,118}[a-z0-9])?",w["candidate_world_key"])
             for w in mp["worlds"]),"unsupported-world-key","rejected")
    return c,selections

def rehearsal_index(p,c,selections,ports,rid):
    # Match all fields of a design reference, never label-only or scope inference.
    identities=set()
    for w in c["model_preview"]["worlds"]:
        pin=selections[w["selection"]]["pin"]
        identities.update(tuple(pin[k] for k in ("pack_id","version","pack_sha256","bindings_sha256","recipe_id"))
                          +(w["model"],s) for s in w["scenario_ids"])
    keys=("pack_id","version","pack_sha256","bindings_sha256","recipe_id","model_id","scenario_id")
    result={}
    for item in p["rehearsals"]:
        r=item["request"]; pin=r["selection"]; k=tuple(pin[name] for name in keys)
        need((r["scope"],r["subject"])==(c["scope"],c["subject"]) and k in identities,
             "rehearsal-scope-or-source-mismatch")
        need(k not in result,"duplicate-rehearsal","rejected")
        data=dep(ports,"P019",r,rid)
        plan=data["plan"]
        need((plan["scope"],plan["subject"])==(r["scope"],r["subject"]) and plan["selection"]==pin
             and plan["workflow"]==r["workflow"] and plan["abi"]==r["abi"]
             and sorted((d["id"],d["local_step_id"]) for d in plan["decisions"])==
                 sorted((m["decision_id"],m["step_id"]) for m in r["mapping"])
             and data["plan_sha256"]==item["expected_plan_sha256"]
             and digest(plan)==data["plan_sha256"],"rehearsal-pin-mismatch")
        # Actual rehearsal is not a native scenario schema, seed payload or authority receipt.
        result[k]=data["plan_sha256"]
    return result

def execute(q,ports):
    p=q["payload"]
    need(p["target"]==CONTRACT["target_pin"],"owner-format-version-unresolved")
    a=p["composition"]["assembly"]
    need(len(a["contexts"])==1,"single-scope-required","rejected")
    ctx=a["contexts"][0]
    policy(q,ctx,ports)
    frozen()
    c,selections=composition(ctx,p,ports,q["request_id"])
    refs=references(ctx,ports,q["request_id"])
    rehearsals=rehearsal_index(p,c,selections,ports,q["request_id"])
    mp=c["model_preview"]
    worlds=[]; unconverted=False
    for w in sorted(mp["worlds"],key=lambda x:x["candidate_world_key"]):
        key=w["candidate_world_key"]; pin=selections[w["selection"]]["pin"]
        scenarios=[]
        for sid in sorted(w["scenario_ids"]):
            k=tuple(pin[x] for x in ("pack_id","version","pack_sha256","bindings_sha256","recipe_id"))+(w["model"],sid)
            proof=rehearsals.get(k); unconverted|=proof is None
            scenarios.append({"scenario_id":sid,"status":"fixture_reference_only" if proof else "unconverted",
                              "rehearsal_sha256":proof})
        worlds.append({"world_key":key,"world_fields":{"world_contract":"kx-world-pack/v1","world_key":key,"title":w["title"]},
             "source":{**pin,"model_id":w["model"]},"scenario_references":scenarios,
             "native_seed_version":None,"native_scenario_schema":None})
    need(mp["default_world"] in {w["world_key"] for w in worlds},"default-world-unresolved")
    candidate={"format":"orkestra.native-candidate/0.2","classification":"fictional","scope":ctx["scope"],
       "source_plan_sha256":p["expected_plan_sha256"],"target":deepcopy(p["target"]),
       "universe_fields":{"universe_contract":"kx-universe-pack/v1","universe_key":ctx["scope"],
          "title":ctx["scope"],"visibility":"private","default_world":mp["default_world"]},
       "worlds":worlds,"source_references":refs,"native_importable":False,"owner_review_required":True,"import_performed":False}
    # Closed offline projection schemas intentionally omit required native seed/scenario versions.
    need(shape(CONTRACT["operations"]["compile_candidate"]["result"]["properties"]["candidate"],candidate),
         "unsupported-manifest-field","rejected")
    codes={"owner-native-contract-unresolved","native-seed-version-unassigned","native-scenario-schema-unqualified",
           "native-scenario-conversion-unimplemented"}
    if mp["relations"] or c["edges"]: codes.add("native-topology-not-converted")
    if c["handoff_state"]=="blocked": codes.add("required-binding-unresolved")
    if unconverted: codes.add("unconverted-scenario-reference")
    h=digest(candidate)
    report={"format":"orkestra.native-preflight/0.1","classification":"fictional","candidate_sha256":h,
       "manifest_subset_validation":"passed-local-projection-only","native_schema_validation":"not-qualified",
       "native_handoff":"blocked","native_importable":False,"import_performed":False,
       "blockers":[{"code":code,"state":"blocked"} for code in sorted(codes)]}
    policy(q,ctx,ports) # No disclosure if fixture authorization changed during compilation.
    if q["operation"]=="native_preflight_report":
        return "blocked",{"preflight":report},[{"code":"owner-native-contract-unresolved","message":"Native handoff is not qualified."}]
    return "ok",{"candidate":candidate,"sha256":h,"preflight":report},[]

def run(request:dict, ports:Mapping[str,Callable[[dict],dict]])->dict:
    q=request if type(request) is dict else {}
    op=q.get("operation"); rid=q.get("request_id")
    r={"format":"orkestra.workstream-result/1.0","workstream":SLUG,
       "operation":op if type(op) is str and re.fullmatch("[a-z][a-z0-9_]{0,63}",op) else "invalid",
       "request_id":rid if type(rid) is str and 1<=len(rid)<=128 else "invalid",
       "simulation_only":True,"native_effect":False,"status":"ok","data":{},"issues":[]}
    try:
        encode(q);schema("workstream-request",q)
        need(q["workstream"]==SLUG and op in CONTRACT["operations"],"unknown-operation","rejected")
        need(shape(CONTRACT["operations"][op]["request"],q["payload"]),"invalid-payload","rejected")
        status,data,issues=execute(q,ports)
        need(shape(CONTRACT["operations"][op]["result"],data),"invalid-local-result","error")
        r.update(status=status,data=data,issues=issues)
    except Stop as e:
        r.update(status=e.status,data={},issues=[{"code":e.code,"message":"Local prerequisite or input check did not pass."}])
    except (ValidationError,ValueError,TypeError,RecursionError):
        r.update(status="rejected",data={},issues=[{"code":"invalid-input","message":"Local input check did not pass."}])
    except Exception:
        r.update(status="error",data={},issues=[{"code":"controlled-error","message":"Local operation did not complete."}])
    return r
