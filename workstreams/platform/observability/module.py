"""P022 private fictional observability. No live health, permission or native effect."""
from pathlib import Path
from typing import Mapping, Callable
from hashlib import sha256
from copy import deepcopy
from threading import RLock
import json
import re
from jsonschema import Draft202012Validator

DIR=Path(__file__).resolve().parent
ROOT=DIR.parents[2]
C=json.loads((DIR/"contract.json").read_text(encoding="utf-8"))
VERSION="0.1.0"
UP="b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f"
ECO="e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783"
DATE="2026-12-23"
AUDIT="koa-audit.private-audit"
ZERO="0"*64
REQUEST=json.loads((ROOT/"schemas/workstream-request.schema.json").read_text(encoding="utf-8"))
RESULT=json.loads((ROOT/"schemas/workstream-result.schema.json").read_text(encoding="utf-8"))
DIAGNOSTICS={"konnaxiondiag.capsule-qualification","levelupdiag-orgo.orgo-qualification","kordiag.kor-qualification"}

class Stop(Exception):
    def __init__(self,code,status="blocked"):
        self.code,self.status=code,status

def need(ok,code="prerequisite-unresolved",status="blocked"):
    if not ok:raise Stop(code,status)

def valid(shape,value):
    return Draft202012Validator(shape).is_valid(value)

def encode(value,limit=262144):
    stack=[(value,0)];count=0
    while stack:
        v,d=stack.pop();count+=1
        if count>20000 or d>24:raise ValueError("JSON bounds")
        if type(v) is dict:
            if any(type(k) is not str or len(k)>512 for k in v):raise ValueError("JSON key")
            stack.extend((x,d+1) for x in v.values())
        elif type(v) is list:stack.extend((x,d+1) for x in v)
        elif type(v) is str:
            if len(v)>65536:raise ValueError("JSON string")
        elif v is not None and type(v) not in (int,bool):raise ValueError("plain JSON only")
        elif type(v) is int and abs(v)>10**15:raise ValueError("JSON integer")
    raw=json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(",",":"),allow_nan=False).encode("utf-8")
    if len(raw)>limit:raise ValueError("JSON bytes")
    return raw

def fp(value):return sha256(encode(value)).hexdigest()

def same(a,b):return encode(a)==encode(b)

def raw(path,pin):
    try:
        p=ROOT
        for name in path.relative_to(ROOT).parts:
            p/=name
            need(not p.is_symlink(),"source-unavailable")
        need(path.is_file() and path.stat().st_size<=4_000_000,"source-unavailable")
        data=path.read_bytes()
        need(sha256(data).hexdigest()==pin,"source-pin-mismatch")
        return data
    except OSError:raise Stop("source-unavailable") from None

def pins():
    raw(ROOT/"library/upstream/index.json",UP)
    catalogue=json.loads(raw(ROOT/"library/ecosystem/catalog.json",ECO))
    for v in C["predecessor_pins"].values():
        path=ROOT/v["path"]
        raw(path/"module.py",v["module_sha256"])
        raw(path/"contract.json",v["contract_sha256"])
    return {o["capability_id"]:o for o in catalogue["components"]}

def call(ports,name,q):
    try:
        fn=ports.get(name)
        need(callable(fn),"port-unavailable")
        r=fn(deepcopy(q))
        encode(r)
        return deepcopy(r)
    except Stop:raise
    except Exception:raise Stop("port-unavailable") from None

def local(ports,name,q):
    spec=C["ports"][name]
    need(valid(spec["request"],q),"invalid-local-port","error")
    r=call(ports,name,q)
    need(valid(spec["response"],r) and same(r["echo"],q) and r["fixture_only"] is True,"fixture-response-invalid")
    return r

def dep(ports,name,op,outer,payload,phase):
    spec=C["ports"][name]["operations"][op]
    need(valid(spec["request"],payload),"dependency-payload-incompatible","error")
    q={"format":"orkestra.workstream-request/1.0","workstream":C["ports"][name]["workstream"],
       "operation":op,"request_id":"p022-"+fp([outer["request_id"],name,op,phase,payload]),
       "simulation_only":True,"payload":payload}
    r=call(ports,name,q)
    need(valid(RESULT,r) and all(r[k]==q[k] for k in ("workstream","operation","request_id"))
         and r["simulation_only"] is True and r["native_effect"] is False and r["status"]=="ok"
         and r["issues"]==[] and valid(spec["result"],r["data"]),"dependency-unresolved")
    return r["data"]

def key(p):return {k:p[k] for k in ("scope","subject","plan")}

def authority(q,ports,phase):
    req={**key(q["payload"]),"operation":q["operation"],"request_id":q["request_id"],
         "phase":phase,"payload_sha256":fp(q["payload"]),"version":VERSION,"simulation_only":True}
    r=local(ports,"fixture-authority",req)
    need(r["allowed"] is True and r["revoked"] is False and type(r["now"]) is int
         and type(r["epoch"]) is int,"policy-unresolved")
    return r

def policy(q,ports,auth,phase):
    p=q["payload"];mapping=auth["policy_context"]
    # P009 covers the scoped plan host, never the diagnostic owner's resource.
    v={"scope":p["scope"],"subject":p["subject"],"owner":mapping["owner"],"role":mapping["role"],
       "identity_version":mapping["identity_version"],"resource":p["plan"]["id"],"version":p["plan"]["version"],
       "resource_digest":p["plan"]["sha256"],"source_version":DATE,"projection":{}}
    if q["operation"]=="append_audit":
        v["intent"]="append-fictional-audit";op="authorize_action_intent";view={}
    else:
        v["projection"]={"state":"reference-only"};op="authorize_read";view={"state":"reference-only"}
    r=dep(ports,"P009",op,q,v,phase)
    need(same(r,{"view":view,"fixture_allow":True,"native_action_approved":False,
                 "native_handoff_state":"blocked","native_qualification":"unresolved"}),"policy-unresolved")

def end_policy(q,ports,first):
    last=authority(q,ports,"after")
    need(last["now"]>=first["now"] and all(same(first[k],last[k]) for k in ("epoch","policy_digest","policy_context")),"policy-changed")
    policy(q,ports,last,"after")
    return last

def owner_reference(q,ports,caps,owner):
    # All evidence locators for the selected owner; frozen file pointers, not access rights.
    for ev in caps[owner]["evidence"]:
        ref={"owner":owner,"id":ev["locator"],"version":DATE,"digest":ev["sha256"],"scope":q["payload"]["scope"]}
        r=dep(ports,"P015","resolve_ref",q,{"scope":ref["scope"],"reference":ref,"expected_digest":ref["digest"],"verification":"catalogue_reference"},"source")
        need(same(r,{"reference":ref,"evidence_level":"pinned-catalogue-member-reference-only"}),"source-unresolved")

def integrity(q,ports,body,digest,phase):
    text=encode(body).decode("utf-8")
    need(sha256(text.encode("utf-8")).hexdigest()==digest,"evidence-pin-mismatch")
    r=dep(ports,"P015","verify_digest",q,{"content":text,"encoding":"utf-8","expected_digest":digest,"scope":q["payload"]["scope"]},phase)
    need(same(r,{"digest":digest,"integrity_only":True}),"evidence-unresolved")

def entry_hash(k,e):
    return fp({"classification":"fictional",**k,**{n:e[n] for n in ("sequence","previous_sha256","event")}})

def snapshot_check(k,s):
    need(valid(C["schemas"]["snapshot"],s) and type(s["revision"]) is int and s["revision"]==len(s["entries"]),"store-unresolved")
    seen=set();previous=ZERO
    for i,e in enumerate(s["entries"],1):
        need(type(e["sequence"]) is int and e["sequence"]==i and e["previous_sha256"]==previous
             and e["event"]["id"] not in seen and e["sha256"]==entry_hash(k,e),"store-integrity-mismatch")
        seen.add(e["event"]["id"]);previous=e["sha256"]
    return s

def store_query(q,ports,cmd,**extra):
    p=q["payload"]
    req={**key(p),"operation":cmd,"request_id":q["request_id"],"payload_sha256":fp(p),
         "simulation_only":True,"version":VERSION,**extra}
    r=local(ports,"fixture-store",req)
    need(r["status"]=="ok","store-conflict")
    return snapshot_check(key(p),r["snapshot"])

class FixtureAuditStore:
    """Dedicated test-local scoped state. No ambient authority, files or native storage."""
    def __init__(self):
        self._rows={}
        self._lock=RLock()
    def __call__(self,q):
        k=key(q);identity=encode(k)
        with self._lock:
            s=self._rows.get(identity,{"revision":0,"entries":[]})
            if q["operation"]=="read":
                return {"echo":deepcopy(q),"fixture_only":True,"status":"ok","snapshot":deepcopy(s)}
            if q["operation"]!="compare_append":return {"echo":deepcopy(q),"fixture_only":True,"status":"conflict"}
            last=s["entries"][-1]["sha256"] if s["entries"] else ZERO
            e=q["entry"]
            if (q["expected_revision"]!=s["revision"] or q["expected_head"]!=last or s["revision"]>=128
                    or e["sequence"]!=s["revision"]+1 or e["previous_sha256"]!=last
                    or e["sha256"]!=entry_hash(k,e) or any(row["event"]["id"]==e["event"]["id"] for row in s["entries"])):
                return {"echo":deepcopy(q),"fixture_only":True,"status":"conflict"}
            new={"revision":s["revision"]+1,"entries":deepcopy(s["entries"]+[e])}
            self._rows[identity]=new
            return {"echo":deepcopy(q),"fixture_only":True,"status":"ok","snapshot":deepcopy(new)}

def append(q,ports,caps,first):
    p=q["payload"];k=key(p)
    owner_reference(q,ports,caps,AUDIT)
    s=store_query(q,ports,"read")
    existing=next((e for e in s["entries"] if e["event"]["id"]==p["event"]["id"]),None)
    if existing:
        need(same(existing["event"],p["event"]),"event-id-conflict","rejected")
        end_policy(q,ports,first)
        return {"entry":existing,"revision":s["revision"],"idempotent":True,**boundary(p)}
    need(s["revision"]<128,"store-capacity")
    e={"sequence":s["revision"]+1,"previous_sha256":s["entries"][-1]["sha256"] if s["entries"] else ZERO,
       "event":p["event"]}
    e["sha256"]=entry_hash(k,e)
    body={"classification":"fictional",**k,**{n:e[n] for n in ("sequence","previous_sha256","event")}}
    integrity(q,ports,body,e["sha256"],"audit")
    end_policy(q,ports,first)
    new=store_query(q,ports,"compare_append",expected_revision=s["revision"],expected_head=e["previous_sha256"],entry=e)
    need(same(new,{"revision":s["revision"]+1,"entries":s["entries"]+[e]}),"store-response-mismatch")
    return {"entry":e,"revision":new["revision"],"idempotent":False,**boundary(p)}

def diagnostic(q,ports,caps,first):
    p=q["payload"];result=[];receipts=[]
    seen=set()
    for target in sorted(p["targets"],key=lambda x:(x["owner"],x["target"]["id"])):
        item=(target["owner"],target["target"]["id"])
        need(item not in seen,"duplicate-diagnostic-target","rejected");seen.add(item)
        owner=target["owner"]
        need(owner in DIAGNOSTICS,"unsupported-diagnostic-owner")
        owner_reference(q,ports,caps,owner)
        req={**key(p),"operation":q["operation"],"request_id":q["request_id"],"payload_sha256":fp(p),
             "selection":target,"source_version":DATE,"simulation_only":True,"version":VERSION}
        r=local(ports,"diagnostic-fixture",req)
        need(r["allowed"] is True and r["revoked"] is False,"diagnostic-unresolved")
        pin=target["receipt"]
        if r["state"]=="not-tested":
            need(pin is None,"diagnostic-unresolved")
            result.append({"owner":owner,"target":target["target"],"receipt":None,"evidence_status":"not-tested"})
            continue
        need(pin is not None and r["state"]=="receipt","diagnostic-unresolved")
        receipt=r["receipt"]
        need(receipt["format"]=="p022.fictional-diagnostic/1" and receipt["classification"]=="fictional" and
             receipt["independent"] is True and all(same(receipt[n],p[n]) for n in ("scope","subject","plan")) and
             receipt["owner"]==owner and same(receipt["target"],target["target"]) and receipt["id"]==pin["id"]
             and receipt["source_version"]==DATE and receipt["policy_digest"]==first["policy_digest"]
             and type(receipt["epoch"]) is int and receipt["epoch"]==first["epoch"],"evidence-context-mismatch")
        need(type(receipt["issued_at"]) is int and type(receipt["expires_at"]) is int and
             receipt["issued_at"]<=first["now"]<receipt["expires_at"] and
             0<receipt["expires_at"]-receipt["issued_at"]<=86400,"evidence-expired-or-future")
        integrity(q,ports,receipt,pin["sha256"],"diagnostic")
        receipts.append(receipt)
        status={"qualified-fixture":"qualified-evidence","blocked":"blocked","failed":"failed"}[receipt["outcome"]]
        result.append({"owner":owner,"target":target["target"],"receipt":pin,"evidence_status":status})
    return result,receipts

def boundary(p):
    return {**key(p),"visibility":"private-fixture","live_health":None,"native_qualification":"unresolved",
            "authorization_granted":False,"publication_allowed":False}

def report(q,ports,caps,first):
    p=q["payload"]
    items,receipts=diagnostic(q,ports,caps,first)
    s=None
    if q["operation"]=="report_validation":
        owner_reference(q,ports,caps,AUDIT)
        s=store_query(q,ports,"read")
    last=end_policy(q,ports,first)
    need(all(r["issued_at"]<=last["now"]<r["expires_at"] for r in receipts),"evidence-expired-or-future")
    statuses={x["evidence_status"] for x in items}
    aggregate=next(x for x in ("failed","blocked","not-tested","qualified-evidence") if x in statuses)
    out={"evidence_status":aggregate,"diagnostics":items,**boundary(p)}
    if s is not None:out.update(events=s["entries"],revision=s["revision"],logs_are_qualification=False)
    return out

def run(request:dict,ports:Mapping[str,Callable[[dict],dict]])->dict:
    q=request if type(request) is dict else {}
    op,rid=q.get("operation"),q.get("request_id")
    out={"format":"orkestra.workstream-result/1.0","workstream":"observability",
         "operation":op if isinstance(op,str) and re.fullmatch("[a-z][a-z0-9_]{0,63}",op) else "invalid",
         "request_id":rid if isinstance(rid,str) and 1<=len(rid)<=128 else "invalid",
         "simulation_only":True,"native_effect":False,"status":"ok","data":{},"issues":[]}
    try:
        q=json.loads(encode(q,65536))
        need(valid(REQUEST,q) and q["workstream"]=="observability" and op in C["operations"],"invalid-envelope","rejected")
        need(valid(C["operations"][op]["request_schema"],q["payload"]),"invalid-payload","rejected")
        first=authority(q,ports,"before")
        caps=pins()
        policy(q,ports,first,"before")
        data=append(q,ports,caps,first) if op=="append_audit" else report(q,ports,caps,first)
        need(valid(C["operations"][op]["result_schema"],data),"invalid-local-result","error")
        out["data"]=data
    except Stop as e:
        out.update(status=e.status,data={},issues=[{"code":e.code,"message":"Local observability input or prerequisite did not pass."}])
    except (ValueError,TypeError,RecursionError,UnicodeError):
        out.update(status="rejected",data={},issues=[{"code":"invalid-input","message":"Bounded fictional JSON required."}])
    except Exception:
        out.update(status="error",data={},issues=[{"code":"controlled-error","message":"Local observability operation did not complete."}])
    return out
