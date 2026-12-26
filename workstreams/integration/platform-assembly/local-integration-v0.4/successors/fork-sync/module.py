"""Isolated fictional review candidate: no runtime owner connection or effect."""
from pathlib import Path
from typing import Mapping, Callable
import hashlib, json, re
from copy import deepcopy
from datetime import date
from jsonschema import Draft202012Validator

HERE=Path(__file__).resolve().parent
ROOT = HERE.parents[5]
C=json.loads((HERE/"contract.json").read_text(encoding="utf-8"))
SLUG=C["slug"]
class Stop(Exception):
    def __init__(self,status,code):self.status,self.code=status,code
def need(test,code="invalid-payload"):
    if not test:raise Stop("rejected",code)
def check(test,code="unresolved-prerequisite"):
    if not test:raise Stop("blocked",code)
def encode(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"),allow_nan=False).encode()
def digest(x):return hashlib.sha256(encode(x)).hexdigest()
def bounded(x):
    count=0
    def visit(v,depth):
        nonlocal count
        count+=1;need(count<=18000 and depth<=32)
        if type(v) is dict:
            need(len(v)<=256 and all(type(k)is str and len(k)<=200 for k in v))
            for k in v.values():visit(k,depth+1)
        elif type(v)is list:
            need(len(v)<=256)
            for k in v:visit(k,depth+1)
        elif type(v)is str:need(len(v)<=2048)
        elif type(v)is int:need(abs(v)<=10**12)
        else:need(v is None or type(v) in (bool,float))
    visit(x,0);need(len(encode(x))<=1000000)
def valid(s,v):return Draft202012Validator(s).is_valid(v)
def pins():
    for p,h in {**C["pins"], **C["lineage_pins"]}.items():
        f=ROOT/p
        check(f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest()==h,"source-or-predecessor-drift")
class Context:
    def __init__(self,q,ports):
        self.q=q;self.p=q["payload"];self.ports=ports
        self.binding={"classification":"fictional","operation":q["operation"],"request_id":q["request_id"],
                      "subject":self.p["subject"],"scope":self.p["scope"],"payload_sha256":digest(self.p),"source_version":self.p["source_version"]}
    def fetch(self,name,lookup):
        fn=self.ports.get(name)
        check(callable(fn),"port-unavailable")
        spec=C["ports"][name]
        need(valid(spec["lookup_schema"],lookup),"invalid-local-query")
        request={"binding":deepcopy(self.binding),"lookup":deepcopy(lookup),"fixture_only":True,
                 "contract_sha256":spec["predecessor_contract_sha256"]}
        try:r=fn(deepcopy(request));bounded(r)
        except Exception:raise Stop("blocked","fixture-response-invalid") from None
        check(type(r)is dict and set(r)=={"request","fixture_only","data"} and r["fixture_only"] is True and r["request"]==request
              and valid(spec["data_schema"],r["data"]),"fixture-response-invalid")
        return deepcopy(r["data"])
    def authorized(self,ref,phase="before"):
        name="P009" if "P009" in C["ports"] else "fixture-policy"
        r=self.fetch(name,{"ref":ref,"phase":phase})
        check(r=={"allowed":True,"revoked":False,"native_authority":False},"scope-policy-unresolved")
    def evidence(self,name,ref):
        r=self.fetch(name,{"ref":ref})
        check(r["ref"]==ref and r["available"] is True and r["revoked"] is False and r["native_verified"] is False,"reference-unavailable")
        return r
def run(request:dict,ports:Mapping[str,Callable[[dict],dict]])->dict:
    q=request if type(request)is dict else {}
    op,rid=q.get("operation"),q.get("request_id")
    out={"format":"orkestra.workstream-result/1.0","workstream":SLUG,
         "operation":op if type(op)is str and re.fullmatch("[a-z][a-z0-9_]{0,63}",op) else "invalid",
         "request_id":rid if type(rid)is str and 0<len(rid)<=128 else "invalid",
         "simulation_only":True,"native_effect":False,"status":"ok","data":{},"issues":[]}
    try:
        bounded(q);need(valid(json.loads((ROOT/"schemas/workstream-request.schema.json").read_text(encoding="utf-8")),q))
        need(q["workstream"]==SLUG and op in C["operations"],"unknown-operation")
        spec=C["operations"][op];need(valid(spec["request"],q["payload"]))
        pins();d=execute(op,Context(q,ports))
        need(valid(spec["result"],d),"invalid-local-result");out["data"]=d
    except Stop as e:out.update(status=e.status,issues=[{"code":e.code,"message":"Local candidate prerequisite or input validation did not pass."}])
    except (ValueError,TypeError,RecursionError,KeyError,OverflowError):out.update(status="rejected",issues=[{"code":"invalid-input","message":"Invalid bounded fixture input."}])
    except Exception:out.update(status="error",issues=[{"code":"local-error","message":"Local operation did not complete."}])
    return out
def same_scope(p,*refs):
    check(all(r["scope"]==p["scope"] for r in refs),"scope-mismatch")
def revision(v):return tuple(map(int,v.split(".")))
def safe_day(s):
    try:return date.fromisoformat(s)
    except ValueError:raise Stop("rejected","invalid-date") from None

def recipe(c,r):
    same_scope(c.p,r);c.authorized(r);c.evidence("P015",r)
    rec=c.fetch("P001",{"ref":r})
    check(rec["ref"]==r and rec["candidate_only"] is True and digest(rec["design"])==r["digest"],"recipe-pin-mismatch")
    for dep in rec["design"]["dependencies"]:
        same_scope(c.p,dep);c.authorized(dep);c.evidence("P015",dep)
    for dep in rec["design"]["dependencies"]:c.authorized(dep,"after")
    c.authorized(r,"after")
    return rec["design"]
def merge(base,local,upstream):
    missing=object();chosen={};conflicts=[]
    # Top-level model/parameter/label design fields; maps within parameters merged by exact key.
    def walk(a,b,c,path):
        if b==c:return b
        if b==a:return c
        if c==a:return b
        if all(type(x)is dict for x in (a,b,c)):
            out={}
            for k in sorted(a.keys()|b.keys()|c.keys()):
                value=walk(a.get(k,missing),b.get(k,missing),c.get(k,missing),path+"/"+k)
                if value is not missing:out[k]=value
            return out
        def describe(x):return {"present":x is not missing,"value":None if x is missing else x}
        conflicts.append({"path":path,"base":describe(a),"local":describe(b),"upstream":describe(c)})
        return b
    return walk(base,local,upstream,""),conflicts
def execute(op,c):
    p=c.p;ref=p["base"]
    base=recipe(c,ref)
    need(p["base_digest"]==ref["digest"],"base-pin-mismatch")
    overlay=p["overlay"];local=deepcopy(base);local.update(overlay)
    if op=="create_fork_plan":
        return {"base":ref,"fork_design":local,"fork_digest":digest(local),"opt_in_required":True,"applied":False,"native_effect":False}
    upstream=p["upstream"]
    need(all(ref[k]==upstream[k] for k in ("owner","namespace","id","scope")) and revision(upstream["version"])>revision(ref["version"]),"invalid-upstream-revision")
    incoming=recipe(c,upstream)
    candidate,conflicts=merge(base,local,incoming)
    lookup={"base":ref,"upstream":upstream,"scope":p["scope"],"subject":p["subject"],
            "local_digest":digest(local),"candidate_digest":digest(candidate),"conflicts_digest":digest(conflicts)}
    review=c.fetch("design-review-fixture",lookup)
    check(all(review[k]==v for k,v in lookup.items()) and review["native_confirmed"] is False
          and review["revoked"] is False,"review-unavailable")
    for rr in (ref,upstream):c.authorized(rr,"after")
    check(c.fetch("design-review-fixture",lookup)==review,"review-drift")
    for rr in (ref,upstream):c.authorized(rr,"after")
    return {"base":ref,"upstream":upstream,"local_design":local,"incoming_design":incoming,"candidate_design":candidate,
            "conflicts":conflicts,"review_state":"conflict-review-required" if conflicts or review["state"]!="fixture-compatible" else "candidate-review-only",
            "opt_in_required":True,"applied":False,"native_effect":False}
