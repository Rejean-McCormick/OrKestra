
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
    scopes=p["scopes"] if op=="build_view" else [p["target_scope"]]
    require(set(scopes)<=set(p["scopes"]) and len(set(p["scopes"]))==len(p["scopes"]),"invalid-scope")
    groups=[]
    for scope in sorted(scopes):
        try: r=scoped(ports,"P009",scope,p["subject"],"read-view")
        except Stop: continue
        allowed=set(r.get("visible_ids",[]))
        rows=[x for x in p["destinations"] if x["scope"]==scope and x["id"] in allowed]
        require(len({x["id"] for x in rows})==len(rows),"duplicate-destination")
        if rows:
            groups.append({"scope":scope,"destinations":[dict(x,reason="scoped fixture visibility; owner resolver must recheck") for x in sorted(rows,key=lambda x:x["id"])]})
    return {"groups":groups,"route_executed":False}
