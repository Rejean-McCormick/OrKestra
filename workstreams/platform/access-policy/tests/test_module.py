"""Repeatable fictional ports; not owner adapters or real grants."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import unittest
from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("p009_candidate", HERE / "module.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def load(name):
    return json.loads((HERE / "fixtures" / name).read_text(encoding="utf-8"))


def request(operation="authorize_read", **changes):
    p = copy.deepcopy(load("fictional-policy-scenario.json")["payloads"][operation])
    p.update(changes)
    return m.envelope("access-policy", operation, "fictional-p009-" + operation, p)


def result(q, data):
    return {"format": "orkestra.workstream-result/1.0", "workstream": q["workstream"],
            "operation": q["operation"], "request_id": q["request_id"], "status": "ok",
            "data": data, "issues": [], "simulation_only": True, "native_effect": False}


class FictionalPorts:
    """Fixed scenario records; never authorize merely by echoing an arbitrary query."""
    def __init__(self):
        self.case = load("fictional-policy-scenario.json")
        self.calls = []
        self.state_calls = 0
        self.patch = {}
        self.state_patch = {}
        self.last_state_patch = {}
        self.identity_patch = {}
        self.source_patch = {}
        self.allowed_fields = None
        self.ports = {"P008": self.identity, "P015": self.source,
                      "fixture-policy-state": self.state, "fixture-policy": self.policy}

    def identity(self, q):
        self.calls.append("P008")
        record = self.case["identity"]
        if q["payload"] != record["request"]:
            return None
        r = result(q, copy.deepcopy(record["result"]))
        r.update(copy.deepcopy(self.identity_patch))
        return r

    def source(self, q):
        self.calls.append("P015")
        # Explicit immutable reference cases from fixture, not a grant.
        for p in self.case["references"]:
            if q["payload"] == p:
                r = result(q, {"reference": copy.deepcopy(p["reference"]),
                               "evidence_level": "pinned-catalogue-member-reference-only"})
                r.update(copy.deepcopy(self.source_patch))
                return r
        return None

    def matches(self, binding):
        expected = self.case["bindings"].get(binding.get("operation"))
        return expected == binding

    def state(self, binding):
        self.calls.append("state")
        self.state_calls += 1
        if not self.matches(binding):
            return None
        data = {"fixture_only": True, "binding": copy.deepcopy(binding), **self.case["state"]}
        data.update(copy.deepcopy(self.state_patch))
        if self.state_calls % 2 == 0:
            data.update(copy.deepcopy(self.last_state_patch))
        return data

    def policy(self, binding):
        self.calls.append("policy")
        if not self.matches(binding):
            return None
        data = {"fixture_only": True, "binding": copy.deepcopy(binding), **self.case["receipt"]}
        data["allowed_fields"] = ([] if binding["operation"] == "authorize_action_intent"
                                  else ["title", "state"])
        if self.allowed_fields is not None:
            data["allowed_fields"] = self.allowed_fields
        data.update(copy.deepcopy(self.patch))
        return data


class Tests(unittest.TestCase):
    def setUp(self):
        self.f = FictionalPorts()

    def run_case(self, q=None):
        q = q if q is not None else request()
        r = m.run(q, self.f.ports)
        self.assertTrue(Draft202012Validator(m.RESULT).is_valid(r), r)
        self.assertEqual(r["request_id"], q["request_id"])
        self.assertIs(r["native_effect"], False)
        self.assertIs(r["simulation_only"], True)
        return r

    def blocked(self, q=None, status="blocked"):
        r = self.run_case(q)
        self.assertEqual(r["status"], status, r)
        self.assertEqual(r["data"], {})
        text = json.dumps(r)
        for private in ["PRIVATE-SECRET", "private_count", "private_label", "fictional-orgo-a-account"]:
            self.assertNotIn(private, text)
        return r

    def test_read_minimal(self):
        r = self.run_case()
        self.assertEqual(r["status"], "ok")
        self.assertEqual(r["data"]["view"], {"title": "Fictional draft", "state": "draft"})
        self.assertEqual(self.f.calls, ["P008", "P015", "P015", "state", "policy", "state"])

    def test_redact_projection(self):
        r = self.run_case(request("redact_projection"))
        self.assertEqual(r["status"], "ok")
        self.assertEqual(set(r["data"]["view"]), {"title", "state"})

    def test_action_only_intent(self):
        r = self.run_case(request("authorize_action_intent"))
        self.assertEqual(r["status"], "ok")
        self.assertEqual(r["data"]["view"], {})
        self.assertIs(r["data"]["native_action_approved"], False)
        self.assertEqual(r["data"]["native_handoff_state"], "blocked")
        self.assertEqual(r["data"]["native_qualification"], "unresolved")

    def test_repeat_no_cache(self):
        a = self.run_case()
        b = self.run_case()
        self.assertEqual(a, b)
        self.assertEqual(self.f.calls.count("policy"), 2)

    def test_revocation_after_prior_success(self):
        self.assertEqual(self.run_case()["status"], "ok")
        self.f.state_patch["revoked"] = True
        self.blocked()
        self.assertEqual(self.f.calls.count("policy"), 1)

    def test_revocation_after_receipt(self):
        self.f.last_state_patch["revoked"] = True
        self.blocked()

    def test_policy_epoch_drift(self):
        self.f.last_state_patch["grant_epoch"] = 8
        self.blocked()

    def test_policy_digest_drift(self):
        self.f.last_state_patch["policy_digest"] = "f"*64
        self.blocked()

    def test_policy_version_drift(self):
        self.f.last_state_patch["policy_revision"] = "0.2.0"
        self.blocked()

    def test_stale_receipt_epoch(self):
        self.f.patch["grant_epoch"] = 6
        self.blocked()

    def test_stale_receipt_policy_version(self):
        self.f.patch["policy_revision"] = "0.0.1"
        self.blocked()

    def test_stale_receipt_policy_digest(self):
        self.f.patch["policy_digest"] = "e"*64
        self.blocked()

    def test_expired_at_boundary(self):
        self.f.last_state_patch["now"] = self.f.case["receipt"]["expires_at"]
        self.blocked()

    def test_ttl_excess(self):
        self.f.patch["expires_at"] = self.f.case["receipt"]["issued_at"] + 61
        self.blocked()

    def test_future_receipt(self):
        self.f.patch["issued_at"] = self.f.case["state"]["now"] + 1
        self.blocked()

    def test_clock_backwards(self):
        self.f.last_state_patch["now"] = self.f.case["state"]["now"] - 1
        self.blocked()

    def test_denied(self):
        self.f.patch["decision"] = "deny"
        self.blocked()

    def test_unknown(self):
        self.f.patch["decision"] = "unknown"
        self.blocked()

    def test_revoked_receipt(self):
        self.f.patch["revoked"] = True
        self.blocked()

    def test_unknown_obligation(self):
        self.f.patch["obligations"] = ["audit-pending"]
        self.blocked()

    def test_hidden_field_not_schema(self):
        self.f.allowed_fields = ["title", "private_count"]
        self.blocked()

    def test_duplicate_allowed_field(self):
        self.f.allowed_fields = ["title", "title"]
        self.blocked()

    def test_allowed_subset(self):
        self.f.allowed_fields = ["state"]
        self.assertEqual(self.run_case()["data"]["view"], {"state": "draft"})

    def test_zero_disclosed_fields(self):
        self.f.allowed_fields = []
        self.assertEqual(self.run_case()["data"]["view"], {})

    def test_action_cannot_disclose_fields(self):
        self.f.allowed_fields = ["title"]
        self.blocked(request("authorize_action_intent"))

    def test_mismatched_scope(self):
        self.blocked(request(scope="fictional-org-b"))

    def test_wrong_subject(self):
        self.blocked(request(subject="fictional-stranger"))

    def test_role_not_grant(self):
        self.blocked(request(role="administrator"))

    def test_wrong_owner(self):
        self.blocked(request(owner="konnaxion.civic-context"))

    def test_unsupported_owner(self):
        self.blocked(request(owner="kor.mobile-projection"))
        self.assertEqual(self.f.calls, [])

    def test_wrong_resource(self):
        self.blocked(request(resource="fictional-unknown"))

    def test_wrong_version(self):
        self.blocked(request(version="0.2.0"))

    def test_wrong_resource_digest(self):
        self.blocked(request(resource_digest="0"*64))

    def test_wrong_identity_version(self):
        self.blocked(request(identity_version="0.2.0"))

    def test_wrong_source_version(self):
        self.blocked(request(source_version="2026-12-22"))

    def test_changed_projection(self):
        self.blocked(request(projection={"title": "PRIVATE-SECRET"}))

    def test_action_wrong_intent(self):
        self.blocked(request("authorize_action_intent", intent="different-intent"))

    def test_malformed_payload(self):
        self.blocked(request(version=12), "rejected")

    def test_request_clock_not_authority(self):
        self.blocked(request(now=1), "rejected")

    def test_request_grant_not_authority(self):
        self.blocked(request(allowed=True), "rejected")

    def test_action_nonempty_projection(self):
        self.blocked(request("authorize_action_intent", projection={"title": "draft"}), "rejected")

    def test_wrong_dependency_correlation(self):
        self.f.identity_patch["request_id"] = "different"
        self.blocked()

    def test_wrong_source_result(self):
        self.f.source_patch["data"] = {"reference": {}, "evidence_level": "pinned-catalogue-member-reference-only"}
        self.blocked()

    def test_claimed_authority_is_not_mapping(self):
        self.f.identity_patch["data"] = {**self.f.case["identity"]["result"], "authority_granted": True}
        self.blocked()

    def test_receipt_binding_drift(self):
        b = copy.deepcopy(self.f.case["bindings"]["authorize_read"])
        b["scope"] = "fictional-org-b"
        self.f.patch["binding"] = b
        self.blocked()

    def test_nonfixture_receipt(self):
        self.f.patch["fixture_only"] = False
        self.blocked()

    def test_extra_receipt_fields(self):
        self.f.patch["native_action_approved"] = True
        self.blocked()

    def test_missing_ports(self):
        for port in ("P008", "P015", "fixture-policy", "fixture-policy-state"):
            with self.subTest(port=port):
                self.f = FictionalPorts()
                del self.f.ports[port]
                self.blocked()

    def test_port_exception_sanitized(self):
        def bad(_):
            raise RuntimeError("PRIVATE-SECRET")
        self.f.ports["fixture-policy"] = bad
        self.blocked()

    def test_no_live_mode(self):
        q = request()
        q["simulation_only"] = False
        self.blocked(q, "rejected")

    def test_over_budget(self):
        self.blocked(request(projection={"title": "x"*17000}), "rejected")

    def test_nonfinite_projection(self):
        self.blocked(request(projection={"title": float("nan")}), "rejected")

    def test_noninteger_clock(self):
        self.f.state_patch["now"] = 100.0
        self.blocked()

    def test_noninteger_receipt_timestamp(self):
        self.f.patch["issued_at"] = 95.0
        self.blocked()

    def test_schema_minimal_invalid_allowed_value(self):
        # Local test-only fixed scenario extension for a malformed, digest-bound value.
        q = request(projection={"title": {"nested": "PRIVATE-SECRET"}, "state": "draft"})
        self.f.case["bindings"]["authorize_read"]["payload_sha256"] = hashlib.sha256(
            m.encoded(q["payload"], 16384)).hexdigest()
        self.blocked(q)

    def test_unapproved_nested_value_hidden(self):
        r = self.run_case()
        self.assertNotIn("PRIVATE-SECRET", json.dumps(r))
        self.assertNotIn("nested", r["data"]["view"])

    def test_receipt_wrong_account(self):
        b = copy.deepcopy(self.f.case["bindings"]["authorize_read"])
        b["account_ref"] = "fictional-other-account"
        self.f.patch["binding"] = b
        self.blocked()

    def test_callback_mutation_isolated(self):
        before = self.f.ports["fixture-policy"]
        def changed(q):
            r = before(q)
            q["scope"] = "fictional-mutated"
            return r
        self.f.ports["fixture-policy"] = changed
        self.assertEqual(self.run_case()["status"], "ok")

    def test_no_input_mutation(self):
        q = request()
        original = copy.deepcopy(q)
        self.run_case(q)
        self.assertEqual(q, original)

    def test_pinned_predecessor_and_catalogue_bytes(self):
        m.verify_pins()

    def test_fixture_pairs_replay(self):
        for case in load("fixture-cases.json"):
            with self.subTest(case=case["name"]):
                self.f = FictionalPorts()
                for port in case.get("missing_ports", []):
                    del self.f.ports[port]
                self.f.patch.update(case.get("receipt_patch", {}))
                self.f.state_patch.update(case.get("state_patch", {}))
                self.f.last_state_patch.update(case.get("last_state_patch", {}))
                actual = self.run_case(load("request-"+case["name"]+".json"))
                self.assertEqual(actual, load("result-"+case["name"]+".json"))

if __name__ == "__main__":
    unittest.main()
