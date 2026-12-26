"""Isolated fictional review candidate: no runtime owner connection or effect."""
from pathlib import Path
from typing import Mapping, Callable
import hashlib, json, re
from copy import deepcopy
from datetime import date
from jsonschema import Draft202012Validator

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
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
    for p,h in C["pins"].items():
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

def no_assessment():
    return {"relation":"NOT_ASSESSED","claims":[],"reason":"scope-or-coverage-unresolved","review_requested":False,"truth_asserted":False,"canonical_mutation":False}
def execute(op,c):
    p=c.p;a,b=p["left"],p["right"]
    try:
        same_scope(p,a,b)
        for r in (a,b):c.authorized(r);c.evidence("P015",r)
        x=c.fetch("fixture-claim",{"ref":a});y=c.fetch("fixture-claim",{"ref":b})
        check(x["ref"]==a and y["ref"]==b and x["subject_ref"]["scope"]==p["scope"] and y["subject_ref"]["scope"]==p["scope"],"claim-binding-mismatch")
        for claim in (x,y):
            c.authorized(claim["subject_ref"]);c.evidence("P015",claim["subject_ref"])
        align=c.fetch("P016",{"left":x["subject_ref"],"right":y["subject_ref"]})
        check(align["left"]==x["subject_ref"] and align["right"]==y["subject_ref"] and align["native_confirmed"] is False and align["relation"] in ("same-exact-reference","fixture-confirmed-reference"),"identity-unresolved")
        if align["relation"]=="same-exact-reference":check(x["subject_ref"]==y["subject_ref"],"identity-mismatch")
        check(x["kind"] in ("observation","normative") and x["kind"]==y["kind"],"unsupported-claim")
        safe_day(x["as_of"]);safe_day(y["as_of"])
        check(all(x[k]==y[k] for k in ("context","population","as_of")),"noncomparable-context")
        if x["measure"]!=y["measure"]:rel="complementary"
        else:
            check(x["unit"]==y["unit"],"unsupported-unit")
            if (a["namespace"],a["id"],a["owner"])==(b["namespace"],b["id"],b["owner"]) and revision(b["version"])>revision(a["version"]) and y["supersedes"]==a:rel="revision"
            elif x["value"]==y["value"]:rel="consistent"
            elif x["kind"]=="normative":rel="normative-disagreement"
            else:rel="direct-conflict"
        for r in (a,b,x["subject_ref"],y["subject_ref"]):c.authorized(r,"after")
        return {"relation":rel,"claims":[x,y],"reason":"scoped-fixture-comparison-only","review_requested":op=="prepare_review","truth_asserted":False,"canonical_mutation":False}
    except Stop as e:
        if e.status=="blocked":return no_assessment()
        raise
