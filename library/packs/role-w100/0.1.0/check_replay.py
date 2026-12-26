"""Validate inert fictional observations and evidence. Not an authorization or invitation engine."""
import copy
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
SCENARIOS = {s["id"]: s for s in PACK["models"][0]["scenarios"]}
MAPPING = {x["local_step"]: x for x in REPLAY["decision_mapping"]}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False).encode()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def matches_agreement(a, owner, visitor, scope, case, listing, visitor_id):
    """Check explicit agreement against both proposals, not grant access."""
    require(a["scope"] == scope and a["case"] == case and a["listing"] == listing
            and a["visitor"] == visitor_id, "agreement scope")
    require(a["day"] == owner["day"] == visitor["day"]
            and owner["start_minute"] <= a["start_minute"] < a["end_minute"] <= owner["end_minute"]
            and a["start_minute"] in visitor["start_options"]
            and a["end_minute"] - a["start_minute"] == visitor["duration_minutes"]
            and a["revision"] == owner["revision"]
            and bool(a["rooms"]) and len(set(a["rooms"])) == len(a["rooms"])
            and set(a["rooms"]) <= set(owner["rooms"]), "agreement outside offered time/rooms/revision")


def matches_replies(a, replies, owner, visitor):
    require(len(replies) == 2 and {r["actor"] for r in replies} == {owner, visitor},
            "two independent replies required")
    require(all(r["scope"] == a["scope"] and r["case"] == a["case"]
                and r["decision"] == "confirm" and r["revision"] == a["revision"]
                and r["agreement_sha256"] == digest(a) for r in replies),
            "stale, refused or mismatched confirmation")


def inspect_observations(f, inv, observations):
    """Return count only from complete observed fixture matrix; do not serve details."""
    visitor = f["actors"]["visitor"]
    other, scope = f["previous_guest"], f["scope"]
    outside = "unrelated-fiction-scope"
    old = f["initial_state"]["obsolete_invitations"]
    require(f["initial_state"]["known_inventory_complete_for_fixture"], "inventory unverified")
    ids = {x["id"] for x in old}
    require(len(ids) == len(old) and inv["id"] not in ids, "duplicate/reused invitation ID")
    actors = [(visitor, scope), (other, scope), (visitor, outside)]
    day, start, end = inv["day"], inv["valid_from"], inv["valid_until"]
    expected = {}
    for x in old:
        for who, sc in actors:
            for d, t in [(x["day"], start), (day, start), (day, end)]:
                expected[(x["id"], who, sc, d, t)] = None
    for who, sc in actors:
        for d, t in [(day, start-1), (day, start), (day, end-1), (day, end), ("Other-day", start)]:
            expected[(inv["id"], who, sc, d, t)] = (
                inv["calendar"] if who == visitor and sc == scope and d == day and start <= t < end else None)
    actual = {}
    for o in observations:
        require(o["fictional"] is True, "non-fictional observation")
        key = (o["invitation_id"], o["actor"], o["scope"], o["day"], o["minute"])
        require(key in expected and key not in actual, "unexpected or duplicate observation")
        actual[key] = o["observed_details"]
    require(actual.keys() == expected.keys(), "incomplete observation matrix")
    leaks = {k[0] for k, value in actual.items() if k[0] in ids and value is not None}
    violation = any(value != expected[k] for k, value in actual.items() if k[0] == inv["id"])
    return len(leaks), violation


def replay(f, recovered=False):
    """Check fixture decision evidence and local dependencies; fail closed, no effects."""
    scenario = SCENARIOS[f["scenario"]]
    scope, case = f["scope"], f["case"]
    actors = f["actors"]
    broker, owner, visitor = [actors[k] for k in ("real-estate-broker", "owner", "visitor")]
    step_ids = {s["id"] for s in scenario["steps"]}
    completed, errors = set(), {}
    measure = None
    a = avail = proposals = inv = None
    for step in scenario["steps"]:
        sid = step["id"]
        if not set(step["needs"]) <= completed:
            errors[sid] = "prerequisite blocked"
            continue
        try:
            e = f["evidence"][sid]
            require(e["fictional"] is True and e["scope"] == scope and e["case"] == case
                    and e["actor"] == actors[step["role"]], "proof identity/scope mismatch")
            require(step["pattern_ref"] == "pattern:" + MAPPING[sid]["pattern"]
                    and step["needs"] == MAPPING[sid]["needs"], "source graph mismatch")
            b = e["body"]
            if sid == "step-01":
                ids = [x["id"] for x in f["initial_state"]["obsolete_invitations"]]
                require(b["retired_ids"] == ids and b["follow_up_owner"] == broker
                        and b["state"] == "fictional-suspension-recorded"
                        and b["not_a_native_receipt"] is True, "missing suspension / follow-up evidence")
            elif sid == "step-02":
                require(b["revision"] == 1 and b["start_minute"] < b["end_minute"]
                        and b["rooms"] and b["day"], "owner availability incomplete")
                avail = b
            elif sid == "step-03":
                require(b["duration_minutes"] == 30 and len(set(b["start_options"])) == 2
                        and b["day"], "visitor proposal incomplete")
                proposals = b
            elif sid == "step-04":
                a = b["agreement"]
                matches_agreement(a, avail, proposals, scope, case,
                                  f["initial_state"]["listing"], visitor)
                matches_replies(a, b["replies"], owner, visitor)
            elif sid == "step-05":
                require(recovered, "interruption before D05")
                interrupt = f["interruption"]
                r = interrupt["recovery_evidence"]
                draft = interrupt["held_draft"]
                require(r["fictional"] is True and r["scope"] == scope and r["case"] == case
                        and r["owner"] == broker and r["before"] == sid
                        and r["held_draft_sha256"] == digest(draft)
                        and draft["state"] == "held-never-issued"
                        and r["discarded_recipient_copy"] is True, "invalid recovery or stale draft")
                current = r["current_agreement"]
                if r["kind"] == "scope-revision":
                    revision = r["owner_revision"]
                    updated = revision["availability"]
                    require(revision["scope"] == scope and revision["case"] == case
                            and revision["actor"] == owner and revision["supersedes"] == a["revision"]
                            and updated["revision"] > avail["revision"]
                            and set(updated["rooms"]) < set(avail["rooms"])
                            and r["withdrawn_agreement_sha256"] == digest(a), "missing scoped owner revision")
                    require(r["retained_step_ids"] == ["step-01", "step-03"]
                            and r["retained_historical_steps"] == ["step-02", "step-04"],
                            "independent evidence or historical revision lost")
                    avail = updated
                else:
                    require(r["kind"] in ("copied-guest", "group-guest")
                            and f["previous_guest"] in draft["recipients"] and current == a
                            and r["retained_step_ids"] == ["step-01", "step-02", "step-03", "step-04"],
                            "recipient-only recovery must preserve valid independent work")
                matches_agreement(current, avail, proposals, scope, case,
                                  f["initial_state"]["listing"], visitor)
                matches_replies(current, r["current_replies"], owner, visitor)
                require(r["fresh_draft"] == {"agreement_sha256": digest(current), "recipients": [visitor],
                                             "state": "rebuilt-from-current-reply"}, "recipient copy not rebuilt")
                inv = b["invitation"]
                expected_calendar = {"day": current["day"], "start_minute": current["start_minute"],
                                     "end_minute": current["end_minute"], "rooms": current["rooms"],
                                     "listing_label": current["listing"]}
                require(inv["fictional"] is True and inv["scope"] == scope and inv["case"] == case
                        and inv["agreement_sha256"] == digest(current) and inv["recipients"] == [visitor]
                        and inv["day"] == current["day"] and inv["valid_from"] == current["start_minute"]
                        and inv["valid_until"] == current["end_minute"]
                        and inv["calendar"] == expected_calendar, "invalid timed visitor projection")
                require(set(inv["calendar"]) == set(f["projection"]["visitor_calendar_allowlist"]),
                        "calendar allowlist mismatch")
                require(b["source_measure"] == REPLAY["success_measure"], "measure definition drift")
                measure, wrong_projection = inspect_observations(f, inv, b["observations"])
                require(measure == 0 and not wrong_projection, "retired leak or unauthorized details observed")
            elif sid == "step-06":
                require(b == {"actor": visitor, "invitation_sha256": digest(inv),
                              "day": inv["day"], "start_minute": inv["valid_from"],
                              "rooms": inv["calendar"]["rooms"], "case": case, "scope": scope},
                        "visitor did not confirm exact issued candidate")
            completed.add(sid)
        except (ValueError, KeyError, TypeError) as error:
            errors[sid] = str(error)
    return {"completed": sorted(completed), "blocked": sorted(step_ids-completed),
            "post_change_measure": measure, "errors": errors, "native_effect": False}


class ReplayTests(unittest.TestCase):
    def setUp(self):
        self.fixtures = copy.deepcopy(REPLAY["scenarios"])

    def test_exact_source_graph_and_all_variants(self):
        self.assertEqual(len(self.fixtures), 3)
        self.assertEqual([MAPPING[f"step-{i:02d}"]["source_guard"] for i in range(1,7)],
                         [True, False, False, True, True, True])
        for f in self.fixtures:
            with self.subTest(scenario=f["scenario"]):
                before, after = replay(f), replay(f, True)
                for k in ("completed", "blocked", "post_change_measure"):
                    self.assertEqual(before[k], f["expected_before_recovery"][k])
                    self.assertEqual(after[k], f["expected_after_recovery"][k])
                self.assertFalse(after["native_effect"])
                self.assertEqual(f["projection"]["public"], {})
                self.assertFalse(f["projection"]["public_release_authorized"])
                self.assertEqual(f["evidence"]["step-05"]["body"]["invitation"]["calendar"],
                                 f["expected_after_recovery"]["calendar"])
                print(f'{f["scenario"]}: before recovery {before["blocked"]}, measure unknown; '
                      f'after recovery {len(after["completed"])} completed, '
                      f'{f["expected_after_recovery"]["obsolete_invitations_observed"]} obsolete ID(s), '
                      f'{after["post_change_measure"]} leaking', flush=True)

    def test_independent_branch_retained_if_owner_unavailable(self):
        f = self.fixtures[0]
        f["evidence"]["step-02"]["actor"] = "wrong-owner"
        result = replay(f, True)
        self.assertEqual(result["completed"], ["step-01", "step-03"])
        self.assertIn("step-04", result["blocked"])

    def test_guarded_steps_reject_missing_or_wrong_actor_proof(self):
        for f in self.fixtures:
            for sid in ("step-01", "step-04", "step-05", "step-06"):
                with self.subTest(scenario=f["scenario"], sid=sid):
                    bad = copy.deepcopy(f)
                    bad["evidence"][sid]["actor"] = "not-confirmed"
                    self.assertIn(sid, replay(bad, True)["blocked"])

    def test_inherited_recipient_or_wrong_scope_blocks(self):
        for f in self.fixtures:
            bad = copy.deepcopy(f)
            bad["interruption"]["recovery_evidence"]["fresh_draft"]["recipients"].append(f["previous_guest"])
            self.assertIn("step-05", replay(bad, True)["blocked"])
            bad = copy.deepcopy(f)
            bad["evidence"]["step-05"]["scope"] = self.fixtures[1]["scope"] + "-wrong"
            self.assertIn("step-05", replay(bad, True)["blocked"])
            bad = copy.deepcopy(f)
            bad["evidence"]["step-05"]["body"]["invitation"]["calendar"]["entry_code"] = "NOT-A-CODE"
            self.assertIn("step-05", replay(bad, True)["blocked"])

    def test_stale_or_refused_consent_blocks_current_revision(self):
        f = self.fixtures[2]
        r = f["interruption"]["recovery_evidence"]
        old = f["evidence"]["step-04"]["body"]["replies"]
        r["current_replies"] = old
        self.assertIn("step-05", replay(f, True)["blocked"])
        self.assertIn("step-03", replay(f, True)["completed"])
        f = self.fixtures[0]
        f["evidence"]["step-04"]["body"]["replies"][1]["decision"] = "refuse"
        self.assertIn("step-04", replay(f, True)["blocked"])

    def test_incomplete_observation_is_unknown_not_zero(self):
        f = self.fixtures[0]
        f["evidence"]["step-05"]["body"]["observations"].pop()
        response = replay(f, True)
        self.assertIsNone(response["post_change_measure"])
        self.assertIn("step-05", response["blocked"])

    def test_measure_counts_distinct_leaking_obsolete_ids(self):
        f = self.fixtures[1]
        b = f["evidence"]["step-05"]["body"]
        obsolete = f["initial_state"]["obsolete_invitations"][0]["id"]
        for o in b["observations"]:
            if o["invitation_id"] == obsolete:
                o["observed_details"] = b["invitation"]["calendar"]
        response = replay(f, True)
        self.assertEqual(response["post_change_measure"], 1)
        self.assertIn("step-05", response["blocked"])
        second = f["initial_state"]["obsolete_invitations"][1]["id"]
        next(o for o in b["observations"] if o["invitation_id"] == second)["observed_details"] = b["invitation"]["calendar"]
        self.assertEqual(replay(f, True)["post_change_measure"], 2)

    def test_new_details_outside_scope_or_interval_block(self):
        for f in self.fixtures:
            b = f["evidence"]["step-05"]["body"]
            inv = b["invitation"]
            for mode in ("wrong-scope", "prior-guest", "expired"):
                bad = copy.deepcopy(f)
                obs = bad["evidence"]["step-05"]["body"]["observations"]
                o = next(o for o in obs if o["invitation_id"] == inv["id"] and (
                    (mode == "wrong-scope" and o["scope"] != f["scope"]) or
                    (mode == "prior-guest" and o["actor"] == f["previous_guest"]) or
                    (mode == "expired" and o["minute"] == inv["valid_until"])))
                o["observed_details"] = inv["calendar"]
                self.assertIn("step-05", replay(bad, True)["blocked"])

    def test_readback_binds_current_invitation(self):
        f = self.fixtures[2]
        f["evidence"]["step-06"]["body"]["rooms"].append("study")
        self.assertEqual(replay(f, True)["blocked"], ["step-06"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
