"""R058 fixed synthetic proof checker. No schedule optimizer or native owner operations."""
import copy
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).parent
STEPS = [f"step-0{i}" for i in range(1, 7)]
PATTERNS = ["M17", "M05", "M13", "M11", "M54", "M27"]
ROLES = ["team-supervisor", "dispatch-lead", "relief-sorter", "team-supervisor",
         "team-supervisor", "incoming-supervisor"]
NEEDS = [[], STEPS[:1], STEPS[:1], STEPS[1:3], STEPS[3:4], STEPS[4:5]]
GUARDS = [False, False, True, False, True, True]


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(values):
    return len(values) == len(set(values))


def validate_mapping(pack, replay):
    mapping = replay["decision_mapping"]
    require(len(mapping) == 6, "Incomplete source graph")
    roles = {r["id"]: r["title"] for r in pack["models"][0]["roles"]}
    for i, m in enumerate(mapping):
        require((m["native_decision"], m["local_step"], m["pattern"], m["actor"],
                 m["source_guard"], m["needs"]) ==
                (f"D0{i+1}", STEPS[i], PATTERNS[i], roles[ROLES[i]], GUARDS[i], NEEDS[i]),
                "Source graph mismatch")
    require(replay["source_exception"]["pattern"] == "M29" and
            replay["source_exception"]["native_before"] == "D05", "Source exception mismatch")
    for scenario in pack["models"][0]["scenarios"]:
        require(len(scenario["steps"]) == 6, "Missing steps")
        for i, s in enumerate(scenario["steps"]):
            require((s["id"], s["role"], s["pattern_ref"], s["needs"]) ==
                    (STEPS[i], ROLES[i], "pattern:" + PATTERNS[i], NEEDS[i]), "Local graph mismatch")


def validate_coverage(c, cap, scope, relief):
    require(set(c) == {"version", "station", "hours", "parcels_per_hour", "accepted_by", "status"} and
            type(c["version"]) is int and c["version"] >= 1 and c["station"] == scope + ":relief-station" and
            c["accepted_by"] == relief and c["status"] == "accepted" and unique(c["hours"]) and
            bool(c["hours"]) and set(c["hours"]) <= set(cap["hours"]) and
            type(c["parcels_per_hour"]) is int and c["parcels_per_hour"] > 0,
            "Coverage not accepted for exact station/hour")


def ready(plan, departure_hour):
    return {p for row in plan["rows"] if row["hour"] + 1 <= departure_hour for p in row["parcel_ids"]}


def validate_plan(plan, coverage, cap, loads, deferred, inventory, actors, version):
    """Check exact allocation proof, not generate an optimized schedule."""
    sup, relief, dispatch = actors["team-supervisor"], actors["relief-sorter"], actors["dispatch-lead"]
    require(set(plan) == {"version","rows","loads","waiting","coverage_sha256","shift"} and
            plan["coverage_sha256"] == digest(coverage) and plan["shift"] == cap["shift"] and
            plan["version"] == version and plan["waiting"] == deferred, "Plan version/scope mismatch")
    require(plan["loads"] == [{"load_id": l["load_id"], "owner": dispatch, "parcel_ids": l["parcel_ids"]}
                              for l in loads], "Load manifest or owner changed")
    expected = [p for l in loads for p in l["parcel_ids"]]
    assigned, positions = [], set()
    for row in plan["rows"]:
        require(set(row) == {"hour","station","owner","parcel_ids"} and row["hour"] in cap["hours"] and
                bool(row["parcel_ids"]), "Invalid sorting slot")
        key = (row["hour"], row["station"])
        require(key not in positions, "Duplicate station/hour assignment")
        positions.add(key)
        if row["station"] == cap["base_station"]:
            limit, owner = cap["base_parcels_per_hour"][cap["hours"].index(row["hour"])], sup
        elif row["station"] == coverage["station"] and row["hour"] in coverage["hours"]:
            limit, owner = coverage["parcels_per_hour"], relief
        else:
            raise ValueError("Unaccepted station/hour")
        require(row["owner"] == owner and len(row["parcel_ids"]) <= limit, "Capacity exceeded or wrong owner")
        assigned.extend(row["parcel_ids"])
    require(unique(assigned) and set(assigned) == set(expected) and
            set(assigned).isdisjoint(deferred) and set(assigned + deferred) == set(inventory),
            "Parcel loss, duplicate or unplanned assignment")
    for l in loads:
        require(set(l["parcel_ids"]) <= ready(plan, l["booked_hour"]), "Load misses booked departure")


def unassigned(inventory, departed, accepted):
    """Count distinct parcel IDs not covered by valid departure/shift assignments."""
    require(unique(inventory) and unique(departed) and unique(accepted) and
            set(departed).isdisjoint(accepted) and set(departed + accepted) <= set(inventory),
            "Invalid parcel accounting")
    return len(set(inventory) - set(departed) - set(accepted))


def simulate(f, *, recovered):
    scope, case, shift, incoming = (f[k] for k in ("scope","case","shift","incoming_shift"))
    actors = f["actors"]
    sup, disp, relief, inc = (actors[k] for k in ("team-supervisor","dispatch-lead","relief-sorter","incoming-supervisor"))
    require(len(set(actors.values())) == 4 and all(v.startswith(scope + ":") for v in actors.values()) and
            shift == scope + ":morning" and incoming == scope + ":afternoon", "Scope/actor mismatch")
    require(f["initial"] == {"completed":[],"departure_scans":[],"incoming_acceptance":None,"native_effect":False},
            "Unexpected initial effects")
    inventory = f["inventory"]
    require(bool(inventory) and unique(inventory) and all(x.startswith(scope + ":parcel-") for x in inventory),
            "Inventory scope or duplicate")
    e = f["evidence"]
    require(set(e) == set(STEPS), "Missing step evidence")
    for sid, role in zip(STEPS, ROLES):
        v = e[sid]
        require(v["fictional"] is True and v["scope"] == scope and v["case"] == case and v["actor"] == actors[role],
                "Evidence actor/scope/case mismatch")
    cap, grouping, coverage, initial_plan, scans, acceptance = [e[s]["body"] for s in STEPS]
    private = f["private_absence"]
    require(set(private) == {"fictional","scope","case","reason","readers","absent_positions"} and
            private["fictional"] is True and private["scope"] == scope + "-restricted" and private["case"] == case and
            private["readers"] == [sup] and private["reason"].startswith("FICTIONAL-PRIVATE-ABSENCE-") and
            private["absent_positions"] == 1, "Private absence scope widened")
    require(set(cap) == {"shift","hours","base_station","base_owner","base_parcels_per_hour","absent_positions"} and
            cap["shift"] == shift and cap["base_station"] == scope + ":base-station" and cap["base_owner"] == sup and
            cap["absent_positions"] == private["absent_positions"] and len(cap["hours"]) == 3 and
            cap["hours"] == list(range(cap["hours"][0],cap["hours"][0]+3)) and
            0 <= cap["hours"][0] and cap["hours"][-1] < 23 and len(cap["base_parcels_per_hour"]) == 3 and
            all(type(n) is int and n >= 0 for n in cap["base_parcels_per_hour"]),
            "Invalid base capacity")
    loads, deferred = grouping["loads"], grouping["deferred"]
    require(set(grouping) == {"loads","deferred","deferred_count","inventory_sha256"} and
            len(loads) == 2 and grouping["deferred_count"] == len(deferred) and
            grouping["inventory_sha256"] == digest(inventory), "Invalid grouping")
    for i,l in enumerate(loads):
        require(set(l) == {"load_id","booked_hour","parcel_ids"} and l["load_id"] == scope + ":van-" + str(i+1) and
                l["booked_hour"] == cap["hours"][0]+2+i and bool(l["parcel_ids"]), "Invalid booked departure")
    all_grouped = [p for l in loads for p in l["parcel_ids"]] + deferred
    require(unique(all_grouped) and set(all_grouped) == set(inventory), "Grouping loses or duplicates parcels")
    validate_coverage(coverage, cap, scope, relief)
    ex = f["interruption"]
    require(ex["fictional"] is True and ex["scope"] == scope and ex["case"] == case and ex["owner"] == sup and
            ex["before"] == "step-05" and ex["kind"] in ("early-arrival","early-donation","coverage-revision"),
            "Interruption scope/owner mismatch")
    correction = ex["kind"] == "coverage-revision"
    old = ex["prior_coverage"] if correction else coverage
    validate_coverage(old, cap, scope, relief)
    validate_plan(initial_plan, old, cap, loads, deferred, inventory, actors, 1)
    if correction:
        require(old["version"] == 1 and coverage["version"] == 2 and
                old["station"] == coverage["station"] and old["parcels_per_hour"] == coverage["parcels_per_hour"] and
                set(old["hours"]) - set(coverage["hours"]) == {cap["hours"][0]} and
                ex["withdrawal"] == {"scope":scope,"case":case,"fictional":True,"by":relief,
                    "prior_coverage_sha256":digest(old),"withdrawn_hour":cap["hours"][0],"status":"superseded",
                    "replacement_coverage_sha256":digest(coverage)}, "Withdrawn coverage not reviewed")
    else:
        require(coverage["version"] == 1, "Unexpected coverage version")
    if not recovered:
        count = 2 if correction else 4
        return {"completed":STEPS[:count],"blocked":STEPS[count:],
                "measure_unassigned_after_handover":None,"native_effect":False}
    plan = ex["revised_plan"]
    validate_plan(plan, coverage, cap, loads, deferred, inventory, actors, 2)
    require(plan["rows"] != initial_plan["rows"] and ex["revised_plan_sha256"] == digest(plan),
            "Revised load sequence missing")
    early, booked = ex["requested_departure_hour"], loads[0]["booked_hour"]
    missing = sorted(set(loads[0]["parcel_ids"]) - ready(plan, early))
    require(ex["first_load_id"] == loads[0]["load_id"] and ex["arrived_hour"] == early and early < booked and
            early == cap["hours"][0]+1 and ex["booked_departure_hour"] == booked and
            bool(missing) and ex["not_ready_if_early"] == missing and
            ex["confirmed_departure_hour"] == booked and ex["confirmed_by"] == disp, "Early departure would omit parcels")
    require(set(scans) == {"scans","counted_waiting","waiting_count","plan_sha256","handover_hour"} and
            scans["plan_sha256"] == digest(plan) and scans["handover_hour"] == loads[1]["booked_hour"] and
            len(scans["scans"]) == 2, "Departure evidence not tied to new plan")
    departed = []
    for i,(load, scan) in enumerate(zip(loads, scans["scans"])):
        require(scan == {"load_id":load["load_id"],"departure_hour":load["booked_hour"],
                         "parcel_ids":load["parcel_ids"],"scan_id":f"{case}-SCAN-{i+1}","actor":disp},
                "Missing, early, late or incorrect departure scan")
        departed.extend(scan["parcel_ids"])
    waiting = scans["counted_waiting"]
    require(unique(waiting) and set(waiting) == set(inventory)-set(departed) and waiting == deferred and
            scans["waiting_count"] == len(waiting), "Counted waiting list differs from inventory")
    require(acceptance == {"shift":incoming,"owner":inc,"first_station":scope+":incoming-station",
                            "parcel_ids":waiting,"accepted_count":len(waiting),"waiting_sha256":digest(waiting),
                            "status":"accepted"}, "Incoming shift has not accepted exact waiting list")
    result = unassigned(inventory, departed, acceptance["parcel_ids"])
    expected_board = {"shift":shift,"available_capacity_by_hour":[{"hour":h,"parcels":b+(
        coverage["parcels_per_hour"] if h in coverage["hours"] else 0)}
        for h,b in zip(cap["hours"],cap["base_parcels_per_hour"])],
        "load_assignments":plan["loads"],"waiting_count":len(waiting),"incoming_shift":incoming,
        "incoming_owner":inc,"first_station":acceptance["first_station"],"accepted_waiting_count":len(waiting)}
    require(f["board_projection"] == expected_board and private["reason"] not in json.dumps(expected_board),
            "Board leaks private reason or shows stale workload/acceptance")
    return {"completed":STEPS,"on_time_loads":2,"departed_count":len(departed),"waiting_count":len(waiting),
            "assigned_incoming_count":len(acceptance["parcel_ids"]),
            "measure_unassigned_after_handover":result,"native_effect":False}


PACK = json.loads((ROOT/"pack.json").read_text())
REPLAY = json.loads((ROOT/"replay.json").read_text())
FIXTURES = {f["scenario"]:f for f in REPLAY["scenarios"]}


class ReplayTests(unittest.TestCase):
    def test_source_map(self):
        validate_mapping(PACK, REPLAY)
        self.assertEqual(REPLAY["success_measure"],"Number of parcels left without an assigned shift after the handover.")
        self.assertEqual(set(FIXTURES),{"original","transfer","correction"})

    def test_three_rehearsals(self):
        for f in FIXTURES.values():
            with self.subTest(scenario=f["scenario"]):
                before = simulate(f,recovered=False)
                self.assertEqual({k:before[k] for k in f["expected_before"]},f["expected_before"])
                self.assertEqual(simulate(f,recovered=True),f["expected_after"])

    def reject(self,name,change):
        f = copy.deepcopy(FIXTURES[name])
        change(f)
        with self.assertRaises(ValueError):
            simulate(f,recovered=True)

    def test_capacity_and_partition(self):
        self.reject("original",lambda f:f["evidence"]["step-01"]["body"]["base_parcels_per_hour"].__setitem__(0,1))
        self.reject("original",lambda f:f["evidence"]["step-02"]["body"]["deferred"].append(f["inventory"][0]))
        self.reject("original",lambda f:f["interruption"]["revised_plan"]["rows"][0]["parcel_ids"].append(f["inventory"][0]))
        self.reject("original",lambda f:f["evidence"]["step-03"]["body"].update(status="refused"))

    def test_early_pickup_and_scan(self):
        self.reject("original",lambda f:f["interruption"].update(confirmed_departure_hour=f["interruption"]["arrived_hour"]))
        self.reject("transfer",lambda f:f["interruption"]["not_ready_if_early"].clear())
        self.reject("original",lambda f:f["evidence"]["step-05"]["body"]["scans"][0]["parcel_ids"].pop())
        self.reject("original",lambda f:f["evidence"]["step-05"]["body"]["scans"][1].update(departure_hour=15))

    def test_coverage_revision_and_retained_dispatch(self):
        self.assertEqual(simulate(FIXTURES["correction"],recovered=False)["completed"],STEPS[:2])
        self.assertEqual(simulate(FIXTURES["original"],recovered=False)["completed"],STEPS[:4])
        self.reject("correction",lambda f:f["interruption"]["withdrawal"].update(status="current"))
        self.reject("correction",lambda f:f["interruption"]["revised_plan"].update(coverage_sha256=digest(f["interruption"]["prior_coverage"])))
        self.reject("correction",lambda f:f["evidence"]["step-03"]["body"].update(hours=[9,10]))

    def test_handover_and_unassigned(self):
        for f in FIXTURES.values():
            departed = [p for l in f["evidence"]["step-02"]["body"]["loads"] for p in l["parcel_ids"]]
            waiting = f["evidence"]["step-06"]["body"]["parcel_ids"]
            self.assertEqual(unassigned(f["inventory"],departed,waiting[:-1]),1)
            self.assertEqual(unassigned(f["inventory"],departed,waiting),0)
        self.reject("original",lambda f:f["evidence"]["step-06"]["body"]["parcel_ids"].pop())
        self.reject("original",lambda f:f["evidence"]["step-06"]["body"].update(status="refused"))
        self.reject("original",lambda f:f["evidence"]["step-05"]["body"].update(waiting_count=0))

    def test_privacy_and_scope(self):
        self.reject("original",lambda f:f["board_projection"].update(reason=f["private_absence"]["reason"]))
        self.reject("original",lambda f:f["private_absence"]["readers"].append(f["actors"]["dispatch-lead"]))
        self.reject("original",lambda f:f["evidence"].update({"step-03":FIXTURES["transfer"]["evidence"]["step-03"]}))
        self.reject("original",lambda f:f["evidence"]["step-06"].update(actor=f["actors"]["team-supervisor"]))


if __name__ == "__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps({"assignment":"R058","test_methods":result.testsRun,"native_effect":False,
        "scenarios":[{"scenario":f["scenario"],"before":simulate(f,recovered=False),
                      "after":simulate(f,recovered=True)} for f in FIXTURES.values()]}))
