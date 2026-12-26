"""Fictional P002 port replay and adversarial tests. No other workstream import."""
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator

DIR = Path(__file__).resolve().parents[1]
ROOT = DIR.parents[2]
spec = importlib.util.spec_from_file_location("p002_discovery_under_test", DIR / "module.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

FIXTURES = DIR / "fixtures"
SCOPE = "fictional-workshop"
SUBJECT = "fictional-reader"
EXACT = "starter-civic@0.1.0/municipal-mobility/citizen-communications"
PRIVATE = "fictional-private"
CAP = "koa-wormhole.context-navigation"
MANAGER = "kristal-manager.federation-registry"
ENVELOPE = json.loads((ROOT / "schemas/workstream-result.schema.json").read_text(encoding="utf-8"))

def read(name):
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def request(op, **updates):
    p = {"scope": SCOPE, "subject": SUBJECT}
    if op != "build_index":
        p.update(query="", filters={"roles": None, "contexts": None, "capabilities": None},
                 locale=None)
        if op == "query_models":
            p["limit"] = 50
        else:
            p["target_id"] = EXACT
    p.update(updates)
    return {"format": "orkestra.workstream-request/1.0", "workstream": "discovery",
            "operation": op, "request_id": "fictional-p002-" + op,
            "simulation_only": True, "payload": p}


class FixturePorts:
    """Explicit owner doubles; only the fictional scoped snapshot grants fixture visibility."""
    def __init__(self):
        self.rows = read("registry-rows.json")["rows"]
        self.generation = 1
        self.allowed = True
        self.revoked = False
        self.store = mod.FixtureIndexStore()
        self.calls = []
        self.p001_mode = "ok"
        self.p024_mode = "ok"
        self.owner_mode = "ok"

    def registry(self, req):
        self.calls.append(("P001", deepcopy(req)))
        # The fixture independently selects its one fictional principal and scope.
        allowed = self.allowed and (req["scope"], req["subject"]) == (SCOPE, SUBJECT)
        out = dict(fixture_only=True, echo=deepcopy(req), allowed=allowed,
                   revoked=self.revoked, generation=self.generation, rows=deepcopy(self.rows))
        if self.p001_mode == "wrong-version":
            out["echo"]["port_version"] = "0.0.9"
        if self.p001_mode == "wrong-correlation":
            out["echo"]["request_id"] = "other"
        if self.p001_mode == "invalid":
            out["fixture_only"] = False
        return out

    def localization(self, req):
        self.calls.append(("P024", deepcopy(req)))
        out = dict(fixture_only=True, echo=deepcopy(req), allowed=True, revoked=False,
                   coverage="exact", label="Fictional localized label",
                   resolved_locale=req["locale"], authority_changed=False, native_effect=False)
        if self.p024_mode == "missing":
            out.update(coverage="missing", label=None, resolved_locale=None)
        if self.p024_mode == "denied":
            out.update(allowed=False, revoked=True)
        if self.p024_mode == "wrong-version":
            out["echo"]["version"] = "9.9.9"
        if self.p024_mode == "wrong-locale":
            out["resolved_locale"] = "de"
        if self.p024_mode == "authority":
            out["authority_changed"] = True
        return out

    def resolver(self, req):
        self.calls.append(("owner:" + req["capability_id"], deepcopy(req)))
        if self.owner_mode == "missing-result":
            return None
        out = dict(fixture_only=True, echo=deepcopy(req), allowed=True, revoked=False,
                   state="reference_only", native_effect=False)
        if self.owner_mode == "unavailable":
            out["state"] = "unavailable"
        if self.owner_mode == "unsupported":
            out["state"] = "unsupported"
        if self.owner_mode == "denied":
            out.update(allowed=False, revoked=True, state="denied")
        if self.owner_mode == "wrong-version":
            out["echo"]["version"] = "9.9.9"
        if self.owner_mode == "wrong-source":
            out["echo"]["evidence_sha256"] = "f" * 64
        if self.owner_mode == "native-effect":
            out["native_effect"] = True
        if self.owner_mode == "invented-destination":
            out["destination"] = "fixture:must-not-be-exposed"
        return out

    def ports(self, *, registry=True, locale=True, resolver=True, store=True):
        p = {}
        if registry:
            p["P001"] = self.registry
        if locale:
            p["P024"] = self.localization
        if store:
            p["index-store"] = self.store
        if resolver:
            p["owner:" + CAP] = self.resolver
        return p

    def revoke_private(self):
        self.generation += 1
        for r in self.rows:
            if r.get("row", {}).get("pack_id") == PRIVATE:
                r["visible"], r["revoked"] = False, True


def fixture_setup(name):
    f = FixturePorts()
    options = {}
    if name == "revoked":
        f.revoke_private()
    elif name == "missing-owner":
        f.owner_mode = "missing-result"
    elif name == "unavailable-owner":
        f.owner_mode = "unavailable"
    elif name == "blocked":
        options["registry"] = False
    elif name == "denied":
        f.revoked = True
    elif name == "wrong-version":
        f.p001_mode = "wrong-version"
    elif name == "locale-blocked":
        options["locale"] = False
    elif name == "locale-missing":
        f.p024_mode = "missing"
    return f, f.ports(**options)


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.f = FixturePorts()

    def invoke(self, q, ports=None):
        result = mod.run(q, self.f.ports() if ports is None else ports)
        Draft202012Validator(ENVELOPE).validate(result)
        self.assertEqual(result["request_id"], q["request_id"])
        self.assertEqual(result["operation"], q["operation"])
        self.assertEqual(result["workstream"], "discovery")
        self.assertTrue(result["simulation_only"])
        self.assertFalse(result["native_effect"])
        if result["status"] != "ok":
            self.assertEqual(result["data"], {})
        else:
            Draft202012Validator(mod.CONTRACT["operations"][q["operation"]]["result"]).validate(result["data"])
        return result

    def test_build_index_minimizes_owner_evidence(self):
        result = self.invoke(request("build_index"))
        self.assertEqual(result["status"], "ok")
        got = result["data"]
        self.assertEqual(got["count"], 5)
        self.assertEqual(got["facets"]["capabilities"][CAP], 2)
        self.assertNotIn("evidence_locator", json.dumps(got))
        self.assertNotIn("Excluded other-scope label", json.dumps(result))
        self.assertEqual(got["native_qualification"], "blocked")

    def test_exact_stable_id_beats_weak_label(self):
        result = self.invoke(request("query_models", query=EXACT))
        matches = result["data"]["matches"]
        self.assertEqual([m["score"] for m in matches], [100, 20])
        self.assertEqual(matches[0]["id"], EXACT)
        self.assertEqual(matches[0]["reasons"], ["exact-id"])

    def test_exact_local_id_beats_weak_label(self):
        got = self.invoke(request("query_models", query="citizen-communications"))["data"]
        self.assertEqual([m["score"] for m in got["matches"]], [80, 20])

    def test_facet_filter_before_counts_and_owner_calls(self):
        filters = {"roles": None, "contexts": None, "capabilities": CAP}
        r = self.invoke(request("query_models", filters=filters, limit=1))
        self.assertEqual(r["data"]["count"], 2)
        self.assertTrue(r["data"]["truncated"])
        self.assertEqual(len(r["data"]["matches"]), 1)
        owner_calls = [q for name, q in self.f.calls if name.startswith("owner:")]
        self.assertEqual(len(owner_calls), 1)
        self.assertTrue(all(q["row_id"] == r["data"]["matches"][0]["id"] for q in owner_calls))

    def test_role_context_capability_search(self):
        for role in ("teacher", "citizen-communications", CAP):
            with self.subTest(role=role):
                r = self.invoke(request("query_models", query=role))
                self.assertGreater(r["data"]["count"], 0)
        r = self.invoke(request("query_models", filters={"roles": "teacher", "contexts": "education",
                                                        "capabilities": None}))
        self.assertEqual(r["data"]["count"], 1)

    def test_incremental_same_snapshot_and_repeat_deterministic(self):
        q = request("build_index")
        a = self.invoke(q)
        n = self.f.store.recomputations
        self.assertEqual(n, 5)
        b = self.invoke(q)
        self.assertEqual(a, b)
        self.assertEqual(self.f.store.recomputations, n)
        self.f.revoke_private()
        c = self.invoke(q)
        self.assertEqual(c["data"]["count"], 4)
        self.assertEqual(self.f.store.recomputations, n)

    def test_incremental_add_pinned_revision(self):
        self.invoke(request("build_index"))
        new = deepcopy(self.f.rows[0])
        row = new["row"]
        row["version"] = "0.2.0"
        row["id"] = mod.exact_id(row)
        row["pack_sha256"] = mod.digest({"fictional": "new pack revision"})
        row["bindings_sha256"] = mod.digest({"fictional": "new binding revision"})
        new["row_sha256"] = mod.digest(row)
        self.f.rows.append(new)
        self.f.generation += 1
        r = self.invoke(request("build_index"))
        self.assertEqual(r["data"]["count"], 6)
        self.assertEqual(self.f.store.recomputations, 6)
        self.assertIn(row["id"], [x["id"] for x in r["data"]["index"]])

    def test_revoked_private_label_count_and_facets_disappear(self):
        before = self.invoke(request("query_models", query="Secret rehearsal"))
        self.assertEqual(before["data"]["count"], 1)
        self.f.revoke_private()
        self.f.calls.clear()
        after = self.invoke(request("query_models", query="Secret rehearsal"))
        self.assertEqual(after["data"]["count"], 0)
        self.assertEqual(after["data"]["matches"], [])
        build = self.invoke(request("build_index"))
        self.assertNotIn("private-facet", build["data"]["facets"]["contexts"])
        serialized = json.dumps([after, build])
        self.assertNotIn("Secret rehearsal", serialized)
        self.assertNotIn(PRIVATE, serialized)
        self.assertTrue(all(name == "P001" for name, _ in self.f.calls))
        self.assertNotIn(PRIVATE, repr(self.f.store._entries))

    def test_denied_and_unknown_explanation_identical(self):
        self.f.revoke_private()
        hidden = next(r["row"]["id"] for r in self.f.rows if r.get("row", {}).get("pack_id") == PRIVATE)
        a = self.invoke(request("explain_match", target_id=hidden))
        b = self.invoke(request("explain_match", target_id="fictional-absent@0.1.0/recipe/model"))
        self.assertEqual(a, b)
        self.assertIsNone(a["data"]["match"])

    def test_explain_positive_and_no_match(self):
        good = self.invoke(request("explain_match", query=EXACT))["data"]["match"]
        self.assertEqual(good["reasons"], ["exact-id"])
        self.assertIsNone(self.invoke(request("explain_match", query="absent"))["data"]["match"])

    def test_cross_scope_and_subject_blocked(self):
        for p in ({"scope": "another-fictional-scope"}, {"subject": "another-fictional-reader"}):
            with self.subTest(p=p):
                self.assertEqual(self.invoke(request("build_index", **p))["status"], "blocked")

    def test_forged_request_rows_rejected_before_port(self):
        r = self.invoke(request("build_index", rows=self.f.rows, allowed=True))
        self.assertEqual(r["status"], "rejected")
        self.assertEqual(self.f.calls, [])

    def test_scope_denial_and_replayed_old_generation(self):
        self.invoke(request("build_index"))
        self.f.generation = 2
        self.f.revoked = True
        self.assertEqual(self.invoke(request("build_index"))["status"], "blocked")
        self.f.revoked = False
        self.f.generation = 1
        self.assertEqual(self.invoke(request("build_index"))["status"], "blocked")
        self.f.generation = 3
        self.assertEqual(self.invoke(request("build_index"))["status"], "ok")

    def test_wrong_registry_port_version_or_correlation(self):
        for mode in ("wrong-version", "wrong-correlation", "invalid"):
            with self.subTest(mode=mode):
                self.f.p001_mode = mode
                self.assertEqual(self.invoke(request("query_models"))["status"], "blocked")

    def test_missing_p001_or_index_store_fails_closed(self):
        self.invoke(request("build_index"))
        for opts in ({"registry": False}, {"store": False}):
            self.assertEqual(self.invoke(request("query_models"), self.f.ports(**opts))["status"], "blocked")

    def test_stale_generation_and_immutable_revision_conflict(self):
        self.invoke(request("build_index"))
        self.f.rows[0]["row"]["label"] = "Fictional altered label"
        self.f.rows[0]["row_sha256"] = mod.digest(self.f.rows[0]["row"])
        self.assertEqual(self.invoke(request("build_index"))["status"], "blocked")
        # New store: explicit newer snapshot with immutable pack bytes changed.
        self.f = FixturePorts()
        self.invoke(request("build_index"))
        self.f.generation += 1
        first = self.f.rows[0]["row"]
        for r in self.f.rows:
            if r.get("row", {}).get("pack_id") == first["pack_id"]:
                r["row"]["pack_sha256"] = "f" * 64
                r["row_sha256"] = mod.digest(r["row"])
        self.assertEqual(self.invoke(request("build_index"))["status"], "blocked")
        self.assertEqual(self.invoke(request("build_index"))["status"], "blocked")

    def test_row_digest_and_catalogue_member_pin_checks(self):
        self.f.rows[0]["row"]["label"] = "Fictional altered label"
        r = self.invoke(request("build_index"))
        self.assertEqual(r["issues"][0]["code"], "source-row-pin-mismatch")
        self.f = FixturePorts()
        r = self.f.rows[0]
        r["row"]["capability_refs"][0]["evidence_sha256"] = "f" * 64
        r["row_sha256"] = mod.digest(r["row"])
        self.assertEqual(self.invoke(request("build_index"))["issues"][0]["code"],
                         "capability-reference-unresolved")

    def test_duplicate_admitted_row_blocked_but_denied_duplicate_ignored(self):
        duplicate = deepcopy(self.f.rows[0])
        self.f.rows.append(duplicate)
        self.assertEqual(self.invoke(request("build_index"))["status"], "blocked")
        duplicate["visible"] = False
        duplicate["row"] = {"label": "Denied malformed duplicate"}
        self.assertEqual(self.invoke(request("build_index"))["status"], "ok")

    def test_non_admitted_review_candidate_blocked(self):
        self.f.rows[0]["admission"] = "candidate_design_only"
        self.assertEqual(self.invoke(request("build_index"))["status"], "blocked")

    def test_corrupt_index_never_exposes_forged_postings(self):
        ports = self.f.ports()
        def corrupt(req):
            r = self.f.store(req)
            if req["action"] == "sync":
                r["facets"]["contexts"]["foreign"] = ["fictional-other@0.1.0/recipe/model"]
            return r
        ports["index-store"] = corrupt
        r = self.invoke(request("query_models"), ports)
        self.assertEqual(r["status"], "blocked")
        self.assertNotIn("foreign", json.dumps(r))

    def hint(self, **opts):
        r = self.invoke(request("explain_match", query=EXACT), self.f.ports(**opts))
        m = r["data"]["match"]
        return next(h for h in m["owner_hints"] if h["capability_id"] == CAP)

    def test_owner_reference_only_no_destination(self):
        h = self.hint()
        self.assertEqual(h["state"], "fixture-reference-only")
        self.assertIsNone(h["destination"])
        self.assertIsNone(h["live_available"])
        self.assertEqual(h["native_qualification"], "blocked")

    def test_missing_owner_remains_unresolved(self):
        self.assertEqual(self.hint(resolver=False)["state"], "unresolved")
        self.f.owner_mode = "missing-result"
        self.assertEqual(self.hint()["state"], "unresolved")

    def test_owner_unavailable_unsupported_distinct(self):
        for mode in ("unavailable", "unsupported"):
            self.f.owner_mode = mode
            self.assertEqual(self.hint()["state"], mode)

    def test_owner_wrong_version_denied_or_native_effect_remains_unresolved(self):
        for mode in ("wrong-version", "wrong-source", "denied", "native-effect", "invented-destination"):
            with self.subTest(mode=mode):
                self.f.owner_mode = mode
                self.assertEqual(self.hint()["state"], "unresolved")

    def test_locale_exact_preserves_identity(self):
        q = request("explain_match", query=EXACT, locale="fr-CA")
        m = self.invoke(q)["data"]["match"]
        self.assertEqual(m["id"], EXACT)
        self.assertEqual(m["score"], 100)
        self.assertEqual(m["label"], "Fictional localized label")
        self.assertEqual(m["localization"], "exact")
        self.assertEqual(m["resolved_locale"], "fr-CA")

    def test_locale_missing_is_explicit_safe_source_label(self):
        self.f.p024_mode = "missing"
        m = self.invoke(request("explain_match", query=EXACT, locale="en"))["data"]["match"]
        self.assertEqual(m["label"], m["source_label"])
        self.assertEqual(m["localization"], "missing")
        self.assertIsNone(m["resolved_locale"])

    def test_locale_requested_blocked_if_p024_unresolved(self):
        q = request("explain_match", locale="en")
        self.assertEqual(self.invoke(q, self.f.ports(locale=False))["status"], "blocked")
        for mode in ("denied", "wrong-version", "wrong-locale", "authority"):
            with self.subTest(mode=mode):
                self.f.p024_mode = mode
                self.assertEqual(self.invoke(q)["status"], "blocked")

    def test_unrequested_locale_does_not_invoke_port(self):
        self.assertEqual(self.invoke(request("query_models"), self.f.ports(locale=False))["status"], "ok")
        self.assertFalse(any(name == "P024" for name, _ in self.f.calls))

    def test_denied_row_never_sent_to_locale_or_owner(self):
        self.f.revoke_private()
        r = self.invoke(request("query_models", locale="en"))
        self.assertEqual(r["status"], "ok")
        self.assertNotIn(PRIVATE, repr(self.f.calls))
        self.assertNotIn("Excluded other-scope", repr(self.f.calls))

    def test_malformed_payload_and_envelope(self):
        for op in mod.CONTRACT["operations"]:
            q = request(op)
            q["payload"] = {"unexpected": True}
            self.assertEqual(self.invoke(q)["status"], "rejected")
        q = request("build_index")
        q["simulation_only"] = False
        self.assertEqual(self.invoke(q)["status"], "rejected")
        self.assertEqual(self.f.calls, [])

    def test_bounds_and_unknown_operation(self):
        q = request("query_models", query="x" * 257)
        self.assertEqual(self.invoke(q)["status"], "rejected")
        q = request("build_index")
        q["operation"] = "launch"
        self.assertEqual(self.invoke(q)["status"], "rejected")
        self.assertEqual(self.f.calls, [])

    def test_five_exact_owner_ports_remain_reference_only(self):
        for owner in mod.CONTRACT["owner_references"]:
            with self.subTest(owner=owner["capability_id"]):
                f = FixturePorts()
                r = deepcopy(next(x for x in f.rows if x.get("row", {}).get("pack_id") == PRIVATE))
                ref = owner["evidence"][0]
                cap = owner["capability_id"]
                r["row"]["capability_refs"] = [{"capability_id": cap, "evidence_locator": ref["locator"],
                                                "evidence_sha256": ref["sha256"], "mode": "reference"}]
                r["row"]["bindings_sha256"] = mod.digest({"fictional": True, "capability": cap})
                r["row_sha256"] = mod.digest(r["row"])
                f.rows = [r]
                ports = f.ports(resolver=False)
                ports["owner:" + cap] = f.resolver
                q = request("explain_match", target_id=r["row"]["id"])
                result = self.invoke(q, ports)
                h = result["data"]["match"]["owner_hints"][0]
                self.assertEqual(h["state"], "fixture-reference-only")
                self.assertEqual(h["capability_id"], cap)
                self.assertIsNone(h["destination"])
                self.assertEqual(h["native_qualification"], "blocked")

    def test_example_projection_pins_from_staged_starters(self):
        from hashlib import sha256
        data = read("registry-rows.json")
        for entry in data["rows"]:
            row = entry["row"]
            if row["pack_id"].startswith("starter-"):
                p = ROOT / "library/packs" / row["pack_id"] / row["version"]
                self.assertEqual(sha256((p / "pack.json").read_bytes()).hexdigest(), row["pack_sha256"])
                self.assertEqual(sha256((p / "bindings.json").read_bytes()).hexdigest(), row["bindings_sha256"])
            else:
                artifacts = data["artifacts"][row["pack_id"]]
                self.assertEqual(mod.digest(artifacts["pack_artifact"]), row["pack_sha256"])
                self.assertEqual(mod.digest(artifacts["binding_artifact"]), row["bindings_sha256"])

    def test_fixture_pairs_match_actual_execution(self):
        for name, scenario in read("scenarios.json")["pairs"].items():
            with self.subTest(name=name):
                _, ports = fixture_setup(scenario)
                q = read("request-" + name + ".json")
                self.assertEqual(self.invoke(q, ports), read("result-" + name + ".json"))


if __name__ == "__main__":
    unittest.main()
