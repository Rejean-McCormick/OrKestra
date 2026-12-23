
"""Independent local workstream implementation. No owner service or native effect."""
from pathlib import Path
from typing import Mapping, Callable
from hashlib import sha256
import json
from jsonschema import Draft202012Validator
from orkestra.core import schema, ValidationError, graph_check, read, digest
ROOT=Path(__file__).resolve().parents[3]
CONTRACT=json.loads(Path(__file__).with_name("contract.json").read_text())
SLUG=CONTRACT["slug"]

class Stop(Exception):
    def __init__(self,status,code):
        self.status=status
        self.code=code

def reject(code="invalid-payload"): raise Stop("rejected",code)
def block(code="dependency-unavailable"): raise Stop("blocked",code)
def require(test,code="invalid-payload"):
    if not test: reject(code)
def confirm(test,code="dependency-unavailable"):
    if not test: block(code)
def encode(value): return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",",":"), allow_nan=False).encode()
def fingerprint(value): return sha256(encode(value)).hexdigest()
def port(ports,name,request):
    fn=ports.get(name)
    confirm(callable(fn))
    res=fn(request)
    confirm(isinstance(res,dict) and res.get("fixture_only") is True,"invalid-fixture-port")
    return res

def scoped(ports,name,scope,subject,operation,**extra):
    res=port(ports,name,dict(scope=scope,subject=subject,operation=operation,**extra))
    confirm(res.get("scope")==scope and res.get("subject")==subject and res.get("operation")==operation and res.get("allowed") is True and res.get("revoked") is False,"policy-unresolved")
    return res

def run(request: dict, ports: Mapping[str, Callable[[dict],dict]]) -> dict:
    q=request if isinstance(request,dict) else {}
    operation=q.get("operation")
    rid=q.get("request_id")
    response={"format":"orkestra.workstream-result/1.0","workstream":SLUG,
        "operation":operation if isinstance(operation,str) and __import__("re").fullmatch("[a-z][a-z0-9_]{0,63}",operation) else "invalid",
        "request_id":rid if isinstance(rid,str) and 1<=len(rid)<=128 else "invalid",
        "simulation_only":True,"native_effect":False,"status":"ok","data":{},"issues":[]}
    try:
        require(len(encode(q))<=1_000_000,"request-too-large")
        schema("workstream-request",q)
        require(q["workstream"]==SLUG and operation in CONTRACT["operations"],"unknown-operation")
        p=q["payload"]
        require(Draft202012Validator(CONTRACT["operations"][operation]["request"]).is_valid(p),"invalid-payload")
        data=execute(operation,p,ports)
        require(Draft202012Validator(CONTRACT["operations"][operation]["result"]).is_valid(data),"invalid-local-result")
        response["data"]=data
    except Stop as e:
        response.update(status=e.status,issues=[{"code":e.code,"message":"Local prerequisite or input validation did not pass."}])
    except (ValidationError,ValueError,TypeError,RecursionError):
        response.update(status="rejected",issues=[{"code":"invalid-input","message":"Validation failed."}])
    except Exception:
        response.update(status="error",issues=[{"code":"local-error","message":"Local operation did not complete."}])
    return response

from orkestra.core import check_pack, no_duplicates, reject_constant
from orkestra.ecosystem import check_bindings, load_ecosystem

def execute(op,p,ports):
    # Store is a trusted fixture port; it returns atomically inserted or previous records.
    def store(action,record):
        return port(ports,"P015",{"action":action,"record":record})
    if op=="admit_candidate":
        pack_bytes=p["pack_json"].encode()
        binding_bytes=p["bindings_json"].encode()
        confirm(binding_bytes,"missing-sidecar")
        pack=json.loads(pack_bytes,object_pairs_hook=no_duplicates,parse_constant=reject_constant)
        binding=json.loads(binding_bytes,object_pairs_hook=no_duplicates,parse_constant=reject_constant)
        require(pack.get("pack_id")==p["namespace"],"namespace-mismatch")
        upstream=ROOT/"library/upstream/index.json"
        check_pack(pack,read(upstream)["entries"],digest(upstream))
        _,caps,csha=load_ecosystem(ROOT)
        if any(b.get("capability_id") not in caps for b in binding.get("bindings",[])):
            block("owner-reference-unresolved")
        ps=sha256(pack_bytes).hexdigest()
        check_bindings(binding,{"pack":pack,"sha256":ps},caps,csha)
        row={"pack_id":pack["pack_id"],"version":pack["version"],"pack_sha256":ps,"bindings_sha256":sha256(binding_bytes).hexdigest()}
        r=store("atomic-admit",row)
        require(r.get("record")==row,"revision-conflict")
        confirm(r.get("state") in ("inserted","existing"),"store-unresolved")
        return dict(row,idempotent=r["state"]=="existing")
    r=store(op,p)
    if op=="resolve_revision":
        confirm(isinstance(r.get("record"),dict),"revision-unavailable")
        row=r["record"]
        require(all(row.get(k)==v for k,v in p.items()),"revision-conflict")
        return row
    rows=r.get("records")
    confirm(isinstance(rows,list),"store-unresolved")
    return {"revisions":sorted((r for r in rows if r.get("pack_id")==p["pack_id"]),key=lambda r:r["version"])}
