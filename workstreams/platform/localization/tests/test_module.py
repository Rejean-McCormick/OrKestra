"""Explicit fictional fixture adapters; never call native owners or sibling modules."""
import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("localization_candidate", ROOT / "module.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def read(name):
    return json.loads((ROOT / "fixtures" / (name + ".json")).read_text(encoding="utf-8"))


def grant(query):
    return {**query, "allowed": True, "native_effect": False, "qualification": "fixture_only"}


def fresh_ports():
    return {name: grant for name in mod.C["ports"]}


def redigest(row):
    row["digest"] = mod.record_digest(row)
    return row


class ModuleTests(unittest.TestCase):
    def check_failure(self, request, code, status="blocked", ports=None):
        result = mod.run(request, fresh_ports() if ports is None else ports)
        self.assertEqual((result["status"], result["issues"][0]["code"]), (status, code))
        self.assertEqual(result["data"], {})
        self.assertFalse(result["native_effect"])
        self.assertTrue(result["simulation_only"])
        self.assertEqual(result["request_id"], request["request_id"])

    def test_fixture_pairs_and_repeatability(self):
        for path in sorted((ROOT / "fixtures").glob("request-*.json")):
            with self.subTest(path=path.name):
                name = path.stem.removeprefix("request-")
                r = read(path.stem)
                expected = read("result-" + name)
                original = copy.deepcopy(r)
                self.assertEqual(mod.run(r, fresh_ports()), expected)
                self.assertEqual(mod.run(r, fresh_ports()), expected)
                self.assertEqual(r, original)
                blocked = ROOT / "fixtures" / ("result-" + name + "-blocked.json")
                if blocked.exists():
                    self.assertEqual(mod.run(r, {}), json.loads(blocked.read_text()))

    def test_missing_each_required_port(self):
        r = read("request-register_translation")
        for name in ("fixture-authority", "P009", "P015"):
            with self.subTest(name=name):
                ports = fresh_ports()
                del ports[name]
                self.check_failure(r, "port-unavailable", ports=ports)

    def test_denied_and_wrong_scope(self):
        r = read("request-resolve_locale-exact")
        for name in ("fixture-authority", "P009", "P015"):
            for field, value, code in (("allowed", False, "port-denied-or-unqualified"),
                                       ("scope", "other", "port-proof-mismatch"),
                                       ("version", "0.2.0", "port-proof-mismatch"),
                                       ("request_id", "wrong", "port-proof-mismatch"),
                                       ("payload_digest", "a"*64, "port-proof-mismatch"),
                                       ("source", {}, "port-proof-mismatch"),
                                       ("qualification", "native", "port-denied-or-unqualified"),
                                       ("native_effect", True, "port-denied-or-unqualified")):
                with self.subTest(name=name, field=field):
                    ports = fresh_ports()
                    ports[name] = lambda q: {**grant(q), field: value}
                    self.check_failure(r, code, ports=ports)

    def test_authority_before_other_ports(self):
        r = read("request-resolve_locale")
        calls = []
        ports = dict.fromkeys(mod.C["ports"], lambda q: calls.append(q) or grant(q))
        ports["fixture-authority"] = lambda q: {**grant(q), "allowed": False}
        self.check_failure(r, "port-denied-or-unqualified", ports=ports)
        self.assertEqual(calls, [])

    def test_cross_scope_no_disclosure(self):
        r = read("request-resolve_locale")
        row = r["payload"]["records"][0]
        row["scope"] = "fictional-other"
        row["label"] = "Synthetic hidden label"
        redigest(row)
        self.check_failure(r, "reference-unavailable")
        self.assertNotIn("Synthetic hidden label", json.dumps(mod.run(r, fresh_ports())))

    def test_wrong_source_version_and_digest(self):
        r = read("request-resolve_locale")
        r["payload"]["source"]["version"] = "0.2.0"
        self.check_failure(r, "source-pin-mismatch")
        r = read("request-resolve_locale")
        r["payload"]["source"]["digest"] = "f"*64
        self.check_failure(r, "source-pin-mismatch")

    def test_tampered_label_digest(self):
        r = read("request-register_translation")
        r["payload"]["translation"]["label"] = "Changed but not repinned"
        self.check_failure(r, "record-digest-mismatch", "rejected")

    def test_invalid_label(self):
        r = read("request-register_translation")
        r["payload"]["translation"]["label"] = " "
        redigest(r["payload"]["translation"])
        self.check_failure(r, "invalid-label", "rejected")

    def test_ambiguous_records(self):
        r = read("request-resolve_locale")
        r["payload"]["records"] *= 2
        self.check_failure(r, "ambiguous-translation", "rejected")

    def test_order_independent_selection_and_fallback_explicit(self):
        r = read("request-resolve_locale-exact")
        expected = mod.run(r, fresh_ports())["data"]
        r["payload"]["records"].reverse()
        self.assertEqual(mod.run(r, fresh_ports())["data"], expected)
        r["payload"]["locale"] = "fr-CA"
        out = mod.run(r, fresh_ports())["data"]
        self.assertEqual((out["coverage"], out["resolved_locale"]), ("fallback", "en"))
        r["payload"]["fallback"] = None
        self.assertEqual(mod.run(r, fresh_ports())["data"]["coverage"], "missing")

    def test_no_guess_for_other_id(self):
        r = read("request-resolve_locale-exact")
        r["payload"]["id"] = "role-b"
        out = mod.run(r, fresh_ports())["data"]
        self.assertEqual((out["stable_id"], out["coverage"], out["label"]), ("role-b", "missing", None))

    def test_invalid_envelopes_and_bounded_shapes(self):
        r = read("request-register_translation")
        for patch in ({"simulation_only": False}, {"format": "wrong"}, {"workstream": "wrong"}, {"extra": 1}):
            self.check_failure({**r, **patch}, "invalid-envelope", "rejected")
        self.check_failure({**r, "operation": "activate_runtime_set"}, "unknown-operation", "rejected")
        bad = copy.deepcopy(r)
        bad["payload"]["translation"]["locale"] = "FR"
        self.check_failure(bad, "invalid-payload", "rejected")
        bad = copy.deepcopy(r)
        bad["payload"]["translation"]["extra"] = "invalid"
        self.check_failure(bad, "invalid-payload", "rejected")
        bad = read("request-resolve_locale")
        bad["payload"]["records"] = [bad["payload"]["records"][0]] * 1001
        self.assertEqual(mod.run(bad, fresh_ports())["status"], "rejected")
        bad = read("request-register_translation")
        bad["payload"]["translation"]["label"] = "x" * 1_000_001
        self.check_failure(bad, "input-too-large", "rejected")

    def test_stale_compare_and_swap(self):
        r = read("request-register_translation-revise")
        r["payload"]["expected_digest"] = "a"*64
        self.check_failure(r, "revision-conflict")
        r = read("request-register_translation-revise")
        r["payload"]["translation"]["revision"] = 5
        redigest(r["payload"]["translation"])
        self.check_failure(r, "invalid-successor", "rejected")

    def test_diff_cannot_change_identity(self):
        r = read("request-diff_translation")
        r["payload"]["new"]["id"] = "another"
        redigest(r["payload"]["new"])
        self.check_failure(r, "identity-change", "rejected")
        r = read("request-diff_translation")
        r["payload"]["new"]["locale"] = "fr"
        redigest(r["payload"]["new"])
        self.check_failure(r, "identity-change", "rejected")

    def test_diff_identical_and_wrong_predecessor(self):
        r = read("request-diff_translation")
        r["payload"]["new"] = copy.deepcopy(r["payload"]["old"])
        self.assertFalse(mod.run(r, fresh_ports())["data"]["changed"])
        r = read("request-diff_translation")
        r["payload"]["new"]["previous_digest"] = "b"*64
        redigest(r["payload"]["new"])
        self.check_failure(r, "invalid-successor", "rejected")

    def test_owner_projection_requires_exact_fixture_proof(self):
        r = read("request-register_translation-projection")
        ports = fresh_ports()
        del ports["owner-projection"]
        self.check_failure(r, "port-unavailable", ports=ports)
        ports["owner-projection"] = lambda q: {**grant(q), "projection": {}}
        self.check_failure(r, "port-proof-mismatch", ports=ports)
        ports["owner-projection"] = lambda q: {**grant(q), "allowed": False}
        self.check_failure(r, "port-denied-or-unqualified", ports=ports)

    def test_owner_projection_wrong_evidence_or_unsupported_activation(self):
        r = read("request-register_translation-projection")
        r["payload"]["translation"]["projection"]["evidence_sha256"] = "f"*64
        redigest(r["payload"]["translation"])
        self.check_failure(r, "projection-pin-mismatch")
        r = read("request-register_translation-projection")
        r["payload"]["translation"]["projection"]["capability_id"] = "semantik-runtime-orchestrator.runtime-set-release"
        redigest(r["payload"]["translation"])
        self.check_failure(r, "projection-unsupported")

    def test_owner_projection_resolution_denied(self):
        seed = read("request-register_translation-projection")
        r = read("request-resolve_locale")
        r["payload"]["records"] = [seed["payload"]["translation"]]
        ports = fresh_ports()
        ports["owner-projection"] = lambda q: {**grant(q), "allowed": False}
        self.check_failure(r, "port-denied-or-unqualified", ports=ports)

    def test_adapter_exception_controlled(self):
        def broken(q):
            raise RuntimeError("private detail")
        r = read("request-resolve_locale")
        ports = fresh_ports()
        ports["P015"] = broken
        self.check_failure(r, "controlled-error", "error", ports)
        self.assertNotIn("private detail", json.dumps(mod.run(r, ports)))

    def test_adapter_does_not_mutate_request(self):
        r = read("request-register_translation")
        original = copy.deepcopy(r)
        def mutate(q):
            q["source"]["version"] = "tampered"
            return grant(q)
        ports = fresh_ports()
        ports["P015"] = mutate
        self.check_failure(r, "port-proof-mismatch", ports=ports)
        self.assertEqual(r, original)


if __name__ == "__main__":
    unittest.main()
