"""Verify the W002 authored fictional exercise, not native delivery or authorization."""
import copy
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
SCENARIOS = {s["id"]: s for s in PACK["models"][0]["scenarios"]}
MAPPING = {s["local_step"]: s for s in REPLAY["decision_mapping"]}


def inspect(f, recovered=False, sheet_bytes=None):
    """Read case-local fixture evidence, returning separate draft views for review.

    This code is not an access-control implementation. Never use its results to
    admit or transmit real records. The caller must be authorized to inspect fixtures.
    """
    s = SCENARIOS[f["scenario"]]
    ev = f["evidence"]
    scope, case, family = f["scope"], f["case_ref"], f["family_ref"]
    sheet = f["current_sheet"]
    recovery = f["interruption"]["recovery_evidence"]
    ref = lambda name: f"{case}:{name}"
    done = set()
    teacher_view = class_preview = None

    def scoped(e):
        return e.get("fictional") is True and (e.get("scope"), e.get("case_ref"), e.get("family_ref")) == (scope, case, family)

    def envelope(e, name, actor, version, guard):
        return (scoped(e) and e.get("ref") == ref(name) and e.get("version") == version
                and e.get("actor") == actor and (not guard or e.get("guard_reviewed") is True)
                and isinstance(e.get("payload"), dict))

    def payload(name):
        return ev[name]["payload"]

    # The event stream is separate from state snapshots; count distinct asks, not
    # topics, acknowledgements, teacher messages or retransmitted copies.
    events = f["events"]
    seen = set()
    request_count = 0
    event_ok = True
    for e in events:
        if (not scoped(e) or e.get("actor") != "parent-or-guardian"
                or not isinstance(e.get("ref"), str) or not e["ref"].startswith(case + ":")
                or e["ref"] in seen or type(e.get("sequence")) is not int or e["sequence"] < 0
                or not isinstance(e.get("topics"), list)):
            event_ok = False
            break
        seen.add(e["ref"])
        if e.get("kind") == "family_request":
            if not e["topics"] or not set(e["topics"]) <= {"drawing", "next_task"}:
                event_ok = False
                break
            request_count += 1
        elif e.get("kind") != "delivery_ack" or e["topics"]:
            event_ok = False
            break
    else:
        if [e["sequence"] for e in events] != sorted(set(e["sequence"] for e in events)):
            event_ok = False

    # Verify precisely the allowed one-page textual artifact; no untrusted path.
    filename = "sheet-" + s["id"] + ".txt"
    expected_text = (
        f'FICTIONAL LEARNING SHEET — {sheet["lesson"]}\n'
        f'Current version: {sheet["plan_version"]}\n'
        f'Previous marker (not current): {sheet["previous_marker"]}\n'
        f'Current activity diagram:\n[{sheet["start"]}]  ---->  [{sheet["current_marker"]}]\n'
        f'First task: {sheet["prompt"]}\n'
    ).encode("utf-8")
    if sheet_bytes is None:
        sheet_bytes = (ROOT / filename).read_bytes() if (ROOT / filename).is_file() else b""
    sheet_ok = (sheet.get("file") == filename and sheet.get("lesson") == f["lesson"]
                and sheet_bytes == expected_text
                and hashlib.sha256(sheet_bytes).hexdigest() == sheet.get("sha256")
                and len(sheet_bytes.splitlines()) <= 12 and len(sheet_bytes) < 1200)

    def check_recovery():
        if not recovered or not envelope(recovery, "recovery", "class-teacher", 2, True):
            return False
        r = recovery["payload"]
        receipt = r.get("receipt", {})
        return (r.get("prior_link_ref") == payload("step-04")["link_ref"]
                and r.get("delivery_ref") == ref("replacement")
                and r.get("delivery_ref") != r.get("prior_link_ref")
                and r.get("channel") == "family-folder" and r.get("recipient") == family
                and r.get("sheet") == sheet and sheet_ok
                and r.get("print_preview_checked") is True and r.get("one_page_readable") is True
                and r.get("fixture_access") == "allow_for_this_fixture_only"
                and receipt == {"kind": "fictional-family-ack", "ref": ref("ack"),
                                "delivery_ref": ref("replacement"), "recipient": family,
                                "sheet_sha256": sheet["sha256"], "received": True}
                and event_ok and any(e["ref"] == receipt["ref"] and e["kind"] == "delivery_ack" for e in events))

    # Fixed source graph: verify D02 and D03 independently, then D04, then D05.
    for t in s["steps"]:
        n = t["id"]
        e = ev.get(n, {})
        if not set(t["needs"]) <= done or not envelope(e, n, t["role"], 1, MAPPING[n]["source_guard"]):
            continue
        p = e["payload"]
        ok = False
        if n == "step-01":
            ok = (p.get("lesson") == f["lesson"] and bool(p.get("date")) and bool(p.get("learning_request"))
                  and isinstance(p.get("date"), str) and isinstance(p.get("learning_request"), str)
                  and event_ok and any(e["ref"] == p.get("request_ref") and e["kind"] == "family_request" for e in events))
            if ok:
                teacher_view = {k: p[k] for k in ("date", "learning_request")}
        elif n == "step-02":
            ok = sheet_ok and p.get("sheet") == sheet
        elif n == "step-03":
            ok = p.get("class_preview") == {"task_status": f["expected_class_status"]}
            if ok:
                class_preview = {"task_status": f["expected_class_status"]}
        elif n == "step-04":
            # Historical issuance is not access now. Blank, offline and withdrawn are all blocked.
            ok = (p.get("sheet_ref") == ref("step-02") and p.get("sheet_sha256") == sheet["sha256"]
                  and p.get("plan_version") == sheet["plan_version"] and p.get("link_ref") == ref("old-link")
                  and p.get("delivery_target") == family and p.get("issuance_state") == "fictionally-issued"
                  and p.get("current_link_state") in {"blank", "unavailable_offline", "withdrawn"})
        elif n == "step-05":
            ok = (check_recovery() and p.get("sheet_sha256") == sheet["sha256"]
                  and p.get("plan_version") == sheet["plan_version"] and p.get("recovery_ref") == ref("recovery")
                  and p.get("return_note") == {"start": sheet["start"], "first_task": sheet["prompt"], "pupil_indicated": True})
        if ok:
            done.add(n)
    return {"completed": sorted(done), "blocked": sorted(set(MAPPING) - done),
            "teacher_private_view": teacher_view, "class_preview": class_preview,
            "final_request_count": request_count if "step-05" in done and event_ok else None,
            "original_link_usable": False, "native_release_authorized": False,
            "native_effect": False}


class ReplayTests(unittest.TestCase):
    def test_source_mapping(self):
        self.assertEqual(set(SCENARIOS), {f["scenario"] for f in REPLAY["scenarios"]})
        for s in SCENARIOS.values():
            self.assertEqual([t["id"] for t in s["steps"]], list(MAPPING))
            roles = {r["id"]: r["title"] for r in PACK["models"][0]["roles"]}
            for t in s["steps"]:
                m = MAPPING[t["id"]]
                self.assertEqual((t["pattern_ref"], roles[t["role"]], t["needs"]), ("pattern:" + m["pattern"], m["actor"], m["needs"]))
            self.assertEqual(s["interruption"]["before"], "step-05")
            self.assertEqual(s["interruption"]["owner"], "class-teacher")

    def test_recovery_and_measure(self):
        for f in REPLAY["scenarios"]:
            with self.subTest(scenario=f["scenario"]):
                before, after = inspect(f), inspect(f, True)
                for k, v in f["expected_before_recovery"].items():
                    self.assertEqual(before[k], v)
                for k, v in f["expected_after_recovery"].items():
                    self.assertEqual(after[k], v)
                self.assertIsNone(before["final_request_count"])
                self.assertEqual(after["final_request_count"], f["expected_request_count"])
                self.assertFalse(after["native_release_authorized"])
                self.assertFalse(after["original_link_usable"])
                self.assertTrue(set(before["completed"]) <= set(after["completed"]))

    def test_missing_drawing_retains_independent_preview(self):
        for f in REPLAY["scenarios"]:
            bad = copy.deepcopy(f)
            del bad["evidence"]["step-02"]
            self.assertEqual(inspect(bad, True)["completed"], ["step-01", "step-03"])
            # Failure of privacy guard independently retains authored sheet.
            bad = copy.deepcopy(f)
            bad["evidence"]["step-03"]["guard_reviewed"] = False
            self.assertEqual(inspect(bad, True)["completed"], ["step-01", "step-02"])

    def test_step_scope_actor_version_and_guard(self):
        for f in REPLAY["scenarios"]:
            for name, m in MAPPING.items():
                for key, value in [("scope", "wrong"), ("family_ref", "wrong"), ("case_ref", "wrong"), ("ref", "wrong"),
                                   ("version", 0), ("actor", "wrong"), ("fictional", False)]:
                    with self.subTest(scenario=f["scenario"], step=name, key=key):
                        bad = copy.deepcopy(f)
                        bad["evidence"][name][key] = value
                        self.assertIn(name, inspect(bad, True)["blocked"])
                if m["source_guard"]:
                    bad = copy.deepcopy(f)
                    bad["evidence"][name]["guard_reviewed"] = False
                    self.assertIn(name, inspect(bad, True)["blocked"])

    def test_recovery_and_receipt_reject_wrong_values(self):
        for f in REPLAY["scenarios"]:
            for key, value in [("prior_link_ref", "wrong"), ("recipient", "wrong"), ("fixture_access", "denied"),
                               ("print_preview_checked", False), ("one_page_readable", False), ("channel", "class-feed"),
                               ("delivery_ref", f["evidence"]["step-04"]["payload"]["link_ref"])]:
                bad = copy.deepcopy(f)
                bad["interruption"]["recovery_evidence"]["payload"][key] = value
                self.assertEqual(inspect(bad, True)["blocked"], ["step-05"])
            for key, value in [("recipient", "wrong"), ("sheet_sha256", "0"*64), ("received", False), ("delivery_ref", "wrong")]:
                bad = copy.deepcopy(f)
                bad["interruption"]["recovery_evidence"]["payload"]["receipt"][key] = value
                self.assertEqual(inspect(bad, True)["blocked"], ["step-05"])
            for key, value in [("scope", "wrong"), ("version", 1), ("actor", "wrong"), ("guard_reviewed", False)]:
                bad = copy.deepcopy(f)
                bad["interruption"]["recovery_evidence"][key] = value
                self.assertEqual(inspect(bad, True)["blocked"], ["step-05"])

    def test_sheet_bytes_wrong_version_and_wrong_start(self):
        for f in REPLAY["scenarios"]:
            for content in (b"", b"blank page", b"stale drawing"):
                self.assertEqual(inspect(f, True, content)["completed"], ["step-01", "step-03"])
            bad = copy.deepcopy(f)
            bad["evidence"]["step-05"]["payload"]["plan_version"] = "old version"
            self.assertIn("step-05", inspect(bad, True)["blocked"])
            bad = copy.deepcopy(f)
            bad["evidence"]["step-05"]["payload"]["return_note"]["start"] = "wrong point"
            self.assertIn("step-05", inspect(bad, True)["blocked"])

    def test_privacy_and_allowlists(self):
        for f in REPLAY["scenarios"]:
            bad = copy.deepcopy(f)
            bad["evidence"]["step-01"]["payload"]["family_circumstances"] = "PRIVATE-SENTINEL"
            result = inspect(bad, True)
            self.assertEqual(set(result["teacher_private_view"]), {"date", "learning_request"})
            self.assertEqual(set(result["class_preview"]), {"task_status"})
            self.assertNotIn("PRIVATE-SENTINEL", json.dumps(result))
            self.assertNotIn(b"PRIVATE-SENTINEL", (ROOT / f["current_sheet"]["file"]).read_bytes())
            bad["evidence"]["step-03"]["payload"]["class_preview"]["family_circumstances"] = "PRIVATE-SENTINEL"
            denied = inspect(bad, True)
            self.assertIsNone(denied["class_preview"])
            self.assertEqual(denied["completed"], ["step-01", "step-02"])

    def test_independent_context_and_family_reuse(self):
        a, b, _ = REPLAY["scenarios"]
        bad = copy.deepcopy(a)
        bad["evidence"]["step-04"] = copy.deepcopy(b["evidence"]["step-04"])
        self.assertEqual(inspect(bad, True)["blocked"], ["step-04", "step-05"])
        bad = copy.deepcopy(a)
        bad["interruption"]["recovery_evidence"] = copy.deepcopy(b["interruption"]["recovery_evidence"])
        self.assertEqual(inspect(bad, True)["blocked"], ["step-05"])

    def test_metric_distinct_messages_and_receipt(self):
        for f in REPLAY["scenarios"]:
            # Count a two-topic first request once; acknowledgements are excluded.
            self.assertEqual(inspect(f, True)["final_request_count"], f["expected_request_count"])
            bad = copy.deepcopy(f)
            bad["events"].append(copy.deepcopy(bad["events"][0]))
            self.assertIsNone(inspect(bad, True)["final_request_count"])
            bad = copy.deepcopy(f)
            bad["events"] = [e for e in bad["events"] if e["kind"] != "delivery_ack"]
            self.assertIn("step-05", inspect(bad, True)["blocked"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
