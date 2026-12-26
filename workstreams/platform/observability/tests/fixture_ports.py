"""Explicit fictional peer double; no owner integration or native receipts."""
import json,hashlib
from pathlib import Path
from copy import deepcopy
import module as m

HERE=Path(__file__).resolve().parents[1]
DATA=json.loads((HERE/"fixtures/fictional-scenario.json").read_text(encoding="utf-8"))
CAT={o["capability_id"]:o for o in json.loads((m.ROOT/"library/ecosystem/catalog.json").read_text(encoding="utf-8"))["components"]}
def fp(x):return hashlib.sha256(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
def reply(q,data=None,status="ok"):
    return {"format":"orkestra.workstream-result/1.0","workstream":q["workstream"],"operation":q["operation"],
            "request_id":q["request_id"],"simulation_only":True,"native_effect":False,"status":status,
            "data":data if status=="ok" else {},
            "issues":[] if status=="ok" else [{"code":"fixture-denied","message":"Fictional dependency unavailable."}]}

class Fixture:
    def __init__(self):
        self.config=deepcopy(DATA)
        self.denied=set()
        self.revoked=set()
        self.calls=[]
        self.store=m.FixtureAuditStore()
        self.ports={"fixture-authority":self.authority,"P009":self.policy,"P015":self.provenance,
                    "fixture-store":self.store_call,"diagnostic-fixture":self.diagnostic}
    def _context(self,q):
        p=q["payload"] if "payload" in q else q
        c=self.config["scopes"].get(p["scope"])
        return c if c and p["scope"] not in self.denied and p["scope"] not in self.revoked else None
    def authority(self,q):
        self.calls.append(("fixture-authority",deepcopy(q)))
        c=self._context(q)
        fallback=self.config["scopes"]["fictional-alpha"]
        ok=bool(c and c["subject"]==q["subject"] and c["plan"]==q["plan"])
        d=c or fallback
        return {"echo":q,"fixture_only":True,"allowed":ok,"revoked":q["scope"] in self.revoked,
                **{k:d[k] for k in ("now","epoch","policy_digest","policy_context")}}
    def policy(self,q):
        self.calls.append(("P009",deepcopy(q)))
        p=q["payload"];c=self._context(q)
        if not c or p["subject"]!=c["subject"] or p["resource"]!=c["plan"]["id"] or p["resource_digest"]!=c["plan"]["sha256"] or p["version"]!=c["plan"]["version"]:
            return reply(q,status="blocked")
        if any(p[k]!=c["policy_context"][k] for k in ("owner","role","identity_version")):return reply(q,status="blocked")
        return reply(q,{"view":p["projection"],"fixture_allow":True,"native_action_approved":False,"native_handoff_state":"blocked","native_qualification":"unresolved"})
    def provenance(self,q):
        self.calls.append(("P015",deepcopy(q)))
        p=q["payload"]
        if not self._context(q):return reply(q,status="blocked")
        if q["operation"]=="resolve_ref":
            r=p["reference"]
            if r["scope"]!=p["scope"] or r["version"]!="2026-12-23" or r["owner"] not in CAT or not any(e["locator"]==r["id"] and e["sha256"]==r["digest"]==p["expected_digest"] for e in CAT[r["owner"]]["evidence"]):
                return reply(q,status="blocked")
            return reply(q,{"reference":r,"evidence_level":"pinned-catalogue-member-reference-only"})
        digest=hashlib.sha256(p["content"].encode("utf-8")).hexdigest()
        if digest!=p["expected_digest"]:return reply(q,status="blocked")
        return reply(q,{"digest":digest,"integrity_only":True})
    def store_call(self,q):
        self.calls.append(("fixture-store",deepcopy(q)))
        c=self._context(q)
        if not c or q["plan"]!=c["plan"] or q["subject"]!=c["subject"]:return {"echo":q,"fixture_only":True,"status":"conflict"}
        return self.store(q)
    def diagnostic(self,q):
        self.calls.append(("diagnostic-fixture",deepcopy(q)))
        c=self._context(q)
        row=next((r for r in c["diagnostics"] if r["owner"]==q["selection"]["owner"] and r["target"]==q["selection"]["target"]),None) if c else None
        common={"echo":q,"fixture_only":True,"allowed":bool(row and c["subject"]==q["subject"] and c["plan"]==q["plan"]),"revoked":False}
        if row is None:return {**common,"state":"unavailable"}
        if row["body"] is None:return {**common,"state":"not-tested"}
        return {**common,"state":"receipt","receipt":deepcopy(row["body"])}

def payload(scope="fictional-alpha"):
    c=DATA["scopes"][scope]
    return {"classification":"fictional","scope":scope,"subject":c["subject"],"plan":deepcopy(c["plan"])}
def select(scope,index):
    r=DATA["scopes"][scope]["diagnostics"][index]
    return deepcopy({k:r[k] for k in ("owner","target","receipt")})
def request(op="derive_health",scope="fictional-alpha",indices=(0,),event_id="fictional-event-1"):
    p=payload(scope)
    if op=="append_audit":p["event"]={"id":event_id,"kind":"validation-observation","outcome":"passed-fixture"}
    else:p["targets"]=[select(scope,i) for i in indices]
    return {"format":"orkestra.workstream-request/1.0","workstream":"observability","operation":op,
            "request_id":"fictional-"+op,"simulation_only":True,"payload":p}
