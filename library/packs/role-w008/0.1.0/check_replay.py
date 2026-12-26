"""Fixed fictional W008 evidence rehearsal, not a transit or authorization engine."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

DATA = json.loads((Path(__file__).parent / "replay.json").read_text())
STEPS = [f"step-{i:02}" for i in range(1, 6)]
ACTORS = ["public-transit-rider", "transit-dispatcher", "public-transit-rider",
          "public-transit-rider", "service-planner"]
NEEDS = [[], ["step-01"], ["step-01"], ["step-02"], ["step-03", "step-04"]]
GUARDS = [False, True, False, True, True]


def scoped(e, f, ref, actor, version=1, guard=True):
    return (e.get("ref"), e.get("scope"), e.get("transfer_ref"), e.get("actor"), e.get("version"), e.get("fictional")) == (
        f["transfer_ref"] + ":" + ref, f["scope"], f["transfer_ref"], actor, version, True
    ) and (not guard or e.get("guard_reviewed") is True)


def minute(x):
    return type(x) is int and 0 <= x < 1440


def positive(x):
    return type(x) is int and x > 0


def schedule_ok(s, f):
    return (s["ref"] == f["transfer_ref"] + ":scheduled" and s["source_kind"] == "fictional-dispatch-schedule"
            and s["service_day"] == "FICTIONAL-DAY-1"
            and all(positive(s[k]) for k in ("route_in", "route_out", "stop_in", "stop_out"))
            and s["route_in"] != s["route_out"] and s["stop_in"] != s["stop_out"]
            and all(minute(s[k]) for k in ("scheduled_arrival_min", "scheduled_departure_min"))
            and s["scheduled_arrival_min"] < s["scheduled_departure_min"])


def notice_scope(n, schedule):
    return (n["route"] == schedule["route_out"] and n["service_day"] == schedule["service_day"]
            and n["schedule_ref"] == schedule["ref"])


def notice_ok(n):
    return (positive(n["revision"]) and isinstance(n["trip"], str) and bool(n["trip"])
            and positive(n["bay"]) and minute(n["issued_min"]) and minute(n["departure_min"])
            and n["issued_min"] < n["departure_min"]
            and n["accessible_space"] is True and n["step_free_path_confirmed"] is True
            and n["state"] == "confirmed")


def notice_projection(n):
    return {k: n[k] for k in ("revision", "trip", "bay", "departure_min", "issued_min", "route", "service_day", "schedule_ref",
                              "accessible_space", "step_free_path_confirmed", "state")}


def recovery_ok(f, initial, report, boarding):
    x = f["interruption"]
    changed_ev, recovery_ev, ack_ev = (x[k] for k in ("changed_notice", "recovery_notice", "acknowledgement"))
    changed, current, ack = (e["payload"] for e in (changed_ev, recovery_ev, ack_ev))
    if not (x["before"] == "step-04" and x["pattern"] == "M47"
            and x["owner"] == "transit-dispatcher"
            and scoped(changed_ev, f, "changed-notice", "transit-dispatcher", 2)
            and scoped(recovery_ev, f, "recovery-notice", "transit-dispatcher", current["revision"])
            and scoped(ack_ev, f, "notice-ack", "public-transit-rider", current["revision"])
            and changed["revision"] == initial["revision"] + 1 == 2
            and all(minute(changed[k]) for k in ("issued_min", "departure_min"))
            and initial["issued_min"] < changed["issued_min"] < changed["departure_min"] == initial["departure_min"]
            and changed["trip"] == initial["trip"] and changed["bay"] != initial["bay"]
            and positive(changed["bay"]) and positive(changed["estimated_remaining_minutes"])
            and notice_scope(changed, f["schedule"]) and notice_scope(current, f["schedule"])
            and notice_ok(current)):
        return False
    reachable = changed["issued_min"] + changed["estimated_remaining_minutes"] <= changed["departure_min"]
    accessible = changed["accessible_space"] is True and changed["step_free_path_confirmed"] is True
    if current["recovery_kind"] == "same-departure":
        if not (reachable and accessible and changed["review_reason"] == "reachable"
                and notice_ok(changed) and notice_projection(current) == notice_projection(changed)
                and current["supersedes_revision"] == initial["revision"]):
            return False
    elif current["recovery_kind"] == "later-departure":
        if not (not (reachable and accessible) and changed["state"] == "withdrawn"
                and changed["review_reason"] == ("insufficient-time" if accessible else "access-unconfirmed")
                and current["revision"] == changed["revision"] + 1
                and current["supersedes_revision"] == changed["revision"]
                and current["issued_min"] > changed["issued_min"]
                and current["trip"] != changed["trip"] and current["departure_min"] > changed["departure_min"]):
            return False
    else:
        return False
    return (ack["notice_revision"] == current["revision"] and ack["trip"] == current["trip"]
            and ack["bay"] == current["bay"] and ack["fixture_access"] == "allow_this_fixture_only"
            and ack["rider_confirms_reachable"] is True and minute(ack["ack_min"])
            and positive(ack["estimated_remaining_minutes"])
            and current["issued_min"] <= ack["ack_min"]
            and minute(boarding["boarding_min"])
            and ack["ack_min"] + ack["estimated_remaining_minutes"] <= boarding["boarding_min"] <= current["departure_min"]
            and report["report_min"] <= current["issued_min"]
            and boarding["notice_revision"] == current["revision"] and boarding["trip"] == current["trip"]
            and boarding["bay"] == current["bay"] and boarding["route"] == f["schedule"]["route_out"]
            and boarding["ack_ref"] == ack_ev["ref"] and boarding["rider_confirmed_boarding"] is True)


def compare(s, obs, boarding, current):
    # Actual elapsed uses original transfer endpoints, not replacement boarding.
    allowed = s["scheduled_departure_min"] - s["scheduled_arrival_min"]
    observed = obs["at_missed_bay_min"] - obs["off_bus_min"]
    return {"stop_in": s["stop_in"], "stop_out": s["stop_out"],
            "scheduled_arrival_min": s["scheduled_arrival_min"], "scheduled_departure_min": s["scheduled_departure_min"],
            "observed_off_bus_min": obs["off_bus_min"], "observed_at_missed_bay_min": obs["at_missed_bay_min"],
            "lift_wait_minutes": obs["lift_wait_minutes"], "replacement_bay": current["bay"],
            "replacement_departure_min": current["departure_min"], "replacement_boarding_min": boarding["boarding_min"],
            "allowed_minutes": allowed, "observed_minutes": observed, "difference_minutes": observed - allowed}


def inspect(f, recovered=False):
    done, note = [], None
    ev, s = f["evidence"], f["schedule"]
    for i, step in enumerate(STEPS):
        e = ev.get(step, {})
        if not set(NEEDS[i]) <= set(done) or not scoped(e, f, step, ACTORS[i], guard=GUARDS[i]):
            continue
        try:
            p = e["payload"]
            if i == 0:
                ok = (schedule_ok(s, f) and p["schedule_ref"] == s["ref"]
                      and all(p[k] == s[k] for k in ("route_in", "route_out", "stop_in", "stop_out"))
                      and minute(p["at_missed_bay_min"]) and minute(p["report_min"])
                      and s["scheduled_departure_min"] < p["at_missed_bay_min"] <= p["report_min"])
            elif i == 1:
                report = ev["step-01"]["payload"]
                ok = (notice_ok(p) and notice_scope(p, s) and p["revision"] == 1
                      and p["issued_min"] >= report["report_min"] and p["departure_min"] > report["at_missed_bay_min"]
                      and p["trip"] != s["trip_out"])
            elif i == 2:
                report = ev["step-01"]["payload"]
                ok = (p["schedule_ref"] == s["ref"] and p["stop_in"] == s["stop_in"] and p["stop_out"] == s["stop_out"]
                      and all(minute(p[k]) for k in ("off_bus_min", "at_missed_bay_min", "lift_wait_minutes"))
                      and p["off_bus_min"] < p["at_missed_bay_min"] == report["at_missed_bay_min"]
                      and p["lift_wait_minutes"] <= p["at_missed_bay_min"] - p["off_bus_min"])
            elif i == 3:
                ok = recovered and recovery_ok(f, ev["step-02"]["payload"], ev["step-01"]["payload"], p)
            else:
                result = compare(s, ev["step-03"]["payload"], ev["step-04"]["payload"],
                                 f["interruption"]["recovery_notice"]["payload"])
                ok = (p["schedule_ref"] == s["ref"] and p["observation_ref"] == ev["step-03"]["ref"]
                      and p["boarding_ref"] == ev["step-04"]["ref"] and p["fixture_access"] == "allow_this_fixture_only"
                      and p["note"] == result and all(type(v) is int for v in p["note"].values()))
                if ok:
                    note = result
            if ok:
                done.append(step)
        except (KeyError, TypeError, ValueError):
            continue
    return {"completed": done, "blocked": [s for s in STEPS if s not in done], "planning_note": note, "native_effect": False}


def planner_projection(f, scope, transfer, audience, marker, recovered):
    """Fixed allowlist demonstration; not a real identity/policy resolver."""
    if (scope, transfer, audience, marker) != (f["scope"], f["transfer_ref"], "service-planner", "allow_this_fixture_only"):
        return {}
    return inspect(f, recovered)["planning_note"] or {}


class TestReplay(unittest.TestCase):
    def fixtures(self):
        return deepcopy(DATA["scenarios"])

    def test_source_mapping(self):
        for i, d in enumerate(DATA["decision_mapping"]):
            self.assertEqual((d["native_decision"], d["local_step"], d["pattern"], d["needs"], d["source_guard"]),
                             (f"D{i+1:02}", STEPS[i], ["M40", "M10", "M17", "M26", "M23"][i], NEEDS[i], GUARDS[i]))
        self.assertEqual(DATA["source_exception"]["pattern"], "M47")
        self.assertEqual(DATA["source_exception"]["before"], "step-04")

    def test_original_and_variants(self):
        for f in self.fixtures():
            with self.subTest(scenario=f["scenario"]):
                before, after = inspect(f), inspect(f, True)
                self.assertEqual(before["completed"], f["expected_before_recovery"]["completed"])
                self.assertEqual(before["blocked"], ["step-04", "step-05"])
                self.assertIsNone(before["planning_note"])
                self.assertEqual(after, f["expected_after_recovery"])

    def test_independent_work(self):
        f = self.fixtures()[0]; del f["evidence"]["step-03"]
        self.assertEqual(inspect(f, True)["completed"], ["step-01", "step-02", "step-04"])
        f = self.fixtures()[0]; del f["evidence"]["step-02"]
        self.assertEqual(inspect(f, True)["completed"], ["step-01", "step-03"])

    def test_invalid_time(self):
        for step, field, value in (("step-01", "at_missed_bay_min", 486), ("step-03", "lift_wait_minutes", 90),
                                   ("step-03", "off_bus_min", 495), ("step-04", "boarding_min", 509),
                                   ("step-04", "boarding_min", 495)):
            f = self.fixtures()[0]; f["evidence"][step]["payload"][field] = value
            self.assertIn(step, inspect(f, True)["blocked"])
        f = self.fixtures()[0]; f["schedule"]["scheduled_departure_min"] = 479
        self.assertEqual(inspect(f, True)["completed"], [])

    def test_stale_or_wrong_ack(self):
        for field, value in (("notice_revision", 2), ("bay", 182), ("trip", "18-A"),
                             ("fixture_access", "deny"), ("rider_confirms_reachable", False), ("ack_min", 507)):
            f = self.fixtures()[0]; f["interruption"]["acknowledgement"]["payload"][field] = value
            self.assertEqual(inspect(f, True)["blocked"], ["step-04", "step-05"])

    def test_reach_and_access(self):
        for field, value in (("step_free_path_confirmed", False), ("accessible_space", False), ("state", "withdrawn"), ("route", 999), ("service_day", "other"), ("schedule_ref", "foreign")):
            f = self.fixtures()[0]; f["interruption"]["recovery_notice"]["payload"][field] = value
            self.assertIn("step-04", inspect(f, True)["blocked"])
        f = self.fixtures()[1]; f["interruption"]["changed_notice"]["payload"]["estimated_remaining_minutes"] = 99
        self.assertIn("step-04", inspect(f, True)["blocked"])
        f = self.fixtures()[2]; f["interruption"]["recovery_notice"]["payload"]["revision"] = 2
        self.assertIn("step-04", inspect(f, True)["blocked"])

    def test_necessary_later_departure(self):
        f = self.fixtures()[0]
        # Original changed bay cannot be reached for the earlier departure; do not accept it.
        x = f["interruption"]; x["recovery_notice"] = deepcopy(x["changed_notice"])
        x["recovery_notice"]["ref"] = f["transfer_ref"]+":recovery-notice"
        x["recovery_notice"]["payload"].update(state="confirmed", recovery_kind="same-departure", supersedes_revision=1)
        self.assertIn("step-04", inspect(f, True)["blocked"])

    def test_guards_and_scope(self):
        for step in ("step-02", "step-04", "step-05"):
            f = self.fixtures()[0]; f["evidence"][step]["guard_reviewed"] = False
            self.assertIn(step, inspect(f, True)["blocked"])
        for step in STEPS:
            f, other, _ = self.fixtures(); f["evidence"][step] = other["evidence"][step]
            self.assertIn(step, inspect(f, True)["blocked"])
        f, other, _ = self.fixtures()
        f["interruption"]["acknowledgement"] = other["interruption"]["acknowledgement"]
        self.assertIn("step-04", inspect(f, True)["blocked"])

    def test_measure_and_planner_note(self):
        for f, expected in zip(self.fixtures(), [(6, 8, 2), (10, 12, 2), (8, 8, 0)]):
            n = inspect(f, True)["planning_note"]
            self.assertEqual(tuple(n[k] for k in ("allowed_minutes", "observed_minutes", "difference_minutes")), expected)
            self.assertNotEqual(n["observed_minutes"], n["replacement_boarding_min"] - n["observed_off_bus_min"])
        f = self.fixtures()[0]; f["evidence"]["step-05"]["payload"]["note"]["observed_minutes"] = 23
        self.assertIn("step-05", inspect(f, True)["blocked"])
        f = self.fixtures()[0]; f["evidence"]["step-05"]["payload"]["note"]["contact"] = "FICTIONAL"
        self.assertIn("step-05", inspect(f, True)["blocked"])

    def test_projection(self):
        for f in self.fixtures():
            args = [f, f["scope"], f["transfer_ref"], "service-planner", "allow_this_fixture_only", True]
            n = planner_projection(*args)
            self.assertEqual(n, f["expected_after_recovery"]["planning_note"])
            self.assertNotIn("private", json.dumps(n))
            for index, bad in ((1, "foreign"), (2, "foreign"), (3, "public"), (4, "deny"), (5, False)):
                copied = args.copy(); copied[index] = bad
                self.assertEqual(planner_projection(*copied), {})


if __name__ == "__main__":
    unittest.main(verbosity=2)
