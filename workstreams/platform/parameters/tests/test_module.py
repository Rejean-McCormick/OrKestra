"""Executable fictional P005 acceptance tests. No network or sibling module imports."""
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import unittest
from jsonschema import Draft202012Validator
from orkestra.core import schema

DIR = Path(__file__).resolve().parents[1]
FIX = DIR / "fixtures"
spec = importlib.util.spec_from_file_location("p005_under_test", DIR / "module.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def read(name):
    return json.loads((FIX / name).read_text(encoding="utf-8"))


class FixturePorts:
    """Fixed fictional reference snapshot; echoes query only for correlation."""
    def __init__(self, variant="normal", mode="normal"):
        self.data = read("fixture-port-data.json")
        assert self.data["fictional"] is True
        self.variant = deepcopy(self.data["variants"][variant])
        self.mode = mode
        self.calls = []
        self.overrides = {}

    def reply(self, name, q):
        self.calls.append((name, deepcopy(q)))
        allowed = (q["scope"] == self.data["scope"] and
                   q["subject"] == self.data["subject"] and
                   q["recipe_id"] == self.variant["mapping"]["recipe_id"] and
                   q["form_id"] == self.variant["mapping"]["form_id"] and
                   q["operation"] in mod.CONTRACT["operations"])
        revoked = self.mode == "revoked" and name == "fixture-authority"
        if self.mode == "projection-denied" and name == "P024":
            allowed = False
        reply = {"query": deepcopy(q), "fixture_only": True, "simulation_only": True,
                 "native_effect": False, "allowed": allowed, "revoked": revoked}
        if not allowed or revoked:
            return reply
        if name == "fixture-authority":
            reply["allowed_field_ids"] = list(self.variant["allowed_field_ids"])
            reply["mapping_version"] = self.variant["mapping"]["version"]
            reply["mapping_digest"] = self.variant["mapping_digest"]
            if self.mode == "field-denied":
                reply["allowed_field_ids"].remove("station_count")
        elif name == "P001":
            reply.update(mapping=deepcopy(self.variant["mapping"]), mapping_digest=self.variant["mapping_digest"])
            if self.mode == "mapping-tamper":
                reply["mapping"]["fields"][0]["max_value"] = 99
            if self.mode == "native-claim":
                reply["native_effect"] = True
        elif name == "P024":
            tr = self.variant["translations"].get(q["locale"])
            if tr is None:
                reply["allowed"] = False
                return reply
            reply["projection"] = deepcopy(tr["projection"])
            if self.mode == "translation-tamper":
                reply["projection"]["labels"]["station_count"]["text"] = "Changed"
            if self.mode == "translation-id-drift":
                reply["projection"]["labels"]["renamed"] = reply["projection"]["labels"].pop("station_count")
        return reply

    def get(self):
        out = {name: (lambda q, name=name: self.reply(name, q))
               for name in mod.CONTRACT["ports"]}
        missing = {"missing-p001": "P001", "missing-p024": "P024", "missing-policy": "fixture-authority"}
        if self.mode in missing:
            del out[missing[self.mode]]
        out.update(self.overrides)
        return out

    def rehash_mapping(self):
        self.variant["mapping_digest"] = mod.fingerprint(self.variant["mapping"])


def request(name="resolve_parameters"):
    return read("request-" + name + ".json")


class Tests(unittest.TestCase):
    def call(self, q=None, f=None, ports=None):
        q = request() if q is None else q
        f = FixturePorts() if f is None else f
        original = deepcopy(q)
        r = mod.run(q, f.get() if ports is None else ports)
        self.assertEqual(q, original)
        schema("workstream-result", r)
        self.assertEqual(r["request_id"], q["request_id"])
        self.assertEqual(r["operation"], q["operation"])
        self.assertIs(r["native_effect"], False)
        self.assertIs(r["simulation_only"], True)
        if r["status"] == "ok":
            self.assertTrue(Draft202012Validator(mod.CONTRACT["operations"][r["operation"]]["result"]).is_valid(r["data"]))
            self.assertEqual(r["data"]["native_handoff"], "blocked-owner-contract-unresolved")
            self.assertFalse(r["issues"])
        else:
            self.assertEqual(r["data"], {})
            self.assertEqual(len(r["issues"]), 1)
        return r

    def assert_issue(self, result, status, issue):
        self.assertEqual(result["status"], status)
        self.assertEqual(result["issues"][0]["code"], issue)

    def test_frozen_fixture_replay(self):
        for c in read("fixture-cases.json")["cases"]:
            with self.subTest(c=c["name"]):
                f = FixturePorts(c["variant"], c["mode"])
                r = self.call(request(c["name"]), f)
                self.assertEqual(r["status"], c["expected_status"])
                if c["expected_issue"]:
                    self.assertEqual(r["issues"][0]["code"], c["expected_issue"])
                self.assertEqual(r, read("result-" + c["name"] + ".json"))

    def test_defaults_optionals_and_zero_false(self):
        r = self.call(request("validate_overlay"))["data"]
        self.assertEqual(r["values"], {"station_count": 0, "include_notes": False,
                         "display_title": "Fictional workshop", "layout_mode": "layout.table",
                         "optional_note": "Fictional note"})
        p = self.call()["data"]
        self.assertNotIn("optional_note", p["values"])
        self.assertTrue(p["complete"])

    def test_required_diagnostics_not_acceptance(self):
        r = self.call(request("check_required"))
        self.assertFalse(r["data"]["complete"])
        self.assertEqual(r["data"]["missing"], ["station_count"])
        self.assertNotIn("values", r["data"])

    def test_locale_does_not_change_values_identity_or_grants(self):
        en = request()
        fr = request("resolve-fr")
        fr["payload"]["values"] = deepcopy(en["payload"]["values"])
        a, b = FixturePorts(), FixturePorts()
        e, f = self.call(en, a)["data"], self.call(fr, b)["data"]
        self.assertEqual(e["values"], f["values"])
        self.assertEqual(e["schema_digest"], f["schema_digest"])
        self.assertEqual(set(e["presentation"]["labels"]), set(f["presentation"]["labels"]))
        self.assertNotEqual(e["presentation"]["labels"], f["presentation"]["labels"])
        for fixture in (a, b):
            authority_query = fixture.calls[0][1]
            self.assertNotIn("locale", authority_query)
            self.assertNotIn("values", authority_query)
        denied = FixturePorts(mode="field-denied")
        self.assert_issue(self.call(fr, denied), "blocked", "scope-denied")

    def test_repeat_no_writes_or_mutation(self):
        f, q = FixturePorts(), request()
        snapshot = deepcopy(f.variant)
        a = self.call(q, f)
        b = self.call(q, f)
        self.assertEqual(a, b)
        self.assertEqual(snapshot, f.variant)
        self.assertEqual([n for n, _ in f.calls], ["fixture-authority", "P001", "P024"] * 2)
        for _, args in f.calls:
            self.assertNotIn("values", args)
            self.assertNotIn("submit", args)

    def test_scope_denial_before_metadata_lookup(self):
        f = FixturePorts()
        r = self.call(request("denied"), f)
        self.assert_issue(r, "blocked", "scope-denied")
        self.assertEqual([n for n, _ in f.calls], ["fixture-authority"])
        self.assertNotIn("station_count", json.dumps(r))

    def test_owner_only_not_sent_or_disclosed(self):
        f = FixturePorts("owner-only")
        r = self.call(request("sensitive-check"), f)
        self.assertTrue(r["data"]["owner_input_required"])
        self.assertFalse(r["data"]["complete"])
        self.assertNotIn("owner_capture", json.dumps(r))
        self.assertNotIn("owner_capture", json.dumps(f.calls[-1]))
        f = FixturePorts("owner-only")
        self.assert_issue(self.call(request("sensitive-value"), f), "rejected", "invalid-overlay-field")
        self.assertNotIn("Fictional forbidden value", json.dumps(f.calls))
        self.assertNotIn("P024", [n for n, _ in f.calls])

    def test_wrong_envelope_and_untrusted_grant(self):
        q = request()
        q["simulation_only"] = False
        f = FixturePorts()
        self.assert_issue(self.call(q, f), "rejected", "invalid-input")
        self.assertEqual(f.calls, [])
        q = request()
        q["payload"]["allowed"] = True
        self.assert_issue(self.call(q), "rejected", "invalid-payload")
        q = request()
        q["payload"]["submit"] = True
        self.assert_issue(self.call(q), "rejected", "invalid-payload")

    def test_unknown_operation(self):
        q = request()
        q["operation"] = "submit"
        self.assert_issue(self.call(q), "rejected", "unknown-operation")

    def test_bounds_before_ports(self):
        q = request()
        q["payload"]["values"]["optional_note"] = "x" * 5000
        f = FixturePorts()
        self.assert_issue(self.call(q, f), "rejected", "invalid-or-oversized-input")
        self.assertEqual(f.calls, [])
        q = request()
        q["payload"]["values"]["station_count"] = float("nan")
        self.assertEqual(mod.run(q, f.get())["status"], "rejected")
        self.assertEqual(f.calls, [])

    def test_explicit_null_empty_and_translated_key_rejected(self):
        for v in (None, "", "   "):
            q = request()
            q["payload"]["values"]["optional_note"] = v
            with self.subTest(v=v):
                self.assertEqual(self.call(q)["status"], "rejected")
        q = request()
        q["payload"]["values"]["Nombre de postes"] = 3
        self.assertEqual(self.call(q)["status"], "rejected")

    def altered_mapping(self, mutate, issue, variant="normal"):
        f = FixturePorts(variant)
        mutate(f.variant["mapping"]["fields"])
        f.rehash_mapping()
        q = request("sensitive-required" if variant=="owner-only" else "resolve_parameters")
        q["payload"]["schema_digest"] = f.variant["mapping_digest"]
        self.assert_issue(self.call(q, f), "blocked", issue)
        self.assertNotIn("P024", [n for n, _ in f.calls])

    def test_duplicate_field_mapping(self):
        self.altered_mapping(lambda fs: fs.append(deepcopy(fs[0])), "duplicate-field-id")

    def test_wrong_default(self):
        self.altered_mapping(lambda fs: fs[0].update(default_value=True), "invalid-field-default")

    def test_sensitive_default(self):
        self.altered_mapping(lambda fs: fs[-1].update(default_value="Fictional forbidden"), "owner-only-default", "owner-only")

    def test_unsupported_descriptor(self):
        self.altered_mapping(lambda fs: fs[0].update(type="computed"), "invalid-fixture-response")
        self.altered_mapping(lambda fs: fs[0].update(condition="fictional"), "invalid-fixture-response")

    def test_bounds_and_label_key_mismatch(self):
        self.altered_mapping(lambda fs: fs[0].update(min_value=20,max_value=1), "invalid-field-bounds")
        self.altered_mapping(lambda fs: fs[0].update(label_key="field.other.label"), "invalid-field-descriptor")

    def test_correctly_rehashed_translation_still_cannot_rename_fields(self):
        f = FixturePorts()
        pr = f.variant["translations"]["en"]["projection"]
        pr["labels"]["renamed"] = pr["labels"].pop("station_count")
        q = request()
        q["payload"]["translation_digest"] = mod.fingerprint(pr)
        self.assert_issue(self.call(q, f), "blocked", "translation-identity-mismatch")

    def test_missing_translation_or_wrong_source_version(self):
        q = request()
        q["payload"]["locale"] = "de"
        self.assert_issue(self.call(q), "blocked", "scope-denied")
        q = request()
        q["payload"]["translation_version"] = "9.0.0"
        self.assert_issue(self.call(q), "blocked", "translation-pin-mismatch")

    def test_port_correlation_mismatch_and_exception(self):
        f = FixturePorts()
        def wrong(q):
            r = f.reply("P001", q)
            r["query"]["subject"] = "fictional-other"
            return r
        f.overrides["P001"] = wrong
        self.assert_issue(self.call(f=f), "blocked", "port-correlation-mismatch")
        def broken(q):
            raise RuntimeError("Fictional hidden detail")
        f.overrides["P001"] = broken
        r = self.call(f=f)
        self.assert_issue(r, "blocked", "port-failed")
        self.assertNotIn("hidden detail", json.dumps(r))

    def test_port_cannot_add_authority_or_receipt(self):
        f = FixturePorts()
        def invented(q):
            r = f.reply("P024", q)
            r["acceptance_receipt"] = "fictional-invented"
            return r
        f.overrides["P024"] = invented
        self.assert_issue(self.call(f=f), "blocked", "invalid-fixture-response")

    def test_policy_pin_mismatch(self):
        f = FixturePorts()
        def stale(q):
            r = f.reply("fixture-authority", q)
            r["mapping_digest"] = "0" * 64
            return r
        f.overrides["fixture-authority"] = stale
        self.assert_issue(self.call(f=f), "blocked", "policy-pin-mismatch")
        self.assertNotIn("P024", [n for n, _ in f.calls])

    def test_optional_owner_only_is_excluded(self):
        f = FixturePorts("owner-only")
        f.variant["mapping"]["fields"][-1]["required"] = False
        f.rehash_mapping()
        projection = f.variant["translations"]["en"]["projection"]
        projection["schema_digest"] = f.variant["mapping_digest"]
        q = request("sensitive-required")
        q["payload"]["schema_digest"] = f.variant["mapping_digest"]
        q["payload"]["translation_digest"] = mod.fingerprint(projection)
        r = self.call(q, f)
        self.assertEqual(r["status"], "ok")
        self.assertTrue(r["data"]["complete"])
        self.assertNotIn("owner_capture", json.dumps(r))
        self.assertNotIn("owner_capture", json.dumps(f.calls[-1]))

    def test_mapping_order_is_pinned(self):
        f = FixturePorts()
        f.variant["mapping"]["fields"].reverse()
        self.assert_issue(self.call(f=f), "blocked", "mapping-integrity-mismatch")


if __name__ == "__main__":
    unittest.main()
