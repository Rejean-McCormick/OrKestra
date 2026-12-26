"""Offline E011 fixture assertions, not an owner-native executor or permission system."""
import copy
import json
import unittest
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
F = json.loads((HERE / "rehearsal.json").read_text())
PACK = json.loads((HERE / "pack.json").read_text())
R = F["relocation"]


def eligible(receipt, scope, revision):
    q = R["requirements"]
    return (receipt["scope"] == scope and receipt["revision"] == revision
            and receipt["owner"] == "fictional-facility-owner"
            and receipt["confirmed"] is True and receipt["permitted_projection"] is True
            and receipt["conflict"] is False and receipt["access_verified"] is True
            and isinstance(receipt["capacity"], int) and receipt["capacity"] >= q["visitors"]
            and isinstance(receipt["accessible_places"], int)
            and receipt["accessible_places"] >= q["accessible_places"]
            and receipt["start"] <= q["start"] and receipt["end"] >= q["end"])


def projection(room, performer):
    if not eligible(room, F["scope"], R["revision"]):
        return None
    if not (performer["confirmed"] and performer["layout_confirmed"]
            and performer["scope"] == F["scope"] and performer["revision"] == R["revision"]
            and performer["venue"] == room["venue"] and performer["start"] == R["requirements"]["start"]
            and performer["end"] == R["requirements"]["end"]):
        return None
    return {"event": R["event"], "revision": R["revision"], "venue": room["venue"],
            "entrance": room["entrance"], "start": R["requirements"]["start"], "end": R["requirements"]["end"]}


def corrected(notices, proposed, receipt):
    if not proposed or not (receipt["scope"] == F["scope"] and receipt["revision"] == proposed["revision"]
                            and receipt["owner"] == "fictional-notice-owner"
                            and receipt["accepted"] and receipt["permission_for_candidate"]
                            and receipt["supersedes"] == notices["poster"]["revision"]
                            and receipt["supersedes"] < proposed["revision"]):
        return None
    result = copy.deepcopy(notices)
    result["poster"] = copy.deepcopy(proposed)
    return result if all(n == proposed for n in result.values()) else None


def slots(tables, offers):
    assignments = []
    for i in range(4):
        ts = sorted(t for t, times in tables.items() if i in times)
        vs = sorted(v for v, times in offers.items() if i in times)
        # In this fixture duplicate_V1 is an alias for V1, not another person.
        vs = sorted(set("V1" if v == "duplicate_V1" else v for v in vs))
        assignments.extend((i, t, v) for t, v in zip(ts, vs))
    return assignments


def tally(paper, tablet):
    choices, unresolved = {}, 0
    for k, v in paper + tablet:
        if k is None:
            unresolved += 1
            continue
        choices.setdefault(k, set()).add(v)
    out = Counter()
    for candidates in choices.values():
        if len(candidates) != 1:
            unresolved += 1
        else:
            out[next(iter(candidates))] += 1
    return dict(out, unresolved=unresolved)


class LocalFixtureTests(unittest.TestCase):
    def test_capacity_and_accessibility(self):
        a, b = R["facility_candidates"]
        self.assertFalse(eligible(a, F["scope"], 2))
        self.assertTrue(eligible(b, F["scope"], 2))
        self.assertFalse(eligible(dict(b, capacity=49), F["scope"], 2))
        self.assertFalse(eligible(dict(b, accessible_places=3), F["scope"], 2))
        self.assertFalse(eligible(dict(b, accessible_places=None), F["scope"], 2))
        self.assertFalse(eligible(dict(b, access_verified=False), F["scope"], 2))

    def test_facility_negative_cases(self):
        b = R["facility_candidates"][1]
        for delta in [{"scope": "birch/event-011"}, {"revision": 1}, {"confirmed": False},
                      {"permitted_projection": False}, {"owner": "unknown"}, {"conflict": True},
                      {"start": "18:30"}, {"end": "19:00"}]:
            with self.subTest(delta=delta):
                self.assertIsNone(projection(dict(b, **delta), R["performer"]))

    def test_performer_negative_cases(self):
        for delta in [{"scope": "birch/event-011"}, {"revision": 1}, {"confirmed": False},
                      {"layout_confirmed": False}, {"venue": "Room A"}, {"end": "19:00"}]:
            self.assertIsNone(projection(R["facility_candidates"][1], dict(R["performer"], **delta)))

    def test_stale_notice_recovery_and_privacy(self):
        p = projection(R["facility_candidates"][1], R["performer"])
        self.assertEqual(p, R["expected_public_projection"])
        self.assertFalse(all(n == p for n in R["notice_before"].values()))
        before = copy.deepcopy(R["notice_before"])
        result = corrected(before, p, R["correction_receipt"])
        self.assertEqual(result, dict.fromkeys(before, p))
        self.assertEqual(before["poster"]["revision"], 1)
        self.assertEqual(before["page"], result["page"])
        self.assertEqual(before["ticket_message"], result["ticket_message"])
        self.assertEqual(set(p), {"event", "revision", "venue", "entrance", "start", "end"})
        self.assertTrue(set(p).isdisjoint(R["private_held_by_owners"]))
        minutes = (datetime.strptime(R["correction_receipt"]["checked_at"], "%H:%M")
                   - datetime.strptime(R["confirmed_at"], "%H:%M")).total_seconds()/60
        self.assertEqual(minutes, 19)
        self.assertFalse(F["native_effects"])

    def test_correction_negative_cases(self):
        p = R["expected_public_projection"]
        for delta in [{"scope": "birch/event-011"}, {"revision": 1}, {"accepted": False},
                      {"permission_for_candidate": False}, {"supersedes": 0}, {"owner": "unknown"}]:
            self.assertIsNone(corrected(R["notice_before"], p, dict(R["correction_receipt"], **delta)))
        tampered = copy.deepcopy(R["notice_before"])
        tampered["ticket_message"]["revision"] = 1
        self.assertIsNone(corrected(tampered, p, R["correction_receipt"]))

    def test_clinic(self):
        c = F["clinic"]
        self.assertEqual(len(slots(c["tables"], c["offers_before"])), 4)
        s = slots(c["tables"], c["offers_after"])
        self.assertEqual(len(s), c["expected_slots"])
        self.assertEqual(len(set((i, t) for i, t, v in s)), len(s))
        self.assertEqual(len(set((i, v) for i, t, v in s)), len(s))
        self.assertEqual(c["claim_tags"], c["accepted_claim_tags"])

    def test_excerpt(self):
        e = F["excerpt"]
        def accepted(p, scope):
            return (p["interval"] == e["approved_interval"] and not p["autoplay"]
                    and e["consent"]["accepted"] and p["revision"] == e["consent"]["revision"]
                    and scope == e["consent"]["scope"])
        self.assertFalse(accepted(e["preview_before"], "foyer-only"))
        self.assertTrue(accepted(e["preview_after"], "foyer-only"))
        self.assertFalse(accepted(e["preview_after"], "web"))
        self.assertFalse(accepted(dict(e["preview_after"], interval=[9, 23]), "foyer-only"))

    def test_practice(self):
        p = F["practice"]
        self.assertNotEqual(p["old"]["revision"], p["new"]["revision"])
        self.assertEqual(p["new"]["arrivals"], [f for f, r in p["new"]["replies"].items() if r == "accept"])
        self.assertEqual(p["new"]["replies"]["F2"], "pending")
        self.assertEqual(p["calendar_before"]["next_week"], p["calendar_after"]["next_week"])
        self.assertEqual(p["calendar_after"]["this_week"], "East/r2")

    def test_feedback(self):
        f = F["feedback"]
        self.assertEqual(tally(f["paper"], f["tablet"]), f["expected_public"])
        self.assertEqual(tally(f["paper"], f["tablet"]+[["S1", "B"]]), {"A": 1, "B": 1, "unresolved": 2})
        self.assertFalse(f["binding_decision"])

    def test_dag_and_scoped_interruptions(self):
        for model in PACK["models"]:
            for scenario in model["scenarios"]:
                with self.subTest(scenario=scenario["id"]):
                    steps = {s["id"]: s for s in scenario["steps"]}
                    before = scenario["interruption"]["before"]
                    self.assertIn(before, steps)
                    self.assertIn(scenario["interruption"]["owner"], {r["id"] for r in model["roles"]})
                    def reachable(hold):
                        completed = set()
                        while True:
                            new = {k for k, s in steps.items() if k != hold and set(s["needs"]) <= completed}
                            if new <= completed:
                                return completed
                            completed |= new
                    pre = reachable(before)
                    self.assertNotIn(before, pre)
                    self.assertTrue(set(steps[before]["needs"]) <= pre)
                    self.assertTrue(len(pre) > 1)
                    self.assertEqual(reachable(None), set(steps))

if __name__ == "__main__":
    unittest.main(verbosity=2)
