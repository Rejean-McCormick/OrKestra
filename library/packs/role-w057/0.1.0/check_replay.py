"""Fixed R057 fictional evidence checker; no native execution, publication or access grants."""
from datetime import date
from pathlib import Path
import copy
import hashlib
import json
import unittest

ROOT = Path(__file__).parent
STEPS = [f"step-0{i}" for i in range(1, 7)]
PATTERNS = ["M01", "M14", "M38", "M24", "M52", "M47"]
ACTORS = ["union-steward", "union-steward", "roster-coordinator", "union-steward",
          "roster-coordinator", "union-steward"]
NEEDS = [[], STEPS[:1], STEPS[:1], STEPS[1:3], STEPS[3:4], STEPS[4:5]]
GUARDS = [False, True, False, True, False, True]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(value):
    """Local fixture fingerprint only; no owner signature."""
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode()).hexdigest()


def week(value):
    y, w, _ = date.fromisoformat(value).isocalendar()
    return f"{y}-W{w:02d}"


def validate_mapping(pack, replay):
    mapping = replay["decision_mapping"]
    require(len(mapping) == 6, "Missing source decisions")
    roles = {r["id"]: r["title"] for r in pack["models"][0]["roles"]}
    for i, m in enumerate(mapping):
        require((m["native_decision"], m["local_step"], m["pattern"], m["actor"],
                 m["source_guard"], m["needs"]) ==
                (f"D0{i+1}", STEPS[i], PATTERNS[i], roles[ACTORS[i]], GUARDS[i], NEEDS[i]),
                "Native source mapping changed")
    require(replay["source_exception"]["pattern"] == "M32" and
            replay["source_exception"]["native_before"] == "D04", "Source interruption mismatch")
    for s in pack["models"][0]["scenarios"]:
        require(len(s["steps"]) == 6, "Incomplete scenario")
        for i, step in enumerate(s["steps"]):
            require((step["id"], step["pattern_ref"], step["role"], step["needs"]) ==
                    (STEPS[i], "pattern:" + PATTERNS[i], ACTORS[i], NEEDS[i]), "Local graph mismatch")


def validate_rows(rows):
    require(len(rows) == 2 and len({x["roster_id"] for x in rows}) == 2 and
            len({x["entry_id"] for x in rows}) == 2, "Two distinct publication entries required")
    for row in rows:
        require(set(row) == {"entry_id", "release_date", "roster_id", "team", "version"} and
                type(row["version"]) is int and row["version"] >= 1, "Archive fields invalid")
        date.fromisoformat(row["release_date"])


def measure(commitment, release, scope, space, issue, coordinator):
    """Unknown until observation. Absolute calendar days; signed offset also reported."""
    if release is None:
        return None, None
    body = release["body"]
    require(release["fictional"] is True and release["scope"] == scope and release["space"] == space and
            release["item"] == issue and release["actor"] == coordinator, "Release scope/actor mismatch")
    require(set(body) == {"roster_id", "channel", "actual_release_date", "receipt_id", "commitment_sha256"} and
            body["roster_id"] == commitment["roster_id"] and body["channel"] == commitment["channel"] and
            body["commitment_sha256"] == digest(commitment) and body["receipt_id"].startswith("FICTION-"),
            "Release receipt not for committed roster/channel/version")
    actual, promised = date.fromisoformat(body["actual_release_date"]), date.fromisoformat(commitment["promised_date"])
    require(actual >= date.fromisoformat(commitment["commitment_date"]), "Observation precedes commitment")
    offset = (actual - promised).days
    return abs(offset), offset


def simulate(f, *, recovered, observed=True):
    scope, issue, case = f["scope"], f["issue"], f["private_case"]
    spaces = f["spaces"]
    require(spaces == {s: scope + "-" + s for s in ("private", "collective", "archive")} and
            issue != case and case.endswith("-PRIVATE-CASE"), "Distinct work boundaries required")
    actors = f["actors"]
    steward, coord, members = actors["union-steward"], actors["roster-coordinator"], actors["member-reviewers"]
    require(len(members) >= 3 and len(set(members + [steward, coord])) == len(members) + 2 and
            all(a.startswith(scope + ":") for a in members + [steward, coord]), "Scope-specific roster invalid")
    require(f["initial"] == {"completed": [], "collective_messages": [],
                             "private_case_open": False, "native_effect": False}, "Unexpected initial effects")
    e = f["evidence"]
    require(set(e) == set(STEPS), "Missing evidence")
    for i, (sid, role) in enumerate(zip(STEPS, ACTORS)):
        v = e[sid]
        space = "private" if i == 1 else "archive" if i == 2 else "collective"
        require(v["fictional"] is True and v["scope"] == scope and v["space"] == spaces[space] and
                v["item"] == (case if i == 1 else issue) and v["actor"] == actors[role],
                "Evidence scope, item or actor mismatch")
    intake, callback, archive, request, commitment, post = [e[s]["body"] for s in STEPS]
    q = "Can the next weekend roster be posted on a predictable date and channel?"
    require(intake == {"question": q, "reviewers": members, "agreement": "agreed",
                       "scope": spaces["collective"]}, "Collective question not agreed")
    require(set(callback) == {"case_id", "member", "owner", "callback_date", "agreed_by",
                              "representation_choice", "individual_account", "readers", "status"} and
            callback["case_id"] == case and callback["member"] in members and callback["owner"] == steward and
            callback["agreed_by"] == callback["member"] and callback["readers"] == [steward, callback["member"]] and
            callback["status"] == "scheduled" and
            callback["representation_choice"].startswith("FICTIONAL-PRIVATE-CHOICE") and
            callback["individual_account"].startswith("FICTIONAL-PRIVATE-ACCOUNT"),
            "Private callback not agreed or access widened")
    date.fromisoformat(callback["callback_date"])
    rows = archive["entries"]
    validate_rows(rows)
    require(set(archive) == {"entries", "archive_sha256", "names_removed"} and archive["names_removed"] is True and
            archive["archive_sha256"] == digest(rows) and all(x["roster_id"].startswith(scope + ":") and
            x["entry_id"].startswith(scope + ":") for x in rows), "Archive source/version mismatch")
    x = f["exception"]
    require(x["fictional"] is True and x["scope"] == scope and x["space"] == spaces["collective"] and
            x["item"] == issue and x["owner"] == steward and x["before"] == "step-04" and
            x["not_sent"] is True and x["retained_callback_sha256"] == digest(e["step-02"]),
            "Unresolved interruption or lost private callback")
    kind = x["kind"]
    require(kind in ("single-date", "site-inference", "archive-revision"), "Unknown exception")
    sample = x["risk_sample"]
    require(all(set(v) == {"member", "date", "team"} and v["member"] in members for v in sample),
            "Unknown linkage sample")
    draft = x["restricted_draft"]
    require(draft["question"] == q and draft["team"] == rows[0]["team"], "Draft not tied to source evidence")
    if kind == "site-inference":
        require(set(draft) == {"question", "posting_week", "team"} and
                draft["posting_week"] == week(rows[0]["release_date"]), "Incorrect held site/week example")
        points = {v["member"] for v in sample if week(v["date"]) == draft["posting_week"] and v["team"] == draft["team"]}
    else:
        require(set(draft) == {"question", "example_date", "team"} and
                draft["example_date"] == rows[0]["release_date"], "Incorrect held date/team example")
        points = {v["member"] for v in sample if v["date"] == draft["example_date"] and v["team"] == draft["team"]}
    require(len(points) == 1, "Expected identifying held example")
    weeks = sorted({week(row["release_date"]) for row in rows})
    # A tiny synthetic linkage illustration, not statistical anonymization or a real membership roster.
    require(all(len({v["member"] for v in sample if week(v["date"]) == w}) >= 2 for w in weeks),
            "Week grouping still points to a single sample member")
    wording = {"version": 2, "question": q, "posting_weeks": weeks,
               "request": "Confirm the next roster posting date and channel."}
    if kind == "archive-revision":
        old = x["prior_entries"]
        validate_rows(old)
        require(old[0] == rows[0] and old[1]["entry_id"] == rows[1]["entry_id"] and
                old[1]["roster_id"] == rows[1]["roster_id"] and old[1]["team"] == rows[1]["team"] and
                old[1]["version"] == 1 and rows[1]["version"] == 2 and
                week(old[1]["release_date"]) != week(rows[1]["release_date"]),
                "Correction must identify and replace just one previous row")
        change = {"entry_id": rows[1]["entry_id"], "roster_id": rows[1]["roster_id"],
                  "old_version": 1, "new_version": 2, "old_date": old[1]["release_date"],
                  "new_date": rows[1]["release_date"], "by": coord, "scope": scope,
                  "space": spaces["archive"], "fictional": True}
        require(x["correction"] == change, "Correction receipt not scoped")
        old_wording = {**wording, "version": 1, "posting_weeks": sorted({week(v["release_date"]) for v in old})}
        require(x["prior_wording"] == old_wording and x["prior_review"] ==
                {"wording_sha256": digest(old_wording), "archive_sha256": digest(old),
                 "reviewers": members, "decision": "approve", "status": "superseded"},
                "Prior review missing or not superseded")
        if not recovered:
            return {"completed": STEPS[:2], "blocked": STEPS[2:], "measure_days": None,
                    "native_effect": False}
    elif not recovered:
        return {"completed": STEPS[:3], "blocked": STEPS[3:], "measure_days": None,
                "native_effect": False}
    require(x["revised_wording"] == wording and request["wording"] == wording and
            request["outbound_payload"] == wording and request["wording_sha256"] == digest(wording) and
            request["recipient"] == coord and set(request) ==
            {"wording", "wording_sha256", "approval", "recipient", "outbound_payload"},
            "Collective request contains stale or identifying details")
    approval = request["approval"]
    require(approval == x["member_review"] and set(approval) ==
            {"wording_sha256", "archive_sha256", "reviewers", "decision", "status", "review_date"} and
            approval["wording_sha256"] == digest(wording) and approval["archive_sha256"] == digest(rows) and
            approval["reviewers"] == members and approval["decision"] == "approve" and
            approval["status"] == "current", "Exact revised wording not currently approved")
    require(set(commitment) == {"roster_id", "promised_date", "channel", "request_sha256", "commitment_date"} and
            commitment["request_sha256"] == digest(wording) and
            commitment["roster_id"].startswith("FICTION-") and commitment["roster_id"].endswith("-NEXT-ROSTER") and
            commitment["channel"] == "FICTIONAL-MEMBER-ROSTER-BOARD" and
            max(date.fromisoformat(v["release_date"]) for v in rows) <= date.fromisoformat(approval["review_date"]) <=
            date.fromisoformat(commitment["commitment_date"]) <= date.fromisoformat(commitment["promised_date"]),
            "Commitment not tied to current reviewed request")
    notice = {k: commitment[k] for k in ("roster_id", "promised_date", "channel")}
    require(post == {"member_notice": notice, "commitment_sha256": digest(commitment),
                     "audience": members, "visibility": "member-only"}, "Unauthorized member projection")
    # Exact field/value projection above plus a sentinel check; not general DLP.
    outward = json.dumps([request["outbound_payload"], notice], ensure_ascii=False)
    require(not any(v in outward for v in (case, callback["member"], callback["callback_date"],
                                          callback["representation_choice"], callback["individual_account"],
                                          digest(e["step-02"]))), "Private detail escaped")
    private_check = f["restricted_callback_verification"]
    require(private_check == {"fictional": True, "scope": scope, "space": spaces["private"],
                              "item": case, "actor": steward,
                              "body": {"callback_sha256": digest(e["step-02"]), "status": "scheduled",
                                       "readers": callback["readers"]}},
            "Independent restricted callback not preserved")
    days, offset = measure(commitment, f["release_observation"] if observed else None,
                           scope, spaces["archive"], issue, coord)
    return {"completed": STEPS, "measure_days": days, "signed_release_offset_days": offset,
            "private_callback_retained": True, "native_effect": False}


PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
FIXTURES = {f["scenario"]: f for f in REPLAY["scenarios"]}


class ReplayTests(unittest.TestCase):
    def test_source_map(self):
        validate_mapping(PACK, REPLAY)
        self.assertEqual(REPLAY["success_measure"],
                         "Days between the promised posting date and the actual release of the next roster.")
        self.assertEqual(set(FIXTURES), {"original", "transfer", "correction"})

    def test_three_rehearsals(self):
        for f in FIXTURES.values():
            with self.subTest(scenario=f["scenario"]):
                before = simulate(f, recovered=False)
                self.assertEqual({k: before[k] for k in f["expected_before"]}, f["expected_before"])
                self.assertEqual(simulate(f, recovered=True), f["expected_after"])

    def test_scoped_retention_and_unknown_measure(self):
        for name in ("original", "transfer"):
            self.assertEqual(simulate(FIXTURES[name], recovered=False)["completed"], STEPS[:3])
        self.assertEqual(simulate(FIXTURES["correction"], recovered=False)["completed"], STEPS[:2])
        for f in FIXTURES.values():
            result = simulate(f, recovered=True, observed=False)
            self.assertEqual(result["completed"], STEPS)
            self.assertIsNone(result["measure_days"])
            self.assertIsNone(result["signed_release_offset_days"])

    def reject(self, name, change):
        f = copy.deepcopy(FIXTURES[name])
        change(f)
        with self.assertRaises(ValueError):
            simulate(f, recovered=True)

    def test_identifying_details_and_group_review(self):
        for change in (
            lambda f: f["evidence"]["step-04"]["body"]["outbound_payload"].update(
                date=f["exception"]["restricted_draft"]["example_date"]),
            lambda f: f["evidence"]["step-04"]["body"]["outbound_payload"].update(
                team=f["exception"]["restricted_draft"]["team"]),
            lambda f: f["evidence"]["step-04"]["body"]["approval"].update(decision="refuse"),
            lambda f: f["exception"].update(not_sent=False),
            lambda f: f["exception"]["risk_sample"].pop(1),
        ):
            with self.subTest(change=change):
                self.reject("original", change)
        self.reject("transfer", lambda f: f["evidence"]["step-04"]["body"]["outbound_payload"].update(team="single-depot"))

    def test_private_callback_and_audience(self):
        self.reject("original", lambda f: f["evidence"]["step-02"]["body"]["readers"].append(f["actors"]["roster-coordinator"]))
        self.reject("original", lambda f: f["evidence"]["step-02"]["body"].update(agreed_by=f["actors"]["union-steward"]))
        self.reject("original", lambda f: f["evidence"]["step-06"]["body"]["member_notice"].update(case=f["private_case"]))
        self.reject("original", lambda f: f["evidence"]["step-06"]["body"].update(visibility="public"))
        self.reject("original", lambda f: f["restricted_callback_verification"]["body"].update(status="closed"))

    def test_cross_context(self):
        self.reject("original", lambda f: f["evidence"].update({"step-03": FIXTURES["transfer"]["evidence"]["step-03"]}))
        self.reject("original", lambda f: f.update(restricted_callback_verification=FIXTURES["transfer"]["restricted_callback_verification"]))
        self.reject("original", lambda f: f["evidence"]["step-04"].update(actor=f["actors"]["roster-coordinator"]))
        self.reject("original", lambda f: f["evidence"]["step-06"]["body"]["audience"].append("fiction-b:member-1"))

    def test_corrected_archive_invalidates_stale_review(self):
        self.reject("correction", lambda f: f["exception"]["prior_review"].update(status="current"))
        self.reject("correction", lambda f: f["evidence"]["step-04"]["body"].update(approval=f["exception"]["prior_review"]))
        self.reject("correction", lambda f: f["exception"]["correction"].update(new_version=1))
        self.reject("correction", lambda f: f["evidence"]["step-03"]["body"]["entries"][1].update(release_date="2026-03-15"))

    def test_release_observation(self):
        self.assertEqual(simulate(FIXTURES["original"], recovered=True)["signed_release_offset_days"], 2)
        self.assertEqual(simulate(FIXTURES["transfer"], recovered=True)["measure_days"], 0)
        self.assertEqual(simulate(FIXTURES["correction"], recovered=True)["signed_release_offset_days"], -1)
        for change in (
            lambda f: f["release_observation"]["body"].update(roster_id="FICTION-OTHER-ROSTER"),
            lambda f: f["release_observation"]["body"].update(channel="another-channel"),
            lambda f: f["release_observation"]["body"].update(actual_release_date="2020-01-01"),
            lambda f: f["release_observation"]["body"].update(commitment_sha256="0"*64),
        ):
            with self.subTest(change=change):
                self.reject("original", change)


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps({"assignment": "R057", "test_methods": result.testsRun, "native_effect": False,
                      "scenarios": [{"scenario": f["scenario"], "before": simulate(f, recovered=False),
                                     "after": simulate(f, recovered=True)} for f in FIXTURES.values()]}))
