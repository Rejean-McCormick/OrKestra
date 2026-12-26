"""Offline assertions on the supplied fictional W085 records; not a workflow executor."""
import copy
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
F = json.loads((ROOT / "replay.json").read_text())
PACK = json.loads((ROOT / "pack.json").read_text())
FIELDS = set(F["projection"]["allowed_candidate_fields"])
STEPS = ["step-%02d" % i for i in range(1, 8)]
def ts(value):
    t = datetime.fromisoformat(value)
    assert t.tzinfo is not None
    return t

def review(fixture, recovered=False):
    """Return local evidence review statuses for this fixed scenario shape."""
    i = fixture["initial"]
    e = copy.deepcopy(fixture["evidence"])
    affected = fixture["interruption"]["affected"]
    if recovered:
        replacement = fixture["interruption"]["replacement"]
        assert replacement["revision"] == e[affected]["revision"] + 1
        assert ts(replacement["verified_at"]) >= ts(e[affected]["verified_at"])
        e[affected] = replacement
    completed = []
    def ok(step, condition):
        record = e[step]
        if (condition and record.get("fictional") is True
            and record.get("scope") == i["scope"] and record.get("event") == i["event"]
            and record.get("revision") == (2 if recovered and step == affected else 1)
            and set(next(m["needs"] for m in F["decision_mapping"] if m["local_step"] == step)) <= set(completed)):
            completed.append(step)
    def exact(record):
        return all(record.get(k) == i[k] for k in FIELDS)
    d1,d2,d3,d4,d5,d6,d7 = (e[k] for k in STEPS)
    durations = [d1[x] for x in ("setup","performance","departure")]
    ok(STEPS[0], all(type(v) is int and v >= 0 for v in durations) and
       sum(durations) <= d1["offer_minutes"] == 60 and 0 < d1["audience"] <= d1["capacity"]
       and 0 <= d1["access_needed"] <= d1["access_available"])
    ok(STEPS[1], exact(d2) and d2["confirmed"] is True and
       d2["capacity"] == d1["capacity"] and d2["access_available"] == d1["access_available"])
    ok(STEPS[2], exact(d3) and d3["confirmed"] is True and
       d3["players"] == i["expected_players"] <= d3["stage_slots"] and
       d3["stands"] == i["expected_stands"] <= d3["stand_slots"] and d3["arrival"] <= i["start"])
    ok(STEPS[3], exact(d4) and d4["confirmed"] is True and
       d4["hall_ref"] == i["event"]+"-HALL-v1" and d4["performer_ref"] == i["event"]+"-PLAYERS-v1"
       and d4["greeter_post"] == i["turn"] and d4["hall_contact_post"] == i["door"]
       and ts(d4["at"]) >= max(ts(d2["at"]),ts(d3["at"])))
    candidate = {k:i[k] for k in sorted(FIELDS)} if STEPS[3] in completed else None
    ok(STEPS[4], d5["receipt_accepted"] is True and d5["recipient_scope"] == i["event"]
       and d5["receipt_ref"] == i["event"]+"-NOTICE-v"+str(d5["revision"])
       and set(d5["page"]) == FIELDS == set(d5["message"]) and d5["page"] == d5["message"] == candidate
       and ts(d5["verified_at"]) >= ts(d4["at"]))
    ok(STEPS[5], d6["signs"] == [{"location":i["origin"],"destination":i["door"]},
                                {"location":i["turn"],"destination":i["door"]}]
       and d6["old_direction_visible"] is False and ts(d6["verified_at"]) >= ts(d4["at"])
       and (affected != STEPS[5] or (recovered and d6.get("old_arrow_covered") is True
            and d6.get("greeter_at") == i["turn"] and d6.get("visible_notice_event") == i["event"])))
    ok(STEPS[6], d7["confirmed"] is True and d7["walk"] == [i["origin"],i["turn"],i["door"]]
       and d7["checkin_door"] == i["door"] and d7["players"] == i["expected_players"]
       and ts(d7["checkin_at"]) <= ts(d7["at"])
       and ts(d7["checkin_at"]).strftime("%H:%M") == d3["arrival"]
       and ts(d7["at"]) >= max(ts(d5["verified_at"]),ts(d6["verified_at"])))
    minutes = (max(ts(d5["verified_at"]),ts(d6["verified_at"]))-ts(d2["at"])).total_seconds()/60 if STEPS[6] in completed else None
    return {"completed":completed,"blocked":[s for s in STEPS if s not in completed],
            "candidate":candidate,"elapsed_minutes":minutes,"public_release_authorized":False,"native_effect":False}

def receipt_review(record, receipt):
    if (receipt.get("fictional") is True and receipt.get("scope") == record["scope"]
        and receipt.get("event") == record["candidate"]["event"]
        and receipt.get("revision") == record["revision"]
        and receipt["verified_minute"] >= record["received_minute"] and set(record["candidate"]) == FIELDS):
        return receipt["verified_minute"]-record["received_minute"]
    return None

def main():
    checks = 0
    results = []
    def check(condition):
        nonlocal checks
        assert condition
        checks += 1
    for f, scenario in zip(F["scenarios"],PACK["models"][0]["scenarios"],strict=True):
        check(f["scenario"] == scenario["id"])
        check(all((s["id"],s["pattern_ref"],s["needs"]) == (m["local_step"],"pattern:"+m["pattern"],m["needs"])
                  for s,m in zip(scenario["steps"],F["decision_mapping"],strict=True)))
        pre, post = review(f), review(f,True)
        check(pre["blocked"] == f["expected_before_recovery"]["blocked"])
        check(pre["completed"] == f["expected_before_recovery"]["retained"])
        check(post["completed"] == f["expected_after_recovery"]["completed"])
        check(post["elapsed_minutes"] == f["expected_after_recovery"]["elapsed_minutes"])
        check(not post["public_release_authorized"] and not post["native_effect"])
        check(set(post["candidate"]) == FIELDS and not f["initial"]["private_booking_values_present"])
        for step, field, value, expected_block in [
            ("step-01","performance",61,"step-01"),("step-01","audience",1000,"step-01"),
            ("step-01","access_needed",1000,"step-01"),("step-02","confirmed",False,"step-02"),
            ("step-03","confirmed",False,"step-03"),("step-03","stage_slots",0,"step-03"),
            ("step-04","performer_ref","OTHER","step-04"),("step-04","door","Wrong door","step-04"),
            ("step-05","scope","OTHER","step-05"),("step-07","checkin_door","Wrong door","step-07"),
            ("step-07","confirmed",False,"step-07")]:
            if step == f["interruption"]["affected"]:continue
            bad=copy.deepcopy(f);bad["evidence"][step][field]=value
            result=review(bad,True)
            check(expected_block in result["blocked"] and "step-07" in result["blocked"])
            if expected_block in STEPS[:4]:check(result["candidate"] is None)
        # Both branches are independently evaluated after the move-plan checkpoint.
        bad=copy.deepcopy(f);bad["interruption"]["replacement"]["scope"]="OTHER"
        check("step-07" in review(bad,True)["blocked"])
        bad=copy.deepcopy(f);bad["interruption"]["replacement"]["revision"]=1
        try:review(bad,True)
        except AssertionError:check(True)
        else:check(False)
        bad=copy.deepcopy(f)
        message=bad["interruption"]["replacement"] if f["interruption"]["affected"]=="step-05" else bad["evidence"]["step-05"]
        message["message"]["holder_contact"]="FICTION-PRIVATE-NOT-ALLOWED"
        check("step-05" in review(bad,True)["blocked"])
        bad=copy.deepcopy(f);bad["evidence"]["step-07"]["at"]="2026-12-23T18:05:00-05:00"
        check(review(bad,True)["elapsed_minutes"]==post["elapsed_minutes"])
        results.append({"scenario":f["scenario"],"before":pre,"after":post})
    check(len({f["initial"]["scope"] for f in F["scenarios"]})==3)
    # A proof copied from a different context remains unusable despite same local role.
    bad=copy.deepcopy(F["scenarios"][0]);bad["evidence"]["step-02"]=copy.deepcopy(F["scenarios"][1]["evidence"]["step-02"])
    check(review(bad,True)["candidate"] is None)
    n=F["notice_review"]
    check(receipt_review(n,n["initial_receipt"]) is None)
    check(receipt_review(n,n["replacement_receipt"]) == n["expected_elapsed_minutes"])
    check(receipt_review(n,{**n["replacement_receipt"],"scope":"fiction-quartet"}) is None)
    print(json.dumps({"assignment":"R085","status":"pass","scenarios":4,"fixture_checks":checks,
                      "results":results,"notice_review_minutes":n["expected_elapsed_minutes"],"native_effect":False},indent=2))

if __name__ == "__main__":
    main()
