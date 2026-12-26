"""P010 fictional acceptance and adversarial replay; no sibling code executed."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import unittest

from orkestra.core import schema

DIR = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("p010_under_test", DIR / "module.py")
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)
FIX = DIR / "fixtures"
SCENARIO = json.loads((FIX / "fictional-scenario.json").read_text(encoding="utf-8"))


def clone(x):
    return copy.deepcopy(x)


def rev(row):
    return {k: row[k] for k in ("version", "digest")}


def request(op, row_index=0, **overrides):
    sc = SCENARIO
    p = {"scope": "fictional-a", "subject": "fictional-reviewer", "owner": sc["owner"],
         "ref": sc["ref"], "identity_version": sc["identity_version"],
         "source_version": sc["source_version"], "role": sc["role"], **rev(sc["rows"][row_index])}
    if op == "register_reference":
        p["supersedes"] = sc["rows"][row_index]["supersedes"]
    p.update(overrides)
    return mod.envelope("publications", op, f"fictional-{op}-{row_index}", clone(p))


class FixturePorts:
    """Explicitly fictional caller-owned revision state, grants and test store."""
    def __init__(self):
        self.sc = clone(SCENARIO)
        self.rows = {r["version"]: r for r in self.sc["rows"]}
        self.deny = set()
        self.withdrawn = set()
        self.store = {}
        self.calls = []
        self.epoch = 1
        self.cas_fail = False

    def permitted(self, p, op):
        sc = self.sc
        record = self.rows.get(p.get("version"))
        return (
            p.get("scope") in sc["scope_subjects"]
            and p.get("subject") in sc["scope_subjects"][p["scope"]]
            and op in sc["operations_by_subject"].get(p.get("subject"), [])
            and p.get("owner") == sc["owner"] and p.get("ref") == sc["ref"]
            and all(p.get(k) == sc[k] for k in ("identity_version", "source_version", "role"))
            and record is not None and p.get("digest") == record["digest"]
            and (p["scope"], p["subject"], p["version"], op) not in self.deny
        )

    def result(self, q, data, status="ok"):
        return {**{k: q[k] for k in ("workstream", "operation", "request_id")},
                "format": "orkestra.workstream-result/1.0", "simulation_only": True,
                "native_effect": False, "status": status, "data": data,
                "issues": [] if status == "ok" else [{"code": "denied", "message": "Fictional refusal."}]}

    def p009(self, q):
        self.calls.append(("P009", clone(q)))
        spec = mod.CONTRACT["ports"]["P009"]["operations"][q["operation"]]
        schema("workstream-request", q)
        assert mod.valid(spec["request"], q["payload"])
        p = clone(q["payload"])
        assert p.pop("projection") == {}
        p["ref"] = p.pop("resource")
        p["digest"] = p.pop("resource_digest")
        op = "get_revision" if q["operation"] == "authorize_read" else p.pop("intent").replace("-", "_")
        allowed = self.permitted(p, op)
        return self.result(q, {"view": {}, "fixture_allow": True,
                               "native_action_approved": False, **mod.FLAGS} if allowed else {},
                           "ok" if allowed else "blocked")

    def p015(self, q):
        self.calls.append(("P015", clone(q)))
        schema("workstream-request", q)
        spec = mod.CONTRACT["ports"]["P015"]["operations"]["resolve_ref"]
        assert mod.valid(spec["request"], q["payload"])
        p = q["payload"]
        ref = p["reference"]
        expected = [e for owner in mod.CONTRACT["owner_references"]
                    if owner["capability_id"] == ref["owner"] for e in owner["evidence"]]
        allowed = p["scope"] in self.sc["scope_subjects"] and ref["scope"] == p["scope"] and (
            ref["version"] == self.sc["source_version"] and p["verification"] == "catalogue_reference"
            and any(e["locator"] == ref["id"] and e["sha256"] == ref["digest"] == p["expected_digest"]
                    for e in expected))
        return self.result(q, {"reference": ref, "evidence_level": "pinned-catalogue-member-reference-only"}
                           if allowed else {}, "ok" if allowed else "blocked")

    def publication(self, q):
        self.calls.append(("fixture-publication", clone(q)))
        assert mod.valid(mod.CONTRACT["ports"]["fixture-publication"]["request"], q)
        p, op = q["payload"], q["operation"]
        allowed = self.permitted(p, op)
        row = self.rows.get(p["version"]) if allowed else None
        return {"fixture_only": True, "binding": q, "decision": "allow" if allowed else "deny",
                "state": ("withdrawn" if p["version"] in self.withdrawn else "available")
                         if allowed else "unavailable", "epoch": self.epoch, "record": clone(row)}

    def store_port(self, q):
        self.calls.append(("fixture-store", clone(q)))
        assert mod.valid(mod.CONTRACT["ports"]["fixture-store"]["request"], q)
        k = tuple(q["key"][f] for f in ("scope", "owner", "ref"))
        state = self.store.get(k, {"records": [], "revoked": []})
        token = mod.fingerprint(state)
        if q["action"] == "snapshot":
            return {"fixture_only": True, "binding": q, "state": clone(state), "token": token}
        committed = not self.cas_fail and q["expected"] == token
        if committed:
            self.store[k] = clone(q["state"])
        return {"fixture_only": True, "binding": q, "committed": committed}

    def ports(self):
        return {"P009": self.p009, "P015": self.p015, "fixture-publication": self.publication,
                "fixture-store": self.store_port}


class Tests(unittest.TestCase):
    def setUp(self):
        self.f = FixturePorts()

    def call(self, op, n=0, ports=None, **kwargs):
        q = request(op, n, **kwargs)
        out = mod.run(q, self.f.ports() if ports is None else ports)
        schema("workstream-result", out)
        self.assertEqual(out["request_id"], q["request_id"])
        self.assertEqual(out["operation"], op)
        self.assertIs(out["native_effect"], False)
        self.assertIs(out["simulation_only"], True)
        if out["status"] == "ok":
            self.assertTrue(mod.valid(mod.CONTRACT["operations"][op]["result"], out["data"]))
        else:
            self.assertEqual(out["data"], {})
            self.assertNotIn(q["payload"]["digest"], json.dumps(out))
        return out

    def ok(self, op, n=0, **kw):
        r = self.call(op, n, **kw)
        self.assertEqual(r["status"], "ok", r)
        return r["data"]

    def bad(self, op, n=0, **kw):
        r = self.call(op, n, **kw)
        self.assertIn(r["status"], ("rejected", "blocked"), r)
        return r

    def chain(self):
        self.ok("register_reference")
        self.ok("register_reference", 1)

    def test_register_idempotent(self):
        self.assertFalse(self.ok("register_reference")["idempotent"])
        self.assertTrue(self.ok("register_reference")["idempotent"])
        self.assertEqual(sum(x[1].get("action") == "compare_and_swap" for x in self.f.calls), 1)

    def test_get_exact(self):
        self.ok("register_reference")
        self.assertEqual(rev(self.ok("get_revision")["reference"]), rev(SCENARIO["rows"][0]))

    def test_old_permitted_lineage_explicit(self):
        self.chain()
        self.assertEqual(self.ok("get_revision")["superseded_by"], rev(SCENARIO["rows"][1]))
        self.assertEqual(self.ok("get_revision", 1)["supersedes"], rev(SCENARIO["rows"][0]))

    def test_three_revisions(self):
        self.chain(); self.ok("register_reference", 2)
        mid = self.ok("get_revision", 1)
        self.assertEqual(mid["supersedes"], rev(SCENARIO["rows"][0]))
        self.assertEqual(mid["superseded_by"], rev(SCENARIO["rows"][2]))

    def test_denied_old_edge_omitted(self):
        self.chain()
        self.f.deny.add(("fictional-a", "fictional-reviewer", "1.0.0", "get_revision"))
        r = self.ok("get_revision", 1)
        self.assertNotIn("supersedes", r)
        self.assertNotIn(SCENARIO["rows"][0]["digest"], json.dumps(r))

    def test_denied_successor_edge_omitted(self):
        self.chain()
        self.f.deny.add(("fictional-a", "fictional-reviewer", "1.0.1", "get_revision"))
        r = self.ok("get_revision")
        self.assertNotIn("superseded_by", r)

    def test_withdrawn_content_no_projection(self):
        self.chain()
        self.f.withdrawn.add("1.0.0")
        self.bad("get_revision")
        self.assertNotIn("supersedes", self.ok("get_revision", 1))

    def test_withdrawn_revoke_allowed_locally(self):
        self.chain(); self.f.withdrawn.add("1.0.0")
        self.assertTrue(self.ok("revoke_projection")["revoked"])

    def test_revoke_idempotent_and_no_reactivation(self):
        self.chain()
        self.assertFalse(self.ok("revoke_projection")["idempotent"])
        self.assertTrue(self.ok("revoke_projection")["idempotent"])
        self.bad("get_revision")
        self.bad("register_reference")
        self.assertNotIn("supersedes", self.ok("get_revision", 1))

    def test_local_revocation_affects_all_subjects_in_scope(self):
        self.chain(); self.ok("revoke_projection")
        self.bad("get_revision", subject="fictional-reader")

    def test_independent_scope(self):
        self.ok("register_reference")
        self.ok("register_reference", scope="fictional-b")
        self.ok("revoke_projection")
        self.bad("get_revision")
        self.ok("get_revision", scope="fictional-b")

    def test_foreign_scope_denial(self):
        self.ok("register_reference", scope="fictional-b")
        self.bad("get_revision", scope="fictional-b", subject="fictional-reader")

    def test_reader_cannot_register_or_revoke(self):
        self.chain()
        self.bad("register_reference", 2, subject="fictional-reader")
        self.bad("revoke_projection", subject="fictional-reader")
        self.ok("get_revision", subject="fictional-reader")

    def test_denial_no_store_lookup(self):
        self.bad("get_revision", subject="fictional-intruder")
        self.assertFalse(any(n == "fixture-store" for n, _ in self.f.calls))

    def test_missing_revision_same_result_as_denial(self):
        self.bad("get_revision")
        r = self.bad("get_revision", subject="fictional-intruder")
        self.assertEqual(r["data"], {})

    def test_wrong_digest_and_version(self):
        self.chain()
        self.bad("get_revision", digest="f"*64)
        self.bad("get_revision", version="2.0.0")

    def test_revision_bytes_cannot_be_replaced(self):
        self.ok("register_reference")
        self.f.rows["1.0.0"]["digest"] = "f"*64
        self.assertEqual(self.bad("register_reference", digest="f"*64)["status"], "rejected")

    def test_missing_parent(self):
        self.bad("register_reference", 1)
        self.assertEqual(self.f.store, {})

    def test_wrong_parent_digest(self):
        self.ok("register_reference")
        parent = {"version": "1.0.0", "digest": "e"*64}
        self.f.rows["1.0.1"]["supersedes"] = parent
        self.bad("register_reference", 1, supersedes=parent)

    def test_fork_rejected(self):
        self.chain()
        parent = rev(SCENARIO["rows"][0])
        self.f.rows["1.0.2"]["supersedes"] = parent
        self.assertEqual(self.bad("register_reference", 2, supersedes=parent)["status"], "rejected")

    def test_self_cycle_rejected(self):
        r = rev(SCENARIO["rows"][0])
        self.f.rows["1.0.0"]["supersedes"] = r
        self.assertEqual(self.bad("register_reference", supersedes=r)["status"], "rejected")

    def test_duplicate_graph_from_store_rejected(self):
        self.chain()
        state = next(iter(self.f.store.values()))
        state["records"].append(clone(state["records"][0]))
        self.bad("get_revision")

    def test_corrupt_cycle_from_store_rejected(self):
        self.chain()
        state = next(iter(self.f.store.values()))
        state["records"][0]["supersedes"] = rev(SCENARIO["rows"][1])
        self.bad("get_revision")

    def test_unsupported_owner_explicit(self):
        for owner in mod.CONTRACT["owner_references"]:
            if owner["capability_id"] != SCENARIO["owner"]:
                with self.subTest(owner=owner["capability_id"]):
                    r = self.bad("get_revision", owner=owner["capability_id"])
                    self.assertEqual(r["issues"][0]["code"], "owner-policy-unsupported")
        self.assertEqual(self.f.calls, [])

    def test_source_version_and_identity_mismatch(self):
        self.bad("register_reference", source_version="2026-12-12")
        self.bad("register_reference", identity_version="0.9.0")

    def test_no_missing_port_success(self):
        for name in self.f.ports():
            with self.subTest(name=name):
                ports = self.f.ports(); del ports[name]
                self.bad("register_reference", ports=ports)
        self.assertEqual(self.f.store, {})

    def test_p015_wrong_pin(self):
        def corrupt(q):
            r = self.f.p015(q)
            r["data"]["reference"]["digest"] = "a"*64
            return r
        self.bad("register_reference", ports=self.f.ports() | {"P015": corrupt})

    def test_p009_forged_correlation(self):
        def corrupt(q):
            r = self.f.p009(q); r["request_id"] = "fictional-other"; return r
        self.bad("register_reference", ports=self.f.ports() | {"P009": corrupt})

    def test_p009_native_effect_rejected(self):
        def corrupt(q):
            r = self.f.p009(q); r["native_effect"] = True; return r
        self.bad("register_reference", ports=self.f.ports() | {"P009": corrupt})

    def test_publication_wrong_scope(self):
        def corrupt(q):
            r = self.f.publication(q); r["binding"]["payload"]["scope"] = "fictional-b"; return r
        self.bad("register_reference", ports=self.f.ports() | {"fixture-publication": corrupt})

    def test_publication_wrong_revision(self):
        def corrupt(q):
            r = self.f.publication(q); r["record"]["digest"] = "a"*64; return r
        self.bad("register_reference", ports=self.f.ports() | {"fixture-publication": corrupt})

    def test_publication_epoch_changed(self):
        def corrupt(q):
            self.f.epoch += 1
            return self.f.publication(q)
        self.bad("register_reference", ports=self.f.ports() | {"fixture-publication": corrupt})
        self.assertEqual(self.f.store, {})

    def test_mixed_epoch_registration_and_read(self):
        def different_epoch(q):
            r = self.f.publication(q)
            if q["operation"] == "get_revision":
                r["epoch"] += 1
            return r
        self.bad("register_reference", ports=self.f.ports() | {"fixture-publication": different_epoch})
        self.assertEqual(self.f.store, {})

    def test_mixed_epoch_neighbor_hidden(self):
        self.chain()
        def different_epoch(q):
            r = self.f.publication(q)
            if q["payload"]["version"] == "1.0.0":
                r["epoch"] += 1
            return r
        r = self.ok("get_revision", 1, ports=self.f.ports() | {"fixture-publication": different_epoch})
        self.assertNotIn("supersedes", r)

    def test_denied_known_and_absent_indistinguishable(self):
        self.ok("register_reference")
        a = self.bad("get_revision", subject="fictional-intruder")
        b = self.bad("get_revision", subject="fictional-intruder", version="9.0.0")
        self.assertEqual(a, b)

    def test_store_token_invalid(self):
        def corrupt(q):
            r = self.f.store_port(q); r["token"] = "a"*64; return r
        self.bad("register_reference", ports=self.f.ports() | {"fixture-store": corrupt})

    def test_cas_failure_preserves_state(self):
        self.f.cas_fail = True
        self.bad("register_reference")
        self.assertEqual(self.f.store, {})

    def test_port_exception_sanitized(self):
        def corrupt(q):
            raise RuntimeError("secret-fictional-label")
        r = self.bad("register_reference", ports=self.f.ports() | {"fixture-publication": corrupt})
        self.assertNotIn("secret-fictional-label", json.dumps(r))

    def test_no_unapproved_extra_fields(self):
        self.bad("register_reference", allowed=True)
        self.bad("register_reference", content="fictional private text")

    def test_malformed_revision_and_digest(self):
        self.bad("register_reference", version="1.0")
        self.bad("register_reference", digest="a"*63)

    def test_wrong_envelope_and_oversize(self):
        q = request("register_reference")
        q["simulation_only"] = False
        self.assertEqual(mod.run(q, self.f.ports())["status"], "rejected")
        q = request("register_reference")
        q["payload"]["ref"] = "x"*33000
        self.assertEqual(mod.run(q, self.f.ports())["status"], "rejected")

    def test_fixture_pairs(self):
        cases = json.loads((FIX/"fixture-cases.json").read_text(encoding="utf-8"))
        for case in cases:
            with self.subTest(case=case["name"]):
                f = FixturePorts()
                for seed in case["seed"]:
                    self.assertEqual(mod.run(seed, f.ports())["status"], "ok")
                if case.get("withdrawn"):
                    f.withdrawn.update(case["withdrawn"])
                ports = f.ports()
                if case.get("missing_port"):
                    del ports[case["missing_port"]]
                q = json.loads((FIX/f"request-{case['name']}.json").read_text(encoding="utf-8"))
                expected = json.loads((FIX/f"result-{case['name']}.json").read_text(encoding="utf-8"))
                self.assertEqual(mod.run(q, ports), expected)


if __name__ == "__main__":
    unittest.main()
