"""R051-specific offline proof checker. No owner operations, permissions or native execution."""
import copy
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
MAPPING = REPLAY["decision_mapping"]
STEPS = [m["local_step"] for m in MAPPING]
VIEW_FIELDS = {"event_id", "day", "room", "agenda_id", "items"}
ITEM_FIELDS = {"id", "title", "start", "end"}


def stale_count(links):
    """Counts active invitation/link records, not distinct people or live network links."""
    return sum(link["active"] is True and link["day"] == "Tuesday" for link in links)


def valid_envelope(record, scenario, actor, version):
    return (record.get("fictional") is True and record.get("scope") == scenario["scope"]
            and record.get("event_id") == scenario["initial"]["event"]["event_id"]
            and record.get("actor") == actor and record.get("version") == version)


def items_by_id(agenda):
    items = agenda["items"]
    by_id = {i["id"]: i for i in items}
    if len(by_id) != len(items) or set(by_id) != {"vote", "guest"}:
        raise ValueError("Expected exactly one vote and one guest")
    return by_id


def valid_slots(agenda, room):
    items = sorted(items_by_id(agenda).values(), key=lambda i: i["start"])
    return (all(type(i["start"]) is int and type(i["end"]) is int
                and room["start"] <= i["start"] < i["end"] <= room["end"] for i in items)
            and items[0]["end"] <= items[1]["start"])


def attendee_view(event_id, room, agenda):
    # Allowlist at both levels. It deliberately contains no private source references.
    return {"event_id": event_id, "day": "Thursday", "room": room["room"],
            "agenda_id": agenda["id"],
            "items": [{k: i[k] for k in ("id", "title", "start", "end")}
                      for i in sorted(agenda["items"], key=lambda i: i["start"])]}


def valid_link_inventory(before, after, view):
    old = {x["id"]: x for x in before}
    new = {x["id"]: x for x in after}
    if len(old) != len(before) or len(new) != len(after) or old.keys() != new.keys():
        return False
    return all(set(new[k]) == {"id", "active", "event_id", "day", "agenda_id"}
               and new[k]["active"] is old[k]["active"]
               and new[k]["event_id"] == old[k]["event_id"] == view["event_id"]
               and (not new[k]["active"] or
                    (new[k]["day"] == view["day"] and new[k]["agenda_id"] == view["agenda_id"]))
               for k in old)


def check_fixture(scenario, recovered=False):
    """Check fixed W051 source proofs and report eligibility, never update a calendar.
    
    Recovery replaces a fictional evidence revision, not completed independent proofs.
    A rejected or missing proof blocks its descendants; the attendee view is returned
    only after all six checks pass. No record is mutated.
    """
    state = scenario["initial"]
    original = state["event"]
    ev = original["event_id"]
    records = scenario["evidence"]
    complete = set()
    agenda = None
    view = None
    try:
        room = records["step-02"]["payload"]
        draft = records["step-03"]["payload"]
    except (KeyError, TypeError):
        room, draft = {}, {}
    for mapping in MAPPING:
        sid = mapping["local_step"]
        if not set(mapping["needs"]) <= complete:
            continue
        try:
            r = records[sid]
            if not valid_envelope(r, scenario, mapping["actor"], "fixture-v1"):
                continue
            p = r["payload"]
            valid = False
            if sid == "step-01":
                valid = (state["native_effect"] is False and original["day"] == "Tuesday"
                         and p["event"] == original
                         and state["baseline"]["approved"] is True
                         and p["baseline_agenda_id"] == original["agenda_id"] == state["baseline"]["id"])
            elif sid == "step-02":
                valid = (p["event_id"] == ev and p["day"] == "Thursday"
                         and p["old_booking_released"] is True and bool(p["receipt_id"])
                         and type(p["start"]) is int and type(p["end"]) is int
                         and 0 <= p["start"] < p["end"] <= 1440 and bool(p["room"]))
            elif sid == "step-03":
                sources = state["drafts"]
                source_items = {i["id"]: i for d in sources for i in d["items"]}
                valid = (len(sources) == 2 and all(d["base_id"] == state["baseline"]["id"] for d in sources)
                         and len({d["id"] for d in sources}) == 2
                         and set(p["sources"]) == {d["id"] for d in sources}
                         and p["id"] not in {d["id"] for d in sources}
                         and p["day"] == "Thursday" and items_by_id(p) == source_items
                         and all(i["origin"] == d["id"] for d in sources for i in d["items"]))
            elif sid == "step-04":
                exception = scenario["interruption"]
                hold = exception["condition_receipt"]
                kind = exception["kind"]
                qualifies = (hold["agenda_id"] == draft["id"] and
                             ((kind in ("overlap", "fixed-guest") and hold["decision"] == "held"
                               and not valid_slots(draft, room))
                              or (kind == "withdrawn-confirmation" and hold["decision"] == "refused"
                                  and hold["guest_confirmation"] == "withdrawn" and valid_slots(draft, room))))
                if not recovered or not qualifies:
                    continue
                rec = exception["recovery_evidence"]
                if not valid_envelope(rec, scenario, "Committee chair", "fixture-v2"):
                    continue
                rp = rec["payload"]
                candidate = rp["revised_agenda"]
                orig_items, new_items = items_by_id(draft), items_by_id(candidate)
                valid = (rp["previous_agenda_id"] == draft["id"] and candidate["id"] != draft["id"]
                         and candidate["id"] not in draft["sources"]
                         and candidate["day"] == "Thursday"
                         and set(candidate["sources"]) == set(draft["sources"])
                         and all((new_items[k]["title"], new_items[k]["origin"]) ==
                                 (orig_items[k]["title"], orig_items[k]["origin"]) for k in orig_items)
                         and valid_slots(candidate, room) and rp["returned_for_review"] is True
                         and rp["confirmed_guest_slot"] == [new_items["guest"]["start"], new_items["guest"]["end"]]
                         and rp["agreed_vote_slot"] == [new_items["vote"]["start"], new_items["vote"]["end"]]
                         and (kind != "withdrawn-confirmation" or
                              (rp["withdrawn_confirmation_replaced"] is True
                               and new_items["guest"] != orig_items["guest"]
                               and new_items["vote"] == orig_items["vote"]))
                         and (kind == "withdrawn-confirmation" or
                              (new_items["guest"] == orig_items["guest"] and new_items["vote"] != orig_items["vote"]))
                         and p["decision"] == "accepted" and p["guard_reviewed"] is True
                         and p["agenda_id"] == candidate["id"] and p["room_receipt_id"] == room["receipt_id"]
                         and p["room"] == room["room"] and p["day"] == "Thursday")
                if valid:
                    agenda = candidate
            elif sid == "step-05":
                expected = attendee_view(ev, room, agenda)
                valid = (p["view"] == expected and p["approval_agenda_id"] == agenda["id"]
                         and valid_link_inventory(state["links"], p["links"], expected))
                if valid:
                    view = expected
            elif sid == "step-06":
                accepted_links = records["step-05"]["payload"]["links"]
                reader = p["reader_fixture"]
                valid = (reader == {"scope":scenario["scope"], "audience":"invited-attendee",
                                    "reviewed":True, "revoked":False, "fictional":True}
                         and p["guard_reviewed"] is True and p["observed_view"] == view
                         and p["observed_links"] == accepted_links
                         and valid_link_inventory(state["links"], p["observed_links"], view)
                         and stale_count(p["observed_links"]) == 0)
            if valid:
                complete.add(sid)
        except (KeyError, TypeError, ValueError, AttributeError):
            # Malformed, missing or scope-mismatched fixture proof is not acceptance.
            continue
    done = sorted(complete)
    result = {"completed": done, "blocked": sorted(set(STEPS)-complete),
              "native_effect": False, "public_release_authorized": False,
              "stale_count": stale_count(records["step-06"]["payload"]["observed_links"])
              if "step-06" in complete else stale_count(state["links"])}
    if "step-06" in complete:
        result["attendee_view"] = view
    return result


class ReplayTests(unittest.TestCase):
    def test_source_mapping(self):
        self.assertEqual([m["native_decision"] for m in MAPPING], ["D01","D02","D03","D04","D05","D06"])
        self.assertEqual([m["pattern"] for m in MAPPING], ["M04","M10","M30","M35","M47","M54"])
        self.assertEqual([m["source_guard"] for m in MAPPING], [False,False,False,True,False,True])
        roles = {r["id"]:r["title"] for r in PACK["models"][0]["roles"]}
        for scenario in PACK["models"][0]["scenarios"]:
            for step, mapping in zip(scenario["steps"], MAPPING, strict=True):
                self.assertEqual((step["id"],step["pattern_ref"],roles[step["role"]],step["needs"]),
                                 (mapping["local_step"],"pattern:"+mapping["pattern"],mapping["actor"],mapping["needs"]))
            self.assertEqual(scenario["interruption"]["before"], "step-04")
        self.assertEqual(REPLAY["source_exception"]["pattern"], "M34")

    def test_before_and_after_each_recovery(self):
        for f in REPLAY["scenarios"]:
            with self.subTest(scenario=f["scenario"]):
                original = copy.deepcopy(f)
                before, after = check_fixture(f), check_fixture(f, recovered=True)
                expected = f["expected_before_recovery"]
                self.assertEqual(before["completed"],expected["retained"])
                self.assertEqual(before["blocked"],expected["blocked"])
                self.assertEqual(before["stale_count"],expected["stale_count"])
                self.assertNotIn("attendee_view", before)
                for k,v in f["expected_after_recovery"].items():
                    self.assertEqual(after[k],v)
                self.assertFalse(after["native_effect"])
                self.assertFalse(after["public_release_authorized"])
                self.assertEqual(f,original)

    def test_cross_context_and_version_rejected(self):
        cases = REPLAY["scenarios"]
        for i,f in enumerate(cases):
            for sid in STEPS:
                for field,value in (("scope",cases[(i+1)%len(cases)]["scope"]),("version","withdrawn"),("actor","unverified"),("fictional",False)):
                    with self.subTest(scenario=f["scenario"], step=sid, field=field):
                        bad = copy.deepcopy(f)
                        bad["evidence"][sid][field] = value
                        self.assertIn(sid,check_fixture(bad,True)["blocked"])
            bad = copy.deepcopy(f)
            bad["interruption"]["recovery_evidence"] = copy.deepcopy(cases[(i+1)%len(cases)]["interruption"]["recovery_evidence"])
            self.assertEqual(check_fixture(bad,True)["completed"],STEPS[:3])

    def test_semantic_negative_cases(self):
        mutations = [
            ("step-02", lambda f: f["evidence"]["step-02"]["payload"].update(old_booking_released=False)),
            ("step-03", lambda f: f["evidence"]["step-03"]["payload"]["items"].pop()),
            ("step-04", lambda f: f["evidence"]["step-04"]["payload"].update(guard_reviewed=False)),
            ("step-04", lambda f: f["evidence"]["step-04"]["payload"].update(agenda_id=f["evidence"]["step-03"]["payload"]["id"])),
            ("step-04", lambda f: f["evidence"]["step-04"]["payload"].update(room_receipt_id="wrong")),
            ("step-04", lambda f: f["interruption"]["recovery_evidence"]["payload"]["revised_agenda"]["items"][0].update(end=1441)),
            ("step-04", lambda f: f["interruption"]["recovery_evidence"]["payload"].update(returned_for_review=False)),
            ("step-05", lambda f: f["evidence"]["step-05"]["payload"]["view"].update(event_id="duplicate-event")),
            ("step-05", lambda f: f["evidence"]["step-05"]["payload"]["links"][0].update(day="Tuesday")),
            ("step-05", lambda f: f["evidence"]["step-05"]["payload"]["links"].pop()),
            ("step-05", lambda f: f["evidence"]["step-05"]["payload"]["view"].update(chair_notes="private")),
            ("step-05", lambda f: f["evidence"]["step-05"]["payload"]["view"]["items"][0].update(origin="private")),
            ("step-06", lambda f: f["evidence"]["step-06"]["payload"].update(guard_reviewed=False)),
            ("step-06", lambda f: f["evidence"]["step-06"]["payload"]["reader_fixture"].update(scope="unrelated")),
            ("step-06", lambda f: f["evidence"]["step-06"]["payload"]["reader_fixture"].update(revoked=True)),
            ("step-06", lambda f: f["evidence"]["step-06"]["payload"]["reader_fixture"].update(audience="public")),
            ("step-06", lambda f: f["evidence"]["step-06"]["payload"]["observed_links"][0].update(day="Tuesday")),
        ]
        for f in REPLAY["scenarios"]:
            for i,(sid,mutate) in enumerate(mutations):
                with self.subTest(scenario=f["scenario"], mutation=i):
                    bad = copy.deepcopy(f); mutate(bad)
                    self.assertIn(sid,check_fixture(bad,True)["blocked"])
                    self.assertNotIn("attendee_view",check_fixture(bad,True))
        bad = copy.deepcopy(REPLAY["scenarios"][2])
        bad["interruption"]["recovery_evidence"]["payload"]["withdrawn_confirmation_replaced"] = False
        self.assertEqual(check_fixture(bad,True)["completed"], STEPS[:3])

    def test_privacy_field_projection_and_measure(self):
        for f in REPLAY["scenarios"]:
            with self.subTest(scenario=f["scenario"]):
                result = check_fixture(f, True)
                view = result["attendee_view"]
                self.assertEqual(set(view),VIEW_FIELDS)
                self.assertTrue(all(set(i)==ITEM_FIELDS for i in view["items"]))
                for value in f["initial"]["private"].values():
                    self.assertNotIn(value,json.dumps(view))
                self.assertEqual(stale_count(f["initial"]["links"]), f["expected_before_recovery"]["stale_count"])
        self.assertEqual(stale_count([{"active":False,"day":"Tuesday"},{"active":True,"day":"Tuesday"}]),1)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if result.wasSuccessful():
        print(json.dumps({"assignment":"R051","scenarios":len(REPLAY["scenarios"]),
                          "test_methods":result.testsRun,"status":"pass","native_effect":False,
                          "measurements":[{"scenario":f["scenario"],"before":check_fixture(f)["stale_count"],
                                           "after":check_fixture(f,True)["stale_count"]} for f in REPLAY["scenarios"]]}))
    raise SystemExit(not result.wasSuccessful())
