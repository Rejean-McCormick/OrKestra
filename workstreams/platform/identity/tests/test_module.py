"""Repeatable synthetic P008 acceptance tests. Run from repository root."""
import copy
import importlib.util
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator
from orkestra.core import schema

DIR = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("p008_candidate", DIR / "module.py")
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)

FIXTURES = DIR / "fixtures"
def load(name):
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))

def request(op="resolve_context", **changes):
    payload = {"scope": "fictional-org-a", "subject": "fictional-reader",
               "owner": "orgo.operational-work", "version": "0.1.0",
               "source_version": "2026-12-23"}
    if op != "list_affiliations":
        payload["role"] = "editor"
    payload.update(changes)
    return {"format": "orkestra.workstream-request/1.0", "workstream": "identity",
            "operation": op, "request_id": "fictional-p008-" + op,
            "simulation_only": True, "payload": payload}

class FixturePorts:
    """Independent synthetic policy/account configuration; never a live adapter."""
    def __init__(self):
        self.state = load("fictional-owner-bindings.json")
        self.calls = []
        self.policy_change = {}
        self.account_change = {}
        self.p015_change = {}
        self.clock_values = []
        self.evidence = {x["capability_id"]: x["evidence"] for x in mod.CONTRACT["owner_references"]}
    def context(self, q):
        keys = ("scope", "subject", "owner", "version")
        return next((r for r in self.state["contexts"] if all(r[k] == q[k] for k in keys)), None)
    def clock(self, q):
        self.calls.append(("fixture-clock", copy.deepcopy(q)))
        return {"fixture_only": True, "binding": q, "now": self.clock_values.pop(0) if self.clock_values else self.state["now"]}
    def policy(self, q):
        self.calls.append(("fixture-policy", copy.deepcopy(q)))
        c = self.context(q)
        ok = bool(c and c["subject"] == self.state["principal"] and q["source_version"] == self.state["source_version"]
                  and (q["operation"] == "list_affiliations" or q["role"] in c["allowed_roles"]))
        a = {"fixture_only": True, "binding": q, "allowed": ok, "revoked": False, "ambiguous": False,
             "account_ref": c["account_ref"] if ok else None,
             "issued_at": self.state["issued_at"], "expires_at": self.state["expires_at"],
             "allowed_affiliations": c["allowed_affiliations"] if ok else []}
        return dict(a, **self.policy_change)
    def account(self, q):
        self.calls.append(("fixture-account", copy.deepcopy(q)))
        c = self.context(q)
        a = {"fixture_only": True, "binding": q, "ambiguous": False, "revoked": False,
             "account_ref": c["account_ref"] if c else None,
             "affiliations": c["affiliations"] if c else []}
        return dict(a, **self.account_change)
    def provenance(self, q):
        self.calls.append(("P015", copy.deepcopy(q)))
        schema("workstream-request", q)
        p = q["payload"]
        ref = p["reference"]
        ok = (q["workstream"] == "provenance" and q["operation"] == "resolve_ref"
              and p["scope"] == ref["scope"] and p["expected_digest"] == ref["digest"]
              and p["verification"] == "catalogue_reference" and ref["version"] == self.state["source_version"]
              and {"locator": ref["id"], "sha256": ref["digest"]} in self.evidence.get(ref["owner"], []))
        a = {"format": "orkestra.workstream-result/1.0", "workstream": "provenance", "operation": "resolve_ref",
             "request_id": q["request_id"], "simulation_only": True, "native_effect": False,
             "status": "ok" if ok else "blocked", "issues": [],
             "data": {"reference": ref, "evidence_level": "pinned-catalogue-member-reference-only"} if ok else {}}
        return dict(a, **self.p015_change)
    def ports(self):
        return {"fixture-clock": self.clock, "fixture-policy": self.policy,
                "fixture-account": self.account, "P015": self.provenance}

class Tests(unittest.TestCase):
    def setUp(self):
        self.f = FixturePorts()
    def call(self, q=None, ports=None):
        q = request() if q is None else q
        r = mod.run(q, self.f.ports() if ports is None else ports)
        schema("workstream-result", r)
        self.assertEqual(r["request_id"], q["request_id"])
        self.assertEqual(r["operation"], q["operation"])
        self.assertEqual(r["workstream"], "identity")
        self.assertIs(r["simulation_only"], True)
        self.assertIs(r["native_effect"], False)
        if r["status"] == "ok":
            Draft202012Validator(mod.CONTRACT["operations"][q["operation"]]["result"]).validate(r["data"])
            self.assertIs(r["data"]["authority_granted"], False)
            self.assertEqual(r["data"]["native_handoff_state"], "blocked")
            self.assertEqual(r["data"]["native_qualification"], "unresolved")
        else:
            self.assertEqual(r["data"], {})
            self.assertEqual(len(r["issues"]), 1)
        return r
    def blocked(self, q=None, ports=None):
        r = self.call(q, ports)
        self.assertEqual(r["status"], "blocked")
        return r
    def test_resolve_context(self):
        r = self.call()
        self.assertEqual(r["status"], "ok")
        self.assertEqual(r["data"]["account_ref"], "fictional-orgo-a-account")
        self.assertEqual(r["data"]["proposal"]["native_role_proposal"], "fictional-orgo-a-editor")
    def test_list_only_authorized_references(self):
        r = self.call(request("list_affiliations"))
        self.assertEqual(r["data"]["affiliations"], [{"affiliation_ref": "fictional-a-board"}, {"affiliation_ref": "fictional-a-team"}])
        self.assertNotIn("account_ref", r["data"])
        self.assertNotIn("native_role_proposal", str(r))
        self.assertNotIn("count", r["data"])
        self.assertNotIn("fictional-hidden", str(r))
    def test_explain_owner_local_only(self):
        r = self.call(request("explain_role"))
        self.assertEqual(r["data"]["explanation"], "owner-local-mapping-proposal-only")
        self.assertNotIn("account_ref", r["data"])
    def test_org_b_never_inherits_editor(self):
        self.blocked(request(scope="fictional-org-b"))
        r = self.call(request(scope="fictional-org-b", role="reviewer"))
        self.assertEqual(r["data"]["proposal"]["native_role_proposal"], "fictional-orgo-b-reviewer")
    def test_owner_scope_distinction(self):
        r = self.call(request(owner="konnaxion.civic-context"))
        self.assertEqual(r["data"]["proposal"]["native_role_proposal"], "fictional-civic-editor")
        self.blocked(request(owner="koali-spaces.host-surfaces"))
        self.assertEqual(self.call(request("list_affiliations", owner="koali-spaces.host-surfaces"))["data"]["affiliations"],
                         [{"affiliation_ref": "fictional-host-context"}])
    def test_other_subject_and_scope_denied_before_owner_or_provenance(self):
        for q in (request(subject="fictional-other"), request(scope="fictional-no-such-org")):
            self.f.calls.clear()
            self.blocked(q)
            self.assertEqual([x[0] for x in self.f.calls], ["fixture-clock", "fixture-policy"])
    def test_no_affiliation_or_role_existence_oracle(self):
        q = request("explain_role", role="reviewer")
        denied = self.blocked(q)
        # Same correlation after removing the owner row entirely.
        self.f.state["contexts"][0]["affiliations"].pop(1)
        missing = self.blocked(q)
        self.assertEqual(denied, missing)
    def test_hidden_rows_do_not_change_result(self):
        q = request("list_affiliations")
        r = self.call(q)
        self.f.state["contexts"][0]["affiliations"] = self.f.state["contexts"][0]["affiliations"][:2]
        self.assertEqual(r, self.call(q))
    def test_foreign_approved_ref_cannot_be_used(self):
        rows = self.f.state["contexts"][0]["affiliations"]
        self.f.account_change["affiliations"] = [rows[-1]]
        self.blocked()
        self.assertEqual(self.call(request("list_affiliations"))["data"]["affiliations"], [])
    def test_empty_visible_projection_not_private_count(self):
        q = request("list_affiliations")
        self.f.policy_change["allowed_affiliations"] = []
        a = self.call(q)
        self.f.account_change["affiliations"] = []
        b = self.call(q)
        self.assertEqual(a, b)
        self.assertEqual(a["data"]["affiliations"], [])
    def test_repeated_and_revoked_no_cache(self):
        self.assertEqual(self.call(), self.call())
        self.f.policy_change["revoked"] = True
        self.blocked()
        self.blocked(request("list_affiliations"))
        self.f.policy_change.clear()
        self.assertEqual(self.call()["status"], "ok")
    def test_policy_denial_overrides_account_allow(self):
        self.f.policy_change["allowed"] = False
        self.blocked()
        self.assertNotIn("fixture-account", [x[0] for x in self.f.calls])
    def test_account_revoked(self):
        self.f.account_change["revoked"] = True
        self.blocked()
    def test_affiliation_revoked(self):
        self.f.state["contexts"][0]["affiliations"][0]["revoked"] = True
        self.blocked()
        self.assertEqual(self.call(request("list_affiliations"))["data"]["affiliations"], [{"affiliation_ref":"fictional-a-board"}])
    def test_ambiguous_identity_policy_and_owner(self):
        self.f.policy_change["ambiguous"] = True
        self.blocked()
        self.f.policy_change.clear()
        self.f.account_change["ambiguous"] = True
        self.blocked()
    def test_duplicate_affiliation_fail_closed(self):
        rows = self.f.state["contexts"][0]["affiliations"]
        rows.append(copy.deepcopy(rows[0]))
        rows[-1]["revoked"] = True
        self.blocked()
        self.blocked(request("list_affiliations"))
    def test_duplicate_functional_role_cannot_override_deny(self):
        mappings = self.f.state["contexts"][0]["affiliations"][0]["role_mappings"]
        mappings.append(dict(mappings[0], allowed=False))
        self.blocked()
    def test_two_visible_role_matches_are_ambiguous(self):
        rows = self.f.state["contexts"][0]["affiliations"]
        rows[1]["role_mappings"].append({"functional_role":"editor","native_role":"fictional-duplicate-role","allowed":True})
        self.blocked()
    def test_wrong_mapping_version(self):
        self.blocked(request(version="0.2.0"))
        self.f.state["contexts"][0]["affiliations"][0]["version"] = "0.2.0"
        self.blocked()
    def test_wrong_capture_version(self):
        self.assertEqual(self.blocked(request(source_version="2025-12-23"))["issues"][0]["code"], "source-unresolved")
        self.assertEqual(self.f.calls, [])
    def test_policy_scope_echo_mismatch(self):
        q = request()
        invalid = dict(q["payload"], request_id=q["request_id"], operation=q["operation"], simulation_only=True, scope="fictional-org-b")
        self.f.policy_change["binding"] = invalid
        self.blocked(q)
    def test_account_subject_echo_mismatch(self):
        q = request()
        invalid = dict(q["payload"], request_id=q["request_id"], operation=q["operation"], simulation_only=True, subject="fictional-other")
        self.f.account_change["binding"] = invalid
        self.blocked(q)
    def test_wrong_account_ref(self):
        self.f.account_change["account_ref"] = "fictional-orgo-b-account"
        self.blocked()
    def test_clock_expiry_and_future_issue(self):
        for change in ({"expires_at": 100}, {"issued_at": 101}, {"expires_at": 151}):
            with self.subTest(change=change):
                self.f.policy_change = change
                self.blocked()
    def test_expiry_during_lookup_and_reversed_clock(self):
        for times in ([100, 120], [100, 99]):
            self.f.clock_values = list(times)
            self.blocked()
    def test_revocation_or_grant_change_during_lookup(self):
        for change in ({"revoked":True}, {"allowed_affiliations":["fictional-a-board"]},
                       {"allowed_affiliations":["fictional-a-board","fictional-a-team","fictional-extra"]}):
            with self.subTest(change=change):
                self.f = FixturePorts()
                original = self.f.account
                def account_then_change(q):
                    answer = original(q)
                    self.f.policy_change = change
                    return answer
                self.blocked(ports=dict(self.f.ports(), **{"fixture-account":account_then_change}))
    def test_p015_wrong_status_correlation_native_or_evidence(self):
        for change in ({"request_id":"fictional-forged"}, {"status":"blocked"}, {"native_effect":True}, {"data":{}}, {"issues":[{"code":"forged","message":"fictional-hidden-role"}]}):
            with self.subTest(change=change):
                self.f.p015_change = change
                r = self.blocked()
                self.assertNotIn("fictional-hidden-role", str(r))
    def test_p015_exact_reference_version_and_digest(self):
        real = self.f.provenance
        for field, replacement in (("digest","a"*64), ("version","2026-12-22"), ("scope","fictional-org-b")):
            def wrong(q, field=field, replacement=replacement):
                a = real(q)
                a["data"]["reference"] = dict(a["data"]["reference"], **{field:replacement})
                return a
            self.blocked(ports=dict(self.f.ports(), P015=wrong))
    def test_p015_checks_all_selected_catalogue_members(self):
        self.call(request("list_affiliations", owner="koali-spaces.host-surfaces"))
        refs = [q["payload"]["reference"] for name,q in self.f.calls if name=="P015"]
        self.assertEqual(len(refs), 3)
        self.assertEqual({r["owner"] for r in refs}, {"konfid.policy-binding","koali-spaces.host-surfaces"})
        self.assertTrue(all(r["version"]=="2026-12-23" for r in refs))
    def test_all_required_ports(self):
        for op in mod.CONTRACT["operations"]:
            for name in self.f.ports():
                ports = self.f.ports()
                ports.pop(name)
                with self.subTest(op=op, port=name):
                    self.blocked(request(op), ports)
    def test_policy_bad_shape_and_receipt_spoof(self):
        for change in ({"allowed":1}, {"fixture_only":False}, {"allowed_affiliations":["fictional-a-team"]*2}, {"receipt":"fictional-native-receipt"}):
            self.f.policy_change = change
            self.blocked()
    def test_request_cannot_supply_authority_or_clock(self):
        for extra in ({"allowed":True}, {"account_ref":"fictional-a"}, {"now":100}, {"authority_granted":True}, {"native_effect":True}):
            q = request(**extra)
            self.assertEqual(self.call(q)["status"], "rejected")
        self.assertFalse(self.f.calls)
    def test_request_malformed_and_wrong_envelope(self):
        for q in (request(role=[]), request(scope=""), request(version="latest"), request(owner="unknown-capability"),
                  dict(request(), simulation_only=False), dict(request(), workstream="provenance"),
                  dict(request(), operation="unsupported"), dict(request(), payload={})):
            self.assertEqual(self.call(q)["status"],"rejected")
        self.assertFalse(self.f.calls)
    def test_missing_source_version(self):
        q = request()
        del q["payload"]["source_version"]
        self.assertEqual(self.call(q)["status"],"rejected")
    def test_oversize_and_deep_requests(self):
        for val in ("a"*17000, [[[[[[[[[[[[[[["x"]]]]]]]]]]]]]]]):
            self.assertEqual(self.call(request(role=val))["status"], "rejected")
        self.assertFalse(self.f.calls)
    def test_oversize_port_response(self):
        self.f.account_change["affiliations"] = [{"affiliation_ref":"fictional-a-team","private":"x"*270000}]
        self.blocked()
    def test_port_exception_sanitized(self):
        def failure(q):
            raise RuntimeError("fictional-hidden-affiliation")
        r = self.blocked(ports=dict(self.f.ports(), **{"fixture-account":failure}))
        self.assertNotIn("fictional-hidden-affiliation", str(r))
    def test_port_mutation_cannot_widen_expected_binding(self):
        q = request()
        saved = copy.deepcopy(q)
        def mutate(binding):
            binding["scope"] = "fictional-org-b"
            return self.f.policy(binding)
        self.blocked(q, dict(self.f.ports(), **{"fixture-policy":mutate}))
        self.assertEqual(q,saved)
    def test_no_owner_account_call_before_provenance_success(self):
        self.f.p015_change["status"] = "blocked"
        self.blocked()
        self.assertNotIn("fixture-account", [x[0] for x in self.f.calls])
    def test_fixture_pairs_replay(self):
        cases = load("fixture-cases.json")
        for case in cases:
            with self.subTest(case=case["name"]):
                f = FixturePorts()
                f.policy_change.update(case.get("policy_change", {}))
                f.account_change.update(case.get("account_change", {}))
                f.p015_change.update(case.get("p015_change", {}))
                ports=f.ports()
                for n in case.get("missing_ports",[]): ports.pop(n)
                q = load("request-"+case["name"]+".json")
                expected = load("result-"+case["name"]+".json")
                self.assertEqual(mod.run(q,ports),expected)

if __name__ == "__main__":
    unittest.main()
