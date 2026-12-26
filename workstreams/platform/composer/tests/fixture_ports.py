"""Explicit fictional test doubles. No sibling imports, live owner access or acceptance."""
import hashlib, json
from pathlib import Path
from copy import deepcopy

HERE=Path(__file__).resolve().parents[1]
CAT=json.loads((HERE/"fixtures/fixture-catalog.json").read_text(encoding="utf-8"))
UPSTREAM=CAT["upstream_sha256"]
ECOSYSTEM=CAT["ecosystem_sha256"]
def fp(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(",",":"),allow_nan=False).encode()).hexdigest()
def reply(q,data,status="ok"):
    return {"format":"orkestra.workstream-result/1.0","workstream":q["workstream"],"operation":q["operation"],
            "request_id":q["request_id"],"simulation_only":True,"native_effect":False,
            "status":status,"data":data if status=="ok" else {},
            "issues":[] if status=="ok" else [{"code":"fixture-denied","message":"Fictional fixture unavailable."}]}
def pin_only(row):
    return {k:row[k] for k in ("pack_id","version","pack_sha256","bindings_sha256")}

class FixturePorts:
    def __init__(self, catalog=None):
        self.catalog=deepcopy(CAT if catalog is None else catalog)
        self.calls=[]
        self.denied=set()
        self.revoked=set()
        self.ports={"fixture-authority":self.authority,"P001":self.registry,"P003":self.graph,"P005":self.parameters}
    def allowed(self,scope):
        return scope in self.catalog["scopes"] and scope not in self.denied and scope not in self.revoked
    def authority(self,q):
        self.calls.append(("fixture-authority",deepcopy(q)))
        allowed=self.allowed(q["scope"]) and self.catalog["scopes"][q["scope"]]["subject"]==q["subject"]
        return {**q,"fixture_only":True,"allowed":allowed,"revoked":q["scope"] in self.revoked}
    def registry(self,q):
        p=q["payload"];self.calls.append(("P001",deepcopy(p)))
        scope=p["scope"]
        refs=self.catalog["scopes"].get(scope,{}).get("recipes",[])
        if not self.allowed(scope) or not any(pin_only(r)=={k:v for k,v in p.items() if k!="scope"} for r in refs):
            return reply(q,{},"blocked")
        body={**p,"upstream_sha256":UPSTREAM,"ecosystem_sha256":ECOSYSTEM,"status":"candidate_design_only",
              "owner_admitted":False,"deployed":False}
        return reply(q,{**body,"review_receipt":{"format":"orkestra.registry-local-review/1.0",
                    "evidence_level":"local_schema_and_reference_checks_only","native_qualified":False,"sha256":fp(body)}})
    def parameters(self,q):
        p=q["payload"];self.calls.append(("P005",deepcopy(p)))
        ref=self.catalog["scopes"].get(p["scope"],{})
        form=ref.get("forms",{}).get(p["form_id"])
        if not self.allowed(p["scope"]) or ref.get("subject")!=p["subject"] or form is None:
            return reply(q,{},"blocked")
        pins={k:v for k,v in p.items() if k not in ("values","scope","subject")}
        if pins!=form["pin"]:
            return reply(q,{},"blocked")
        values={**form["defaults"],**p["values"]}
        return reply(q,{"version":p["version"],"schema_digest":p["schema_digest"],"complete":True,
                        "owner_input_required":False,"native_handoff":"blocked-owner-contract-unresolved","values":values})
    def graph(self,q):
        p=q["payload"];self.calls.append(("P003",{"scope":p["scope"],"nodes":deepcopy(p["nodes"]),"edges":deepcopy(p["edges"])}))
        if not self.allowed(p["scope"]):
            return reply(q,{},"blocked")
        refs=self.catalog["scopes"][p["scope"]]["recipes"]
        allowed={r["recipe_id"]:r for r in refs}
        nodes={}
        for n in p["nodes"]:
            row=allowed.get(n["pin"]["recipe_id"])
            if row is None or n["pin"]!={k:row[k] for k in ("pack_id","version","pack_sha256","bindings_sha256","recipe_id")}:
                return reply(q,{},"blocked")
            nodes[n["id"]]=row
        for a in p["artifacts"]:
            if hashlib.sha256(a["pack_json"].encode()).hexdigest()!=a["pack_sha256"] or hashlib.sha256(a["bindings_json"].encode()).hexdigest()!=a["bindings_sha256"]:
                return reply(q,{},"blocked")
        conflicts=[]
        blocked={n for n,r in nodes.items() if r["required_unresolved"]}
        for edge in p["edges"]:
            target=nodes[edge["target"]]
            pin={k:target[k] for k in ("pack_id","version","pack_sha256","bindings_sha256","recipe_id")}
            code=None
            if edge["target_pin"]!=pin:code="target-pin-mismatch"
            elif edge["kind"]=="requires_model":
                m=edge["model"]
                if not any(b["id"]==m["binding_id"] and b["model"]==m["model_id"] and
                           all(b[k]==m[k] for k in ("capability_id","mode","need")) for b in target["bindings"]):
                    code="model-contract-mismatch"
            if code:conflicts.append({**{k:edge[k] for k in ("source","target","kind")},"code":code})
        for _ in nodes:
            blocked.update(e["source"] for e in p["edges"] if e["kind"]!="references_recipe" and e["target"] in blocked)
        return reply(q,{"scope":p["scope"],"compatible":not conflicts,"conflicts":sorted(conflicts,key=lambda c:(c["source"],c["target"],c["kind"])),
                        "evidence_level":"local-candidate-design-only","native_qualified":False,"permission_granted":False,
                        "handoff_blocked_nodes":sorted(blocked)})

def form_request(scope, recipe_id, values=None):
    form=CAT["scopes"][scope]["forms"]["fictional-"+recipe_id]["pin"]
    return {**{k:v for k,v in form.items() if k!="recipe_id"},"values":values or {}}
def node(scope, recipe_id, alias):
    row=next(r for r in CAT["scopes"][scope]["recipes"] if r["recipe_id"]==recipe_id)
    return {"id":alias,"pin":{k:row[k] for k in ("pack_id","version","pack_sha256","bindings_sha256","recipe_id")}}
def context(scope, recipes):
    ns=[node(scope,r,a) for a,r in recipes]
    return {"scope":scope,"subject":CAT["scopes"][scope]["subject"],"selections":ns,
            "default_selection":ns[0]["id"],"forms":{n["id"]:form_request(scope,n["pin"]["recipe_id"]) for n in ns},"edges":[]}
def assembly(*contexts):
    return {"format":"orkestra.composer-request/0.1","mode":"simulation","ecosystem_sha256":ECOSYSTEM,"contexts":list(contexts)}
def request(op,payload,rid=None):
    return {"format":"orkestra.workstream-request/1.0","workstream":"composer","operation":op,
            "request_id":rid or "fictional-"+op,"simulation_only":True,"payload":payload}
def base():
    a=context("fictional-alpha",[("personal","personal-hub"),("civic","municipal-mobility")])
    b=context("fictional-beta",[("personal","personal-hub")])
    a["edges"]=[{"source":"civic","target":"personal","kind":"requires_recipe","target_pin":deepcopy(a["selections"][0]["pin"])}]
    return assembly(a,b)
