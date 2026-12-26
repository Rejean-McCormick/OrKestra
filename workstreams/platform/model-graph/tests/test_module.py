"""Repeatable fictional acceptance tests; no execution or import of P001/P015."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import unittest
from jsonschema import Draft202012Validator
from orkestra.core import schema

DIR = Path(__file__).resolve().parents[1]
ROOT = DIR.parents[2]
spec = importlib.util.spec_from_file_location("p003_review_candidate", DIR / "module.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
SCOPE = "fictional-composition-a"
UPSTREAM = "b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f"
ECOSYSTEM = "e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783"


def load(name):
    return json.loads((DIR / "fixtures" / name).read_text(encoding="utf-8"))


def stable(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def identity(a):
    return {k: a[k] for k in ("pack_id", "version", "pack_sha256", "bindings_sha256")}


def response(q, data=None, status="ok"):
    return {"format": "orkestra.workstream-result/1.0", "workstream": q["workstream"],
            "operation": q["operation"], "request_id": q["request_id"], "simulation_only": True,
            "native_effect": False, "status": status, "data": data or {},
            "issues": [] if status == "ok" else [{"code": "fixture-unavailable", "message": "Fictional result unavailable."}]}


class FixturePorts:
    """Explicit trusted doubles. Registry allowlists exact bytes/pins; provenance hashes bytes."""
    def __init__(self, artifacts, scope=SCOPE):
        self.allowed = {tuple(identity(a).values()) for a in artifacts}
        self.scope = scope
        self.deny = False
        self.revoked = False
        self.calls = []
        self.policy_digest = None
        cat = json.loads((ROOT / "library/ecosystem/catalog.json").read_text(encoding="utf-8"))
        self.catalogue = {(c["capability_id"], e["locator"]): e["sha256"]
                          for c in cat["components"] for e in c["evidence"]}

    def policy(self, q):
        self.calls.append(("policy", q["operation"]))
        ok = not self.deny and q["scope"] == self.scope and q["payload_sha256"] == self.policy_digest
        return {**q, "fixture_only": True, "allowed": ok, "revoked": self.revoked}

    def registry(self, q):
        self.calls.append(("P001", q["operation"]))
        p = q["payload"]
        if (q["operation"] != "resolve_revision" or p["scope"] != self.scope
                or tuple(identity(p).values()) not in self.allowed):
            return response(q, status="blocked")
        body = {**p, "upstream_sha256": UPSTREAM, "ecosystem_sha256": ECOSYSTEM,
                "status": "candidate_design_only", "owner_admitted": False, "deployed": False}
        receipt = {"format": "orkestra.registry-local-review/1.0",
                   "evidence_level": "local_schema_and_reference_checks_only",
                   "sha256": sha(stable(body)), "native_qualified": False}
        return response(q, {**body, "review_receipt": receipt})

    def provenance(self, q):
        self.calls.append(("P015", q["operation"]))
        p = q["payload"]
        if p["scope"] != self.scope:
            return response(q, status="blocked")
        if q["operation"] == "verify_digest":
            actual = sha(p["content"].encode("utf-8"))
            if actual == p["expected_digest"] and p["encoding"] == "utf-8":
                return response(q, {"digest": actual, "integrity_only": True})
        elif q["operation"] == "resolve_ref":
            r = p["reference"]
            if (r["scope"] == self.scope and r["version"] == "2026-12-23"
                    and r["digest"] == p["expected_digest"] == self.catalogue.get((r["owner"], r["id"]))
                    and p["verification"] == "catalogue_reference"):
                return response(q, {"reference": r, "evidence_level": "pinned-catalogue-member-reference-only"})
        return response(q, status="blocked")

    def get(self, q):
        self.policy_digest = sha(stable(q["payload"]))
        return {"fixture-authority": self.policy, "P001": self.registry, "P015": self.provenance}


def remint(q, index, edit_pack=None, edit_bindings=None):
    """Create a new explicit fictional test candidate with precisely recomputed pins."""
    a = q["payload"]["artifacts"][index]
    old = identity(a)
    p, b = json.loads(a["pack_json"]), json.loads(a["bindings_json"])
    if edit_pack:
        edit_pack(p)
    a["pack_json"] = json.dumps(p, ensure_ascii=False, indent=2) + "\n"
    a["pack_sha256"] = sha(a["pack_json"].encode())
    b["pack_sha256"] = a["pack_sha256"]
    if edit_bindings:
        edit_bindings(b)
    a["bindings_json"] = json.dumps(b, ensure_ascii=False, indent=2) + "\n"
    a["bindings_sha256"] = sha(a["bindings_json"].encode())
    def rewrite(pin):
        if identity(pin) == old:
            pin.update(identity(a))
    for n in q["payload"]["nodes"]:
        rewrite(n["pin"])
    for e in q["payload"]["edges"]:
        rewrite(e["target_pin"])
    if "change" in q["payload"]:
        rewrite(q["payload"]["change"]["replacement"])


class Tests(unittest.TestCase):
    def setUp(self):
        self.q = load("request-resolve_graph.json")
        self.f = FixturePorts(load("request-impact_preview.json")["payload"]["artifacts"])

    def run_q(self, q=None, mutate_ports=None, fixture=None):
        q = copy.deepcopy(q if q is not None else self.q)
        f = fixture or self.f
        ports = f.get(q)
        if mutate_ports:
            mutate_ports(ports)
        before = copy.deepcopy(q)
        res = mod.run(q, ports)
        self.assertEqual(q, before)
        schema("workstream-result", res)
        self.assertEqual(res["request_id"], q["request_id"])
        self.assertEqual(res["operation"], q["operation"])
        self.assertIs(res["native_effect"], False)
        self.assertIs(res["simulation_only"], True)
        if res["status"] == "ok":
            Draft202012Validator(mod.CONTRACT["operations"][q["operation"]]["result"]).validate(res["data"])
        else:
            self.assertEqual(res["data"], {})
            self.assertTrue(res["issues"])
        return res

    def code(self, result, status, code):
        self.assertEqual(result["status"], status, result)
        self.assertEqual(result["issues"][0]["code"], code)

    def test_resolve_actual_recipe_and_binding_dag(self):
        r = self.run_q()
        self.assertEqual(r["status"], "ok", r)
        d = r["data"]
        self.assertEqual(d["order"], ["personal", "civic", "education"])
        personal = next(x for x in d["nodes"] if x["id"] == "personal")
        self.assertEqual(personal["models"], ["personal-followup"])
        self.assertLess(personal["binding_order"].index("nav"), personal["binding_order"].index("mobile"))
        self.assertIn("policy", personal["required_unresolved"])
        self.assertEqual(personal["handoff_state"], "blocked")
        self.assertTrue(all(b["permission_granted"] is False and b["native_contract"] is None
                            for n in d["nodes"] for b in n["bindings"]))
        self.assertEqual(sha(stable({k:v for k,v in d.items() if k != "graph_sha256"})), d["graph_sha256"])
        self.assertIn(("P001", "resolve_revision"), self.f.calls)
        self.assertIn(("P015", "verify_digest"), self.f.calls)
        self.assertIn(("P015", "resolve_ref"), self.f.calls)

    def test_required_graph_block_propagation_and_reference_noninheritance(self):
        q=copy.deepcopy(self.q)
        idx=next(i for i,a in enumerate(q["payload"]["artifacts"]) if a["pack_id"]=="starter-civic")
        def references_only(b):
            for row in b["bindings"]:
                row["mode"]="reference"
        remint(q,idx,edit_bindings=references_only)
        f=FixturePorts(q["payload"]["artifacts"])
        r=self.run_q(q,fixture=f)
        self.assertEqual(r["status"],"ok",r)
        civic=next(n for n in r["data"]["nodes"] if n["id"]=="civic")
        self.assertEqual(civic["required_unresolved"],[])
        self.assertEqual(civic["required_recipe_dependencies_unresolved"],["personal"])
        self.assertEqual(civic["handoff_state"],"blocked")
        edge=q["payload"]["edges"][0]
        edge["kind"]="references_recipe"
        del edge["model"]
        r=self.run_q(q,fixture=f)
        civic=next(n for n in r["data"]["nodes"] if n["id"]=="civic")
        self.assertEqual(civic["required_recipe_dependencies_unresolved"],[])
        self.assertEqual(civic["handoff_state"],"reference_plan_only")
        self.assertFalse(civic["bindings"][0]["permission_granted"])

    def test_deterministic_repeated_and_reordered(self):
        a = self.run_q()
        q = copy.deepcopy(self.q)
        for name in ("artifacts", "nodes", "edges"):
            q["payload"][name].reverse()
        self.assertEqual(a, self.run_q(q))
        self.assertEqual(a, self.run_q())

    def test_exact_model_and_pin_conflict(self):
        q = load("request-check_compatibility.json")
        self.assertTrue(self.run_q(q)["data"]["compatible"])
        e = q["payload"]["edges"][0]
        e["target_pin"]["version"] = "0.8.0"
        r = self.run_q(q)
        self.assertFalse(r["data"]["compatible"])
        self.assertEqual(r["data"]["conflicts"][0]["code"], "target-pin-mismatch")
        e["target_pin"]["version"] = "0.1.0"
        e["model"]["binding_id"] = "same-label-not-identity"
        r = self.run_q(q)
        self.assertFalse(r["data"]["compatible"])
        self.assertEqual(r["data"]["conflicts"][0]["code"], "model-contract-mismatch")

    def test_impact_actual_replacement_transitive(self):
        q = load("request-impact_preview.json")
        r = self.run_q(q)
        self.assertEqual(r["status"], "ok", r)
        v = r["data"]
        self.assertEqual(v["affected"], ["civic", "education", "personal"])
        self.assertEqual(v["transitive_dependents"], ["education"])
        self.assertFalse(v["direct_dependents"][0]["model_contract_matches"])
        self.assertIn("nav", v["changed_bindings"])
        self.assertTrue(v["requires_review"])
        self.assertFalse(v["applied"])

    def test_missing_ports_all_operations(self):
        for op in mod.CONTRACT["operations"]:
            q = load("request-" + op + ".json")
            for name in ("fixture-authority", "P001", "P015"):
                with self.subTest(op=op, port=name):
                    self.code(self.run_q(q, lambda p:p.pop(name)), "blocked", "dependency-unavailable")

    def test_deny_revoked_scope_and_no_lookup(self):
        self.f.deny = True
        denied = self.run_q()
        self.code(denied, "blocked", "scope-policy-unresolved")
        self.assertEqual(self.f.calls, [("policy", "resolve_graph")])
        self.f.deny = False
        self.f.revoked = True
        self.assertEqual(denied, self.run_q())
        q = copy.deepcopy(self.q)
        q["payload"]["scope"] = "fictional-other-scope"
        self.f.revoked = False
        self.assertEqual(denied, self.run_q(q))
        self.assertNotIn("fictional-other-scope", json.dumps(denied))

    def test_wrong_scope_from_registry(self):
        def patch(p):
            real = p["P001"]
            def bad(q):
                r = real(q)
                r["data"]["scope"] = "fictional-other-scope"
                return r
            p["P001"] = bad
        self.code(self.run_q(mutate_ports=patch), "blocked", "dependency-response-mismatch")

    def test_forged_policy_ack(self):
        def patch(p):
            real = p["fixture-authority"]
            p["fixture-authority"] = lambda q: {**real(q), "payload_sha256": "0"*64}
        self.code(self.run_q(mutate_ports=patch), "blocked", "scope-policy-unresolved")

    def test_forged_receipt_or_owner_approval(self):
        for field,value in [("owner_admitted",True),("version","0.9.0"),("pack_sha256","0"*64)]:
            def patch(p, f=field, v=value):
                real = p["P001"]
                def bad(q):
                    r = real(q); r["data"][f] = v; return r
                p["P001"] = bad
            with self.subTest(field=field):
                self.code(self.run_q(mutate_ports=patch), "blocked", "dependency-response-mismatch")

    def test_provenance_mismatch_correlation_and_no_error_metadata(self):
        def patch(p):
            real=p["P015"]
            def bad(q):
                r=real(q); r["request_id"]="private-fixture";return r
            p["P015"]=bad
        r=self.run_q(mutate_ports=patch)
        self.code(r,"blocked","dependency-response-mismatch")
        self.assertNotIn("private-fixture",json.dumps(r))
        def fail(p):
            def x(q): raise RuntimeError("synthetic-hidden-detail")
            p["P015"]=x
        r=self.run_q(mutate_ports=fail)
        self.code(r,"blocked","dependency-unresolved")
        self.assertNotIn("synthetic-hidden-detail",json.dumps(r))

    def test_version_unavailable(self):
        f=FixturePorts([])
        self.code(self.run_q(fixture=f),"blocked","dependency-unresolved")

    def test_tampered_raw_hash(self):
        q=copy.deepcopy(self.q);q["payload"]["artifacts"][0]["pack_json"] += " "
        self.code(self.run_q(q),"rejected","artifact-pin-mismatch")

    def test_duplicate_nodes_and_edges(self):
        q=copy.deepcopy(self.q);q["payload"]["nodes"].append(q["payload"]["nodes"][0])
        self.code(self.run_q(q),"rejected","duplicate-node")
        q=copy.deepcopy(self.q);q["payload"]["edges"].append(q["payload"]["edges"][0])
        self.code(self.run_q(q),"rejected","duplicate-edge")

    def test_cross_scope_node_extra_field(self):
        q=copy.deepcopy(self.q);q["payload"]["nodes"][0]["scope"]="foreign"
        self.code(self.run_q(q),"rejected","invalid-payload")
        self.assertEqual(self.f.calls,[])

    def test_cycle_and_unsupported_edge(self):
        q=copy.deepcopy(self.q)
        target=next(n["pin"] for n in q["payload"]["nodes"] if n["id"]=="education")
        q["payload"]["edges"].append({"source":"personal","target":"education","kind":"references_recipe","target_pin":target})
        self.code(self.run_q(q),"rejected","dependency-cycle")
        q["payload"]["edges"][-1]["kind"]="grant"
        self.code(self.run_q(q),"rejected","invalid-payload")

    def test_unresolved_binding_dependency(self):
        q=copy.deepcopy(self.q)
        idx=next(i for i,a in enumerate(q["payload"]["artifacts"]) if a["pack_id"]=="starter-civic")
        # A valid minimal recipe selecting only citizen-communications; its new binding
        # dependency references a model not included in the selected recipe.
        def pack_edit(p):
            r=p["recipes"][0]
            r["worlds"]=[w for w in r["worlds"] if w["model"]=="citizen-communications"]
            r["default_world"]=r["worlds"][0]["key"];r["relations"]=[]
        def bind_edit(b):
            next(x for x in b["bindings"] if x["id"]=="navigation")["depends_on"]=["work-rehearsal"]
        remint(q,idx,pack_edit,bind_edit)
        self.code(self.run_q(q,fixture=FixturePorts(q["payload"]["artifacts"])),
                  "blocked","selected-binding-dependency-unresolved")

    def test_immutable_conflicting_revisions(self):
        q=load("request-impact_preview.json")
        replacement=q["payload"]["change"]["replacement"]
        a=next(a for a in q["payload"]["artifacts"] if identity(a)==identity(replacement))
        replacement["version"]="0.1.0";a["version"]="0.1.0"
        self.code(self.run_q(q),"rejected","immutable-revision-conflict")

    def test_unknown_recipe_and_artifact_set(self):
        q=copy.deepcopy(self.q);q["payload"]["nodes"][0]["pin"]["recipe_id"]="unknown"
        self.code(self.run_q(q),"rejected","unknown-recipe")
        q=copy.deepcopy(self.q);q["payload"]["artifacts"].pop()
        self.code(self.run_q(q),"rejected","artifact-set-mismatch")

    def test_live_and_malformed(self):
        q=copy.deepcopy(self.q);q["simulation_only"]=False
        self.code(self.run_q(q),"rejected","invalid-input")
        q=copy.deepcopy(self.q);q["payload"]={"unexpected":True}
        self.code(self.run_q(q),"rejected","invalid-payload")
        self.assertEqual(self.f.calls,[])

    def test_ports_match_candidate_contract_shapes(self):
        specs = mod.CONTRACT["ports"]
        def patch(ports):
            for name in tuple(ports):
                original = ports[name]
                def checked(q, name=name, original=original):
                    if name == "fixture-authority":
                        Draft202012Validator(specs[name]["request"]).validate(q)
                        r = original(q)
                        Draft202012Validator(specs[name]["response"]).validate(r)
                        return r
                    schema("workstream-request", q)
                    ss = specs[name] if name == "P001" else specs[name]["operations"][q["operation"]]
                    Draft202012Validator(ss["request_payload_schema"]).validate(q["payload"])
                    r = original(q)
                    schema("workstream-result", r)
                    Draft202012Validator(ss["result_data_schema"]).validate(r["data"])
                    return r
                ports[name] = checked
        self.assertEqual(self.run_q(mutate_ports=patch)["status"], "ok")

    def test_resolve_incompatible_graph_blocks(self):
        q=copy.deepcopy(self.q)
        q["payload"]["edges"][0]["target_pin"]["pack_sha256"]="f"*64
        self.code(self.run_q(q),"blocked","incompatible-graph")
        q=load("request-impact_preview.json")
        q["payload"]["edges"][0]["model"]["mode"]="handoff_proposal"
        self.code(self.run_q(q),"blocked","incompatible-graph")

    def test_provenance_ref_mode_or_evidence_mismatch(self):
        for field,value in [("evidence_level","verified-pinned-archive-member-bytes"),("reference",{})]:
            def patch(p, field=field, value=value):
                real=p["P015"]
                def bad(q):
                    r=real(q)
                    if q["operation"]=="resolve_ref":
                        r["data"][field]=value
                    return r
                p["P015"]=bad
            self.code(self.run_q(mutate_ports=patch),"blocked","dependency-response-mismatch")

    def test_malformed_artifact_duplicate_json_keys(self):
        q=copy.deepcopy(self.q)
        a=q["payload"]["artifacts"][0]
        old=identity(a)
        a["pack_json"]=a["pack_json"].replace('"pack_id": "starter-personal"',
                         '"pack_id": "starter-personal", "pack_id": "starter-personal"',1)
        a["pack_sha256"]=sha(a["pack_json"].encode())
        for pin in [n["pin"] for n in q["payload"]["nodes"]] + [e["target_pin"] for e in q["payload"]["edges"]]:
            if identity(pin)==old: pin.update(identity(a))
        self.code(self.run_q(q,fixture=FixturePorts(q["payload"]["artifacts"])),
                  "rejected","invalid-artifact")

    def test_fixture_pairs_replayed(self):
        for path in sorted((DIR/"fixtures").glob("request-*.json")):
            label=path.stem.removeprefix("request-")
            q=load(path.name)
            fixture=FixturePorts(load("request-impact_preview.json")["payload"]["artifacts"])
            patch=None
            if label=="blocked": patch=lambda p:p.pop("P015")
            if label=="denied": fixture.deny=True
            with self.subTest(label=label):
                self.assertEqual(self.run_q(q,patch,fixture),load("result-"+label+".json"))


if __name__ == "__main__":
    unittest.main()
