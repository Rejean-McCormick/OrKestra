"""Deterministic W046 fictional record verifier, not a native runtime or permission service."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
SCENARIOS = {x["id"]: x for x in PACK["models"][0]["scenarios"]}
FIXTURES = {x["scenario"]: x for x in REPLAY["scenarios"]}
IDS = [f"step-0{i}" for i in range(1, 7)]
ROLES = ["restaurant-server", "host", "kitchen-expediter", "restaurant-server", "kitchen-expediter", "restaurant-server"]
PATTERNS = ["M01", "M10", "M17", "M29", "M26", "M53"]
NEEDS = [[], [IDS[0]], [IDS[0]], IDS[1:3], [IDS[3]], [IDS[4]]]
AREAS = ["service", "reservation", "kitchen", "service", "kitchen", "service"]
GUARDS = [False, False, False, False, True, True]


def scoped(obj, fixture, area):
    return (isinstance(obj, dict) and obj.get("fictional") is True
            and obj.get("organization_scope") == fixture["organization_scope"]
            and obj.get("scope") == fixture["organization_scope"] + "-" + area)


def matches(obj, **expected):
    return all(obj.get(k) == v for k, v in expected.items())


def same_rows(a, b):
    """Exact records, not aggregate counts that could conceal duplicate rows."""
    return a == b


def overlap(a, b):
    return a["arrival_minute"] < b["end_minute"] and b["arrival_minute"] < a["end_minute"]


def valid_step(f, i):
    s = SCENARIOS[f["scenario"]]["steps"][i]
    e = f["evidence"][IDS[i]]
    return (matches(s, id=IDS[i], role=ROLES[i], pattern_ref="pattern:" + PATTERNS[i], needs=NEEDS[i],
                    scope=f["organization_scope"] + "-" + AREAS[i])
            and scoped(e, f, AREAS[i]) and matches(e, decision=IDS[i], role=ROLES[i],
                                                   pattern_ref="pattern:" + PATTERNS[i], source_guard=GUARDS[i])
            and isinstance(e.get("evidence_ref"), str) and bool(e["evidence_ref"])
            and (not GUARDS[i] or e.get("reviewed") is True))


def valid_move_request(f):
    b, t, bk, q = (f["initial"]["bill"], f["initial"]["ticket"],
                    f["initial"]["first_booking"], f["move_request"])
    n = bk["party_size"]
    seat_numbers = list(range(1, n + 1))
    return (scoped(bk, f, "reservation") and scoped(b, f, "billing")
            and scoped(q, f, "service") and n > 0
            and matches(bk, status="confirmed")
            and matches(b, party_id=bk["party_id"], table_number=bk["table_number"], status="open", revision=1)
            and matches(q, all_agreed=True, party_id=bk["party_id"], from_table=bk["table_number"],
                        guest_count=n, seat_numbers=seat_numbers, bill_id=b["bill_id"])
            and q["table_number"] != q["from_table"]
            and t["bill_id"] == b["bill_id"])


def valid_original_ticket(f):
    b, t = f["initial"]["bill"], f["initial"]["ticket"]
    q = f["move_request"]
    rows = b["lines"]
    portions = t["portions"]
    expected = [(i, row["portion_id"]) for i, row in zip(q["seat_numbers"], rows)]
    return (scoped(t, f, "kitchen") and scoped(b, f, "billing")
            and matches(t, bill_id=b["bill_id"], party_id=b["party_id"], table_number=q["from_table"],
                        revision=1, status="in-progress")
            and len(rows) == len(portions) == q["guest_count"]
            and [x["seat_number"] for x in rows] == q["seat_numbers"]
            and len({x["line_id"] for x in rows}) == len(rows)
            and len({x["portion_id"] for x in rows}) == len(rows)
            and all(x["quantity"] == 1 for x in rows)
            and [(x["seat_number"], x["portion_id"]) for x in portions] == expected
            and all(x["state"] in ("ready", "in-progress") for x in portions)
            and f["independent_kitchen_before"] == t == f["independent_kitchen_during_hold"])


def valid_booking_recovery(f):
    """A hold is not a confirmation. Both current booking revisions and consent must be checked."""
    it = f["interruption"]
    q = f["move_request"]
    first = f["initial"]["first_booking"]
    provisional, competing = it["provisional_booking"], it["competing_booking"]
    if not all(scoped(x, f, "reservation") for x in [first, provisional, competing, it["hold_receipt"]]):
        return False
    if not (matches(it, before=IDS[3], owner="host", pattern_ref="pattern:M23")
            and matches(provisional, table_number=q["table_number"], status="provisional",
                        revision=first["revision"] + 1, reservation_id=first["reservation_id"], party_id=first["party_id"],
                        party_size=first["party_size"], arrival_minute=first["arrival_minute"], end_minute=first["end_minute"])
            and matches(competing, status="confirmed", table_number=provisional["table_number"])
            and first["reservation_id"] != competing["reservation_id"]
            and first["party_id"] != competing["party_id"] and overlap(provisional, competing)
            and matches(it["hold_receipt"], status="held-no-move", table_number=q["table_number"],
                        first_reservation=provisional["reservation_id"], second_reservation=competing["reservation_id"])
            and q["minute"] < it["hold_receipt"]["minute"] < it["resolution_minute"]):
        return False
    after = it["confirmed_bookings"]
    if len(after) != 2 or after[0]["table_number"] == after[1]["table_number"]:
        return False
    # Scope, exact identities, revision, same period/party size, consent, sufficient places.
    for before, current in zip([provisional, competing], after):
        if not (scoped(current, f, "reservation") and matches(current,
                reservation_id=before["reservation_id"], party_id=before["party_id"],
                revision=before["revision"] + 1, status="confirmed", party_size=before["party_size"],
                arrival_minute=before["arrival_minute"], end_minute=before["end_minute"],
                guest_contact=before["guest_contact"])
                and current["arrival_minute"] < current["end_minute"]
                and 0 < current["party_size"] <= f["table_capacities"].get(str(current["table_number"]), 0)):
            return False
        choices = [x for x in it["choices"] if scoped(x, f, "reservation")
                   and matches(x, reservation_id=current["reservation_id"], party_id=current["party_id"],
                               party_size=current["party_size"], table_number=current["table_number"])
                   and it["hold_receipt"]["minute"] < x["minute"] <= it["resolution_minute"]]
        # No silent reassignment and no acceptance superseded by refusal.
        if not choices or max(choices, key=lambda x: x["minute"])["status"] != "accepted":
            return False
    if f["scenario"] == "correction":
        if not (after[1]["table_number"] == competing["table_number"]
                and after[0]["table_number"] != provisional["table_number"]
                and any(scoped(x, f, "reservation") and matches(x, reservation_id=competing["reservation_id"],
                           party_id=competing["party_id"], party_size=competing["party_size"], status="declined",
                           table_number=15) and it["hold_receipt"]["minute"] < x["minute"] < it["resolution_minute"]
                        for x in it["choices"])):
            return False
    elif after[0]["table_number"] != provisional["table_number"] or after[1]["table_number"] == competing["table_number"]:
        return False
    return True


def valid_move_receipt(f):
    b, t = f["initial"]["bill"], f["initial"]["ticket"]
    mb, mt, receipt = f["moved_bill"], f["moved_ticket"], f["move_receipt"]
    first = f["interruption"]["confirmed_bookings"][0]
    destination = first["table_number"]
    seats = f["move_request"]["seat_numbers"]
    # Only the destination and revision change; original ID, state and line/portion identities persist.
    expected_bill = dict(b, table_number=destination, revision=b["revision"] + 1)
    expected_ticket = dict(t, table_number=destination, revision=t["revision"] + 1)
    return (mb == expected_bill and mt == expected_ticket
            and scoped(receipt, f, "service") and matches(receipt, party_id=b["party_id"], bill_id=b["bill_id"],
                ticket_id=t["ticket_id"], table_number=destination, seat_numbers=seats, booking_revision=first["revision"],
                bill_revision=mb["revision"], ticket_revision=mt["revision"])
            and bool(receipt["receipt_id"]) and receipt["minute"] > f["interruption"]["resolution_minute"])


def valid_readback(f, ack):
    t, move = f["moved_ticket"], f["move_receipt"]
    return (scoped(ack, f, "kitchen") and matches(ack, ticket_id=t["ticket_id"],
             ticket_revision=t["revision"], table_number=t["table_number"], seat_numbers=move["seat_numbers"],
             accepted=True) and bool(ack["receipt_id"]) and ack["minute"] > move["minute"])


def source_measure(f):
    """Count distinct tickets reissued OR delivered to old table after move; no double-counting."""
    move = f["move_receipt"]
    old = f["move_request"]["from_table"]
    reissued = {x["ticket_id"] for x in f["ticket_events"] if scoped(x, f, "kitchen")
                and x["kind"] == "reissued" and x["minute"] > move["minute"]}
    misdirected = {x["ticket_id"] for x in f["delivery_receipts"] if scoped(x, f, "service")
                   and x["table_number"] == old and x["minute"] > move["minute"]}
    return len(reissued | misdirected)


def valid_served(f, ack):
    t, b, move, final = f["moved_ticket"], f["moved_bill"], f["move_receipt"], f["bill_review"]
    deliveries, events = f["delivery_receipts"], f["ticket_events"]
    if not (scoped(final, f, "billing") and matches(final, bill_id=b["bill_id"], table_number=b["table_number"],
            revision=b["revision"], status="open", reviewed=True) and same_rows(final["lines"], b["lines"])
            and len(deliveries) == len(t["portions"])
            and len({x["receipt_id"] for x in deliveries}) == len(deliveries)):
        return False
    if not all(scoped(x, f, "service") and matches(x, ticket_id=t["ticket_id"], ticket_revision=t["revision"],
                    table_number=t["table_number"]) and ack["minute"] < x["minute"] < final["minute"]
               for x in deliveries):
        return False
    if sorted((x["seat_number"], x["portion_id"]) for x in deliveries) != sorted((x["seat_number"], x["portion_id"]) for x in t["portions"]):
        return False
    if len(events) != 2 or not all(scoped(x, f, "kitchen") for x in events):
        return False
    t0 = f["initial"]["ticket"]
    return (matches(events[0], kind="issued", ticket_id=t0["ticket_id"], revision=t0["revision"], table_number=t0["table_number"])
            and events[0]["minute"] < f["move_request"]["minute"]
            and matches(events[1], kind="destination-revised", ticket_id=t["ticket_id"], revision=t["revision"],
                        table_number=t["table_number"], minute=move["minute"])
            and source_measure(f) == 0)


def replay(f, recovered=False, corrected_readback=True):
    """Evaluate local evidence dependencies. No state mutations, dispatches, or owner effects."""
    ack = f["confirmed_readback"] if corrected_readback else f["candidate_readback"]
    results = [lambda: valid_move_request(f), lambda: recovered and valid_booking_recovery(f),
               lambda: valid_original_ticket(f), lambda: valid_move_receipt(f),
               lambda: valid_readback(f, ack), lambda: valid_served(f, ack)]
    done = []
    for i, sid in enumerate(IDS):
        if set(NEEDS[i]) <= set(done) and valid_step(f, i) and results[i]():
            done.append(sid)
    moved = IDS[3] in done
    return {"completed": done, "blocked": [x for x in IDS if x not in done],
            "served": len(f["delivery_receipts"]) if IDS[5] in done else 0,
            "bill_table": f["moved_bill"]["table_number"] if moved else f["initial"]["bill"]["table_number"],
            "ticket_table": f["moved_ticket"]["table_number"] if moved else f["initial"]["ticket"]["table_number"],
            "native_effect": False}


def project_service(f, access, record):
    """Closed local candidate projection; deny wrong scope/role, missing consent or stale destination."""
    if not (scoped(access, f, "service") and matches(access, role="restaurant-server", reviewed=True, active=True)
            and scoped(record, f, "service") and valid_booking_recovery(f) and valid_move_receipt(f)
            and matches(record, party_id=f["move_request"]["party_id"], table_number=f["move_receipt"]["table_number"],
                        seat_numbers=f["move_receipt"]["seat_numbers"])):
        return None
    if type(record["table_number"]) is not int or not all(type(x) is int for x in record["seat_numbers"]):
        return None
    return {k: deepcopy(record[k]) for k in REPLAY["projection"]["allowed_candidate_fields"]}


class ReplayTests(unittest.TestCase):
    def test_source_graph_and_roles(self):
        self.assertEqual(REPLAY["workflow_ref"], "workflow:W046")
        self.assertEqual(REPLAY["workflow_sha256"], "23a185202f9f118f049e25ba3acd85df62e22bbe9e0750fb0093d664278685d0")
        for i, mapping in enumerate(REPLAY["decision_mapping"]):
            self.assertTrue(matches(mapping, native_decision=f"D0{i+1}", local_step=IDS[i],
                                    pattern=PATTERNS[i], source_guard=GUARDS[i], needs=NEEDS[i]))
        for f in FIXTURES.values():
            for i in range(6):
                self.assertTrue(valid_step(f, i))
                self.assertEqual(SCENARIOS[f["scenario"]]["interruption"]["before"], IDS[3])
        self.assertTrue(matches(REPLAY["source_exception"], native_before="D04", pattern="M23", owner="host"))

    def test_original_and_variants(self):
        for sid, f in FIXTURES.items():
            with self.subTest(scenario=sid):
                pre = replay(f)
                self.assertEqual(pre["completed"], f["expected_before"]["retained"])
                for key in ("blocked", "served", "bill_table", "ticket_table"):
                    self.assertEqual(pre[key], f["expected_before"][key])
                after = replay(f, True)
                self.assertEqual(after["completed"], f["expected_after"]["completed"])
                self.assertEqual(after["served"], f["expected_after"]["served"])
                self.assertEqual(after["bill_table"], f["expected_after"]["table_number"])
                self.assertEqual(after["ticket_table"], after["bill_table"])
                self.assertEqual(source_measure(f), f["expected_after"]["reissued_or_old_table_ticket_count"])
                self.assertFalse(after["native_effect"])

    def test_conflict_acceptance_capacity_revisions(self):
        for sid, original in FIXTURES.items():
            for mutation in ("no-acceptance", "same-table", "insufficient-capacity", "stale-revision", "wrong-party", "other-scope", "later-refusal"):
                with self.subTest(scenario=sid, mutation=mutation):
                    f = deepcopy(original)
                    it = f["interruption"]
                    a = it["confirmed_bookings"]
                    if mutation == "no-acceptance":
                        it["choices"] = []
                    elif mutation == "same-table":
                        a[1]["table_number"] = a[0]["table_number"]
                    elif mutation == "insufficient-capacity":
                        f["table_capacities"][str(a[0]["table_number"])] = 0
                    elif mutation == "stale-revision":
                        a[1]["revision"] -= 1
                    elif mutation == "wrong-party":
                        a[1]["party_id"] = a[0]["party_id"]
                    elif mutation == "other-scope":
                        a[1]["organization_scope"] = "other"
                    elif mutation == "later-refusal":
                        choice = next(x for x in it["choices"] if x["reservation_id"] == a[1]["reservation_id"] and x["table_number"] == a[1]["table_number"])
                        it["choices"].append(dict(choice, status="declined", minute=28))
                    out = replay(f, True)
                    self.assertEqual(out["completed"], [IDS[0], IDS[2]])
                    self.assertEqual(out["served"], 0)

    def test_independent_kitchen_work_and_all_guests(self):
        f = deepcopy(FIXTURES["original"])
        f["evidence"][IDS[1]]["organization_scope"] = "other"
        self.assertEqual(replay(f, True)["completed"], [IDS[0], IDS[2]])
        f = deepcopy(FIXTURES["original"])
        f["independent_kitchen_during_hold"]["portions"][0]["state"] = "lost"
        self.assertIn(IDS[2], replay(f, True)["blocked"])
        f = deepcopy(FIXTURES["original"])
        f["move_request"]["all_agreed"] = False
        self.assertEqual(replay(f, True)["completed"], [])

    def test_same_ticket_and_bill_only(self):
        for target, key, val in [("moved_bill", "bill_id", "new-bill"), ("moved_ticket", "ticket_id", "new-ticket"),
                                 ("moved_ticket", "table_number", 7), ("moved_ticket", "revision", 1)]:
            f = deepcopy(FIXTURES["original"])
            f[target][key] = val
            with self.subTest(target=target, key=key):
                self.assertIn(IDS[3], replay(f, True)["blocked"])
                self.assertEqual(replay(f, True)["served"], 0)
        f = deepcopy(FIXTURES["original"])
        f["moved_bill"]["lines"].append(deepcopy(f["moved_bill"]["lines"][0]))
        self.assertIn(IDS[3], replay(f, True)["blocked"])

    def test_guard_and_stale_readback(self):
        f = FIXTURES["correction"]
        self.assertEqual(replay(f, True, False)["completed"], IDS[:4])
        self.assertEqual(replay(f, True, False)["served"], 0)
        self.assertEqual(replay(f, True, True)["completed"], IDS)
        for i in (4, 5):
            q = deepcopy(f)
            q["evidence"][IDS[i]]["reviewed"] = False
            self.assertIn(IDS[i], replay(q, True)["blocked"])
        q = deepcopy(f)
        q["confirmed_readback"]["ticket_revision"] = 1
        self.assertIn(IDS[4], replay(q, True)["blocked"])
        q = deepcopy(f)
        q["delivery_receipts"][0]["minute"] = q["confirmed_readback"]["minute"]
        self.assertIn(IDS[5], replay(q, True)["blocked"])

    def test_receipts_duplicate_lines_and_measure(self):
        for mutation in ("duplicate-line", "duplicate-seat", "wrong-table", "reissue", "missing-portion", "receipt-other-scope"):
            f = deepcopy(FIXTURES["original"])
            with self.subTest(mutation=mutation):
                if mutation == "duplicate-line":
                    f["bill_review"]["lines"].append(deepcopy(f["bill_review"]["lines"][0]))
                elif mutation == "duplicate-seat":
                    f["delivery_receipts"][1] = deepcopy(f["delivery_receipts"][0])
                elif mutation == "wrong-table":
                    f["delivery_receipts"][0]["table_number"] = f["move_request"]["from_table"]
                elif mutation == "reissue":
                    f["ticket_events"].append(dict(f["ticket_events"][1], kind="reissued", minute=31))
                elif mutation == "missing-portion":
                    f["delivery_receipts"].pop()
                else:
                    f["delivery_receipts"][0]["organization_scope"] = "other"
                self.assertIn(IDS[5], replay(f, True)["blocked"])
                self.assertEqual(source_measure(f), int(mutation in ("wrong-table", "reissue")))
        f = deepcopy(FIXTURES["original"])
        f["ticket_events"].append(dict(f["ticket_events"][1], kind="reissued", minute=31))
        f["delivery_receipts"][0]["table_number"] = f["move_request"]["from_table"]
        self.assertEqual(source_measure(f), 1)  # union, not double count

    def test_privacy_projection_and_scopes(self):
        for f in FIXTURES.values():
            view, access = f["service_view"], f["projection_access"]
            result = project_service(f, access, view)
            self.assertEqual(result, {"table_number": view["table_number"], "seat_numbers": view["seat_numbers"]})
            self.assertFalse(set(result) & set(REPLAY["projection"]["private_fields"]))
            self.assertIsNone(project_service(f, dict(access, active=False), view))
            self.assertIsNone(project_service(f, dict(access, reviewed=False), view))
            self.assertIsNone(project_service(f, dict(access, role="guest"), view))
            self.assertIsNone(project_service(f, dict(access, organization_scope="another"), view))
            self.assertIsNone(project_service(f, access, dict(view, table_number=99)))
        self.assertIsNone(project_service(FIXTURES["original"], FIXTURES["original"]["projection_access"], FIXTURES["transfer"]["service_view"]))
        self.assertFalse(REPLAY["projection"]["public_release_authorized"])

    def test_handoff_subset(self):
        f = FIXTURES["correction"]
        h = REPLAY["handoff_model_fixture"]
        sub = PACK["models"][1]["scenarios"][0]
        self.assertEqual(h["scenario"], sub["id"])
        keys = ["review-bookings", "confirm-destination", "readback"]
        self.assertEqual([x["id"] for x in sub["steps"]], keys)
        self.assertEqual([x["pattern_ref"] for x in sub["steps"]], ["pattern:M10", "pattern:M29", "pattern:M26"])
        for recovered in (False, True):
            done = []
            if recovered and valid_booking_recovery(f):
                done.append(keys[0])
                if valid_move_receipt(f):
                    done.append(keys[1])
                    if valid_readback(f, f["confirmed_readback"]):
                        done.append(keys[2])
            self.assertEqual(done, h["expected_after" if recovered else "expected_before"])
        self.assertFalse(h["native_effect"])


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps({"assignment": "R046", "fixture_tests": result.testsRun, "full_scenarios": len(FIXTURES),
                      "handoff_model_fixture": 1, "source_measure": {k: source_measure(f) for k, f in FIXTURES.items()},
                      "native_effect": False, "status": "pass"}))
