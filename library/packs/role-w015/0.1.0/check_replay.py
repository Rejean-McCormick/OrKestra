"""Offline, authored W015 example checks. Not a workflow, grade or permission engine."""
import copy
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIXTURE = json.loads((ROOT / "replay.json").read_text())
PACK = json.loads((ROOT / "pack.json").read_text())
SOURCE = json.loads((ROOT / "source-verification.json").read_text())
TOKENS = {f"r{i:02d}" for i in range(1, 13)}
CRITERIA = ["equal-groups", "twelve-distinct-items", "spoken-or-drawn-explanation"]


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def quantities(attempt):
    """Describe explicit paper-token placement; ambiguity is not proof of an incorrect answer."""
    groups = attempt["groups"]
    if attempt["unassigned"] or not groups or any(not g for g in groups):
        raise ValueError("unavailable or ambiguous placement")
    flat = [token for group in groups for token in group]
    if len(flat) != 12 or set(flat) != TOKENS or len(set(flat)) != len(flat):
        raise ValueError("missing or repeated token")
    if len({len(group) for group in groups}) != 1:
        raise ValueError("unequal groups")
    if not attempt["explanation"].strip():
        raise ValueError("explanation missing")
    return {"bags": len(groups), "per_bag": len(groups[0]), "total": len(flat)}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_scope(record, context, recipient):
    require(record["context"] == context and record["recipient"] == recipient,
            "wrong attempt compartment")
    require(record["attempt_id"] == recipient + "-attempt", "wrong attempt")


def recover(case):
    first, old, current = (case[k] for k in
                           ("first_attempt", "second_attempt_before", "second_attempt_after"))
    proof = case["recovery"]
    context = case["context"]
    for attempt, who in [(first, "learner-a"), (old, "learner-b"), (current, "learner-b")]:
        verify_scope(attempt, context, who)
        require(attempt["classification"] == "fictional_simulation", "nonfictional attempt")
    require(proof["context"] == context and proof["recipient"] == "learner-b",
            "wrong recovery compartment")
    require(first["revision"] == 1 and old["revision"] == 1 and current["revision"] == old["revision"] + 1,
            "stale or unexpected revision")
    require(proof["old_digest"] == digest(old) and proof["current_digest"] == digest(current)
            and proof["retained_first_digest"] == digest(first), "mismatched recovery digest")
    # The original branch remains available while the second branch lacks usable evidence.
    quantities(first)
    try:
        quantities(old)
    except ValueError:
        pass
    else:
        raise ValueError("held branch must contain actual unresolved evidence")
    current_q = quantities(current)
    require(proof["disputed_token"] == "r12" and
            sum(g.count("r12") for g in current["groups"]) == 1, "unresolved disputed token")
    require(proof["recount"] == current_q["total"] == 12 and
            proof["teacher_review"] == "fictional_teacher_review", "missing synthetic recount/review")
    return first, current


def check_observations(case, attempts):
    observations = case["observations"]
    require(len(observations) == 2, "two distinct observations required")
    by_recipient = {o["recipient"]: o for o in observations}
    require(set(by_recipient) == {"learner-a", "learner-b"}, "duplicate/missing observation")
    for attempt in attempts:
        recipient = attempt["recipient"]
        obs = by_recipient[recipient]
        verify_scope(obs, case["context"], recipient)
        require(obs["revision"] == attempt["revision"] and obs["attempt_digest"] == digest(attempt),
                "observation references wrong or withdrawn revision")
        require(obs["teacher"] == "teacher" and obs["guard_confirmation"] == "fictional_teacher_review",
                "review checkpoint unconfirmed")
        require(obs["observed"] == quantities(attempt) and obs["explanation"] == attempt["explanation"],
                "observation contradicts diagram or explanation")
        require(bool(obs["feedback"].strip()), "individual feedback absent")
    return by_recipient


def check_replies(case, attempts, observations):
    replies = case["replies"]
    require(len(replies) == 2, "two separate replies required")
    by_recipient = {reply["recipient"]: reply for reply in replies}
    require(set(by_recipient) == set(observations), "duplicate/missing reply")
    count = 0
    for attempt in attempts:
        recipient = attempt["recipient"]
        answer = by_recipient[recipient]
        verify_scope(answer, case["context"], recipient)
        require(answer["revision"] == attempt["revision"] and answer["feedback_digest"] == digest(observations[recipient]),
                "reply not linked to current individual feedback")
        require(answer["after_feedback"] is True and answer["guard_confirmation"] == "fictional_teacher_review",
                "feedback checkpoint unconfirmed")
        require(type(answer["bags"]) is int and type(answer["per_bag"]) is int, "non-numeric reply")
        q = quantities(attempt)
        count += (answer["bags"], answer["per_bag"]) == (q["bags"], q["per_bag"])
    return count


def display_candidate(attempts):
    # Canonical order by shape, not by learner; no token IDs or connection to attempt order.
    shapes = sorted([sorted(len(group) for group in a["groups"]) for a in attempts])
    return {"diagrams": [{"groups": shape} for shape in shapes]}


def check_display(candidate):
    require(set(candidate) == {"diagrams"} and len(candidate["diagrams"]) == 2,
            "display allowlist")
    for diagram in candidate["diagrams"]:
        require(set(diagram) == {"groups"}, "private display fields")
        sizes = diagram["groups"]
        require(bool(sizes) and all(type(n) is int and n > 0 for n in sizes)
                and len(set(sizes)) == 1 and sum(sizes) == 12, "invalid display shape")
    return copy.deepcopy(candidate)


def fixture_view(case, context, viewer, target=None):
    """Only explicit fictional view cases, not actual identity/authorization."""
    require(context == case["context"], "cross-context view denied")
    if viewer == "class-display" and target is None:
        return check_display(display_candidate(recover(case)))
    if viewer in {"learner-a", "learner-b"} and viewer == target:
        attempts = recover(case)
        obs = check_observations(case, attempts)[viewer]
        # No answer key, other pupil's reply, private teacher note or internal guard metadata.
        return {"feedback": obs["feedback"], "observed": copy.deepcopy(obs["observed"])}
    raise ValueError("view denied")


def replay(case):
    require(case["initial_state"] == {"completed": [], "criteria": CRITERIA}, "criteria absent")
    first, current = recover(case)
    # Specific W015 evidence checkpoints, not an interpreter for arbitrary workflows.
    before = {"completed": ["step-01", "step-02"], "blocked": ["step-03", "step-04", "step-05"]}
    recovered = {"completed": ["step-01", "step-02", "step-03"], "available": ["step-04"], "blocked": ["step-05"]}
    obs = check_observations(case, (first, current))
    count = check_replies(case, (first, current), obs)
    final = {"completed": ["step-01", "step-02", "step-03", "step-04", "step-05"],
             "correct_replies": count, "total_replies": 2}
    return {"before_hold": before, "after_recovery": recovered, "final": final,
            "class_diagrams": check_display(display_candidate((first, current)))}


class RehearsalTests(unittest.TestCase):
    def setUp(self):
        self.cases = copy.deepcopy(FIXTURE["cases"])
        self.original, self.transfer, self.correction = self.cases

    def rejects(self, fn, case, *args):
        with self.assertRaises(ValueError):
            fn(case, *args)

    def test_01_source_mapping_and_prerequisites(self):
        mapped = SOURCE["decision_mapping"]
        self.assertEqual([m["source_id"] for m in mapped], ["D01","D02","D03","D04","D05"])
        self.assertEqual([m["pattern"] for m in mapped], ["M08","M20","M20","M57","M24"])
        self.assertEqual([m["guard"] for m in mapped], [False,False,False,True,True])
        roles = {r["id"]: r for r in PACK["models"][0]["roles"]}
        for case, scenario in zip(self.cases, PACK["models"][0]["scenarios"]):
            self.assertEqual(case["id"], scenario["id"])
            for local, step, m in zip(case["checkpoints"], scenario["steps"], mapped):
                self.assertEqual(local["local_step"], step["id"])
                self.assertEqual(local["pattern"], "pattern:" + m["pattern"])
                self.assertEqual(local["role"], step["role"])
                self.assertEqual(roles[local["role"]]["title"], m["actor"])
                self.assertEqual(local["needs"], ["step-" + x[1:] for x in m["needs"]])
                self.assertEqual(local["needs"], step["needs"])
                self.assertEqual(local["guard"], m["guard"])
                self.assertEqual(local["scope"], step["scope"])
            self.assertEqual(case["interruption"]["before"], scenario["interruption"]["before"])
            self.assertEqual(case["interruption"]["pattern"], "pattern:M37")

    def test_02_original_source_measure(self):
        self.assertEqual(FIXTURE["source_measure"], "Count pupils who can name both the number of bags and the rolls per bag after feedback.")
        self.assertEqual(replay(self.original)["final"]["correct_replies"], 2)

    def test_03_distinct_scenarios_expected(self):
        for case in self.cases:
            with self.subTest(case=case["id"]):
                result = replay(case)
                for field in result:
                    self.assertEqual(result[field], case["expected"][field])
        self.assertEqual(quantities(self.transfer["first_attempt"])["bags"], 6)
        self.assertEqual(replay(self.correction)["final"]["correct_replies"], 1)

    def test_04_ambiguous_outline_holds(self):
        self.rejects(quantities, self.original["second_attempt_before"])
        self.assertEqual(quantities(self.original["first_attempt"])["total"], 12)
        self.assertEqual(replay(self.original)["before_hold"]["completed"], ["step-01","step-02"])

    def test_05_transfer_missing_is_not_proof(self):
        self.rejects(quantities, self.transfer["second_attempt_before"])

    def test_06_duplicate_can_have_twelve_marks(self):
        old = self.correction["second_attempt_before"]
        self.assertEqual(sum(map(len, old["groups"])), 12)
        self.assertEqual(len({t for g in old["groups"] for t in g}), 11)
        self.rejects(quantities, old)

    def test_07_independent_branch_retained(self):
        for case in self.cases:
            self.assertEqual(digest(recover(case)[0]), case["recovery"]["retained_first_digest"])

    def test_08_bad_recovery_recount(self):
        self.original["recovery"]["recount"] = 11
        self.rejects(recover, self.original)

    def test_09_wrong_recovery_recipient(self):
        self.original["recovery"]["recipient"] = "learner-a"
        self.rejects(recover, self.original)

    def test_10_wrong_scope_recovery(self):
        self.original["recovery"]["context"] = self.transfer["context"]
        self.rejects(recover, self.original)

    def test_11_stale_recovery(self):
        curr = self.original["second_attempt_after"]
        curr["revision"] = 1
        self.original["recovery"]["current_digest"] = digest(curr)
        self.rejects(recover, self.original)

    def test_12_missing_teacher_recount_confirmation(self):
        self.original["recovery"]["teacher_review"] = None
        self.rejects(recover, self.original)

    def test_13_changed_independent_attempt(self):
        self.original["first_attempt"]["explanation"] = "Different explanation"
        self.rejects(recover, self.original)

    def test_14_unequal_groups(self):
        curr = self.original["second_attempt_after"]
        curr["groups"][0].append(curr["groups"][1].pop())
        self.rejects(quantities, curr)

    def test_15_recovered_but_still_duplicate(self):
        curr = self.original["second_attempt_after"]
        curr["groups"][-1][-1] = "r11"
        self.original["recovery"]["current_digest"] = digest(curr)
        self.rejects(recover, self.original)

    def test_16_unknown_roll(self):
        curr = self.original["second_attempt_after"]
        curr["groups"][-1][-1] = "r99"
        self.rejects(quantities, curr)

    def test_17_guard_observation_absent(self):
        self.original["observations"][1]["guard_confirmation"] = None
        self.rejects(replay, self.original)

    def test_18_observation_wrong_scope(self):
        self.original["observations"][1]["context"] = self.transfer["context"]
        self.rejects(replay, self.original)

    def test_19_observation_wrong_revision(self):
        self.original["observations"][1]["revision"] = 1
        self.rejects(replay, self.original)

    def test_20_observation_wrong_total(self):
        self.original["observations"][1]["observed"]["total"] = 11
        self.rejects(replay, self.original)

    def test_21_distinct_observations(self):
        self.original["observations"][1] = self.original["observations"][0]
        self.rejects(replay, self.original)

    def test_22_feedback_absent(self):
        self.original["observations"][1]["feedback"] = ""
        self.rejects(replay, self.original)

    def test_23_reply_before_feedback(self):
        self.original["replies"][1]["after_feedback"] = False
        self.rejects(replay, self.original)

    def test_24_feedback_digest_mismatch(self):
        self.original["replies"][1]["feedback_digest"] = digest(self.original["observations"][0])
        self.rejects(replay, self.original)

    def test_25_reply_guard_absent(self):
        self.original["replies"][1]["guard_confirmation"] = None
        self.rejects(replay, self.original)

    def test_26_reply_missing(self):
        self.original["replies"].pop()
        self.rejects(replay, self.original)

    def test_27_reply_wrong_recipient(self):
        self.original["replies"][1]["recipient"] = "learner-a"
        self.rejects(replay, self.original)

    def test_28_wrong_quantity_not_counted(self):
        self.original["replies"][1]["per_bag"] = 4
        self.assertEqual(replay(self.original)["final"]["correct_replies"], 1)

    def test_29_swapped_quantities_not_counted(self):
        self.assertEqual(replay(self.correction)["final"]["correct_replies"], 1)

    def test_30_display_allowlist(self):
        view = fixture_view(self.original, self.original["context"], "class-display")
        self.assertEqual(view, self.original["expected"]["class_diagrams"])
        self.assertEqual(set(view), {"diagrams"})
        self.assertTrue(all(set(d) == {"groups"} for d in view["diagrams"]))

    def test_31_class_feedback_denied(self):
        self.rejects(fixture_view, self.original, self.original["context"], "class-display", "learner-a")

    def test_32_other_learner_feedback_denied(self):
        self.rejects(fixture_view, self.original, self.original["context"], "learner-a", "learner-b")

    def test_33_self_feedback_no_teacher_notes(self):
        view = fixture_view(self.original, self.original["context"], "learner-a", "learner-a")
        self.assertEqual(set(view), {"feedback","observed"})
        self.assertEqual(view["observed"], {"bags":3,"per_bag":4,"total":12})

    def test_34_cross_context_reuse_denied(self):
        self.rejects(fixture_view, self.original, self.transfer["context"], "learner-a", "learner-a")
        self.rejects(fixture_view, self.original, self.transfer["context"], "class-display")

    def test_35_unknown_role_denied(self):
        self.rejects(fixture_view, self.original, self.original["context"], "unverified-teacher", "learner-a")

    def test_36_annotated_class_candidate_rejected(self):
        self.rejects(check_display, FIXTURE["display_review"]["rejected_candidate"])
        dirty = display_candidate(recover(self.correction))
        dirty["diagrams"][0]["private_note"] = "fictional"
        self.rejects(check_display, dirty)

    def test_37_clean_display_review(self):
        review = FIXTURE["display_review"]
        self.assertEqual(check_display(review["clean_candidate"]), review["expected_projection"])
        self.assertEqual(review["expected_projection"], display_candidate(recover(self.correction)))
        scenario = PACK["models"][1]["scenarios"][0]
        for local, step in zip(review["checkpoints"], scenario["steps"]):
            self.assertEqual(local["local_step"], step["id"])
            for key, pack_key in [("pattern", "pattern_ref"), ("role", "role"), ("needs", "needs"), ("scope", "scope")]:
                self.assertEqual(local[key], step[pack_key])
        with self.assertRaisesRegex(ValueError, "private display fields"):
            check_display(review["rejected_candidate"])
        self.assertEqual(review["expected_status"]["before_recovery"]["blocked"], ["projection-check", "projection-read"])
        self.assertEqual(review["expected_status"]["after_recovery"]["completed"], [s["id"] for s in scenario["steps"]])

    def test_38_unordered_anonymous_shapes(self):
        attempts = recover(self.transfer)
        self.assertEqual(display_candidate(attempts), display_candidate(tuple(reversed(attempts))))

    def test_39_criteria_required(self):
        self.original["initial_state"]["criteria"].pop()
        self.rejects(replay, self.original)

    def test_40_no_native_effect_in_local_output(self):
        self.assertEqual(set(replay(self.original)), {"before_hold","after_recovery","final","class_diagrams"})
        self.assertEqual(PACK["status"], "candidate_design_only")

    def test_41_projection_boundary_model(self):
        self.assertEqual(PACK["models"][1]["id"], "anonymous-exemplars")
        self.assertEqual(PACK["recipes"][1]["worlds"][1]["model"], "anonymous-exemplars")
        self.assertEqual(PACK["recipes"][1]["relations"][0]["type"], "references")


if __name__ == "__main__":
    unittest.main(verbosity=2)
