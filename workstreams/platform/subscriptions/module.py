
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
    policy=scoped(ports,"P009",p["scope"],p["subject"],"read-watch",topic=p["topic"])
    confirm(policy.get("topic")==p["topic"],"policy-unresolved")
    intent={k:p[k] for k in ("scope","subject","topic","seen_version","seen_digest")}
    if op=="follow_topic":
        s=port(ports,"P021",{"action":"save-intent","intent":intent})
        confirm(s.get("intent")==intent,"store-unresolved")
        return {"intent":intent,"suggestions":[],"delivered":False}
    refs=port(ports,"P010",{"scope":p["scope"],"topic":p["topic"]})
    confirm(refs.get("scope")==p["scope"] and refs.get("topic")==p["topic"],"source-unresolved")
    suggestions={}
    for row in refs.get("revisions",[]):
        if row.get("withdrawn") is not False or row.get("visible") is not True: continue
        if row.get("scope")!=p["scope"] or row.get("topic")!=p["topic"]: continue
        if row.get("version")==p["seen_version"] and row.get("digest")==p["seen_digest"]: continue
        key=(row["version"],row["digest"])
        suggestions[key]={"version":key[0],"digest":key[1],"topic":p["topic"],"scope":p["scope"]}
    return {"intent":intent,"suggestions":[suggestions[k] for k in sorted(suggestions)],"delivered":False}
