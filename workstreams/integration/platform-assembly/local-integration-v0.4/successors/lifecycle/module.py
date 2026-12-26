"""P007 local fictional lifecycle review. No native commands, effects or authority."""
from pathlib import Path
from typing import Mapping, Callable
from hashlib import sha256
import json
import re
from copy import deepcopy
from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
CONTRACT = json.loads((HERE / "contract.json").read_text(encoding="utf-8"))
SLUG = "lifecycle"
PINS = CONTRACT["frozen_source_pins"]
DEPS = CONTRACT["dependencies"]
REQUIRED = CONTRACT["required_review_parties"]

class Stop(Exception):
    def __init__(self, status, code):
        self.status, self.code = status, code

def require(condition, code="invalid-payload", status="rejected"):
    if not condition:
        raise Stop(status, code)

def block(condition, code):
    require(condition, code, "blocked")

def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")

def fingerprint(value):
    return sha256(encode(value)).hexdigest()

def bounded(value, limit=1_000_000):
    """Reject non-JSON values, cycles, deep or excessively wide data before hashing."""
    count = 0
    def visit(v, depth):
        nonlocal count
        count += 1
        require(depth <= 32 and count <= 25000)
        if type(v) is dict:
            require(len(v) <= 256 and all(type(k) is str and len(k) <= 512 for k in v))
            for item in v.values(): visit(item, depth + 1)
        elif type(v) is list:
            require(len(v) <= 512)
            for item in v: visit(item, depth + 1)
        elif type(v) is str:
            require(len(v) <= 10000)
        elif type(v) is int:
            require(abs(v) <= 10**12)
        else:
            require(v is None or type(v) is bool or type(v) is float)
    visit(value, 0)
    require(len(encode(value)) <= limit)

def valid(schema, data):
    return Draft202012Validator(schema).is_valid(data)

def check_pins():
    for path, expected in {**PINS, **CONTRACT["lineage_pins"]}.items():
        block((ROOT / path).is_file() and sha256((ROOT / path).read_bytes()).hexdigest() == expected, "frozen-source-drift")
    for dep in DEPS.values():
        for path, expected in dep["pins"].items():
            block((ROOT / path).is_file() and sha256((ROOT / path).read_bytes()).hexdigest() == expected, "predecessor-drift")

def query(ports, name, binding, context):
    """A local proposed facade; exact correlation and fixture provenance on every reply."""
    fn = ports.get(name)
    block(callable(fn), "port-unavailable")
    req = {"classification":"fictional", "binding":deepcopy(binding), "context":deepcopy(context)}
    try:
        response = fn(deepcopy(req))
        bounded(response)
    except Exception:
        raise Stop("blocked", "fixture-response-invalid") from None
    block(type(response) is dict and set(response) == {"classification","fixture_only","binding","context","data"}
          and response["classification"] == "fictional" and response["fixture_only"] is True
          and response["binding"] == req["binding"] and response["context"] == req["context"]
          and type(response["data"]) is dict, "fixture-response-invalid")
    return deepcopy(response["data"])

def policy(ports, binding, context):
    identity = query(ports, "P008", binding, context)
    block(identity == {"resolved":True,"revoked":False,"authority_granted":False}, "identity-unresolved")
    result = query(ports, "P009", binding, context)
    block(result == {"fixture_allow":True,"revoked":False,"native_action_approved":False}, "policy-unresolved")

def candidate(ports, binding, ref):
    data = query(ports, "P006", binding, {"candidate_ref":ref})
    block(valid(DEPS["P006"]["compile_result_schema"], data), "candidate-unresolved")
    c = data["candidate"]
    block(data["sha256"] == ref["digest"] and fingerprint(c) == ref["digest"]
          and c["scope"] == binding["scope"] and data["preflight"]["candidate_sha256"] == ref["digest"]
          and c["classification"] == "fictional" and c["native_importable"] is False
          and c["import_performed"] is False and data["preflight"]["native_handoff"] == "blocked",
          "candidate-pin-mismatch")
    block(len({w["world_key"] for w in c["worlds"]}) == len(c["worlds"]), "candidate-world-duplicate")
    return c

def version_key(v):
    return tuple(int(i) for i in v.split("."))

def make_intent(p):
    return {"classification":"fictional","scope":p["scope"],"subject":p["subject"],"role":p["role"],
            "recipe":p["recipe"],"effect":p["effect"],"target":p["target"],"prior":p["prior"],
            "source_version":p["source_version"],"intent_id":p["intent_id"]}

def check_intent(intent):
    effect, prior, target = intent["effect"], intent["prior"], intent["target"]
    if effect == "build":
        require(prior is None, "build-prior-forbidden")
    elif effect == "upgrade":
        require(prior is not None and version_key(target["version"]) > version_key(prior["version"])
                and target["digest"] != prior["digest"], "invalid-upgrade")
    elif effect == "rollback":
        require(prior is not None and version_key(target["version"]) < version_key(prior["version"])
                and target["digest"] != prior["digest"], "invalid-rollback")
    elif effect == "activate":
        require(prior is None, "activation-prior-forbidden")

def projection(c):
    # Compare versioned design fields only, not owner data, commands or World runtime state.
    return {"target":c["target"],"source_plan_sha256":c["source_plan_sha256"],
            "source_references":sorted(c["source_references"], key=encode),
            "universe_fields":c["universe_fields"],
            "worlds":{w["world_key"]:w for w in c["worlds"]}}

def diff_paths(base, local, proposed, prefix=""):
    """Three-way diff; arrays compared atomically, maps recursively with missing sentinel."""
    missing = object()
    changes = []
    def walk(a,b,c,path):
        if a == b == c:
            return
        if all(type(v) is dict for v in (a,b,c)):
            for key in sorted(a.keys() | b.keys() | c.keys()):
                walk(a.get(key,missing),b.get(key,missing),c.get(key,missing),path+"/"+key.replace("~","~0").replace("/","~1"))
            return
        if b == c:
            kind = "converged"
        elif a == b:
            kind = "incoming-change"
        elif a == c:
            kind = "local-change"
        else:
            kind = "conflict"
        changes.append({"path":path or "/", "kind":kind})
    walk(base,local,proposed,prefix)
    return changes

def review_result(intent, state, checked):
    return {"intent_sha256":fingerprint(intent), "intent_id":intent["intent_id"],
            "effect":intent["effect"], "review_state":state,
            "required_review_parties":REQUIRED[intent["effect"]],
            "checked_review_parties":sorted(checked), "native_acceptance":False,
            "native_qualification":"unresolved","native_handoff_state":"blocked",
            "activation_performed":False,"rollback_performed":False}

def check_receipts(ports, binding, intent, references):
    digest = fingerprint(intent)
    # Intent history is independently configured, not written by the request or inferred from prepare.
    stored = query(ports, "intent-fixture", binding, {"intent_id":intent["intent_id"],"intent_sha256":digest})
    block(stored == {"intent":intent,"intent_sha256":digest}, "intent-unresolved")
    # Time is resolved through an injected fixture clock, never caller-supplied timestamps.
    stamp = query(ports, "clock-fixture", binding, {})
    block(set(stamp)=={"now"} and type(stamp["now"]) is int and 0 <= stamp["now"] <= 10**11, "clock-unresolved")
    now = stamp["now"]
    owners = REQUIRED[intent["effect"]]
    block(len(references)==len(owners) and len({r["id"] for r in references})==len(owners)
          and sorted(r["issuer"] for r in references)==sorted(owners), "review-parties-unresolved")
    checked = []
    for ref in sorted(references,key=lambda r:r["issuer"]):
        context = {"intent_sha256":digest,"receipt_ref":ref}
        observation = query(ports, "documentary-receipt-fixture", binding, context)
        record = observation.get("receipt")
        block(set(observation)=={"receipt","native_verified"} and observation["native_verified"] is False
              and valid(CONTRACT["receipt_schema"],record), "receipt-unresolved")
        # Independent issuer observation is separate from documentary fixture observation.
        issuer_observation = query(ports, "owner-fixture", binding, context)
        block(issuer_observation == {"receipt":record,"native_authenticated":False}, "receipt-issuer-unresolved")
        block(fingerprint(record)==ref["digest"] and record["id"]==ref["id"] and record["issuer"]==ref["issuer"]
              and record["intent_sha256"]==digest and record["intent"]==intent
              and record["decision"]=="candidate-review-accepted" and record["revoked"] is False
              and type(record["issued_at"]) is int and type(record["expires_at"]) is int
              and record["issued_at"] <= now < record["expires_at"], "receipt-invalid")
        if ref["issuer"] == "konnaxiondiag.capsule-qualification":
            # Historical source shows 900s Gate TTL. This conservative local test cap is not a native gate.
            block(record["expires_at"]-record["issued_at"] <= 900, "diagnostic-window-invalid")
        checked.append(ref["issuer"])
    return checked

def execute(op,p,ports,rid):
    refs = [p[k] for k in ("target","prior","base","adapted","proposed") if k in p and p[k] is not None]
    binding = {"scope":p["scope"],"subject":p["subject"],"role":p["role"],"recipe":p["recipe"],
               "source_version":p["source_version"],"operation":op,"request_id":rid,"payload_sha256":fingerprint(p)}
    policy(ports,binding,{"phase":"before"})
    if op == "explain_upgrade":
        require(version_key(p["proposed"]["version"]) > version_key(p["base"]["version"]), "invalid-upgrade")
        require(all(a["version"] != b["version"] or a["digest"] == b["digest"] for a in refs for b in refs), "version-drift")
        docs = [projection(candidate(ports,binding,p[k])) for k in ("base","adapted","proposed")]
        changes = diff_paths(*docs)
        block(len(changes)<=512,"diff-too-large")
        data = {"changes":changes,"conflict_count":sum(c["kind"]=="conflict" for c in changes),
                "approval_required":True,"native_acceptance":False,"native_handoff_state":"blocked",
                "rollback_performed":False,"activation_performed":False}
    else:
        intent = make_intent(p)
        check_intent(intent)
        if op == "prepare_build_intent":
            require(intent["effect"]=="build","separate-effect-required")
        for ref in refs:
            candidate(ports,binding,ref)
        if op == "prepare_build_intent":
            data = review_result(intent,"candidate-intent-prepared",[])
        else:
            block(p["intent_sha256"]==fingerprint(intent),"intent-pin-mismatch")
            checked = check_receipts(ports,binding,intent,p["receipt_refs"])
            data = review_result(intent,"fictional-review-receipts-checked",checked)
    policy(ports,binding,{"phase":"after"})
    return data

def run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict:
    q = request if type(request) is dict else {}
    op, rid = q.get("operation"), q.get("request_id")
    result = {"format":"orkestra.workstream-result/1.0","workstream":SLUG,
              "operation":op if type(op) is str and re.fullmatch(r"[a-z][a-z0-9_]{0,63}",op) else "invalid",
              "request_id":rid if type(rid) is str and 1<=len(rid)<=128 else "invalid",
              "simulation_only":True,"native_effect":False,"status":"ok","data":{},"issues":[]}
    try:
        bounded(q)
        require(valid(json.loads((ROOT/"schemas/workstream-request.schema.json").read_text(encoding="utf-8")),q))
        require(q["workstream"]==SLUG and op in CONTRACT["operations"],"unknown-operation")
        p=q["payload"]
        require(valid(CONTRACT["operations"][op]["request"],p))
        check_pins()
        data=execute(op,p,ports,rid)
        require(valid(CONTRACT["operations"][op]["result"],data),"invalid-local-result","error")
        result["data"]=data
    except Stop as e:
        result.update(status=e.status,issues=[{"code":e.code,"message":"Local review prerequisite or validation did not pass."}])
    except (ValueError,TypeError,RecursionError,UnicodeError):
        result.update(status="rejected",issues=[{"code":"invalid-input","message":"Input is not bounded plain JSON."}])
    except Exception:
        result.update(status="error",issues=[{"code":"local-error","message":"Local operation did not complete."}])
    return result
