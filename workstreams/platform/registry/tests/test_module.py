"""Isolated P001 replay, concurrency and adversarial tests. No sibling imports."""
from concurrent.futures import ThreadPoolExecutor
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
from threading import Barrier
import unittest
from unittest.mock import patch
import zipfile
from jsonschema import Draft202012Validator
from orkestra.core import schema

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]
FIX = HERE / "fixtures"
SPEC = importlib.util.spec_from_file_location("registry_candidate", HERE / "module.py")
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)
CAT = json.loads((ROOT / "library/ecosystem/catalog.json").read_text())
CAPS = {x["capability_id"]: x for x in CAT["components"]}


def read(name):
    return json.loads((FIX / name).read_text())


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def json_text(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def authority(q, allowed=True, revoked=False, visible_versions=("0.1.0", "0.2.0", "0.10.0")):
    return {**q, "fixture_only": True, "allowed": allowed, "revoked": revoked,
            "visible_versions": list(visible_versions)}


def provenance_fixture(q):
    """Explicit expected P015 interface only; not execution of sibling code."""
    p = q["payload"]
    data = {}
    status = "blocked"
    if q["operation"] == "verify_digest" and p["encoding"] == "utf-8":
        got = digest(p["content"])
        if got == p["expected_digest"]:
            data, status = {"digest": got, "integrity_only": True}, "ok"
    elif q["operation"] == "resolve_ref":
        ref = p["reference"]
        owner = CAPS.get(ref["owner"])
        if (owner and ref["scope"] == p["scope"] and ref["version"] == CAT["source_date"]
                and p["verification"] == "catalogue_reference"
                and any(e == {"locator":ref["id"], "sha256":ref["digest"]} for e in owner["evidence"])
                and p["expected_digest"] == ref["digest"]):
            data, status = {"reference": ref, "evidence_level": "pinned-catalogue-member-reference-only"}, "ok"
    return {"format": "orkestra.workstream-result/1.0", "workstream": "provenance",
            "operation": q["operation"], "request_id": q["request_id"], "status": status,
            "data": data, "issues": [] if status == "ok" else [{"code":"reference-unavailable", "message":"Fixture unresolved."}],
            "simulation_only": True, "native_effect": False}


def ports(store=None, **overrides):
    return {"fixture-authority": authority, "P015": provenance_fixture,
            "registry-store": store if store is not None else mod.FixtureRegistryStore(), **overrides}


def changed(q, *, version=None, title=None, sidecar_only=False):
    """Create a different internally valid pack or sidecar byte identity."""
    q = copy.deepcopy(q)
    p = q["payload"]
    pack, sidecar = json.loads(p["pack_json"]), json.loads(p["bindings_json"])
    if version:
        pack["version"] = sidecar["version"] = p["version"] = version
    if title:
        pack["title"] = title
    if version or title:
        p["pack_json"] = json_text(pack)
        p["pack_sha256"] = digest(p["pack_json"])
        sidecar["pack_sha256"] = p["pack_sha256"]
        p["bindings_json"] = json_text(sidecar)
    if sidecar_only:
        p["bindings_json"] += " "
    p["bindings_sha256"] = digest(p["bindings_json"])
    return q


class ModuleTests(unittest.TestCase):
    def setUp(self):
        self.store = mod.FixtureRegistryStore()
        self.ports = ports(self.store)
        self.admit = read("request-admit_candidate.json")
        self.resolve = read("request-resolve_revision.json")
        self.list = read("request-list_revisions.json")

    def call(self, q, use_ports=None):
        result = mod.run(q, self.ports if use_ports is None else use_ports)
        schema("workstream-result", result)
        self.assertFalse(result["native_effect"])
        self.assertTrue(result["simulation_only"])
        if isinstance(q, dict) and isinstance(q.get("request_id"), str) and 0 < len(q["request_id"]) <= 128:
            self.assertEqual(result["request_id"], q["request_id"])
        return result

    def fail(self, result, status, code):
        self.assertEqual(result["status"], status, result)
        self.assertEqual(result["issues"][0]["code"], code, result)
        self.assertEqual(result["data"], {})

    def seeded(self):
        r = self.call(self.admit)
        self.assertEqual(r["status"], "ok", r)
        return r

    def test_actual_fixture_pairs(self):
        first = self.seeded()
        self.assertEqual(first, read("result-admit_candidate.json"))
        self.assertEqual(self.call(self.resolve), read("result-resolve_revision.json"))
        self.assertEqual(self.call(self.list), read("result-list_revisions.json"))
        scenarios = {
            "idempotent": self.ports,
            "conflict": self.ports,
            "missing-sidecar": self.ports,
            "unknown-owner": self.ports,
            "wrong-version": self.ports,
            "blocked": {k:v for k,v in self.ports.items() if k != "P015"},
            "denied": {**self.ports,"fixture-authority":lambda q:authority(q,allowed=False)},
            "list-hidden": {**self.ports,"fixture-authority":lambda q:authority(q,visible_versions=())},
            "malformed": self.ports,
        }
        for case, test_ports in scenarios.items():
            with self.subTest(case=case):
                self.assertEqual(self.call(read("request-"+case+".json"), test_ports), read("result-"+case+".json"))

    def test_exact_byte_idempotency_and_independent_pin_collisions(self):
        original = self.seeded()["data"]
        repeat = self.call(self.admit)["data"]
        self.assertEqual({k:v for k,v in repeat.items() if k!="idempotent"},
                         {k:v for k,v in original.items() if k!="idempotent"})
        self.assertTrue(repeat["idempotent"])
        self.assertFalse(original["idempotent"])
        self.assertFalse(original["owner_admitted"])
        self.assertFalse(original["deployed"])
        self.assertFalse(original["review_receipt"]["native_qualified"])
        for competitor in (changed(self.admit, title="Different fictional pack"),
                           changed(self.admit, sidecar_only=True)):
            self.fail(self.call(competitor), "rejected", "revision-conflict")
        self.assertEqual(len(self.call(self.list)["data"]["revisions"]), 1)
        self.assertEqual(self.call(self.resolve)["data"]["pack_sha256"], original["pack_sha256"])

    def test_missing_overlay_or_pin_no_store_write(self):
        for key, value, code in (("bindings_json", "", "missing-sidecar"),
                                 ("bindings_json", None, "missing-sidecar"),
                                 ("bindings_sha256", None, "missing-sidecar-pin")):
            q = copy.deepcopy(self.admit)
            if value is None:
                del q["payload"][key]
            else:
                q["payload"][key] = value
            self.fail(self.call(q), "blocked", code)
        for key, code in (("bindings_json", "missing-sidecar"), ("bindings_sha256", "missing-sidecar-pin")):
            q = copy.deepcopy(self.admit)
            q["payload"][key] = None
            self.fail(self.call(q), "blocked", code)
        self.assertEqual(self.call(self.list)["data"]["revisions"], [])

    def test_tampered_bytes_and_sidecar_pack_identity(self):
        for key in ("pack_json", "bindings_json"):
            q = copy.deepcopy(self.admit)
            q["payload"][key] += " "
            self.fail(self.call(q), "rejected", "digest-mismatch")
        q = copy.deepcopy(self.admit)
        b = json.loads(q["payload"]["bindings_json"])
        b["pack_sha256"] = "0" * 64
        q["payload"]["bindings_json"] = json_text(b)
        q["payload"]["bindings_sha256"] = digest(q["payload"]["bindings_json"])
        self.fail(self.call(q), "rejected", "invalid-input")
        self.assertEqual(self.call(self.list)["data"]["revisions"], [])

    def test_unknown_capability_and_member_pin_blocked(self):
        for field, value in (("capability_id","unknown.capability"),("evidence_locator","fictional/missing.md")):
            q = copy.deepcopy(self.admit)
            b = json.loads(q["payload"]["bindings_json"])
            b["bindings"][0][field] = value
            q["payload"]["bindings_json"] = json_text(b)
            q["payload"]["bindings_sha256"] = digest(q["payload"]["bindings_json"])
            self.fail(self.call(q), "blocked", "owner-reference-unresolved")
        self.assertEqual(self.call(self.list)["data"]["revisions"], [])

    def test_frozen_source_version_and_catalogue_pin_checks(self):
        q = copy.deepcopy(self.admit)
        b = json.loads(q["payload"]["bindings_json"])
        b["ecosystem_sha256"] = "0"*64
        q["payload"]["bindings_json"] = json_text(b)
        q["payload"]["bindings_sha256"] = digest(q["payload"]["bindings_json"])
        self.fail(self.call(q), "blocked", "ecosystem-pin-unresolved")
        q = copy.deepcopy(self.admit)
        pack = json.loads(q["payload"]["pack_json"])
        pack["upstream_sha256"] = "0"*64
        q["payload"]["pack_json"] = json_text(pack)
        q["payload"]["pack_sha256"] = digest(q["payload"]["pack_json"])
        self.fail(self.call(q), "blocked", "upstream-pin-unresolved")
        with patch.object(mod, "UPSTREAM", "0"*64):
            self.fail(self.call(self.list), "blocked", "source-index-pin-mismatch")

    def test_namespace_version_safety_and_strict_json(self):
        for field, value in (("namespace","../starter-personal"), ("namespace","other"),
                             ("version","../0.1.0"), ("version","00.1.0"), ("version","0.2.0")):
            q = copy.deepcopy(self.admit)
            q["payload"][field] = value
            self.assertEqual(self.call(q)["status"], "rejected")
        for invalid in ('{"format": "x", "format":"y"}', '{"value": NaN}', '[]'):
            q = copy.deepcopy(self.admit)
            q["payload"]["pack_json"] = invalid
            q["payload"]["pack_sha256"] = digest(invalid)
            self.assertEqual(self.call(q)["status"], "rejected")
        q = copy.deepcopy(self.admit)
        q["payload"]["pack_json"] = "x" * 524289
        q["payload"]["pack_sha256"] = digest(q["payload"]["pack_json"])
        self.assertEqual(self.call(q)["status"], "rejected")
        self.assertEqual(self.call(self.list)["data"]["revisions"], [])

    def test_schema_and_binding_graph_rejected(self):
        q = copy.deepcopy(self.admit)
        sidecar = json.loads(q["payload"]["bindings_json"])
        sidecar["bindings"][0]["depends_on"] = [sidecar["bindings"][0]["id"]]
        q["payload"]["bindings_json"] = json_text(sidecar)
        q["payload"]["bindings_sha256"] = digest(q["payload"]["bindings_json"])
        self.fail(self.call(q), "rejected", "invalid-input")

    def test_policy_denies_before_lookup_and_no_existence_leak(self):
        self.seeded()
        absent = copy.deepcopy(self.resolve)
        absent["payload"]["version"] = "9.9.9"
        denied = {**self.ports, "fixture-authority":lambda q:authority(q,allowed=False)}
        with patch.object(mod,"load_pins",side_effect=AssertionError("lookup before policy")):
            self.assertEqual(self.call(self.resolve, denied), self.call(absent, denied))
            self.fail(self.call(self.resolve,denied), "blocked", "policy-denied")
        for field, value in (("scope","other"),("revision","0.2.0"),("payload_digest","0"*64),("version","wrong"),("operation","invalid")):
            f = lambda q: {**authority(q),field:value}
            self.fail(self.call(self.admit,{**self.ports,"fixture-authority":f}),"blocked","policy-response-mismatch")
        self.fail(self.call(self.list,{**self.ports,"fixture-authority":lambda q:authority(q,revoked=True)}),
                  "blocked","policy-denied")

    def test_scope_partition_and_deny_safe_revision_selection(self):
        self.seeded()
        for version in ("0.10.0","0.2.0"):
            self.assertEqual(self.call(changed(self.admit, version=version))["status"], "ok")
        rows = self.call(self.list)["data"]["revisions"]
        self.assertEqual([x["version"] for x in rows], ["0.1.0","0.2.0","0.10.0"])
        only = {**self.ports,"fixture-authority":lambda q:authority(q,visible_versions=("0.2.0",))}
        rows = self.call(self.list,only)["data"]["revisions"]
        self.assertEqual([x["version"] for x in rows],["0.2.0"])
        self.assertEqual(set(self.call(self.list,only)["data"]),{"revisions"})
        other_list = copy.deepcopy(self.list)
        other_list["payload"]["scope"] = "fictional-library-b"
        self.assertEqual(self.call(other_list)["data"]["revisions"],[])
        other_resolve = copy.deepcopy(self.resolve)
        other_resolve["payload"]["scope"] = "fictional-library-b"
        self.fail(self.call(other_resolve),"blocked","revision-unavailable")
        other_admit = changed(self.admit,title="Separate fictional library")
        other_admit["payload"]["scope"] = "fictional-library-b"
        self.assertEqual(self.call(other_admit)["status"],"ok")
        self.assertEqual(len(self.call(other_list)["data"]["revisions"]),1)
        self.assertEqual(len(self.call(self.list)["data"]["revisions"]),3)

    def test_exact_resolve_missing_version_and_competing_digest(self):
        self.seeded()
        q = copy.deepcopy(self.resolve)
        q["payload"]["version"] = "9.9.9"
        self.fail(self.call(q), "blocked", "revision-unavailable")
        for k in ("pack_sha256","bindings_sha256"):
            q = copy.deepcopy(self.resolve)
            q["payload"][k] = "0"*64
            self.fail(self.call(q), "rejected", "revision-conflict")
        self.assertEqual(self.call(self.resolve)["status"], "ok")

    def test_dependency_fail_closed_and_provenance_correlation(self):
        for name in ("fixture-authority","P015","registry-store"):
            reduced={k:v for k,v in self.ports.items() if k!=name}
            self.fail(self.call(self.admit,reduced),"blocked","dependency-unavailable")
        for field,value in (("request_id","forged"),("workstream","other"),("native_effect",True),
                            ("data",{"digest":"0"*64,"integrity_only":True})):
            forged=lambda q:{**provenance_fixture(q),field:value}
            self.fail(self.call(self.admit,{**self.ports,"P015":forged}),"blocked","provenance-response-mismatch")
        self.assertEqual(self.call(self.list)["data"]["revisions"],[])

    def test_provenance_checks_both_bytes_and_every_exact_locator(self):
        observed=[]
        def audit(q):
            observed.append(q)
            return provenance_fixture(q)
        self.assertEqual(self.call(self.admit,{**self.ports,"P015":audit})["status"],"ok")
        hashes=[q["payload"]["expected_digest"] for q in observed if q["operation"]=="verify_digest"]
        self.assertEqual(hashes,[self.admit["payload"]["pack_sha256"],self.admit["payload"]["bindings_sha256"]])
        refs={(q["payload"]["reference"]["owner"],q["payload"]["reference"]["id"]) for q in observed if q["operation"]=="resolve_ref"}
        sidecar=json.loads(self.admit["payload"]["bindings_json"])
        self.assertEqual(refs,{(b["capability_id"],b["evidence_locator"]) for b in sidecar["bindings"]})
        self.assertEqual(len({q["request_id"] for q in observed}),len(observed))

    def test_store_response_poisoning_no_metadata_exposed(self):
        self.seeded()
        def bad(q):
            r=self.store(q)
            if q["operation"]=="list_revisions":
                r["records"][0]["scope"]="foreign"
            return r
        self.fail(self.call(self.list,{**self.ports,"registry-store":bad}),"blocked","store-response-mismatch")
        def poisoned(q):
            r=self.store(q)
            if q["operation"]=="resolve_revision":
                r["pack_json"]+=" "
            return r
        self.fail(self.call(self.resolve,{**self.ports,"registry-store":poisoned}),"blocked","store-integrity-failed")
        def injected(q):
            r=self.store(q)
            if q["operation"]=="resolve_revision":
                r["record"]["private_secret"]="hidden"
            return r
        self.fail(self.call(self.resolve,{**self.ports,"registry-store":injected}),"blocked","store-response-mismatch")
        self.assertEqual(self.call(self.resolve)["status"],"ok")

    def test_store_atomic_capacity_no_partial_content(self):
        with patch.object(mod,"MAX_STORE_BYTES",10):
            self.fail(self.call(self.admit),"blocked","store-capacity")
        self.assertEqual(self.store._state, ({},{}))
        self.seeded()
        before=self.store._state
        with patch.object(mod,"MAX_STORE_REVISIONS",1):
            self.fail(self.call(changed(self.admit,version="0.2.0")),"blocked","store-capacity")
        self.assertIs(self.store._state,before)
        self.assertEqual(len(before[0]),1)
        self.assertEqual(len(before[1]),2)

    def test_concurrent_same_bytes_atomic_idempotency(self):
        barrier=Barrier(8)
        def task(_):
            barrier.wait(timeout=10)
            return mod.run(self.admit,self.ports)
        with ThreadPoolExecutor(max_workers=8) as executor:
            out=list(executor.map(task,range(8)))
        self.assertTrue(all(r["status"]=="ok" for r in out),out)
        self.assertEqual(sum(not r["data"]["idempotent"] for r in out),1)
        self.assertEqual(len(self.store._state[0]),1)
        self.assertEqual(len(self.store._state[1]),2)

    def test_concurrent_conflicting_content_only_one_commit(self):
        barrier=Barrier(2)
        def task(q):
            barrier.wait(timeout=10)
            return mod.run(q,self.ports)
        competitor=changed(self.admit,title="Competing fictional candidate")
        with ThreadPoolExecutor(max_workers=2) as executor:
            out=list(executor.map(task,[self.admit,competitor]))
        self.assertEqual(sorted(r["status"] for r in out),["ok","rejected"])
        rejected=next(r for r in out if r["status"]=="rejected")
        self.fail(rejected,"rejected","revision-conflict")
        self.assertEqual(len(self.store._state[0]),1)
        self.assertEqual(len(self.store._state[1]),2)

    def test_no_mutability_through_returned_result_and_store_corruption(self):
        first=self.seeded()
        first["data"]["review_receipt"]["sha256"]="0"*64
        self.assertNotEqual(self.call(self.resolve)["data"]["review_receipt"]["sha256"],"0"*64)
        rows,blobs=self.store._state
        key=next(iter(blobs))
        blobs[key]=b"corrupted fixture"
        self.fail(self.call(self.resolve),"blocked","store-integrity-failed")

    def test_bad_envelopes_and_closed_nested_result_schema(self):
        for q in (None, {"bad":True}, {**self.admit,"simulation_only":False},
                  {**self.admit,"request_id":""}, {**self.admit,"operation":"unknown"},
                  {**self.admit,"payload":{"unexpected":"value"}}):
            self.assertEqual(self.call(q)["status"],"rejected")
        self.seeded()
        r=self.call(self.resolve)["data"]
        r["owner_admitted"]=True
        self.assertFalse(Draft202012Validator(mod.CONTRACT["operations"]["resolve_revision"]["result"]).is_valid(r))

    def test_fixtures_envelope_and_positive_payload_shapes(self):
        requests={}
        for file in FIX.glob("request-*.json"):
            q=json.loads(file.read_text())
            schema("workstream-request",q)
            requests[(q["operation"],q["request_id"])]=q
        for file in FIX.glob("result-*.json"):
            r=json.loads(file.read_text())
            schema("workstream-result",r)
            q=requests[(r["operation"],r["request_id"])]
            if r["status"]=="ok":
                definition=mod.CONTRACT["operations"][r["operation"]]
                Draft202012Validator(definition["request"]).validate(q["payload"])
                Draft202012Validator(definition["result"]).validate(r["data"])

    @unittest.skipUnless(os.environ.get("ORK_P001_SMARTDUMP"),"supplied expanded SmartDump not configured")
    def test_three_owner_archives_and_six_exact_evidence_files(self):
        path=Path(os.environ["ORK_P001_SMARTDUMP"])
        with path.open("rb") as file:
            actual=hashlib.file_digest(file,"sha256").hexdigest()
        self.assertEqual(actual,CAT["source_sha256"])
        count=0
        with zipfile.ZipFile(path) as outer:
            import io
            for ref in mod.CONTRACT["owner_references"]:
                owner=CAPS[ref["capability_id"]]
                raw=outer.read("smartdump/"+owner["archive"])
                self.assertEqual(hashlib.sha256(raw).hexdigest(),owner["archive_sha256"])
                self.assertEqual(ref["source_archive_sha256"],owner["archive_sha256"])
                self.assertEqual(ref["evidence"],owner["evidence"])
                self.assertIsNone(owner["adopted_contract"])
                with zipfile.ZipFile(io.BytesIO(raw)) as archive:
                    for evidence in owner["evidence"]:
                        self.assertEqual(hashlib.sha256(archive.read(evidence["locator"])).hexdigest(),evidence["sha256"])
                        count+=1
        self.assertEqual(count,6)


if __name__ == "__main__":
    unittest.main()
