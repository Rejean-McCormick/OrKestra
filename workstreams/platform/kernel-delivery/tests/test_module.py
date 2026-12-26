"""Fictional tests only. No sibling import or owner runtime."""
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch
import unittest
import sys
import json

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import module as m

FIX = HERE / "fixtures"
CASES = json.loads((FIX / "fictional-port-cases.json").read_text(encoding="utf-8"))["cases"]


def load(kind, name):
    return json.loads((FIX / f"{kind}-{name}.json").read_text(encoding="utf-8"))


def records(name):
    return deepcopy(CASES[name])


def ports_for(transcript, calls=None):
    """Closed exact query fixtures, not generic always-allow mocks."""
    def make(name, pairs):
        def callback(query):
            if calls is not None:
                calls.append((name, deepcopy(query)))
            for item in pairs:
                if m.exact(item["query"], query):
                    return deepcopy(item["response"])
            raise LookupError("unmatched fictional query")
        return callback
    return {name: make(name, pairs) for name, pairs in transcript.items()}


class Acceptance(unittest.TestCase):
    def run_case(self, name):
        out = m.run(load("request", name), ports_for(records(name)))
        self.assertEqual(out, load("result", name))
        self.assertTrue(m.valid(m.RESULT, out))
        self.assertIs(out["native_effect"], False)
        self.assertIs(out["simulation_only"], True)
        return out

    def blocked(self, out, code=None):
        self.assertEqual(out["status"], "blocked", out)
        self.assertEqual(out["data"], {})
        self.assertIs(out["native_effect"], False)
        if code:
            self.assertEqual(out["issues"][0]["code"], code)
        self.assertNotIn("PRIVATE-SECRET", json.dumps(out))

    def test_all_fixture_pairs(self):
        for name in CASES:
            with self.subTest(name=name):
                self.run_case(name)

    def test_direct_owner_exchange(self):
        for name in ("prepare_envelope", "impact", "reconsideration"):
            plan = self.run_case(name)["data"]["candidate_envelope"]
            self.assertEqual(set((plan["route"]["sender"], plan["route"]["receiver"])), {"orgo", "konnaxion"})
            self.assertIsNone(plan["route"]["relay"])
            self.assertIs(plan["route"]["external_connector_active"], False)
            self.assertEqual(plan["native_handoff_state"], "blocked")
            self.assertNotIn("specversion", plan)
            self.assertNotIn("authority", plan)
            self.assertNotIn("data", plan)
            self.assertIs(plan["sent"], False)

    def test_unadopted_even_schema_valid(self):
        r = load("request", "unadopted")
        s = m.CONTRACT["known_profiles"][r["payload"]["profile"]["id"]]
        self.assertTrue(m.valid(m.load_schema(s["local_schema"], s["payload_sha256"]), r["payload"]["data"]))
        self.blocked(self.run_case("unadopted"), "profile-unadopted")

    def test_no_external_connector_even_with_matching_ports(self):
        r = load("request", "prepare_envelope")
        r["payload"]["profile"]["external"] = True
        calls = []
        self.blocked(m.run(r, ports_for(records("prepare_envelope"), calls)), "external-connection-unavailable")
        self.assertEqual(calls, [])

    def test_external_as_internal_rejected(self):
        r = load("request", "prepare_envelope")
        r["payload"]["profile"]["receiver"] = "daat"
        self.blocked(m.run(r, {}), "external-connection-unavailable")

    def test_required_governance_authority_and_artifact_not_fabricated(self):
        p = self.run_case("prepare_envelope")["data"]["candidate_envelope"]
        self.assertTrue(p["authority_required"])
        self.assertEqual(p["required_artifact_keys"], ["decision_record"])
        self.assertFalse("artifact_refs" in p)

    def test_repeat_and_no_dispatch(self):
        r = load("request", "prepare_envelope")
        calls = []
        ports = ports_for(records("prepare_envelope"), calls)
        ports["send"] = lambda _: self.fail("never dispatch")
        ports["daat"] = lambda _: self.fail("never activate")
        out = m.run(r, ports)
        self.assertEqual(out["status"], "ok")
        n = len(calls)
        self.assertEqual(out, m.run(r, ports))
        self.assertEqual(len(calls), 2*n)
        self.assertEqual(n, 10)

    def test_idempotency_key_stable_request_id(self):
        r = load("request", "prepare_envelope")
        a = m.proposed(r["payload"], r["operation"], r["request_id"])
        b = m.proposed(r["payload"], r["operation"], "fictional-other")
        self.assertEqual(a["idempotency_key"], b["idempotency_key"])
        self.assertEqual(a["proposal_digest"], b["proposal_digest"])

    def test_key_scoped_even_same_role(self):
        r = load("request", "prepare_envelope")
        p = r["payload"]
        a = m.proposed(p, r["operation"], r["request_id"])
        p["scope"] = p["intent"]["scope"] = "fictional-org-b"
        b = m.proposed(p, r["operation"], r["request_id"])
        self.assertNotEqual(a["idempotency_key"], b["idempotency_key"])
        self.blocked(m.run(r, ports_for(records("prepare_envelope"))))

    def test_content_change_same_key_different_digest(self):
        r = load("request", "prepare_envelope")
        p = r["payload"]
        a = m.proposed(p, r["operation"], r["request_id"])
        p["data"]["decision_revision"] = "fictional-revision-002"
        p["intent"]["data_digest"] = m.fingerprint(p["data"])
        b = m.proposed(p, r["operation"], r["request_id"])
        self.assertEqual(a["idempotency_key"], b["idempotency_key"])
        self.assertNotEqual(a["proposal_digest"], b["proposal_digest"])
        self.blocked(self.run_case("intent-conflict"), "intent-conflict")

    def test_all_retry_outcomes_no_replay(self):
        for name in ("retry_intent", "retry-succeeded", "retry-not-executed"):
            out = self.run_case(name)
            self.assertTrue(out["data"]["reconcile_with_owner"])
            self.assertIs(out["data"]["retry_allowed"], False)
            self.assertIs(out["data"]["dispatch_performed"], False)

    def test_missing_prior_proposal(self):
        self.blocked(self.run_case("history-missing"), "receipt-unavailable")

    def test_profile_direction_mismatch(self):
        r = load("request", "prepare_envelope")
        r["payload"]["profile"].update(sender="orgo", receiver="konnaxion")
        self.blocked(m.run(r, {}), "profile-pin-mismatch")

    def test_unknown_profile(self):
        r = load("request", "prepare_envelope")
        r["payload"]["profile"]["id"] = "fictional-unknown"
        self.blocked(m.run(r, {}), "profile-unavailable")

    def test_wrong_payload_schema_pin(self):
        r = load("request", "prepare_envelope")
        r["payload"]["profile"]["payload_schema_digest"] = "1"*64
        self.blocked(m.run(r, {}), "profile-pin-mismatch")

    def test_native_schema_invalid(self):
        r = load("request", "prepare_envelope")
        r["payload"]["data"] = {"arbitrary": "fictional"}
        r["payload"]["intent"]["data_digest"] = m.fingerprint(r["payload"]["data"])
        out = m.run(r, {})
        self.assertEqual(out["status"], "rejected")
        self.assertEqual(out["issues"][0]["code"], "profile-payload-invalid")

    def test_open_native_scope_cannot_cross_local_scope(self):
        r = load("request", "prepare_envelope")
        r["payload"]["data"]["execution_scope"] = {"scope": "fictional-org-b"}
        r["payload"]["intent"]["data_digest"] = m.fingerprint(r["payload"]["data"])
        self.blocked(m.run(r, {}), "scope-unavailable")

    def test_wrong_identity_version(self):
        r = load("request", "prepare_envelope")
        r["payload"]["identity_version"] = "2.0.0"
        self.blocked(m.run(r, {}), "source-version-unavailable")

    def test_missing_each_port(self):
        for name in ("P008","P009","P015","fixture-bilateral","fixture-intent-history"):
            with self.subTest(name=name):
                p = records("prepare_envelope")
                p.pop(name)
                self.blocked(m.run(load("request", "prepare_envelope"), ports_for(p)), "port-unavailable")

    def test_missing_receipt_port(self):
        p = records("verify_receipt")
        p.pop("fixture-receipt")
        self.blocked(m.run(load("request", "verify_receipt"), ports_for(p)), "port-unavailable")

    def test_dependency_response_correlation(self):
        for name in ("P008","P009","P015"):
            with self.subTest(name=name):
                p = records("prepare_envelope")
                p[name][0]["response"]["request_id"] = "fictional-unrelated"
                self.blocked(m.run(load("request", "prepare_envelope"), ports_for(p)))

    def test_source_projection_drift(self):
        p = records("prepare_envelope")
        p["P015"][0]["response"]["data"]["reference"]["digest"] = "0"*64
        self.blocked(m.run(load("request", "prepare_envelope"), ports_for(p)))

    def test_second_owner_denial(self):
        self.blocked(self.run_case("policy-denied"))

    def test_wrong_owner_identity(self):
        p = records("prepare_envelope")
        p["P008"][0]["response"]["data"]["owner"] = "orgo.operational-work"
        self.blocked(m.run(load("request", "prepare_envelope"), ports_for(p)))

    def test_policy_cannot_upgrade_native(self):
        p = records("prepare_envelope")
        p["P009"][0]["response"]["data"]["native_action_approved"] = True
        self.blocked(m.run(load("request", "prepare_envelope"), ports_for(p)))

    def test_fixture_bilateral_not_native_adoption(self):
        self.blocked(self.run_case("bilateral-denied"), "profile-unadopted")
        p = records("prepare_envelope")
        p["fixture-bilateral"][0]["response"]["native_adopted"] = True
        self.blocked(m.run(load("request", "prepare_envelope"), ports_for(p)))

    def test_binding_echo_required(self):
        p = records("prepare_envelope")
        p["fixture-bilateral"][0]["response"]["binding"]["scope"] = "fictional-org-b"
        self.blocked(m.run(load("request", "prepare_envelope"), ports_for(p)))

    def test_port_error_not_disclosed(self):
        p = ports_for(records("prepare_envelope"))
        def fail(_): raise m.Stop("PRIVATE-SECRET", "ok")
        p["P015"] = fail
        self.blocked(m.run(load("request", "prepare_envelope"), p))

    def test_port_extra_metadata_rejected(self):
        p = records("prepare_envelope")
        p["P008"][0]["response"]["data"]["private"] = "PRIVATE-SECRET"
        self.blocked(m.run(load("request", "prepare_envelope"), ports_for(p)))

    def test_mutating_port_cannot_mutate_request(self):
        r = load("request", "prepare_envelope")
        original = deepcopy(r)
        p = ports_for(records("prepare_envelope"))
        inner = p["P015"]
        def edit(q):
            ans = inner(q)
            q["payload"]["scope"] = "fictional-org-b"
            return ans
        p["P015"] = edit
        self.assertEqual(m.run(r, p), load("result", "prepare_envelope"))
        self.assertEqual(r, original)

    def test_receipt_scope_even_if_digest_matches(self):
        r = load("request", "verify_receipt")
        p = records("verify_receipt")
        item = p["fixture-receipt"][0]
        item["response"]["receipt"]["source"]["organization"] = "fictional-org-b"
        rd = m.fingerprint(item["response"]["receipt"])
        r["payload"]["receipt_ref"]["digest"] = rd
        item["response"]["receipt_ref"]["digest"] = rd
        item["query"]["receipt_ref"]["digest"] = rd
        self.blocked(m.run(r, ports_for(p)), "receipt-mismatch")

    def test_receipt_effect_binding_even_if_digest_matches(self):
        r = load("request", "verify_receipt")
        p = records("verify_receipt")
        item = p["fixture-receipt"][0]
        item["response"]["receipt"]["data"]["proposal_digest"] = "0"*64
        rd = m.fingerprint(item["response"]["receipt"])
        r["payload"]["receipt_ref"]["digest"] = rd
        item["response"]["receipt_ref"]["digest"] = rd
        item["query"]["receipt_ref"]["digest"] = rd
        self.blocked(m.run(r, ports_for(p)), "receipt-mismatch")

    def test_receipt_state_from_request_rejected(self):
        r = load("request", "verify_receipt")
        r["payload"]["receipt_ref"]["state"] = "accepted"
        self.assertEqual(m.run(r, {})["status"], "rejected")

    def test_native_mode_rejected(self):
        r = load("request", "prepare_envelope")
        r["simulation_only"] = False
        self.assertEqual(m.run(r, {})["status"], "rejected")

    def test_oversized_and_cyclic(self):
        r = load("request", "prepare_envelope")
        r["payload"]["data"]["large"] = "x"*33000
        self.assertEqual(m.run(r, {})["status"], "rejected")
        r["payload"]["data"]["large"] = r
        self.assertEqual(m.run(r, {})["status"], "rejected")

    def test_nonfinite(self):
        r = load("request", "prepare_envelope")
        r["payload"]["data"]["nan"] = float("nan")
        self.assertEqual(m.run(r, {})["status"], "rejected")

    def test_unknown_operation(self):
        r = load("request", "prepare_envelope")
        r["operation"] = "dispatch"
        self.assertEqual(m.run(r, {})["status"], "rejected")

    def test_pin_drift(self):
        r = load("request", "prepare_envelope")
        with patch.object(m, "CONTRACT", deepcopy(m.CONTRACT)):
            m.CONTRACT["predecessor_pins"]["P009"]["contract_sha256"] = "1"*64
            self.blocked(m.run(r, {}), "predecessor-pin-mismatch")
        with patch.object(m, "CONTRACT", deepcopy(m.CONTRACT)):
            m.CONTRACT["frozen_pins"]["library/ecosystem/catalog.json"] = "1"*64
            self.blocked(m.run(r, {}), "source-pin-mismatch")

    def test_local_schema_pin_drift(self):
        r = load("request", "prepare_envelope")
        with patch.object(m, "CONTRACT", deepcopy(m.CONTRACT)):
            m.CONTRACT["known_profiles"][r["payload"]["profile"]["id"]]["local_schema"] = "fixtures/missing.json"
            self.blocked(m.run(r, {}), "schema-pin-mismatch")


if __name__ == "__main__":
    unittest.main()
