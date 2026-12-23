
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

def execute(op,p,ports):
    f=port(ports,"P001",{"version":p["version"],"digest":p["schema_digest"]})
    confirm(f.get("version")==p["version"] and f.get("digest")==p["schema_digest"],"field-pin-mismatch")
    fields=f.get("fields")
    confirm(isinstance(fields,list) and len(fields)<=200,"fields-unresolved")
    by={x["id"]:x for x in fields}
    require(len(by)==len(fields) and not(p["values"].keys()-by.keys()),"unknown-field")
    values={}; missing=[]; sensitive=[]
    types={"text":str,"integer":int,"boolean":bool}
    for ident,s in sorted(by.items()):
        if s["sensitive"]:
            require(ident not in p["values"],"sensitive-field")
            if s["required"]: sensitive.append(ident)
            continue
        v=p["values"].get(ident,s.get("default"))
        if v is None:
            if s["required"]: missing.append(ident)
            continue
        require(type(v) is types[s["kind"]],"wrong-field-type")
        values[ident]=v
    complete=not(missing or sensitive)
    if op=="validate_overlay": confirm(complete,"required-field-unresolved")
    return {"values":values,"missing":missing,"sensitive_unresolved":sensitive,"complete":complete}
