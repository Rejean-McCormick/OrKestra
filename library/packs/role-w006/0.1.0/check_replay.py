"""Local fixed-fiction fixture verification; not an owner workflow or policy engine."""
from copy import deepcopy
from datetime import date
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import unittest

from pypdf import PdfReader

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / "replay.json").read_text())
STEPS = [f"step-{n:02}" for n in range(1, 7)]
ACTORS = ["driver", "driver", "records-clerk", "records-clerk", "language-reviewer", "driver"]
NEEDS = [[], ["step-01"], ["step-01"], ["step-02", "step-03"], ["step-04"], ["step-05"]]
GUARDS = [False, False, True, False, True, True]


def scoped(e, f, actor, ref, version, guard):
    return (e.get("scope"), e.get("case_ref"), e.get("actor"), e.get("ref"),
            e.get("version"), e.get("fictional")) == (
                f["scope"], f["case_ref"], actor, f["case_ref"] + ":" + ref, version, True
            ) and (not guard or e.get("guard_reviewed") is True)


def events_ok(f):
    events = f["events"]
    if not events or len({e["ref"] for e in events}) != len(events):
        return False
    topics = {"spanish-copy", "separate-location-labels", "complete-key", "correct-key", "correct-revision"}
    # Only authored topic values from this fixture's event vocabulary.
    for n, e in enumerate(events, 1):
        if not (e["scope"] == f["scope"] and e["case_ref"] == f["case_ref"]
                and e["actor"] == "driver" and e["fictional"] is True and e["sequence"] == n):
            return False
        if n == len(events):
            if e["kind"] != "receipt" or e["ref"] != f["case_ref"] + ":receipt-event" or e["topics"] != []:
                return False
        elif (e["kind"] != "request" or e["ref"] != f["case_ref"] + ":request-" + str(n)
              or not e["topics"] or not set(e["topics"]) <= topics):
            return False
    return len(events) >= 2


def packet_ok(f, packet, digest):
    """Match actual PDF bytes AND two-page revision/marker/legend evidence."""
    try:
        if sha256(packet).hexdigest() != digest:
            return False
        pages = PdfReader(BytesIO(packet)).pages
        if len(pages) != 2:
            return False
        first, second = (p.extract_text() for p in pages)
        header = f'Caso: {f["case_ref"]} | Revisión: {f["expected_revision"]}'
        for i, page in enumerate((first, second), 1):
            if not all(s in page for s in (header, "COPIA FICTICIA",
                                           "Determinación jurídica: pendiente", f"Página {i} de 2")):
                return False
        if not all(s in first for s in ("Marcador A", "Marcador B", "Dos referencias distintas")):
            return False
        pos = -1
        for k in f["expected_key"]:
            for s in (k["label"], k["source_label"], f'Marcador {k["pin"]} de la página 1'):
                pos = second.find(s, pos + 1)
                if pos == -1:
                    return False
        return "Acusar recibo no implica aceptar una determinación jurídica" in second
    except Exception:
        return False


def inspect(f, recovered=False, supplied_packet=None):
    done = []
    ev = f["evidence"]
    case, rev = f["case_ref"], f["expected_revision"]
    entries, key = f["expected_entries"], f["expected_key"]
    locations = [e["location"] for e in entries]
    # Validate literal fixture structure independently of completion expectations.
    distinct = (len(locations) == len(set(locations)) == 2
                and [e["pin"] for e in entries] == ["A", "B"]
                and [e["kind"] for e in entries] == ["meeting-point", "reported-location"]
                and [e["source_kind"] for e in entries] == ["dated-original-note", "driver-account"]
                and [e["source_ref"] for e in entries] == [case+":step-03", case+":step-02"]
                and [k["pin"] for k in key] == ["A", "B"]
                and len({k["label"] for k in key}) == 2
                and [k["source_ref"] for k in key] == [case+":step-03", case+":step-02"])
    for i, step in enumerate(STEPS):
        e = ev.get(step, {})
        if not set(NEEDS[i]) <= set(done) or not scoped(e, f, ACTORS[i], step, 1, GUARDS[i]):
            continue
        p = e.get("payload", {})
        if i == 0:
            ok = distinct and events_ok(f) and p.get("request_ref") == case+":request-1" and p.get("language") == "es" and p.get("format") == "paper" and p.get("landmarks") == locations
        elif i == 1:
            ok = p.get("account_kind") == "participant-report" and p.get("pins") == [{"pin": x["pin"], "location": x["location"]} for x in entries]
        elif i == 2:
            try:
                valid_date = date.fromisoformat(p.get("date", "")) is not None
            except (ValueError, TypeError):
                valid_date = False
            ok = valid_date and p.get("note_ref") == case+":original-note" and p.get("author_ref") == case+":fictional-note-author" and p.get("meeting_point") == locations[0] and p.get("earlier_wording") == f["expected_earlier_wording"] and p.get("note_kind") == "archival-fictional-note"
        elif i == 3:
            ok = p.get("revision") == rev and p.get("entries") == entries and p.get("history") == {"note_ref": case+":original-note", "earlier_wording": f["expected_earlier_wording"]} and p.get("legal_finding") == "open"
        elif i == 4:
            ok = p.get("revision") == rev and p.get("language") == "es" and p.get("key") == key and p.get("review_kind") == "fictional-language-review"
        else:
            r = f["interruption"]["recovery_evidence"]
            rp = r.get("payload", {})
            name = f'preview-{f["scenario"]}-complete.pdf'
            digest = rp.get("preview_sha256")
            packet = supplied_packet if supplied_packet is not None else (ROOT / name).read_bytes()
            ok = (recovered and scoped(r, f, "records-clerk", "print-recovery", 2, True)
                  and rp.get("revision") == rev and rp.get("preview_file") == name
                  and rp.get("page_count") == 2 and rp.get("delivered_together") is True
                  and rp.get("fixture_access") == "allow_this_fixture_only"
                  and rp.get("receipt_ref") == case+":receipt-event" and rp.get("legal_finding") == "open"
                  and packet_ok(f, packet, digest)
                  and p.get("revision") == rev and p.get("language") == "es" and p.get("format") == "paper"
                  and p.get("pin_labels") == key and p.get("receipt_ref") == case+":receipt-event"
                  and p.get("packet_ref") == r.get("ref") and p.get("received_both_pages") is True
                  and p.get("legal_finding") == "open" and p.get("acknowledgement_kind") == "receipt-only"
                  and p.get("preview_sha256") == digest)
        if ok:
            done.append(step)
    return {"completed": done, "blocked": [s for s in STEPS if s not in done],
            "request_count": sum(e["kind"] == "request" for e in f["events"]) if STEPS[-1] in done else None,
            "native_effect": False, "legal_finding": "open"}


def driver_projection(f, scope, case, audience, marker, recovered):
    # Deliberately fixed fictional allowlist, NOT native authentication or authorization.
    if (scope, case, audience, marker) != (f["scope"], f["case_ref"], "driver", "allow_this_fixture_only") or STEPS[-1] not in inspect(f, recovered)["completed"]:
        return {}
    return {"case_ref": case, "revision": f["expected_revision"], "language": "es",
            "key": [{"pin": k["pin"], "location_label": k["label"], "source_label": k["source_label"]}
                    for k in f["expected_key"]]}


class TestReplay(unittest.TestCase):
    def fixtures(self):
        return deepcopy(DATA["scenarios"])

    def test_native_mapping(self):
        for i, m in enumerate(DATA["decision_mapping"]):
            self.assertEqual((m["native_decision"], m["local_step"], m["pattern"], m["needs"], m["source_guard"]),
                             (f"D{i+1:02}", STEPS[i], ["M01", "M17", "M38", "M42", "M32", "M26"][i], NEEDS[i], GUARDS[i]))

    def test_original_and_variants(self):
        for f in self.fixtures():
            with self.subTest(scenario=f["scenario"]):
                self.assertEqual(inspect(f)["completed"], f["expected_before_recovery"]["completed"])
                self.assertEqual(inspect(f)["blocked"], ["step-06"])
                final = inspect(f, True)
                self.assertEqual(final["completed"], STEPS)
                self.assertEqual(final["request_count"], f["expected_request_count"])
                self.assertFalse(final["native_effect"])
                self.assertEqual(final["legal_finding"], "open")

    def test_actual_failed_and_corrected_pdf(self):
        for f in self.fixtures():
            fail = f["interruption"]["failed_preview"]
            raw = (ROOT / fail["file"]).read_bytes()
            self.assertEqual(sha256(raw).hexdigest(), fail["sha256"])
            self.assertEqual(len(PdfReader(BytesIO(raw)).pages), 2 if f["print_failure"] == "stale-key" else 1)
            self.assertFalse(packet_ok(f, raw, fail["sha256"]))
            rp = f["interruption"]["recovery_evidence"]["payload"]
            good = (ROOT / rp["preview_file"]).read_bytes()
            self.assertTrue(packet_ok(f, good, rp["preview_sha256"]))
            self.assertIn("step-06", inspect(f, True, raw)["blocked"])
            self.assertIn("step-06", inspect(f, True, good + b"altered")["blocked"])

    def test_independent_work(self):
        for absent, preserved in (("step-02", "step-03"), ("step-03", "step-02")):
            f = self.fixtures()[0]; del f["evidence"][absent]
            outcome = inspect(f, True)
            self.assertIn(preserved, outcome["completed"])
            self.assertTrue(set(["step-04", "step-05", "step-06"]) <= set(outcome["blocked"]))

    def test_missing_and_denied_guard(self):
        for step in ("step-03", "step-05", "step-06"):
            f = self.fixtures()[0]; f["evidence"][step]["guard_reviewed"] = False
            self.assertIn(step, inspect(f, True)["blocked"])

    def test_wrong_record_and_translation(self):
        for step, field, value in (("step-03", "author_ref", ""), ("step-04", "history", {}),
                                    ("step-04", "entries", []), ("step-05", "key", []),
                                    ("step-05", "revision", "Q17-R1"), ("step-04", "legal_finding", "closed")):
            f = self.fixtures()[0]; f["evidence"][step]["payload"][field] = value
            self.assertIn(step, inspect(f, True)["blocked"])

    def test_recovery_and_receipt_failures(self):
        for field, value in (("delivered_together", False), ("fixture_access", "deny"), ("revision", "Q17-R1"), ("preview_sha256", "0"*64), ("page_count", 1)):
            f = self.fixtures()[0]; f["interruption"]["recovery_evidence"]["payload"][field] = value
            self.assertEqual(inspect(f, True)["blocked"], ["step-06"])
        for field, value in (("acknowledgement_kind", "legal-acceptance"), ("received_both_pages", False), ("revision", "Q17-R1"), ("pin_labels", []), ("preview_sha256", "0"*64)):
            f = self.fixtures()[0]; f["evidence"]["step-06"]["payload"][field] = value
            self.assertEqual(inspect(f, True)["blocked"], ["step-06"])

    def test_wrong_scope(self):
        for step in STEPS:
            f, other, _ = self.fixtures(); f["evidence"][step] = other["evidence"][step]
            self.assertIn(step, inspect(f, True)["blocked"])
        f, other, _ = self.fixtures()
        f["interruption"]["recovery_evidence"] = other["interruption"]["recovery_evidence"]
        self.assertEqual(inspect(f, True)["blocked"], ["step-06"])

    def test_request_count(self):
        f = self.fixtures()[0]; f["events"].insert(1, deepcopy(f["events"][0]))
        self.assertIsNone(inspect(f, True)["request_count"])

    def test_projection(self):
        for f in self.fixtures():
            args = [f, f["scope"], f["case_ref"], "driver", "allow_this_fixture_only", True]
            result = driver_projection(*args)
            self.assertEqual(set(result), {"case_ref", "revision", "language", "key"})
            self.assertEqual(set(result["key"][0]), {"pin", "location_label", "source_label"})
            for i, bad in ((1, "other-scope"), (2, "other-case"), (3, "public"), (4, "deny"), (5, False)):
                changed = args.copy(); changed[i] = bad
                self.assertEqual(driver_projection(*changed), {})


if __name__ == "__main__":
    unittest.main(verbosity=2)
