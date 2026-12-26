"""R056-specific offline proof checks. No policy engine, scheduler or native effects."""
import copy
from datetime import datetime, timedelta
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).parent
STEPS = [f"step-0{i}" for i in range(1, 7)]
PATTERNS = ["M01", "M07", "M14", "M10", "M55", "M54"]
ACTORS = ["human-resources-adviser", "employee", "human-resources-adviser",
          "room-coordinator", "employee", "human-resources-adviser"]
GUARDS = [False, True, True, False, False, True]
BOOKING_FIELDS = {"title", "room", "start", "duration_minutes"}
PROPOSAL_FIELDS = {"version", "features", "start", "duration_minutes", "recipients"}


def digest(value):
    """Fixture-local JSON fingerprint, not an owner signature."""
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False).encode()).hexdigest()


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def time(value):
    result = datetime.fromisoformat(value)
    require(result.tzinfo is not None, "Timestamp must be timezone-qualified")
    return result


def visible_reason(fixture, views):
    """Count distinct known readers of the exact fictional reason across provided views.

    This deliberately does not infer unseen readers, actual viewing or general DLP.
    Unknown audience or cross-scope data is a blocked observation, not zero leakage.
    """
    group, roster = set(fixture["designated_review_group"]), set(fixture["roster"])
    readers = set()
    channels = set()
    for view in views:
        require(view["scope"] == fixture["scope"] and view["case"] == fixture["case"],
                "Wrong visibility context")
        require(view["channel"] not in channels, "Duplicate view channel")
        channels.add(view["channel"])
        audience = set(view["readers"])
        require(audience <= roster and len(audience) == len(view["readers"]),
                "Unresolved or duplicated audience")
        if fixture["reason"] in json.dumps(view["content"], ensure_ascii=False):
            readers.update(audience - group)
    return sorted(readers)


def validate_mapping(pack, replay):
    mapping = replay["decision_mapping"]
    require(len(mapping) == 6, "Unexpected source route")
    for i, item in enumerate(mapping):
        require((item["native_decision"], item["local_step"], item["pattern"],
                 item["source_guard"], item["needs"]) ==
                (f"D0{i+1}", STEPS[i], PATTERNS[i], GUARDS[i],
                 [] if i == 0 else [STEPS[i-1]]), "Source map changed")
    source_roles = [r["title"] for r in [next(r for r in pack["models"][0]["roles"] if
                     r["id"] == actor) for actor in ACTORS]]
    require([item["actor"] for item in mapping] == source_roles, "Actor map changed")
    require(replay["source_exception"]["pattern"] == "M40" and
            replay["source_exception"]["native_before"] == "D05", "Source exception changed")
    for scenario in pack["models"][0]["scenarios"]:
        require(len(scenario["steps"]) == 6, "Missing local step")
        for i, step in enumerate(scenario["steps"]):
            require((step["id"], step["pattern_ref"], step["role"], step["needs"]) ==
                    (STEPS[i], "pattern:" + PATTERNS[i], ACTORS[i], mapping[i]["needs"]),
                    "Scenario source route mismatch")


def simulate(f, *, recovered):
    """Check one complete evidence fixture at the interruption or after recovery.

    No writes, message sending, real consent checks or dynamic workflow execution.
    """
    scope, case = f["scope"], f["case"]
    actors = f["actors"]
    employee, adviser, coordinator = (actors[k] for k in
                                       ("employee", "human-resources-adviser", "room-coordinator"))
    group = f["designated_review_group"]
    roster = f["roster"]
    audience = f["team_audience"]
    require(group == [employee, adviser] and len(roster) == len(set(roster)) and
            set(group + audience) == set(roster) and coordinator in audience and
            not set(group) & set(audience) and
            all(x.startswith(scope + ":") for x in roster) and len(set(actors.values())) == 3,
            "Invalid scope-specific roster")
    require(f["initial"] == {"completed": [], "outbound_messages": [], "calendar_views": [],
                             "native_effect": False}, "Unexpected initial effects")
    evidence = f["evidence"]
    require(set(evidence) == set(STEPS), "Missing evidence")
    for sid, role in zip(STEPS, ACTORS):
        e = evidence[sid]
        require(e["fictional"] is True and e["scope"] == scope and e["case"] == case and
                e["actor"] == actors[role], "Evidence actor, scope or case mismatch")
    times = [time(evidence[s]["time"]) for s in STEPS]
    require(all(a < b for a, b in zip(times, times[1:])), "Evidence chronology")
    intake, consent, excerpt, receipt, assessment, audit = [evidence[s]["body"] for s in STEPS]
    require(set(intake) == {"reason", "preferred_features", "review_group", "request_version"} and
            intake["reason"] == f["reason"] and intake["reason"].startswith("FICTIONAL-PRIVATE-REASON-")
            and intake["review_group"] == group and intake["request_version"] == 1,
            "Intake review boundary")
    rec = f["recovery"]
    require(rec["fictional"] is True and rec["scope"] == scope and rec["case"] == case and
            rec["owner"] == adviser and rec["restricted_first"] is True,
            "Recovery not scoped or not restricted first")
    historical = visible_reason(f, f["exposure_views"])
    incident = rec["incident"]
    require(incident["fictional"] is True and incident["scope"] == scope and
            incident["case"] == case and incident["restricted_to"] == group and
            incident["exposure_snapshot_sha256"] == digest(f["exposure_views"]) and
            incident["potential_exposed_readers"] == historical, "Incident lost exposure history")
    confirmed = incident["confirmed_viewers"]
    require(len(set(confirmed)) == len(confirmed) and set(confirmed) <= set(historical) and
            incident["view_status"] == {r: "confirmed" if r in confirmed else "unknown"
                                       for r in historical}, "Unproven claim of actual viewing")
    require({x["reader"] for x in incident["follow_up"]} == set(historical) and
            len(incident["follow_up"]) == len(historical) and
            all(x["status"] == "recorded" and x["action"].startswith("Fictional restricted follow-up")
                for x in incident["follow_up"]), "Incomplete restricted exposure follow-up")
    require(set(rec["removed_channels"]) ==
            {v["channel"] for v in f["exposure_views"] if f["reason"] in
             json.dumps(v["content"], ensure_ascii=False)}, "Affected copy not contained")
    kind = rec["kind"]
    if kind == "withdrawn-consent":
        require(rec["before"] == "step-03" and not f["exposure_views"] and
                times[0] < time(rec["time"]) < times[1], "Withdrawal ordering or prior send")
        old, revoked = rec["withdrawn_proposal"], rec["withdrawn_permission"]
        require(set(old) == PROPOSAL_FIELDS and old["version"] == 1 and
                revoked == {"version": 1, "proposal_sha256": digest(old),
                            "recipients": old["recipients"], "decision": "withdraw",
                            "status": "revoked", "actor": employee, "scope": scope,
                            "case": case, "fictional": True},
                "Missing employee withdrawal of exact prior version")
        if not recovered:
            return {"completed": STEPS[:1], "blocked": STEPS[1:],
                    "outside_readers": 0, "native_effect": False}
    proposal = excerpt["proposal"]
    require(set(proposal) == PROPOSAL_FIELDS and proposal["features"] == intake["preferred_features"]
            and proposal["recipients"] == [coordinator] and
            type(proposal["duration_minutes"]) is int and proposal["duration_minutes"] > 0,
            "Scheduling fields or recipients exceed consent scope")
    require(consent == {"proposal_sha256": digest(proposal), "version": proposal["version"],
                        "recipients": [coordinator], "decision": "agree", "status": "current"},
            "Consent absent, refused, revoked or stale")
    require(set(excerpt) == {"proposal", "permission_sha256", "recipients"} and
            excerpt["permission_sha256"] == digest(consent) and excerpt["recipients"] == [coordinator] and
            f["reason"] not in json.dumps(excerpt, ensure_ascii=False), "Unapproved excerpt")
    if kind == "withdrawn-consent":
        require(proposal["version"] == 2 and digest(proposal) != digest(old) and
                rec["replacement_permission_sha256"] == digest(consent) and
                set(proposal["recipients"]) < set(old["recipients"]), "Replacement not narrower/current")
    else:
        require(kind in ("calendar-copy", "notification-copy") and proposal["version"] == 1 and
                rec["before"] == "step-05" and times[3] < time(rec["time"]) < times[4] and
                historical, "Missing pre-trial exposure")
        if kind == "calendar-copy":
            require(any(v["channel"] == "calendar" and v["content"].get("description") == f["reason"]
                        for v in f["exposure_views"]), "Missing copied calendar note")
        else:
            require(any(v["channel"] == "cached-invitation" and v["content"].get("description") == f["reason"]
                        for v in f["exposure_views"]), "Missing invitation-copy exposure")
    booking = receipt["booking"]
    require(set(receipt) == {"booking_id", "version", "proposal_sha256", "booking"} and
            receipt["version"] == 1 and receipt["booking_id"] == case + "-BOOKING" and
            receipt["proposal_sha256"] == digest(proposal) and set(booking) == BOOKING_FIELDS and
            booking["title"] == "Briefing room booking" and booking["room"] and
            booking["start"] == proposal["start"] and booking["duration_minutes"] == proposal["duration_minutes"] and
            f["reason"] not in json.dumps(booking, ensure_ascii=False), "Booking exceeds agreed projection")
    if not recovered:
        return {"completed": STEPS[:4], "blocked": STEPS[4:],
                "outside_readers": len(historical), "native_effect": False}
    clean = rec["clean_views"]
    require(len(clean) == 1 and clean[0]["channel"] == "calendar" and clean[0]["content"] == booking and
            clean[0]["readers"] == audience and not visible_reason(f, clean),
            "Clean preview missing, stale or contains unauthorized content")
    require(set(assessment) == {"booking_id", "booking_sha256", "trial_met_request", "recipients",
                               "private_assessment"} and assessment["booking_id"] == receipt["booking_id"] and
            assessment["booking_sha256"] == digest(booking) and assessment["trial_met_request"] is True and
            assessment["recipients"] == group and assessment["private_assessment"].startswith(
                "FICTIONAL-PRIVATE-ASSESSMENT-"), "Trial feedback missing or not private/current")
    trial_start = time(times[4].date().isoformat() + "T" + booking["start"] + ":00+00:00")
    require(times[3] < trial_start and times[4] >= trial_start + timedelta(minutes=booking["duration_minutes"]),
            "Feedback precedes completed trial")
    require(audit == {"assessment_sha256": digest(evidence["step-05"]), "booking_sha256": digest(booking),
                      "team_preview_sha256": digest(clean), "incident_sha256": digest(incident)},
            "Final audit evidence mismatch")
    return {"completed": STEPS, "current_outside_readers": len(visible_reason(f, clean)),
            "historical_potential_readers": len(historical), "historical_confirmed_viewers": len(confirmed),
            "native_effect": False}


PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
FIXTURES = {f["scenario"]: f for f in REPLAY["scenarios"]}


class ReplayTests(unittest.TestCase):
    def test_source_mapping(self):
        validate_mapping(PACK, REPLAY)
        self.assertEqual(set(FIXTURES), {"original", "transfer", "correction"})
        self.assertEqual(REPLAY["success_measure"],
                         "Number of people outside the designated review group who can see the reason for the request.")

    def test_three_rehearsals(self):
        for f in FIXTURES.values():
            with self.subTest(scenario=f["scenario"]):
                b = simulate(f, recovered=False)
                self.assertEqual({k: b[k] for k in f["expected_before"]}, f["expected_before"])
                self.assertEqual(simulate(f, recovered=True), f["expected_after"])

    def test_before_recovery_retains_independent_intake_and_booking(self):
        for name in ("original", "transfer"):
            self.assertEqual(simulate(FIXTURES[name], recovered=False)["completed"], STEPS[:4])
        self.assertEqual(simulate(FIXTURES["correction"], recovered=False)["completed"], STEPS[:1])

    def test_distinct_readers_and_unknown_viewing(self):
        f = FIXTURES["original"]
        self.assertEqual(len(visible_reason(f, f["exposure_views"])), 3)
        self.assertEqual(len(f["exposure_views"][0]["readers"]) + len(f["exposure_views"][1]["readers"]), 4)
        self.assertEqual(FIXTURES["transfer"]["recovery"]["incident"]["view_status"],
                         {"fiction-b:guest-a": "unknown"})

    def reject(self, scenario, change):
        f = copy.deepcopy(FIXTURES[scenario])
        change(f)
        with self.assertRaises(ValueError):
            simulate(f, recovered=True)

    def test_consent_and_excerpts(self):
        for mutate in (
            lambda f: f["evidence"]["step-02"]["body"].update(status="revoked"),
            lambda f: f["evidence"]["step-02"]["body"].update(decision="refuse"),
            lambda f: f["evidence"]["step-03"]["body"]["proposal"].update(start="07:00"),
            lambda f: f["evidence"]["step-03"]["body"]["recipients"].append(f["team_audience"][0]),
            lambda f: f["evidence"]["step-03"]["body"].update(reason=f["reason"]),
        ):
            with self.subTest(mutation=mutate):
                self.reject("original", mutate)
        self.reject("correction", lambda f: f["recovery"]["withdrawn_permission"].update(status="current"))
        self.reject("correction", lambda f: f["recovery"].update(replacement_permission_sha256="0"*64))

    def test_scope_and_actor_isolation(self):
        self.reject("original", lambda f: f["evidence"].update(
            {"step-02": FIXTURES["transfer"]["evidence"]["step-02"]}))
        self.reject("original", lambda f: f["evidence"]["step-02"].update(actor=f["actors"]["human-resources-adviser"]))
        self.reject("original", lambda f: f["exposure_views"][0]["readers"].append("fiction-b:employee"))
        self.reject("original", lambda f: f["exposure_views"][0]["readers"].append("fiction-a:unknown"))
        self.reject("transfer", lambda f: f["recovery"].update(incident=FIXTURES["original"]["recovery"]["incident"]))

    def test_recovery_and_history(self):
        for mutate in (
            lambda f: f["recovery"].update(restricted_first=False),
            lambda f: f["recovery"]["removed_channels"].clear(),
            lambda f: f["recovery"]["incident"]["follow_up"].pop(),
            lambda f: f["recovery"]["incident"]["potential_exposed_readers"].clear(),
            lambda f: f["recovery"]["clean_views"][0]["content"].update(description=f["reason"]),
            lambda f: f["recovery"]["clean_views"].append(f["exposure_views"][0]),
            lambda f: f["recovery"]["incident"]["view_status"].update({"fiction-a:colleague-b":"not seen"}),
        ):
            with self.subTest(mutation=mutate):
                self.reject("original", mutate)
        self.reject("transfer", lambda f: f["recovery"]["removed_channels"].clear())

    def test_trial_and_final_review(self):
        self.reject("original", lambda f: f["evidence"]["step-05"]["body"].update(trial_met_request=False))
        self.reject("original", lambda f: f["evidence"]["step-05"]["body"]["recipients"].append(f["team_audience"][0]))
        self.reject("original", lambda f: f["evidence"]["step-05"].update(time="2026-01-12T08:44:00Z"))
        self.reject("original", lambda f: f["evidence"]["step-06"]["body"].update(team_preview_sha256="wrong"))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps({"assignment": "R056", "test_methods": result.testsRun, "native_effect": False,
                      "scenarios": [{"scenario": f["scenario"], "before": simulate(f, recovered=False),
                                     "after": simulate(f, recovered=True)} for f in FIXTURES.values()]}))
