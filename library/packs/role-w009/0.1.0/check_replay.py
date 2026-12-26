"""Fixed fictional W009 evidence rehearsal. No actual application transmission."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / "replay.json").read_text())
STEPS = [f"step-{i:02}" for i in range(1, 7)]
ACTORS = ["job-seeker", "volunteer-coordinator", "job-seeker", "job-seeker", "job-seeker", "hiring-coordinator"]
NEEDS = [[], ["step-01"], ["step-01"], ["step-02", "step-03"], ["step-04"], ["step-05"]]
GUARDS = [False, True, True, False, True, True]


def digest(b):
    return sha256(b).hexdigest()


def note_digest(n):
    return digest(json.dumps(n, sort_keys=True, separators=(",", ":")).encode())


def scoped(e, f, ref, actor, version=1, guard=True):
    return (e.get("scope"), e.get("vacancy_ref"), e.get("ref"), e.get("actor"), e.get("version"), e.get("fictional")) == (
        f["scope"], f["vacancy_ref"], f["vacancy_ref"]+":"+ref, actor, version, True
    ) and (not guard or e.get("guard_reviewed") is True)


def applicant_rows(entries):
    return [e for e in entries if e["contributor"] == "applicant" and e["credit"] == "confirmed"]


def key(e):
    return (e["repair"], e["part"], e["skill"])


def unsupported_count(claims, samples, witness):
    """Count individual claims without a matching sample OR witness row.
    Attribution itself is separately gated by the reviewed contributor note.
    """
    supported = {key(e) for e in samples} | {key(e) for e in witness}
    return sum(key(c) not in supported for c in claims)


def attachment(s):
    return {k: s[k] for k in ("repair", "part", "file", "sha256", "kind")}


def sample_ok(f, s, rid, supplied=None):
    expected_name = f'sample-{f["scenario"]}-{rid.lower()}.svg'
    permit = s["permission"]
    if not (s["repair"] == rid and s["kind"] == "fictional-close-up-diagram"
            and s["file"] == expected_name and s["patron_details_removed"] is True
            and s["skill"] == f["vacancy"]["requested_skill"]
            and permit == {"ref": f["vacancy_ref"]+":permit-"+rid, "scope": f["scope"],
                           "vacancy_ref": f["vacancy_ref"], "recipient": f["vacancy"]["recipient"],
                           "sha256": s["sha256"], "state": "allowed", "fictional": True,
                           "issuer": "fictional-sample-rights-holder", "revision": 1}):
        return False
    try:
        raw = supplied if supplied is not None else (ROOT / expected_name).read_bytes()
        if digest(raw) != s["sha256"]:
            return False
        # Fixed authored SVG primitives only; no remote references, embedded images or scripts.
        root = ET.fromstring(raw)
        prefix = "{http://www.w3.org/2000/svg}"
        if root.tag != prefix+"svg" or any(e.tag not in {prefix+x for x in ("svg", "rect", "text", "path")} for e in root.iter()):
            return False
        if any("href" in attr or attr.lower().startswith("on") for e in root.iter() for attr in e.attrib):
            return False
        content = " ".join(e.text or "" for e in root.iter(prefix+"text"))
        return ("FICTIONAL CLOSE-UP DIAGRAM" in content and rid in content and s["part"] in content
                and "FICTIONAL-PRIVATE" not in content)
    except (OSError, ValueError, ET.ParseError):
        return False


def recovery(f):
    """Return current reviewed attribution and permitted samples; never infer credits."""
    x = f["interruption"]
    ev = f["evidence"]
    rev = x["revised_note"]
    note = rev["payload"]["note"]
    original = ev["step-02"]["payload"]["entries"]
    shared = x["shared_repair"]
    if not (x["before"] == "step-04" and x["owner"] == "volunteer-coordinator" and x["pattern"] == "M23"
            and scoped(rev, f, "revised-note", "volunteer-coordinator", 2)
            and rev["payload"]["supersedes_revision"] == 1 and note["revision"] == 2
            and rev["payload"]["note_sha256"] == note_digest(note)
            and applicant_rows(note["entries"]) == applicant_rows(original)
            and len(note["entries"]) == len(original) == 4):
        return None
    old = [e for e in original if e["contributor"] == "unresolved-shared"]
    other = [e for e in note["entries"] if e["contributor"] == "co-contributor"]
    if not (len(old) == len(other) == 1 and old[0]["repair"] == shared == other[0]["repair"]
            and key(old[0]) == key(other[0]) and other[0]["credit"] in ("confirmed", "disputed")
            and any(e["repair"] == shared and e["part"] != other[0]["part"] for e in applicant_rows(note["entries"]))):
        return None
    disputes = [{"repair": shared, "part": other[0]["part"]}] if other[0]["credit"] == "disputed" else []
    if note["omitted_disputed_parts"] != disputes:
        return None
    checks = x["contributor_checks"]
    if len(checks) != 2:
        return None
    for check, ref, actor in zip(checks, ("check-applicant", "check-co-contributor"), ("job-seeker", "co-contributor")):
        if not scoped(check, f, ref, actor, 2) or check["payload"] != {
            "note_sha256": rev["payload"]["note_sha256"], "repair": shared, "acknowledged": True, "disputed_parts": disputes
        }:
            return None
    samples = ev["step-03"]["payload"]["samples"]
    excluded = set()
    for w in x["permission_withdrawals"]:
        matches = [s for s in samples if s["repair"] == w["repair"] and s["file"] == w["file"]
                   and s["sha256"] == w["sha256"] and s["permission"]["ref"] == w["permission_ref"]]
        if len(matches) != 1 or w["repair"] in excluded or not (
            w["state"] == "withdrawn" and w["scope"] == f["scope"] and w["vacancy_ref"] == f["vacancy_ref"]
            and w["actor"] == "fictional-sample-rights-holder" and w["fictional"] is True and w["revision"] == 2
        ):
            return None
        excluded.add(w["repair"])
    kept = [s for s in samples if s["repair"] not in excluded]
    rows = [e for e in applicant_rows(note["entries"]) if e["repair"] not in excluded]
    if {key(s) for s in kept} != {key(e) for e in rows} or not rows:
        return None
    omissions = [{"repair": d["repair"], "part": d["part"], "reason": "disputed-contribution"} for d in disputes]
    omissions += [{"repair": e["repair"], "part": e["part"], "reason": "permission-withdrawn"}
                  for e in applicant_rows(note["entries"]) if e["repair"] in excluded]
    claims = [{"id": "claim-"+e["repair"].lower(), **{k: e[k] for k in ("repair", "part", "skill", "contributor")}} for e in rows]
    witness = [{k: e[k] for k in ("repair", "part", "skill", "contributor")} for e in rows]
    packet = {"classification": "fictional_simulation", "vacancy_ref": f["vacancy_ref"],
              "recipient": f["vacancy"]["recipient"], "skill": f["vacancy"]["requested_skill"], "claims": claims,
              "contribution_sentence": "I completed hand stitching on "+", ".join(e["repair"]+" ("+e["part"]+")" for e in claims)+".",
              "attachments": [attachment(s) for s in kept], "witness_summary": witness}
    return packet, omissions, kept


def inspect(f, recovered=False, packet_bytes=None, receipt_bytes=None):
    done = []
    ev = f["evidence"]
    vac = f["vacancy"]
    packet = None
    for i, step in enumerate(STEPS):
        e = ev.get(step, {})
        if not set(NEEDS[i]) <= set(done) or not scoped(e, f, step, ACTORS[i], guard=GUARDS[i]):
            continue
        try:
            p = e["payload"]; rid = ev["step-01"]["payload"]["repair_ids"]
            if i == 0:
                ok = (vac["ref"] == f["vacancy_ref"] == p["vacancy_ref"] and vac["fictional"] is True
                      and vac["recipient"] == "fictional-hiring:"+f["vacancy_ref"]
                      and p["skill"] == vac["requested_skill"] == "hand stitching"
                      and len(rid) == len(set(rid)) == 3 and all(x.isalnum() for x in rid))
            elif i == 1:
                app = applicant_rows(p["entries"])
                old = [x for x in p["entries"] if x["contributor"] == "unresolved-shared"]
                ok = (p["revision"] == 1 and p["shift_ref"] == f["vacancy_ref"]+":fictional-mending-shift"
                      and p["source_kind"] == "fictional-shift-log" and len(p["entries"]) == 4
                      and [x["repair"] for x in app] == rid and len(old) == 1 and old[0]["credit"] == "unreviewed"
                      and old[0]["repair"] == f["interruption"]["shared_repair"]
                      and all(x["skill"] == vac["requested_skill"] and x["part"] for x in p["entries"]))
            elif i == 2:
                ok = (p["projection_reviewed"] is True and len(p["samples"]) == 3
                      and all(sample_ok(f, s, x) for s, x in zip(p["samples"], rid)))
            elif i == 3:
                result = recovery(f) if recovered else None
                if result is None:
                    continue
                expected, omissions, kept = result
                name = f'packet-{f["scenario"]}.json'
                raw = packet_bytes if packet_bytes is not None else (ROOT / name).read_bytes()
                packet = json.loads(raw)
                ok = (p["packet_file"] == name and p["packet_sha256"] == digest(raw)
                      and p["note_sha256"] == f["interruption"]["revised_note"]["payload"]["note_sha256"]
                      and p["claims"] == expected["claims"] and p["omitted_claims"] == omissions and packet == expected
                      and unsupported_count(packet["claims"], kept, packet["witness_summary"]) == 0)
            elif i == 4:
                ok = (p["recipient"] == vac["recipient"] and p["vacancy_ref"] == vac["ref"]
                      and p["packet_sha256"] == ev["step-04"]["payload"]["packet_sha256"]
                      and p["attachments"] == packet["attachments"] and p["submission_ref"] == vac["ref"]+":simulated-submission"
                      and p["fixture_access"] == "allow_this_fixture_only" and p["mode"] == "simulation-only")
            else:
                name = f'receipt-{f["scenario"]}.json'
                raw = receipt_bytes if receipt_bytes is not None else (ROOT / name).read_bytes()
                r = json.loads(raw); sub = ev["step-05"]["payload"]
                expected = {"classification": "fictional_simulation", "vacancy_ref": vac["ref"], "recipient": vac["recipient"],
                            "submission_ref": sub["submission_ref"], "packet_sha256": sub["packet_sha256"],
                            "attachments": sub["attachments"], "receipt_kind": "receipt-only", "native_effect": False}
                ok = (p["receipt_file"] == name and p["receipt_sha256"] == digest(raw) and r == expected
                      and all(p[k] == expected[k] for k in ("submission_ref", "vacancy_ref", "packet_sha256", "attachments", "receipt_kind"))
                      and p["visible_to"] == "applicant")
            if ok:
                done.append(step)
        except (KeyError, TypeError, ValueError, OSError):
            continue
    submitted = "step-05" in done
    return {"completed": done, "blocked": [s for s in STEPS if s not in done],
            "unsupported_skill_claims": unsupported_count(packet["claims"],
                [dict(a, skill=packet["skill"]) for a in packet["attachments"]], packet["witness_summary"]) if submitted else None,
            "submitted_claims": len(packet["claims"]) if submitted else None, "native_effect": False}


def hiring_projection(f, scope, vacancy, audience, marker, recovered):
    if (scope, vacancy, audience, marker) != (f["scope"], f["vacancy_ref"], f["vacancy"]["recipient"], "allow_this_fixture_only"):
        return {}
    if "step-05" not in inspect(f, recovered)["completed"]:
        return {}
    return json.loads((ROOT / f'packet-{f["scenario"]}.json').read_text())


def applicant_receipt_projection(f, scope, vacancy, audience, marker, recovered):
    if (scope, vacancy, audience, marker) != (f["scope"], f["vacancy_ref"], "applicant", "allow_this_fixture_only"):
        return {}
    if "step-06" not in inspect(f, recovered)["completed"]:
        return {}
    return json.loads((ROOT / f'receipt-{f["scenario"]}.json').read_text())


class TestReplay(unittest.TestCase):
    def fixtures(self):
        return deepcopy(DATA["scenarios"])

    def test_mapping(self):
        for i, d in enumerate(DATA["decision_mapping"]):
            self.assertEqual((d["native_decision"], d["local_step"], d["pattern"], d["needs"], d["source_guard"]),
                (f"D{i+1:02}", STEPS[i], ["M03", "M38", "M14", "M09", "M35", "M26"][i], NEEDS[i], GUARDS[i]))
        self.assertEqual(DATA["source_exception"]["pattern"], "M23")
        self.assertEqual(DATA["source_exception"]["before"], "step-04")

    def test_original_and_variants(self):
        for f in self.fixtures():
            before, after = inspect(f), inspect(f, True)
            self.assertEqual(before["completed"], f["expected_before_recovery"]["completed"])
            self.assertEqual(before["blocked"], f["expected_before_recovery"]["blocked"])
            self.assertIsNone(before["unsupported_skill_claims"])
            self.assertEqual(after, f["expected_after_recovery"])

    def test_independent_branches(self):
        for absent, kept in (("step-02", "step-03"), ("step-03", "step-02")):
            f = self.fixtures()[0]; del f["evidence"][absent]
            result = inspect(f, True)
            self.assertIn(kept, result["completed"])
            self.assertTrue({"step-04", "step-05", "step-06"} <= set(result["blocked"]))

    def test_contributor_checks(self):
        for i in range(2):
            f = self.fixtures()[0]; f["interruption"]["contributor_checks"][i]["payload"]["acknowledged"] = False
            self.assertEqual(inspect(f, True)["blocked"], ["step-04", "step-05", "step-06"])
        f = self.fixtures()[0]; f["interruption"]["contributor_checks"][1]["payload"]["note_sha256"] = "0"*64
        self.assertIn("step-04", inspect(f, True)["blocked"])

    def test_inaccurate_credits(self):
        f = self.fixtures()[0]; r = f["interruption"]["revised_note"]["payload"]
        r["note"]["entries"][-1]["contributor"] = "applicant"
        r["note_sha256"] = note_digest(r["note"])
        self.assertIn("step-04", inspect(f, True)["blocked"])

    def test_sample_permission_and_bytes(self):
        for k, v in (("state", "withdrawn"), ("recipient", "other"), ("scope", "foreign"), ("sha256", "0"*64), ("issuer", "unknown"), ("revision", 0)):
            f = self.fixtures()[0]; f["evidence"]["step-03"]["payload"]["samples"][0]["permission"][k] = v
            self.assertIn("step-03", inspect(f, True)["blocked"])
        for f in self.fixtures():
            for s in f["evidence"]["step-03"]["payload"]["samples"]:
                self.assertTrue(sample_ok(f, s, s["repair"]))
                self.assertFalse(sample_ok(f, s, s["repair"], (ROOT/s["file"]).read_bytes()+b"altered"))

    def test_omissions_and_withdrawal(self):
        f = self.fixtures()[2]; actual = hiring_projection(f, f["scope"], f["vacancy_ref"], f["vacancy"]["recipient"], "allow_this_fixture_only", True)
        self.assertEqual(len(actual["attachments"]), 2)
        self.assertEqual(len(actual["claims"]), 2)
        self.assertNotIn("C303", json.dumps(actual)); self.assertNotIn("replacement handle", json.dumps(actual))
        f["interruption"]["permission_withdrawals"] = []
        self.assertIn("step-04", inspect(f, True)["blocked"])

    def test_measure(self):
        f = self.fixtures()[0]; p = json.loads((ROOT/"packet-original.json").read_text())
        claims = p["claims"]; samples = [dict(a, skill=p["skill"]) for a in p["attachments"]]
        self.assertEqual(unsupported_count(claims, [], p["witness_summary"]), 0)
        self.assertEqual(unsupported_count(claims, samples, []), 0)
        self.assertEqual(unsupported_count(claims, [], p["witness_summary"][:2]), 1)
        self.assertEqual(unsupported_count(claims+[dict(claims[0], part="unbacked claim")], samples, p["witness_summary"]), 1)

    def test_packet_and_receipt(self):
        f = self.fixtures()[0]; raw = (ROOT/"packet-original.json").read_bytes()
        self.assertIn("step-04", inspect(f, True, packet_bytes=raw+b" ")["blocked"])
        altered = json.loads(raw); altered["patron_name"] = "FICTIONAL-PRIVATE-TAG"
        forged = json.dumps(altered).encode(); f["evidence"]["step-04"]["payload"]["packet_sha256"] = digest(forged)
        self.assertIn("step-04", inspect(f, True, packet_bytes=forged)["blocked"])
        f = self.fixtures()[0]; unbacked = json.loads(raw)
        unbacked["claims"].append(dict(unbacked["claims"][0], id="claim-invented", part="unsupported"))
        forged = json.dumps(unbacked).encode()
        f["evidence"]["step-04"]["payload"]["packet_sha256"] = digest(forged)
        self.assertIn("step-04", inspect(f, True, packet_bytes=forged)["blocked"])
        f = self.fixtures()[0]; receipt = json.loads((ROOT/"receipt-original.json").read_text()); receipt["attachments"].pop()
        forged = json.dumps(receipt).encode(); f["evidence"]["step-06"]["payload"]["receipt_sha256"] = digest(forged)
        self.assertIn("step-06", inspect(f, True, receipt_bytes=forged)["blocked"])
        f = self.fixtures()[0]; f["evidence"]["step-05"]["payload"]["recipient"] = "wrong"
        self.assertIn("step-05", inspect(f, True)["blocked"])

    def test_guards_scope_and_projection(self):
        for step in ("step-02", "step-03", "step-05", "step-06"):
            f = self.fixtures()[0]; f["evidence"][step]["guard_reviewed"] = False
            self.assertIn(step, inspect(f, True)["blocked"])
        for step in STEPS:
            f, other, _ = self.fixtures(); f["evidence"][step] = other["evidence"][step]
            self.assertIn(step, inspect(f, True)["blocked"])
        for f in self.fixtures():
            args = [f, f["scope"], f["vacancy_ref"], f["vacancy"]["recipient"], "allow_this_fixture_only", True]
            result = hiring_projection(*args); self.assertTrue(result)
            for banned in ("FICTIONAL-PRIVATE", "shift_ref", "co-contributor", "raw_private_tags"):
                self.assertNotIn(banned, json.dumps(result))
            for i, bad in ((1,"other"), (2,"other"), (3,"public"), (4,"deny"), (5,False)):
                changed=args.copy(); changed[i]=bad; self.assertEqual(hiring_projection(*changed), {})
            receipt_args = [f, f["scope"], f["vacancy_ref"], "applicant", "allow_this_fixture_only", True]
            self.assertEqual(applicant_receipt_projection(*receipt_args)["attachments"], result["attachments"])
            for i, bad in ((1,"other"), (2,"other"), (3,"public"), (4,"deny"), (5,False)):
                changed=receipt_args.copy(); changed[i]=bad; self.assertEqual(applicant_receipt_projection(*changed), {})


if __name__ == "__main__":
    unittest.main(verbosity=2)
