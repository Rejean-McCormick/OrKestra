"""Tests use a closed local fictional fixture store; no authority derived from requests."""
import unittest
import json
import copy
import importlib.util
import base64
import io
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("p023_candidate",ROOT/"module.py")
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
read=lambda n:json.loads((ROOT/"fixtures"/n).read_text(encoding="utf-8"))


class FixturePorts:
    def __init__(self, db=None):
        self.db=copy.deepcopy(db if db is not None else read("fixture-ports.json"))
        self.calls=[]
    def handle(self,name,q):
        self.calls.append((name,copy.deepcopy(q)))
        d=self.db
        allowed=(q["scope"]==d["scope"] and q["subject"]==d["subject"]
                 and q["as_of"]==d["as_of"] and q["simulation_only"] is True
                 and q["version"]=="0.1.0")
        data={}
        selector=q.get("selector")
        # independent lookup by record identity, not constructing an approval from request pins
        source=next((x for x in d["sources"] if (x["selector"]["pack_id"],x["selector"]["version"],x["selector"]["recipe"])
                     ==(selector["pack_id"],selector["version"],selector["recipe"])),None) if selector else None
        if allowed:
            if name=="fixture-authority":
                data={"as_of":d["as_of"],"policy":d["policy"]}
            elif name=="P009" and q["purpose"]=="policy":
                data={"policy":d["policy"],"expires":d["policy_expires"]}
            elif name=="P009" and q["purpose"]=="rights" and source:
                data={"selector":source["selector"],"policy":d["policy"],"rights":source["rights"],"expires":source["expires"],
                      "may_export":source["may_export"],"may_cache":source["may_cache"]}
            elif name=="P010" and source:
                data={"selector":source["selector"],"available":source["available"],"expires":source["publication_expires"]}
            elif name=="P015" and source:
                data={"selector":source["selector"],**mod.PINS,"integrity_only":True}
            elif name=="P001" and source:
                data={"selector":source["selector"],"pack_text":source["pack_text"],"bindings_text":source["bindings_text"],"candidate_only":True}
            elif name=="cache-inventory":
                entries=sorted([x for x in d["cache"] if x["scope"]==d["scope"] and x["subject"]==d["subject"]
                                and x["cache_id"] in q["cache_ids"]],key=lambda x:x["cache_id"])
                allowed=len(entries)==len(q["cache_ids"])
                if allowed:data={"entries":entries,"inventory_digest":mod.fingerprint(entries)}
            else:
                allowed=False
        return {"scope":q["scope"],"subject":q["subject"],"version":"0.1.0","simulation_only":True,
                "request_digest":mod.fingerprint(q),"allowed":allowed,"data":copy.deepcopy(data) if allowed else {}}
    def ports(self):
        return {name:lambda q,n=name:self.handle(n,q) for name in mod.C["ports"]}
    def apply_plan(self,result):
        """Fictional caller-owned CAS, no native or module-side write."""
        data=result["data"]
        ids=set(data["invalidated"]+data["retained"])
        matches=sorted([x for x in self.db["cache"] if x["scope"]==self.db["scope"] and x["subject"]==self.db["subject"]
                        and x["cache_id"] in ids],key=lambda x:x["cache_id"])
        if mod.fingerprint(matches)!=data["inventory_digest"]:
            return False
        remaining=[x for x in matches if x["cache_id"] in data["retained"]]
        if mod.fingerprint(remaining)!=data["remaining_digest"]:
            return False
        self.db["cache"]=[x for x in self.db["cache"] if not (x["scope"]==self.db["scope"] and x["subject"]==self.db["subject"]
                     and x["cache_id"] in data["invalidated"])]
        return True


def request(op,payload,tag=None):
    return {"format":"orkestra.workstream-request/1.0","workstream":"offline-distribution","operation":op,
            "request_id":"fictional-"+(tag or op),"simulation_only":True,"payload":payload}


def val_request(b,result,payload_updates=None,tag=None):
    p=copy.deepcopy(b["payload"])
    p.update(issued_on=p["as_of"],archive_b64=result["data"]["archive_b64"],
             archive_sha256=result["data"]["archive_sha256"],manifest_digest=result["data"]["manifest_digest"])
    if payload_updates:p.update(payload_updates)
    return request("validate_bundle",p,tag)


def archive_bytes(result):
    return base64.b64decode(result["data"]["archive_b64"],validate=True)


def alter_bundle(raw,extra=None,change=None,remove=None):
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        parts=[(i,z.read(i)) for i in z.infolist()]
    b=io.BytesIO()
    with zipfile.ZipFile(b,"w") as z:
        for i,data in parts:
            if i.filename==remove:continue
            if change and i.filename==change[0]:data=change[1]
            z.writestr(i,data)
        if extra:
            z.writestr(extra[0],extra[1])
    return b.getvalue()


class ModuleTests(unittest.TestCase):
    def setUp(self):
        self.store=FixturePorts()
        self.ports=self.store.ports()
        self.b=read("request-build_export_plan.json")
        self.inv=read("request-invalidate_cache.json")
    def run_ok(self,q,ports=None):
        result=mod.run(q,self.ports if ports is None else ports)
        self.assertEqual(result["status"],"ok",result)
        self.assertFalse(result["native_effect"])
        self.assertTrue(result["simulation_only"])
        self.assertFalse(result["data"]["activation"])
        self.assertEqual(result["data"]["native_qualification"],"unresolved")
        return result
    def no_data(self,q,ports=None,status=None,code=None):
        res=mod.run(q,self.ports if ports is None else ports)
        self.assertNotEqual(res["status"],"ok")
        if status:self.assertEqual(res["status"],status,res)
        if code:self.assertEqual(res["issues"][0]["code"],code,res)
        self.assertEqual(res["data"],{})
        self.assertFalse(res["native_effect"])
        self.assertTrue(res["simulation_only"])
        self.assertEqual(res["request_id"],q["request_id"])
        return res
    def test_fixture_pairs(self):
        for pair in mod.C["fixture_pairs"]:
            q=read(pair["request"].split("/")[-1])
            wanted=read(pair["result"].split("/")[-1])
            with self.subTest(pair=pair["result"]):
                s=FixturePorts()
                ports={} if pair["port_mode"]=="missing" else s.ports()
                self.assertEqual(mod.run(q,ports),wanted)
    def test_build_deterministic_rights_filtered(self):
        r=self.run_ok(self.b); again=self.run_ok(self.b); self.assertEqual(r,again)
        perm=copy.deepcopy(self.b);perm["payload"]["entries"].reverse()
        self.assertEqual(self.run_ok(perm)["data"],r["data"])
        raw=archive_bytes(r);self.assertEqual(mod.sha(raw),r["data"]["archive_sha256"])
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            self.assertEqual(z.namelist(),sorted(z.namelist()))
            self.assertEqual(len(z.namelist()),3)
            self.assertIsNone(z.testzip())
            m=json.loads(z.read("manifest.json"));self.assertEqual(m,r["data"]["manifest"])
            self.assertEqual(mod.fingerprint(m),r["data"]["manifest_digest"])
            for row in m["entries"]:
                body=z.read(row["path"]);self.assertEqual(row["sha256"],mod.sha(body))
                self.assertEqual(row["size"],len(body));v=json.loads(body)
                self.assertNotIn(b"private-note-canary",body)
                self.assertNotIn(b"Fictional source title",body)
                self.assertNotIn(b"source_refs",body)
                self.assertNotIn(b"bindings",body.replace(b"bindings_sha256",b""))
                if row["rights"]=="reference_only":self.assertIsNone(v["recipe"])
                else:self.assertEqual(v["recipe"]["parameters"],["language","organization","territory"])
    def test_roundtrip_and_later_validation(self):
        b=self.run_ok(self.b);q=val_request(self.b,b);self.assertTrue(self.run_ok(q)["data"]["valid"])
        self.store.db["as_of"]="2026-12-24"
        q["payload"]["as_of"]="2026-12-24"
        self.assertTrue(self.run_ok(q)["data"]["valid"])
    def test_stale_clock_policy_and_expiry(self):
        q=copy.deepcopy(self.b);q["payload"]["as_of"]="2026-12-22"
        self.no_data(q,status="blocked")
        q=copy.deepcopy(self.b);q["payload"]["policy"]["digest"]="0"*64
        self.no_data(q,status="rejected",code="stale-policy")
        self.store.db["policy_expires"]=self.store.db["as_of"]
        self.no_data(self.b,status="rejected",code="stale-policy")
    def test_each_failing_dependency(self):
        for name in mod.DEPS:
            with self.subTest(name=name):
                ports=dict(self.ports);del ports[name]
                self.no_data(self.b,ports,status="blocked",code="port-unavailable")
    def test_unbound_or_wrong_port(self):
        for field,value in [("scope","fictional-other-school"),("subject","fictional-other-reader"),
            ("version","9.9.9"),("simulation_only",False),("request_digest","0"*64),("allowed",False)]:
            ports=dict(self.ports);ports["P015"]=lambda q,f=field,v=value:{**self.store.handle("P015",q),f:v}
            self.no_data(self.b,ports,status="blocked")
    def test_deny_before_fetch_and_no_leak(self):
        self.store.db["sources"][0]["may_export"]=False
        out=self.no_data(self.b,status="blocked",code="reference-unavailable")
        self.assertNotIn("fictional-reference",json.dumps(out))
        self.assertFalse(any(n in ("P015","P001") for n,_ in self.store.calls))
    def test_rights_denied_or_expired(self):
        for field,value in [("rights","denied"),("may_cache",False),("expires",self.store.db["as_of"]),("available",False),
                            ("publication_expires",self.store.db["as_of"])]:
            s=FixturePorts();s.db["sources"][0][field]=value
            self.no_data(self.b,s.ports(),status="blocked")
    def test_cross_scope_denial(self):
        for field in ["scope","subject"]:
            q=copy.deepcopy(self.b);q["payload"][field]="fictional-forged"
            self.no_data(q,status="blocked")
    def test_wrong_source_and_raw_bytes(self):
        q=copy.deepcopy(self.b);q["payload"]["entries"][0]["pack_sha256"]="0"*64
        self.no_data(q,status="blocked")
        self.store.db["sources"][0]["pack_text"]+=" "
        self.no_data(self.b,status="rejected",code="source-pin-mismatch")
        self.store.db["sources"][0]["pack_text"]=read("fixture-ports.json")["sources"][0]["pack_text"]
        self.store.db["sources"][0]["bindings_text"]+=" "
        self.no_data(self.b,status="rejected",code="source-pin-mismatch")
    def test_frozen_index_pin_mismatch(self):
        for field in mod.PINS:
            ports=dict(self.ports)
            def poison(q,f=field):
                result=self.store.handle("P015",q);result["data"][f]="0"*64;return result
            ports["P015"]=poison
            self.no_data(self.b,ports,status="rejected",code="source-pin-mismatch")
    def test_malformed_payload_and_traversal_selector(self):
        for key,value in [("pack_id","../private"),("recipe","C:\\secret"),("version","1.0"),("pack_sha256","bad"),
                          ("bindings_sha256","bad")]:
            q=copy.deepcopy(self.b);q["payload"]["entries"][0][key]=value
            self.no_data(q,status="rejected")
        q=copy.deepcopy(self.b);q["payload"]["entries"].append(q["payload"]["entries"][0])
        self.no_data(q,status="rejected",code="unsafe-entry")
        q=copy.deepcopy(self.b);q["payload"]["unexpected"]=True
        self.no_data(q,status="rejected")
    def test_manifest_and_archive_digest(self):
        r=self.run_ok(self.b)
        for field in ["archive_sha256","manifest_digest"]:
            q=val_request(self.b,r,{field:"0"*64})
            self.no_data(q,status="rejected",code="bundle-digest-mismatch")
        self.no_data(val_request(self.b,r,{"archive_b64":"abc"}),status="rejected")
    def test_archive_traversal_absolute_backslash_and_duplicates(self):
        r=self.run_ok(self.b);raw=archive_bytes(r)
        for name in ["../private.json","/etc/passwd","C:/test.json","recipes\\private.json","recipes/x/../z.json","manifest.json","MANIFEST.JSON"]:
            with self.subTest(name=name):
                bad=alter_bundle(raw,extra=(name,b"fictional"))
                self.no_data(val_request(self.b,r,{"archive_b64":base64.b64encode(bad).decode(),"archive_sha256":mod.sha(bad)}),status="rejected")
    def test_archive_symlink_compressed_extra_removed_and_changed(self):
        r=self.run_ok(self.b);raw=archive_bytes(r)
        path=r["data"]["manifest"]["entries"][0]["path"]
        # replace canonical member with symlink-like entry, compressed member, or changed bytes
        with zipfile.ZipFile(io.BytesIO(raw)) as z:reference=z.read(path)
        for mode,compression in [(0o120777,zipfile.ZIP_STORED),(0o100644,zipfile.ZIP_DEFLATED)]:
            i=zipfile.ZipInfo(path);i.create_system=3;i.external_attr=mode<<16;i.compress_type=compression
            altered=alter_bundle(raw,remove=path,extra=(i,reference))
            self.no_data(val_request(self.b,r,{"archive_b64":base64.b64encode(altered).decode(),"archive_sha256":mod.sha(altered)}),status="rejected")
        for bad in [alter_bundle(raw,remove=path),alter_bundle(raw,change=(path,b"fictional altered")),raw+b"trailing",raw[:100]]:
            self.no_data(val_request(self.b,r,{"archive_b64":base64.b64encode(bad).decode(),"archive_sha256":mod.sha(bad)}),status="rejected")
    def test_revalidate_current_rights_publication_and_expiry(self):
        r=self.run_ok(self.b);q=val_request(self.b,r)
        self.store.db["sources"][0]["available"]=False
        self.no_data(q,status="blocked")
        s=FixturePorts();s.db["sources"][0]["rights"]="licensed_for_reuse"
        self.no_data(q,s.ports(),status="rejected")
        s=FixturePorts();s.db["as_of"]="2027-01-01"
        q["payload"]["as_of"]="2027-01-01"
        self.no_data(q,s.ports(),status="blocked")
    def test_cache_plan_pure_scoped_and_cas(self):
        db=copy.deepcopy(self.store.db);r=self.run_ok(self.inv)
        self.assertEqual(self.store.db,db)
        self.assertEqual(r["data"]["invalidated"],["fixture-expired","fixture-old-policy"])
        self.assertEqual(r["data"]["retained"],["fixture-fresh"])
        self.assertNotIn("fixture-other-scope",json.dumps(r))
        self.assertEqual(r,self.run_ok(self.inv))
        self.assertTrue(self.store.apply_plan(r));self.assertFalse(self.store.apply_plan(r))
        self.assertIn("fixture-other-scope",[i["cache_id"] for i in self.store.db["cache"]])
        q=copy.deepcopy(self.inv);q["payload"]["cache_ids"]=["fixture-fresh"]
        self.assertEqual(self.run_ok(q)["data"]["invalidated"],[])
    def test_cache_cross_scope_and_unknown_same_denial(self):
        for cache_id in ["fixture-other-scope","fixture-nonexistent"]:
            q=copy.deepcopy(self.inv);q["payload"]["cache_ids"]=[cache_id]
            out=self.no_data(q,status="blocked")
            self.assertNotIn(cache_id,json.dumps(out))
    def test_cache_rights_and_publication_changes(self):
        for f,v in [("available",False),("rights","licensed_for_reuse"),("may_cache",False)]:
            s=FixturePorts();s.db["sources"][0][f]=v
            result=self.run_ok(self.inv,s.ports())
            self.assertEqual(result["data"]["invalidated"],["fixture-expired","fixture-fresh","fixture-old-policy"])
    def test_cache_inventory_wrong_scope_tamper(self):
        for field,value in [("scope","fictional-other-school"),("subject","fictional-other-reader"),("archive_sha256","bad")]:
            ports=dict(self.ports)
            def bad(q,f=field,v=value):
                r=self.store.handle("cache-inventory",q);r["data"]["entries"][0][f]=v;return r
            ports["cache-inventory"]=bad
            self.no_data(self.inv,ports)
    def test_non_simulation_and_oversized_and_cycle(self):
        q=copy.deepcopy(self.b);q["simulation_only"]=False;self.no_data(q,status="rejected")
        q=copy.deepcopy(self.b);q["payload"]["entries"]=[q["payload"]["entries"][0]]*257;self.no_data(q,status="rejected")
        q=copy.deepcopy(self.b);q["payload"]["cycle"]=q;self.no_data(q,status="rejected")
    def test_port_exception_is_generic(self):
        ports=dict(self.ports)
        def fail(_):raise RuntimeError("fictional secret details")
        ports["P001"]=fail
        out=self.no_data(self.b,ports,status="blocked")
        self.assertNotIn("secret details",json.dumps(out))

if __name__=="__main__":
    unittest.main()
