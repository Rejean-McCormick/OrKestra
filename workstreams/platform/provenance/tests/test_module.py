"""Focused local and optional supplied-source tests; no owner runtime or network."""
import base64
import copy
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import unittest
from unittest.mock import patch
import warnings
import zipfile
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[2]
SPEC = importlib.util.spec_from_file_location("provenance_candidate", ROOT / "module.py")
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)
FIX = ROOT / "fixtures"


def read(name):
    return json.loads((FIX / name).read_text())


def grant(r):
    return {"scope": r["scope"], "version": "0.1.0", "allowed": True,
            "simulation_only": True, "payload_digest": r["payload_digest"]}


PORTS = {"fixture-authority": grant}


def arc_reply(req, raw):
    return {**grant(req), "reference": req["reference"], "archive": req["archive"],
            "archive_sha256": req["archive_sha256"],
            "archive_base64": base64.b64encode(raw).decode("ascii")}


def zip_bytes(entries):
    buf = io.BytesIO()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as z:
            for name, data in entries:
                z.writestr(name, data)
    return buf.getvalue()


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


class ModuleTests(unittest.TestCase):
    def assert_failure(self, result, status, code):
        self.assertEqual(result["status"], status)
        self.assertEqual(result["issues"][0]["code"], code)
        self.assertEqual(result["data"], {})
        self.assertFalse(result["native_effect"])
        self.assertTrue(result["simulation_only"])

    def test_existing_fixture_pairs_and_repeatability(self):
        for op in mod.OPERATIONS:
            with self.subTest(op=op):
                q = read(f"request-{op}.json")
                expected = read(f"result-{op}.json")
                self.assertEqual(mod.run(q, PORTS), expected)
                self.assertEqual(mod.run(q, PORTS), expected)
                self.assertEqual(mod.run(q, {}), read(f"result-{op}-blocked.json"))

    def test_explicit_negative_fixture_pairs(self):
        for case in ("verify_digest-tampered", "trace_origin-foreign",
                     "resolve_ref-missing", "resolve_ref-denied", "resolve_ref-archive"):
            with self.subTest(case=case):
                ports = {"fixture-authority": lambda q: {**grant(q), "allowed": False}} if case.endswith("denied") else PORTS
                expected = "result-" + case + ("-blocked" if case.endswith("archive") else "") + ".json"
                self.assertEqual(mod.run(read("request-" + case + ".json"), ports), read(expected))

    def test_envelope_and_nested_schema(self):
        for op in mod.OPERATIONS:
            q = read(f"request-{op}.json")
            for patch_data in ({"simulation_only": False}, {"format": "bad"},
                               {"workstream": "other"}, {"operation": "unknown"},
                               {"request_id": ""}, {"payload": []}, {"extra": 1}):
                with self.subTest(op=op, patch_data=patch_data):
                    self.assertEqual(mod.run({**q, **patch_data}, PORTS)["status"], "rejected")
            malformed = copy.deepcopy(q)
            malformed["payload"]["unexpected"] = True
            self.assert_failure(mod.run(malformed, PORTS), "rejected", "invalid-payload")
        q = read("request-trace_origin.json")
        q["payload"]["nodes"][0]["parents"] = [{}]
        self.assert_failure(mod.run(q, PORTS), "rejected", "invalid-payload")

    def test_scope_policy_fail_closed_and_no_existence_oracle(self):
        q = read("request-resolve_ref.json")
        absent = read("request-resolve_ref-missing.json")
        absent["request_id"] = q["request_id"]
        deny = {"fixture-authority": lambda p: {**grant(p), "allowed": False, "secret": "hidden"}}
        # Same denied response for a known or nonexistent locator, including safe correlation.
        with patch.object(mod, "load_catalog", side_effect=AssertionError("lookup before policy")):
            self.assertEqual(mod.run(q, deny), mod.run(absent, deny))
        self.assert_failure(mod.run(q, deny), "blocked", "policy-denied")
        self.assert_failure(mod.run(absent, PORTS), "blocked", "reference-missing")
        cross = copy.deepcopy(q)
        cross["payload"]["reference"]["scope"] = "fictional-other"
        self.assert_failure(mod.run(cross, PORTS), "blocked", "reference-unavailable")
        for key, value, code in (("version", "wrong", "port-denied-or-unqualified"),
                                 ("scope", "other", "port-denied-or-unqualified"),
                                 ("simulation_only", False, "port-denied-or-unqualified"),
                                 ("payload_digest", "0" * 64, "policy-request-mismatch")):
            self.assert_failure(mod.run(q, {"fixture-authority": lambda p: {**grant(p), key: value}}), "blocked", code)

    def test_port_failure_sanitized(self):
        def bad(_):
            raise RuntimeError("PRIVATE")
        result = mod.run(read("request-resolve_ref.json"), {"fixture-authority": bad})
        self.assert_failure(result, "blocked", "port-unavailable")
        self.assertNotIn("PRIVATE", json.dumps(result))

    def test_reference_version_and_digest_and_path(self):
        q = read("request-resolve_ref.json")
        for field, value, status, code in (
                ("version", "2026-12-22", "blocked", "source-version-unavailable"),
                ("digest", "0" * 64, "rejected", "digest-mismatch"),
                ("id", "../private", "rejected", "invalid-reference")):
            clone = copy.deepcopy(q)
            clone["payload"]["reference"][field] = value
            self.assert_failure(mod.run(clone, PORTS), status, code)
        q["payload"]["reference"]["digest"] = q["payload"]["expected_digest"] = "0"*64
        self.assert_failure(mod.run(q, PORTS), "rejected", "digest-mismatch")
        q = read("request-resolve_ref.json")
        with patch.object(mod, "CATALOG_PIN", "0"*64):
            self.assert_failure(mod.run(q, PORTS), "rejected", "catalogue-pin-mismatch")

    def test_digest_exact_bytes_empty_unicode_and_tampering(self):
        q = read("request-verify_digest.json")
        for raw in (b"", b"\x00\xff\r\n", "é".encode()):
            q["payload"].update(content=base64.b64encode(raw).decode(), encoding="base64",
                                expected_digest=digest(raw))
            self.assertEqual(mod.run(q, PORTS)["data"]["digest"], digest(raw))
        q["payload"].update(content="é", encoding="utf-8", expected_digest=digest("é".encode()))
        self.assertEqual(mod.run(q, PORTS)["status"], "ok")
        q["payload"]["content"] = "e\u0301"
        self.assert_failure(mod.run(q, PORTS), "rejected", "digest-mismatch")
        q["payload"].update(content="a===", encoding="base64")
        self.assert_failure(mod.run(q, PORTS), "rejected", "invalid-base64")

    def test_provenance_kinds_deterministic_and_redacted(self):
        q = read("request-trace_origin.json")
        p = q["payload"]
        p["nodes"] = [{"id": ident, "kind": kind, "scope": p["scope"], "digest": digest(ident.encode()),
                      "parents": parents} for ident, kind, parents in (
            ("a", "source", []), ("b", "semantic", ["a"]), ("c", "assembly", ["a"]),
            ("d", "release", ["c", "b"]), ("e", "qualification", ["d"]))]
        p["nodes"] += [{"id": "private-foreign", "kind": "source", "scope": "unrelated",
                         "digest": "e"*64, "parents": []}]
        p["target"] = "e"
        result = mod.run(q, PORTS)
        self.assertEqual([n["kind"] for n in result["data"]["trace"]],
                         ["source", "semantic", "assembly", "release", "qualification"])
        self.assertEqual(result["data"]["evidence_level"], "declared-digests-and-graph-only")
        self.assertNotIn("private-foreign", json.dumps(result))
        p["nodes"].reverse()
        for node in p["nodes"]:
            node["parents"].reverse()
        self.assertEqual(mod.run(q, PORTS), result)

    def test_dag_cycle_duplicate_missing_and_foreign_equivalent(self):
        q = read("request-trace_origin.json")
        q["payload"]["nodes"][0]["parents"] = ["b"]
        self.assert_failure(mod.run(q, PORTS), "rejected", "cycle")
        q = read("request-trace_origin.json")
        q["payload"]["nodes"].append(copy.deepcopy(q["payload"]["nodes"][0]))
        self.assert_failure(mod.run(q, PORTS), "rejected", "duplicate-node")
        missing = read("request-trace_origin.json")
        missing["payload"]["nodes"].pop(0)
        foreign = read("request-trace_origin.json")
        foreign["payload"]["nodes"][0]["scope"] = "fictional-other"
        self.assertEqual(mod.run(missing, PORTS), mod.run(foreign, PORTS))
        self.assert_failure(mod.run(foreign, PORTS), "blocked", "reference-unavailable")
        missing["payload"]["target"] = "nonexistent"
        self.assert_failure(mod.run(missing, PORTS), "blocked", "reference-unavailable")

    def test_iterative_graph_bound(self):
        q = read("request-trace_origin.json")
        p = q["payload"]
        p["nodes"] = [{"id": f"n{i}", "scope": p["scope"], "kind": "assembly",
                       "digest": "1"*64, "parents": [f"n{i-1}"] if i else []} for i in range(1000)]
        p["target"] = "n999"
        self.assertEqual(len(mod.run(q, PORTS)["data"]["trace"]), 1000)
        p["nodes"].append(copy.deepcopy(p["nodes"][0]))
        self.assert_failure(mod.run(q, PORTS), "rejected", "invalid-payload")

    def test_archive_byte_verifier_exact_and_hostile_members(self):
        content = b"fictional\x00bytes"
        raw = zip_bytes([("fixture/member.bin", content)])
        mod.verify_archive_member(raw, digest(raw), "fixture/member.bin", digest(content))
        for data, archive_hash, member, member_hash, code in (
            (raw + b"x", digest(raw), "fixture/member.bin", digest(content), "archive-digest-mismatch"),
            (raw, digest(raw), "fixture/member.bin", "0"*64, "member-digest-mismatch"),
            (raw, digest(raw), "missing.bin", digest(content), "archive-member-ambiguous-or-missing"),
            (raw, digest(raw), "../member.bin", digest(content), "invalid-reference"),
            (b"not zip", digest(b"not zip"), "fixture/member.bin", digest(content), "invalid-archive")):
            with self.subTest(code=code), self.assertRaises(mod.Failure) as err:
                mod.verify_archive_member(data, archive_hash, member, member_hash)
            self.assertEqual(err.exception.code, code)
        duplicate = zip_bytes([("fixture/member.bin", content)]*2)
        with self.assertRaises(mod.Failure) as err:
            mod.verify_archive_member(duplicate, digest(duplicate), "fixture/member.bin", digest(content))
        self.assertEqual(err.exception.code, "archive-member-ambiguous-or-missing")
        link = zipfile.ZipInfo("fixture/member.bin")
        link.create_system = 3
        link.external_attr = 0o120777 << 16
        symbolic = zip_bytes([(link, b"other")])
        with self.assertRaises(mod.Failure) as err:
            mod.verify_archive_member(symbolic, digest(symbolic), "fixture/member.bin", digest(b"other"))
        self.assertEqual(err.exception.code, "unsafe-archive-member")
        with patch.object(mod, "MAX_MEMBER_BYTES", 2), self.assertRaises(mod.Failure) as err:
            mod.verify_archive_member(raw, digest(raw), "fixture/member.bin", digest(content))
        self.assertEqual(err.exception.code, "archive-member-too-large")

    def test_archive_mode_end_to_end_using_fictional_catalogue_double(self):
        # This is an explicit catalogue test double, not evidence for the frozen catalogue.
        q = read("request-resolve_ref-archive.json")
        ref = q["payload"]["reference"]
        raw = zip_bytes([(ref["id"], b"fictional source")])
        ref["digest"] = q["payload"]["expected_digest"] = digest(b"fictional source")
        catalog = {"source_date": ref["version"], "components": [{
            "capability_id": ref["owner"], "archive": "fictional.zip", "archive_sha256": digest(raw),
            "evidence": [{"locator": ref["id"], "sha256": ref["digest"]}]}]}
        with patch.object(mod, "load_catalog", return_value=catalog):
            result = mod.run(q, {**PORTS, "fixture-archive": lambda r: arc_reply(r, raw)})
            self.assertEqual(result["data"]["evidence_level"], "verified-pinned-archive-member-bytes")
            self.assertNotIn("archive_base64", json.dumps(result))
            self.assert_failure(mod.run(q, PORTS), "blocked", "port-unavailable")
            self.assert_failure(mod.run(q, {**PORTS, "fixture-archive": lambda r: arc_reply(r, raw+b"x")}),
                                "rejected", "archive-digest-mismatch")
            self.assert_failure(mod.run(q, {**PORTS, "fixture-archive": lambda r: {**arc_reply(r, raw), "archive": "wrong.zip"}}),
                                "blocked", "archive-response-mismatch")

    @unittest.skipUnless(os.environ.get("ORK_P015_SMARTDUMP"), "supplied expanded SmartDump not configured")
    def test_supplied_snapshot_all_five_archives_and_eight_members(self):
        # Source archive path is explicitly specified by the test operator, never by a request.
        smartdump = Path(os.environ["ORK_P015_SMARTDUMP"])
        catalog = mod.load_catalog()
        self.assertEqual(digest(smartdump.read_bytes()), catalog["source_sha256"])
        owners = {o["capability_id"]:o for o in catalog["components"]}
        count = 0
        with zipfile.ZipFile(smartdump) as outer:
            for dependency in mod.C["owner_dependencies"]:
                owner = owners[dependency["capability_id"]]
                self.assertEqual(owner["evidence"], dependency["evidence"])
                self.assertIsNone(owner["adopted_contract"])
                raw = outer.read("smartdump/" + owner["archive"])
                for evidence in owner["evidence"]:
                    q = read("request-resolve_ref-archive.json")
                    q["payload"]["reference"].update(owner=owner["capability_id"], id=evidence["locator"],
                                                       digest=evidence["sha256"])
                    q["payload"]["expected_digest"] = evidence["sha256"]
                    result = mod.run(q, {**PORTS, "fixture-archive": lambda r: arc_reply(r, raw)})
                    self.assertEqual(result["status"], "ok", (owner["repository"], evidence["locator"], result))
                    self.assertEqual(result["data"]["evidence_level"], "verified-pinned-archive-member-bytes")
                    if q == read("request-resolve_ref-archive.json"):
                        self.assertEqual(result, read("result-resolve_ref-archive.json"))
                    count += 1
        self.assertEqual(count, 8)

    def test_all_fixture_envelopes_and_nested_success_schemas(self):
        requests = {}
        req_schema = json.loads((REPO/"schemas/workstream-request.schema.json").read_text())
        res_schema = json.loads((REPO/"schemas/workstream-result.schema.json").read_text())
        for file in FIX.glob("request-*.json"):
            q = json.loads(file.read_text())
            Draft202012Validator(req_schema).validate(q)
            requests[q["operation"], q["request_id"]] = q
        for file in FIX.glob("result-*.json"):
            result = json.loads(file.read_text())
            Draft202012Validator(res_schema).validate(result)
            q = requests[result["operation"], result["request_id"]]
            op = mod.C["operations"][q["operation"]]
            if result["status"] == "ok":
                Draft202012Validator(op["request_schema"]).validate(q["payload"])
                Draft202012Validator(op["result_schema"]).validate(result["data"])


if __name__ == "__main__":
    unittest.main()
