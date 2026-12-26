"""Fixed W087 fictional resource/scope checks, not a scheduling or booking engine."""
import copy
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
F = json.loads((ROOT / "replay.json").read_text())
PACK = json.loads((ROOT / "pack.json").read_text())
STEPS = ["step-%02d" % n for n in range(1, 7)]
PUBLIC = {"slot_ref","start","end","repair_type"}


def overlaps(a,b):
    """Half-open intervals: adjacent bookings do not overlap."""
    return max(a["start"],b["start"]) < min(a["end"],b["end"])


def overlapping_indices(rows):
    """Count each affected booking once, even if several conflicts exist."""
    bad=set()
    for j,a in enumerate(rows):
        for k,b in enumerate(rows[j+1:],j+1):
            if a["scope"]==b["scope"] and overlaps(a,b) and (
                a["volunteer"]==b["volunteer"] or a["table"]==b["table"]):
                bad.update((j,k))
    return bad


def contains(resource,appointment):
    return resource["start"]<=appointment["start"]<appointment["end"]<=resource["end"]


def review(f,recovered=False):
    i=f["initial"]; e=copy.deepcopy(f["evidence"])
    if recovered:
        for key,new in f["interruption"]["replacements"].items():
            e[key]=new
    completed=[]
    scope,event,room,other=(i[k] for k in ("scope","event","clinic_room","other_room"))
    d1,d2,d3,d4,d5,d6=(e[s] for s in STEPS)
    slot,duration=d1["slot_minutes"],d1["duration_minutes"]
    def same(row):
        return row.get("fictional") is True and row.get("scope")==scope and row.get("event")==event
    def valid_range(row):
        return (type(row["start"]) is int and type(row["end"]) is int
            and 0<=row["start"]<row["end"]<=duration)
    def ok(step, condition):
        needs=next(m["needs"] for m in F["decision_mapping"] if m["local_step"]==step)
        if condition and same(e[step]) and set(needs)<=set(completed):
            completed.append(step)
    valid_grid=type(slot) is int and type(duration) is int and 0<slot<=duration and duration%slot==0
    ok(STEPS[0],valid_grid and d1["one_volunteer_and_table"] is True
       and d1["one_repair_per_slot"] is True and bool(d1["required_skill"] and d1["repair_type"])
       and not i["private_contact_values_present"])
    if not valid_grid:
        return {"completed":completed,"blocked":[s for s in STEPS if s not in completed],
                "prepared_handles":[],"held_handles":[],"diagnostic_overlap_count":None,
                "booking_overlap_count":None,"public_candidate":[],"fixture_calendar_enabled":False,
                "native_effect":False,"publication_authorized":False}
    tables=d2["reservations"]
    eligible_tables=[r for r in tables if same(r) and r["confirmed"] is True and
                     r["revision"]==1 and valid_range(r) and r["room"] in {room,other}]
    table_conflicts=any(a["table"]==b["table"] and overlaps(a,b)
                         for n,a in enumerate(eligible_tables) for b in eligible_tables[n+1:])
    ok(STEPS[1],d2["confirmed"] is True and d2["revision"]==1 and len(eligible_tables)==len(tables)
       and not table_conflicts and d2["clinic_table_minutes"]==
       sum(r["end"]-r["start"] for r in eligible_tables if r["room"]==room))
    commitments=d3["commitments"]
    active=[r for r in commitments if same(r) and r["confirmed"] is True and r["status"]=="confirmed"
        and valid_range(r) and r["room"] in {room,other} and
        r["commitment_ref"] not in i["withdrawn_commitment_refs"] and
        r["revision"] in {1,i["current_commitment_revision"]}]
    # An overlapping confirmed commitment is not usable until explicit resolution.
    conflict_refs=set()
    for n,a in enumerate(active):
        for b in active[n+1:]:
            if a["volunteer"]==b["volunteer"] and overlaps(a,b):
                conflict_refs.update((a["commitment_ref"],b["commitment_ref"]))
    current=d3["revision"]==i["current_commitment_revision"]
    recorded_ok=all(same(c) and valid_range(c) and c["room"] in {room,other}
        and c["revision"] in {1,i["current_commitment_revision"]}
        and c["status"] in {"confirmed","withdrawn","superseded","ineligible"}
        and c["confirmed"]==(c["status"]=="confirmed")
        and (c["status"]=="confirmed" or c["revision"]==i["current_commitment_revision"])
        and (c["commitment_ref"] not in i["withdrawn_commitment_refs"] or c["status"]=="withdrawn")
        for c in commitments)
    ok(STEPS[2],current and d3["confirmed"] is True and d3["room_lead_resolution"] is True
       and d3.get("resolution_ref")==event+"-ROOM-REVIEW-v2" and recorded_ok
       and len({c["commitment_ref"] for c in commitments})==len(commitments)
       and not conflict_refs and bool(active)
       and all(d1["required_skill"] in c["skills"] for c in active if c["room"]==room))
    roster=d4["roster"]; other_plan=d4["other_room_plan"]
    all_rows=roster+other_plan
    bad=overlapping_indices(all_rows)
    def eligible(b, expected_room):
        return (same(b) and b["room"]==expected_room and valid_range(b)
                and b["end"]-b["start"]==slot and b["start"]%slot==0
                and b["repair"]==d1["repair_type"]
                and any(t["table"]==b["table"] and t["room"]==b["room"]
                        and contains(t,b) for t in eligible_tables)
                and any(c["volunteer"]==b["volunteer"] and c["room"]==b["room"]
                        and c["commitment_ref"] not in conflict_refs and contains(c,b)
                        and d1["required_skill"] in c["skills"] for c in active))
    prepared=[b["slot_ref"] for n,b in enumerate(roster) if n not in bad and eligible(b,room)]
    held=[b["slot_ref"] for b in roster if b["slot_ref"] not in prepared]
    times=list(range(0,duration,slot))
    # Compare declared candidate count with independently derived resource limits.
    limits=[]
    for start in times:
        interval={"start":start,"end":start+slot}
        free_tables={t["table"] for t in eligible_tables if t["room"]==room and contains(t,interval)}
        free_volunteers={c["volunteer"] for c in active if c["room"]==room
            and c["commitment_ref"] not in conflict_refs and d1["required_skill"] in c["skills"]
            and contains(c,interval)}
        limits.append(min(len(free_tables),len(free_volunteers)))
    concurrency=[sum(b["start"]==t for b in roster) for t in times]
    ok(STEPS[3],d4["revision"]==2 and len(roster)==sum(limits)==i["expected_clinic_slots"]
       and len({b["slot_ref"] for b in all_rows})==len(all_rows) and not bad
       and all(b["revision"]==2 and eligible(b,room) for b in roster)
       and all(b["revision"]==1 and eligible(b,other) for b in other_plan)
       and concurrency==limits)
    trials=d5["overlimit_trials"]
    # Trial each existing concurrent window plus one proposed extra booking.
    trial_ok=(len(trials)==len(times) and sorted(t["start"] for t in trials)==times and all(
        same(t) and t["slot_ref"] not in {b["slot_ref"] for b in all_rows}
        and sum(b["start"]==t["start"] for b in roster)+1>limits[t["start"]//slot]
        and bool(overlapping_indices(all_rows+[t])) for t in trials))
    ok(STEPS[4],d5["confirmed"] is True and d5["roster_revision"]==d4["revision"]
       and d5["tested_simultaneous"] is True and d5["tested_overlimit_refusal"] is True
       and d5["trial_concurrency"]==concurrency==limits and d5["first_window_limit"]==limits[0]
       and d5["last_window_limit"]==limits[-1] and trial_ok)
    def at(t):
        return i["date"]+f"T{10+t//60:02d}:{t%60:02d}:00-05:00"
    projection=[dict(slot_ref=b["slot_ref"],start=at(b["start"]),end=at(b["end"]),repair_type=b["repair"]) for b in roster]
    routes=[dict(scope=scope,event=event,fictional=True,handle=b["slot_ref"],target_slot_ref=b["slot_ref"],
                 revision=d4["revision"],start=at(b["start"]),end=at(b["end"])) for b in roster]
    withheld=[b["slot_ref"] for b in f["evidence"]["step-04"]["roster"] if b["slot_ref"] not in {q["slot_ref"] for q in roster}]
    ok(STEPS[5],d6["confirmed"] is True and d6["roster_revision"]==d4["revision"]
       and d6["public_candidate"]==projection and all(set(b)==PUBLIC for b in projection)
       and d6["route_checks"]==routes and d6["unlisted_handles"]==withheld)
    enabled=STEPS[5] in completed
    return {"completed":completed,"blocked":[s for s in STEPS if s not in completed],
            "prepared_handles":prepared,"held_handles":held,"diagnostic_overlap_count":len(bad),
            "candidate_concurrency":concurrency,"resource_limits":limits,
            "booking_overlap_count":len(bad) if enabled else None,
            "public_candidate":projection if enabled else [],"fixture_calendar_enabled":enabled,
            "native_effect":False,"publication_authorized":False}


def receipt_review(candidate,receipt):
    s=candidate["public_slot"]
    return (set(s)==PUBLIC and set(receipt)=={"scope","revision","slot_ref","start","end","fictional"}
            and receipt["fictional"] is True and receipt["scope"]==candidate["scope"]
            and receipt["revision"]==candidate["revision"]
            and all(receipt[k]==s[k] for k in ("slot_ref","start","end")))


def main():
    results=[];checks=0
    def check(condition):
        nonlocal checks
        assert condition
        checks+=1
    for f,scenario in zip(F["scenarios"],PACK["models"][0]["scenarios"],strict=True):
        check(f["scenario"]==scenario["id"])
        check(all((s["id"],s["pattern_ref"],s["needs"])==(m["local_step"],"pattern:"+m["pattern"],m["needs"])
            for s,m in zip(scenario["steps"],F["decision_mapping"],strict=True)))
        pre,post=review(f),review(f,True);expected=f["expected_before_recovery"];final=f["expected_after_recovery"]
        check(pre["blocked"]==expected["blocked"])
        check(pre["completed"]==expected["retained"])
        check(pre["prepared_handles"]==expected["unaffected_prepared_handles"])
        check(pre["held_handles"]==expected["held_handles"])
        check(pre["diagnostic_overlap_count"]==expected["diagnostic_overlap_count"])
        check(pre["public_candidate"]==[] and pre["booking_overlap_count"] is None)
        check(post["completed"]==final["completed"])
        check(post["booking_overlap_count"]==final["booking_overlap_count"])
        check(len(post["public_candidate"])==final["clinic_slots"])
        check(post["candidate_concurrency"]==post["resource_limits"]==final["trial_concurrency"])
        check(not post["native_effect"] and not post["publication_authorized"])
        check(all(set(b)==PUBLIC for b in post["public_candidate"]))
        check(post["fixture_calendar_enabled"])
        # Scope, skill, time, privacy, current-revision, guard and route negative cases.
        mutations=[
            ("step-01",["slot_minutes"],0,"step-01"),
            ("step-01",["one_repair_per_slot"],False,"step-01"),
            ("step-02",["reservations",0,"confirmed"],False,"step-02"),
            ("step-02",["reservations",0,"scope"],"other","step-02"),
            ("step-03",["confirmed"],False,"step-03"),
            ("step-03",["revision"],1,"step-03"),
            ("step-03",["commitments",0,"skills"],[],"step-03"),
            ("step-03",["commitments",0,"scope"],"other","step-03"),
            ("step-04",["roster",0,"end"],1,"step-04"),
            ("step-04",["roster",0,"table"],"no-table","step-04"),
            ("step-04",["roster",0,"volunteer"],"no-volunteer","step-04"),
            ("step-04",["roster",0,"revision"],1,"step-04"),
            ("step-05",["confirmed"],False,"step-05"),
            ("step-05",["trial_concurrency",0],99,"step-05"),
            ("step-05",["overlimit_trials"],[],"step-05"),
            ("step-06",["public_candidate",0,"volunteer_contact"],"FICTION-PRIVATE","step-06"),
            ("step-06",["route_checks",0,"scope"],"other","step-06"),
            ("step-06",["route_checks",0,"target_slot_ref"],"wrong-slot","step-06"),
            ("step-06",["route_checks",0,"revision"],1,"step-06"),
            ("step-06",["confirmed"],False,"step-06")]
        for step,path,value,block in mutations:
            bad=copy.deepcopy(f)
            target=bad["interruption"]["replacements"].get(step,bad["evidence"][step])
            for key in path[:-1]:target=target[key]
            target[path[-1]]=value
            out=review(bad,True)
            check(block in out["blocked"] and not out["fixture_calendar_enabled"] and not out["public_candidate"])
            if block=="step-03":check("step-02" in out["completed"])
            if block=="step-02":check("step-03" in out["completed"])
        # Double-book a volunteer and independently double-book a table.
        for resource in ("volunteer","table"):
            bad=copy.deepcopy(f)
            roster=bad["interruption"]["replacements"]["step-04"]["roster"]
            wrong=copy.deepcopy(roster[0]);wrong["slot_ref"]="EXTRA"
            wrong["volunteer" if resource=="table" else "table"]="OTHER"
            roster.append(wrong)
            out=review(bad,True)
            check(out["diagnostic_overlap_count"]>=2 and "step-04" in out["blocked"])
        results.append({"scenario":f["scenario"],"before":pre,"after":post})
    # Unit checks count distinct affected rows, not pairs; half-open boundaries and scope.
    b=lambda v,t,s,e,scope="a":dict(volunteer=v,table=t,start=s,end=e,scope=scope)
    check(len(overlapping_indices([b("v","t",0,30),b("v","t",30,60)]))==0)
    check(len(overlapping_indices([b("v","t1",0,30),b("v","t2",10,40),b("v","t3",20,50)]))==3)
    check(len(overlapping_indices([b("v1","t",0,30),b("v2","t",0,30)]))==2)
    check(len(overlapping_indices([b("v","t",0,30),b("v","t",0,30,"b")]))==0)
    bad=copy.deepcopy(F["scenarios"][0]);bad["interruption"]["replacements"]["step-03"]=copy.deepcopy(F["scenarios"][1]["interruption"]["replacements"]["step-03"])
    check(not review(bad,True)["fixture_calendar_enabled"])
    check(len({f["initial"]["scope"] for f in F["scenarios"]})==3)
    n=F["calendar_review"]
    check(not receipt_review(n["candidate"],n["initial_receipt"]))
    check(receipt_review(n["candidate"],n["replacement_receipt"]))
    check(not receipt_review(n["candidate"],{**n["replacement_receipt"],"patron_contact":"FICTION-PRIVATE"}))
    print(json.dumps({"assignment":"R087","status":"pass","scenarios":4,"fixture_checks":checks,
                      "results":results,"calendar_receipt_review":"pass","native_effect":False},indent=2))


if __name__=="__main__":
    main()
