"""Offline checks for authored fictional W016 evidence; not a grading or workflow engine."""
import copy
import csv
import hashlib
import io
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIXTURE = json.loads((ROOT / "replay.json").read_text())
PACK = json.loads((ROOT / "pack.json").read_text())
SOURCE = json.loads((ROOT / "source-verification.json").read_text())
RUBRIC = ["minute", "value", "unit", "explicit-gap", "qualify-uncertainty"]
MINUTES = list(range(5))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def parse_csv(text):
    """Strict fictional five-minute extract: blank is None, literal 0 is observed."""
    reader = csv.reader(io.StringIO(text), strict=True)
    require(next(reader, None) == ["minute", "value"], "wrong source columns")
    rows = []
    for row in reader:
        require(len(row) == 2 and re.fullmatch(r"0[0-4]", row[0]) is not None, "invalid minute")
        require(row[1] == "" or re.fullmatch(r"0|[1-9][0-9]*", row[1]) is not None,
                "invalid sample, no implicit conversion")
        value = None if row[1] == "" else int(row[1])
        rows.append({"minute": int(row[0]), "value": value,
                     "status": "missing" if value is None else "observed"})
    require([r["minute"] for r in rows] == MINUTES, "missing, duplicate or reordered minute")
    return rows


def scope(record, case, principal, field="owner"):
    require(record["context"] == case["context"] and record[field] == principal,
            "wrong evidence compartment")
    if "classification" in record:
        require(record["classification"] == "fictional_simulation", "not a fictional fixture")


def recover(case):
    raw, notes, before, after = [case[k] for k in
                                 ("source_view", "display_notes", "extract_before", "extract_after")]
    proof = case["recovery"]
    scope(raw, case, "group-b")
    scope(notes, case, "group-a")
    scope(before, case, "group-b")
    scope(after, case, "group-b")
    scope(proof, case, "group-b")
    require(raw["source_id"] == "sample-view" and notes["note_id"] == "display-notes"
            and before["extract_id"] == after["extract_id"] == "sample-extract", "wrong evidence object")
    require(raw["revision"] == notes["revision"] == before["revision"] == 1
            and after["revision"] == before["revision"] + 1, "wrong or stale revision")
    require(all(o["unit"] == case["unit"] for o in (raw, notes, before, after)), "unit mismatch")
    require(proof["source_view_digest"] == before["source_view_digest"] == after["source_view_digest"] == digest(raw),
            "unattached original source view")
    require(proof["old_digest"] == digest(before) and proof["current_digest"] == digest(after)
            and proof["retained_notes_digest"] == digest(notes), "recovery digest mismatch")
    source_rows, old_rows, repaired_rows = [parse_csv(o["csv"]) for o in (raw, before, after)]
    missing = [r["minute"] for r in source_rows if r["status"] == "missing"]
    require(missing == [2] and notes["pause_minute"] == 2, "source missing minute changed")
    require(notes["observations"] == [{"minute": r["minute"], "value": r["value"]}
                                      for r in source_rows if r["status"] == "observed"],
            "independent display notes disagree with original observed points")
    differences = [r["minute"] for r, old in zip(source_rows, old_rows) if r != old]
    require(bool(differences) and 2 in differences and old_rows[2]["value"] == 0,
            "interruption must show actual blank-to-zero discrepancy")
    require(proof["corrected_minutes"] == differences and proof["missing_minutes"] == missing,
            "incorrect repair scope")
    require(repaired_rows == source_rows, "corrected extract must retain all original cells")
    require(proof["method"] in {"manual-mark-with-attached-original-view", "source-comparison-and-corrected-extract"}
            and proof["guard_confirmation"] == "fictional_second_group_review",
            "missing scoped synthetic guard confirmation")
    expected_timeline = {"context": case["context"], "unit": case["unit"], "rows": source_rows,
                         "source_view_digest": digest(raw), "extract_digest": digest(after),
                         "display_notes_digest": digest(notes), "classification": "fictional_simulation"}
    require(case["timeline"] == expected_timeline, "timeline disagrees with pinned evidence")
    return expected_timeline


def classify_claim(claim, timeline):
    """Evaluate explicit structured assertions only; not NLP, grading, interpolation or truth."""
    samples = {r["minute"]: r for r in timeline["rows"]}
    require(set(claim) == {"id", "kind", "minutes", "value", "unit"}, "unexpected claim fields")
    require(isinstance(claim["id"], str) and bool(claim["id"]), "claim ID required")
    minutes = claim["minutes"]
    require(bool(minutes) and all(type(m) is int and m in samples for m in minutes)
            and minutes == sorted(set(minutes)), "invalid claim references")
    require(claim["unit"] == timeline["unit"], "claim has wrong unit")
    kind, asserted = claim["kind"], claim["value"]
    missing = [m for m in minutes if samples[m]["status"] == "missing"]
    observed = [samples[m]["value"] for m in minutes if m not in missing]
    if kind == "unknown":
        require(asserted is None and len(missing) == len(minutes), "unknown assertion not a missing sample")
        return False
    require(type(asserted) is int and asserted >= 0, "numeric assertion required")
    if kind == "assumed_zero":
        require(asserted == 0 and len(missing) == len(minutes), "assumption must target missing minute")
        return True
    if kind == "continuous_constant":
        require(len(minutes) >= 2 and minutes == list(range(minutes[0], minutes[-1]+1)),
                "continuous assertion must name the complete interval")
    elif kind == "observed_equal":
        require(len(minutes) >= 2, "comparison needs two or more points")
    elif kind == "observed_value":
        require(len(minutes) == 1, "individual observation needs one minute")
    else:
        raise ValueError("unknown structured claim kind")
    require(all(value == asserted for value in observed), "assertion contradicts an observed sample")
    # If a numeric assertion depends on any unobserved minute, count it once; merely
    # reporting that minute as unknown is not reliance. Even equality of discrete
    # observed endpoints never establishes uninterrupted continuity between points.
    return bool(missing)


def check_reports(case, timeline):
    initial = case["initial_reports"]
    feedback = case["feedback"]
    revised = case["revised_reports"]
    groups = {"group-a", "group-b"}
    for records in (initial, feedback, revised):
        require(len(records) == 2 and {r["recipient"] for r in records} == groups,
                "two separate group records required")
    init = {r["recipient"]: r for r in initial}
    fb = {r["recipient"]: r for r in feedback}
    rev = {r["recipient"]: r for r in revised}
    flagged = []
    visited = set()
    for who in sorted(groups):
        prior, note, current = init[who], fb[who], rev[who]
        for record in (prior, note, current):
            scope(record, case, who, "recipient")
            require(record["report_id"] == who + "-report", "wrong group report")
        require(prior["revision"] == 1 and current["revision"] == prior["revision"] + 1
                and current["prior_digest"] == digest(prior), "stale or mismatched report revision")
        require(prior["unit"] == current["unit"] == case["unit"], "report unit mismatch")
        require(note["initial_digest"] == digest(prior) and note["timeline_digest"] == digest(timeline)
                and current["timeline_digest"] == digest(timeline), "feedback does not refer to current timeline and initial report")
        require(note["teacher"] == "teacher" and note["guard_confirmation"] == "fictional_teacher_review"
                and note["feedback"].strip(), "missing private feedback review")
        require(current["feedback_digest"] == digest(note)
                and current["guard_confirmation"] == "fictional_teacher_review",
                "revision lacks linked private feedback or explicit review")
        require(current["marked_gap_minutes"] == [2], "gap must be explicitly marked in each revision")
        require(bool(prior["claims"]) and bool(current["claims"]), "missing conclusion")
        for claim in prior["claims"]:
            classify_claim(claim, timeline)
        for claim in current["claims"]:
            require(claim["id"] not in visited, "duplicate revised conclusion ID")
            visited.add(claim["id"])
            if classify_claim(claim, timeline):
                flagged.append(claim["id"])
    return sorted(flagged), len(visited)


def check_extract(candidate, timeline):
    """Allowlist and compare to separate fictional timeline; not a publishing function."""
    require(set(candidate) == {"unit", "rows"}, "non-allowlisted extract fields")
    require(candidate["unit"] == timeline["unit"] and len(candidate["rows"]) == 5,
            "wrong extract unit or length")
    for row in candidate["rows"]:
        require(set(row) == {"minute", "value", "status"}, "private extract fields")
        require(type(row["minute"]) is int and
                (row["value"] is None or type(row["value"]) is int), "invalid extract types")
    require(candidate["rows"] == timeline["rows"], "extract changes source evidence or missing marker")
    return copy.deepcopy(candidate)


def anonymous_extract(timeline):
    return check_extract({"unit": timeline["unit"], "rows": copy.deepcopy(timeline["rows"])}, timeline)


def fixture_view(case, context, viewer, target=None):
    """Explicit synthetic views only, not actual authentication / authorization."""
    require(case["context"] == context, "cross-context view denied")
    timeline = recover(case)
    if viewer == "class-display" and target is None:
        return anonymous_extract(timeline)
    if viewer in {"group-a", "group-b"} and viewer == target:
        check_reports(case, timeline)
        note = next(n for n in case["feedback"] if n["recipient"] == viewer)
        return {"feedback": note["feedback"]}
    raise ValueError("view denied")


def replay(case):
    require(case["initial_state"] == {"completed": [], "rubric": RUBRIC}, "rubric missing")
    timeline = recover(case)
    # Fixed W016 example checkpoints; not an arbitrary workflow interpreter.
    before = {"completed": ["step-01","step-02"], "blocked": ["step-03","step-04","step-05","step-06"]}
    after = {"completed": ["step-01","step-02","step-03"], "available": ["step-04"],
             "blocked": ["step-05","step-06"]}
    flagged, total = check_reports(case, timeline)
    return {"before_hold": before, "after_recovery": after,
            "final": {"completed": ["step-01","step-02","step-03","step-04","step-05","step-06"],
                      "conclusions_relying_on_missing": len(flagged), "total_conclusions": total,
                      "flagged_ids": flagged, "follow_up_required": bool(flagged)},
            "anonymous_extract": anonymous_extract(timeline)}


class RehearsalTests(unittest.TestCase):
    def setUp(self):
        self.cases = copy.deepcopy(FIXTURE["cases"])
        self.original, self.transfer, self.correction = self.cases

    def rejects(self, fn, *args):
        with self.assertRaises(ValueError):
            fn(*args)

    def test_01_source_mapping_and_guards(self):
        mapped = SOURCE["decision_mapping"]
        self.assertEqual([m["source_id"] for m in mapped], ["D01","D02","D03","D04","D05","D06"])
        self.assertEqual([m["pattern"] for m in mapped], ["M08","M22","M38","M06","M57","M54"])
        self.assertEqual([m["guard"] for m in mapped], [False,False,True,False,True,True])
        roles = {r["id"]: r for r in PACK["models"][0]["roles"]}
        for case, scenario in zip(self.cases, PACK["models"][0]["scenarios"]):
            self.assertEqual(case["id"], scenario["id"])
            for local, step, m in zip(case["checkpoints"], scenario["steps"], mapped):
                self.assertEqual(local["local_step"], step["id"])
                self.assertEqual(local["pattern"], "pattern:"+m["pattern"])
                self.assertEqual(roles[local["role"]]["title"], m["actor"])
                self.assertEqual(local["role"], step["role"])
                self.assertEqual(local["needs"], ["step-"+x[1:] for x in m["needs"]])
                self.assertEqual(local["needs"], step["needs"])
                self.assertEqual(local["guard"], m["guard"])
                self.assertEqual(local["scope"], step["scope"])
            self.assertEqual(case["interruption"]["before"], scenario["interruption"]["before"])
            self.assertEqual(case["interruption"]["pattern"], "pattern:M42")

    def test_02_source_measure(self):
        self.assertEqual(FIXTURE["source_measure"], "Count conclusions on the revised reports that still rely on the missing minute.")

    def test_03_all_cases_expected(self):
        for case in self.cases:
            with self.subTest(case=case["id"]):
                self.assertEqual(replay(case), case["expected"])

    def test_04_original_blank_not_zero(self):
        self.assertIsNone(parse_csv(self.original["source_view"]["csv"])[2]["value"])
        self.assertEqual(parse_csv(self.original["extract_before"]["csv"])[2]["value"], 0)
        self.assertIsNone(recover(self.original)["rows"][2]["value"])

    def test_05_actual_measured_zeros_preserved(self):
        rows = recover(self.transfer)["rows"]
        self.assertEqual([r["minute"] for r in rows if r["value"] == 0 and r["status"] == "observed"], [0,1,3])
        self.assertIsNone(rows[2]["value"])

    def test_06_correction_restores_neighbour(self):
        self.assertEqual(parse_csv(self.correction["extract_before"]["csv"])[3]["value"], 200)
        self.assertEqual(recover(self.correction)["rows"][3]["value"], 180)

    def test_07_independent_work_preserved(self):
        for case in self.cases:
            self.assertEqual(digest(case["display_notes"]), case["recovery"]["retained_notes_digest"])
            self.assertEqual(replay(case)["before_hold"]["completed"], ["step-01","step-02"])

    def test_08_genuine_zero_not_missing(self):
        self.assertEqual(parse_csv("minute,value\n00,0\n01,0\n02,\n03,0\n04,5\n")[0]["status"], "observed")

    def test_09_duplicate_minute_rejected(self):
        self.rejects(parse_csv, self.original["source_view"]["csv"].replace("03,","02,"))

    def test_10_absent_row_rejected(self):
        self.rejects(parse_csv, self.original["source_view"]["csv"].replace("02,\n",""))

    def test_11_whitespace_not_silently_zero(self):
        self.rejects(parse_csv, self.original["source_view"]["csv"].replace("02,\n","02, \n"))

    def test_12_non_numeric_rejected(self):
        self.rejects(parse_csv, self.original["source_view"]["csv"].replace("120","NaN"))

    def test_13_ambiguous_columns_rejected(self):
        self.rejects(parse_csv, self.original["source_view"]["csv"].replace("minute,value","time,reading"))

    def test_14_wrong_scope_recovery(self):
        self.original["recovery"]["context"] = self.transfer["context"]
        self.rejects(recover, self.original)

    def test_15_wrong_owner_recovery(self):
        self.original["recovery"]["owner"] = "group-a"
        self.rejects(recover, self.original)

    def test_16_missing_original_attachment(self):
        self.original["recovery"]["source_view_digest"] = ""
        self.rejects(recover, self.original)

    def test_17_stale_revision(self):
        self.original["extract_after"]["revision"] = 1
        self.original["recovery"]["current_digest"] = digest(self.original["extract_after"])
        self.rejects(recover, self.original)

    def test_18_zero_filled_repair_rejected(self):
        self.original["extract_after"]["csv"] = self.original["extract_before"]["csv"]
        self.original["recovery"]["current_digest"] = digest(self.original["extract_after"])
        self.rejects(recover, self.original)

    def test_19_missing_neighbour_repair_rejected(self):
        ext = self.correction["extract_after"]
        ext["csv"] = ext["csv"].replace("03,180","03,200")
        self.correction["recovery"]["current_digest"] = digest(ext)
        self.rejects(recover, self.correction)

    def test_20_real_zero_erased_rejected(self):
        ext = self.transfer["extract_after"]
        ext["csv"] = ext["csv"].replace("00,0","00,")
        self.transfer["recovery"]["current_digest"] = digest(ext)
        self.rejects(recover, self.transfer)

    def test_21_missing_source_guard(self):
        self.original["recovery"]["guard_confirmation"] = None
        self.rejects(recover, self.original)

    def test_22_independent_notes_mutated(self):
        self.original["display_notes"]["observations"][0]["value"] = 0
        self.rejects(recover, self.original)

    def test_23_observed_notes_disagreement_even_rehashed(self):
        self.original["display_notes"]["observations"][0]["value"] = 0
        self.original["recovery"]["retained_notes_digest"] = digest(self.original["display_notes"])
        self.rejects(recover, self.original)

    def test_24_timeline_interpolation_rejected(self):
        self.original["timeline"]["rows"][2] = {"minute":2,"value":120,"status":"observed"}
        self.rejects(recover, self.original)

    def test_25_unit_mismatch_rejected(self):
        self.original["extract_after"]["unit"] = "tokens"
        self.original["recovery"]["current_digest"] = digest(self.original["extract_after"])
        self.rejects(recover, self.original)

    def test_26_feedback_guard_missing(self):
        self.original["feedback"][1]["guard_confirmation"] = None
        self.rejects(replay, self.original)

    def test_27_feedback_wrong_group(self):
        self.original["feedback"][1]["recipient"] = "group-a"
        self.rejects(replay, self.original)

    def test_28_feedback_wrong_context(self):
        self.original["feedback"][1]["context"] = self.transfer["context"]
        self.rejects(replay, self.original)

    def test_29_feedback_wrong_timeline(self):
        self.original["feedback"][1]["timeline_digest"] = digest(self.transfer["timeline"])
        self.rejects(replay, self.original)

    def test_30_revision_guard_missing(self):
        self.original["revised_reports"][1]["guard_confirmation"] = None
        self.rejects(replay, self.original)

    def test_31_revision_wrong_feedback(self):
        self.original["revised_reports"][1]["feedback_digest"] = digest(self.original["feedback"][0])
        self.rejects(replay, self.original)

    def test_32_revision_missing_gap_marker(self):
        self.original["revised_reports"][0]["marked_gap_minutes"] = []
        self.rejects(replay, self.original)

    def test_33_revision_stale(self):
        self.original["revised_reports"][0]["revision"] = 1
        self.rejects(replay, self.original)

    def test_34_duplicate_conclusion_id_rejected(self):
        self.correction["revised_reports"][1]["claims"][0]["id"] = "a-2"
        self.rejects(replay, self.correction)

    def test_35_unknown_is_not_reliance(self):
        q = self.original["revised_reports"][1]["claims"][0]
        self.assertFalse(classify_claim(q, recover(self.original)))

    def test_36_observed_endpoint_equality_is_not_reliance(self):
        q = self.original["revised_reports"][0]["claims"][0]
        self.assertFalse(classify_claim(q, recover(self.original)))

    def test_37_uninterrupted_constancy_depends_on_gap(self):
        self.assertTrue(classify_claim(self.correction["revised_reports"][0]["claims"][1], recover(self.correction)))

    def test_38_assumed_zero_depends_on_gap(self):
        self.assertTrue(classify_claim(self.correction["revised_reports"][0]["claims"][2], recover(self.correction)))

    def test_39_count_conclusions_not_groups(self):
        final = replay(self.correction)["final"]
        self.assertEqual(final["conclusions_relying_on_missing"], 2)
        self.assertEqual(final["flagged_ids"], ["a-2","a-3"])
        self.assertTrue(final["follow_up_required"])

    def test_40_continuous_claim_cannot_omit_gap(self):
        q = copy.deepcopy(self.correction["revised_reports"][0]["claims"][1])
        q["minutes"].remove(2)
        self.rejects(classify_claim, q, recover(self.correction))

    def test_41_observed_false_value_rejected(self):
        q = copy.deepcopy(self.transfer["revised_reports"][1]["claims"][1])
        q["value"] = 99
        self.rejects(classify_claim, q, recover(self.transfer))

    def test_42_claim_unknown_at_observed_zero_rejected(self):
        q = copy.deepcopy(self.transfer["revised_reports"][1]["claims"][0])
        q["minutes"] = [0]
        self.rejects(classify_claim, q, recover(self.transfer))

    def test_43_class_extract_no_group_information(self):
        view = fixture_view(self.original, self.original["context"], "class-display")
        self.assertEqual(view, self.original["expected"]["anonymous_extract"])
        self.assertEqual(set(view), {"unit","rows"})
        self.assertTrue(all(set(r) == {"minute","value","status"} for r in view["rows"]))

    def test_44_class_feedback_denied(self):
        self.rejects(fixture_view, self.original, self.original["context"], "class-display", "group-a")

    def test_45_other_group_feedback_denied(self):
        self.rejects(fixture_view, self.original, self.original["context"], "group-a", "group-b")

    def test_46_self_feedback_no_notes(self):
        self.assertEqual(set(fixture_view(self.original, self.original["context"], "group-a", "group-a")), {"feedback"})

    def test_47_cross_context_denied(self):
        self.rejects(fixture_view, self.original, self.transfer["context"], "group-a", "group-a")
        self.rejects(fixture_view, self.original, self.transfer["context"], "class-display")

    def test_48_annotated_extract_denied(self):
        self.rejects(check_extract, FIXTURE["display_review"]["rejected_candidate"], recover(self.correction))
        q = anonymous_extract(recover(self.correction))
        q["rows"][0]["report_id"] = "fictional-report"
        self.rejects(check_extract, q, recover(self.correction))

    def test_49_zero_filled_class_extract_denied(self):
        q = anonymous_extract(recover(self.transfer))
        q["rows"][2].update(value=0,status="observed")
        self.rejects(check_extract, q, recover(self.transfer))

    def test_50_clean_extract_review(self):
        review = FIXTURE["display_review"]
        self.assertEqual(check_extract(review["clean_candidate"], recover(self.correction)), review["expected_projection"])
        sc = PACK["models"][1]["scenarios"][0]
        for local, step in zip(review["checkpoints"], sc["steps"]):
            self.assertEqual(local["local_step"], step["id"])
            for key, pack_key in [("pattern","pattern_ref"),("role","role"),("needs","needs"),("scope","scope")]:
                self.assertEqual(local[key], step[pack_key])
        self.assertEqual(review["expected_status"]["before_recovery"]["blocked"], ["extract-check","extract-read"])
        self.assertEqual(review["expected_status"]["after_recovery"]["completed"], [s["id"] for s in sc["steps"]])

    def test_51_missing_rubric_denied(self):
        self.original["initial_state"]["rubric"].pop()
        self.rejects(replay, self.original)

    def test_52_design_only_boundary(self):
        self.assertEqual(PACK["status"], "candidate_design_only")
        self.assertEqual(PACK["recipes"][1]["relations"][0]["type"], "references")
        self.assertEqual(PACK["recipes"][1]["worlds"][1]["model"], "anonymous-timeline-review")


if __name__ == "__main__":
    unittest.main(verbosity=2)
