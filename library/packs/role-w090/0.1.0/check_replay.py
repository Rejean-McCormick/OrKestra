"""Fixed W090 synthetic occurrence/reply checks; no scheduling, safety or attendance authority."""
import copy
import hashlib
import json
from datetime import datetime
from pathlib import Path

ROOT=Path(__file__).resolve().parent
F=json.loads((ROOT/"replay.json").read_text())
PACK=json.loads((ROOT/"pack.json").read_text())
STEPS=["step-%02d"%n for n in range(1,8)]
TEAM={"venue","start","end"}


def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def date(value):
    t=datetime.fromisoformat(value)
    if t.tzinfo is None:raise ValueError("timezone required")
    return t


def review(f,recovered=False):
    i=f["initial"];e=f["evidence"];scope,event=i["scope"],i["event"]
    completed=[]
    def same(q):
        return q.get("scope")==scope and q.get("event")==event and q.get("fictional") is True
    def ok(step,condition):
        needs=next(m["needs"] for m in F["decision_mapping"] if m["local_step"]==step)
        if condition and same(e[step]) and set(needs)<=set(completed):
            completed.append(step)
    d1,d2,d3,d4,d5,d6,d7=(e[s] for s in STEPS)
    old=i["old_plan"];plan=d4["plan"];booking=d2["reservation"]
    oldrefs={q["reply_ref"] for q in i["old_replies"]}
    families=set(i["expected_family_units"])
    valid_old=all(same(q) and q["family"] in families and q["occurrence"]==old["occurrence"]
        and q["revision"]==1 and q["plan_sha256"]==digest(old) and q["status"]=="accept"
        for q in i["old_replies"])
    ok(STEPS[0],same(old) and d1["old_plan"]==old and d1["closed"] is True and d1["suspended"] is True
       and valid_old and len(oldrefs)==len(i["old_replies"]) and set(d1["invalidated_reply_refs"])==oldrefs
       and not i["private_values_present"])
    ok(STEPS[1],d2["confirmed"] is True and booking["occurrence"]==old["occurrence"]
       and booking["revision"]==2 and booking["reservation_ref"]!=old["reservation_ref"]
       and booking["venue"]!=old["venue"] and date(booking["start"])>date(old["start"])
       and (date(booking["end"])-date(booking["start"])).total_seconds()==3600)
    adults=set(i["assigned_adults"]);staff=d3["replies"]
    ok(STEPS[2],d3["confirmed"] is True and set(d3["assigned_adults"])==adults
       and len(staff)==len(adults) and {q["adult"] for q in staff}==adults
       and len({q["reply_ref"] for q in staff})==len(staff)
       and all(same(q) and q["confirmed"] is True and q["occurrence"]==booking["occurrence"]
               and q["revision"]==booking["revision"] and q["venue"]==booking["venue"]
               and date(q["available_from"])<=date(booking["start"])<date(booking["end"])<=date(q["available_until"])
               for q in staff))
    ok(STEPS[3],same(plan) and d4["confirmed"] is True
       and {k:plan[k] for k in booking}==booking
       and set(d4["staff_refs"])=={q["reply_ref"] for q in staff}
       and date(d4["dated_at"])<date(plan["start"]))
    calendar=f["interruption"]["calendar_replacement"] if recovered else f["interruption"]["calendar_before"]
    following=i["following_week_baseline"]
    next_preserved=calendar==[plan,following] and following["occurrence"]!=plan["occurrence"] and following["reservation_ref"]!=plan["reservation_ref"]
    candidate={k:plan[k] for k in sorted(TEAM)}
    receipt=d5["notice_receipt"];requests=d5["requests"];replies=d5["replies"]
    def exact(q):
        return (same(q) and q["occurrence"]==plan["occurrence"] and q["revision"]==plan["revision"]
                and q["plan_sha256"]==digest(plan))
    calendar_ok=(recovered and next_preserved and f["interruption"]["removed_occurrence_ref"]==old["occurrence"]
        and f["interruption"]["superseded_reservation_ref"]==old["reservation_ref"]
        and receipt==f["interruption"]["replacement_receipt"] and exact(receipt)
        and receipt["reservation_ref"]==plan["reservation_ref"] and receipt["confirmed"] is True
        and receipt["fictional_delivery_only"] is True and receipt["team_notice_sha256"]==digest(candidate)
        and date(d4["dated_at"])<=date(receipt["at"])<date(plan["start"]))
    valid_requests=(len(requests)==len(families) and {q["family"] for q in requests}==families
        and len({q["request_ref"] for q in requests})==len(requests)
        and all(exact(q) and q["channel"]=="private" and date(receipt["at"])<=date(q["at"])<date(plan["start"]) for q in requests))
    reqs={q["family"]:q for q in requests}
    def reply_valid(q,late=False):
        req=reqs.get(q["family"])
        if not req or not exact(q) or q["channel"]!="private" or q["request_ref"]!=req["request_ref"]:
            return False
        if q["status"]=="pending":
            return not late and q["reply_ref"] is None and q["at"] is None
        if q["status"] not in {"accept","decline"} or not isinstance(q["reply_ref"],str) or q["reply_ref"] in oldrefs:
            return False
        return (date(req["at"])<=date(q["at"]) and
                (date(plan["start"])<=date(q["at"])<date(plan["end"]) if late else date(q["at"])<=date(plan["start"])))
    replied_refs=[q["reply_ref"] for q in replies if q["reply_ref"] is not None]
    ok(STEPS[4],d5["confirmed"] is True and calendar_ok and valid_requests
       and d5["team_notice"]==candidate and set(d5["team_notice"])==TEAM
       and len(replies)==len(families) and {q["family"] for q in replies}==families
       and len(replied_refs)==len(set(replied_refs)) and all(reply_valid(q) for q in replies))
    arrivals=d6["arrivals"]
    arrival_families={q["family"] for q in arrivals}
    ok(STEPS[5],d6["private_sheet"] is True and len(arrival_families)==len(arrivals)
       and arrival_families<=families and len({q["arrival_ref"] for q in arrivals})==len(arrivals)
       and all(same(q) and q["occurrence"]==plan["occurrence"] and q["revision"]==plan["revision"]
               and q["venue"]==plan["venue"] and q["channel"]=="private"
               and date(plan["start"])<=date(q["at"])<=date(d6["dated_at"])<=date(plan["end"]) for q in arrivals))
    base={q["family"]:q for q in replies}
    arrival_by={q["family"]:q for q in arrivals}
    late_replies=d7["late_replies"];followups=d7["followups"];parts=d7["participants"]
    unexpected={f for f in arrival_families if base.get(f,{}).get("status")!="accept"}
    no_arrival={q["family"] for q in replies if q["status"]=="accept"}-arrival_families
    late_by={q["family"]:q for q in late_replies}
    follow_by={q["family"]:q for q in followups}
    late_ok=(len(late_by)==len(late_replies) and set(late_by)==unexpected
        and len({q["reply_ref"] for q in late_replies})==len(late_replies)
        and not set(replied_refs)&{q["reply_ref"] for q in late_replies}
        and all(base.get(q["family"],{}).get("status")=="pending" and reply_valid(q,True)
                and q["status"]=="accept" and date(q["at"])>=date(arrival_by[q["family"]]["at"]) for q in late_replies))
    def follow_valid(q):
        f=q["family"]
        if not same(q) or q["channel"]!="private" or not date(plan["start"])<=date(q["at"])<=date(d7["reviewed_at"]):
            return False
        if f in unexpected:
            return (f in late_by and q["kind"]=="unexpected-arrival"
                and q["disposition"]=="fresh-confirmation-before-participation"
                and q["reply_ref"]==late_by[f]["reply_ref"] and date(q["at"])>=date(late_by[f]["at"]))
        if f in no_arrival:
            return (q["kind"]=="confirmed-no-arrival" and q["disposition"]=="absence-reviewed-privately"
                and q["reply_ref"]==base[f]["reply_ref"])
        return False
    follow_ok=(len(follow_by)==len(followups) and set(follow_by)==unexpected|no_arrival and all(follow_valid(q) for q in followups))
    latest={**base,**late_by}
    expected_parts={q["family"] for q in arrivals if latest.get(q["family"],{}).get("status")=="accept"}
    fresh={q["family"]:q for q in list(base.values())+late_replies if q["status"]=="accept" and reply_valid(q,q in late_replies)}
    # Count old reply references carried into a participation proposal without exact fresh consent.
    carryover=sum(q["reply_ref"] in oldrefs and (q["family"] not in fresh or q["reply_ref"]!=fresh[q["family"]]["reply_ref"]) for q in parts)
    def participant_valid(q):
        f=q["family"];a=arrival_by.get(f);reply=fresh.get(f)
        return (same(q) and q["channel"]=="private" and a is not None and reply is not None
                and q["arrival_ref"]==a["arrival_ref"] and q["reply_ref"]==reply["reply_ref"]
                and max(date(a["at"]),date(reply["at"]))<=date(q["admitted_at"])<=date(d7["reviewed_at"])
                and (f not in unexpected or (f in follow_by and date(follow_by[f]["at"])<=date(q["admitted_at"]))))
    ok(STEPS[6],d7["confirmed"] is True and late_ok and follow_ok and len(parts)==len(expected_parts)
       and {q["family"] for q in parts}==expected_parts and expected_parts==arrival_families
       and all(participant_valid(q) for q in parts) and carryover==0
       and date(d6["dated_at"])<=date(d7["reviewed_at"])<=date(plan["end"]))
    ready=STEPS[6] in completed
    return {"completed":completed,"blocked":[s for s in STEPS if s not in completed],
            "old_reply_diagnostic_count":len(oldrefs) if not recovered else carryover,
            "future_occurrence_preserved":calendar_ok,
            "team_notice_candidate":candidate if STEPS[4] in completed else None,
            "old_reply_carryover_count":carryover if ready else None,
            "participating_units":len(parts) if ready else None,
            "fixture_private_followups":len(followups) if ready else None,
            "publication_authorized":False,"native_effect":False}


def receipt_review(c,r):
    return (set(c["notice"])==TEAM and set(r)=={"scope","occurrence","revision","reservation_ref","notice_sha256","fictional"}
            and r["fictional"] is True and all(r[k]==c[k] for k in ("scope","occurrence","revision","reservation_ref"))
            and r["notice_sha256"]==digest(c["notice"]))


def main():
    checks=0;results=[]
    def check(condition):
        nonlocal checks
        assert condition
        checks+=1
    for f,sc in zip(F["scenarios"],PACK["models"][0]["scenarios"],strict=True):
        check(f["scenario"]==sc["id"])
        check(all((s["id"],s["pattern_ref"],s["needs"])==(m["local_step"],"pattern:"+m["pattern"],m["needs"])
            for s,m in zip(sc["steps"],F["decision_mapping"],strict=True)))
        pre,post=review(f),review(f,True);before=f["expected_before_recovery"];after=f["expected_after_recovery"]
        check(pre["blocked"]==before["blocked"] and pre["completed"]==before["retained"])
        check(pre["old_reply_diagnostic_count"]==before["old_reply_diagnostic_count"])
        check(pre["team_notice_candidate"] is None and pre["old_reply_carryover_count"] is None)
        check(post["completed"]==after["completed"])
        check(post["old_reply_carryover_count"]==after["old_reply_carryover_count"])
        check(post["participating_units"]==after["participating_units"])
        check(post["future_occurrence_preserved"] and set(post["team_notice_candidate"])==TEAM)
        check(not post["publication_authorized"] and not post["native_effect"])
        # Source guards, exact plan, recurrence, stale/private reply and arrival negatives.
        oldref=f["initial"]["old_replies"][0]["reply_ref"]
        mutations=[
            ("step-01",["suspended"],False,"step-01"),
            ("step-01",["invalidated_reply_refs"],[],"step-01"),
            ("step-02",["confirmed"],False,"step-02"),
            ("step-02",["reservation","revision"],1,"step-02"),
            ("step-03",["replies",0,"confirmed"],False,"step-03"),
            ("step-03",["replies",0,"available_until"],f["evidence"]["step-04"]["plan"]["start"],"step-03"),
            ("step-03",["replies",0,"scope"],"other","step-03"),
            ("step-04",["confirmed"],False,"step-04"),
            ("step-04",["staff_refs"],[],"step-04"),
            ("step-05",["confirmed"],False,"step-05"),
            ("step-05",["requests",0,"scope"],"wrong-team","step-05"),
            ("step-05",["requests",0,"revision"],1,"step-05"),
            ("step-05",["requests",0,"channel"],"public","step-05"),
            ("step-05",["replies",0,"reply_ref"],oldref,"step-05"),
            ("step-05",["replies",0,"plan_sha256"],"0"*64,"step-05"),
            ("step-05",["replies",0,"revision"],1,"step-05"),
            ("step-05",["replies",0,"status"],"pending","step-05"),
            ("step-05",["team_notice","family_contact"],"FICTION-PRIVATE-NOT-ALLOWED","step-05"),
            ("step-06",["arrivals",0,"venue"],"wrong-gate","step-06"),
            ("step-06",["arrivals",0,"revision"],1,"step-06"),
            ("step-06",["private_sheet"],False,"step-06"),
            ("step-07",["confirmed"],False,"step-07"),
            ("step-07",["participants",0,"reply_ref"],oldref,"step-07"),
            ("step-07",["participants",0,"arrival_ref"],"wrong-arrival","step-07")]
        for step,path,value,block in mutations:
            bad=copy.deepcopy(f);target=bad["evidence"][step]
            for key in path[:-1]:target=target[key]
            target[path[-1]]=value
            out=review(bad,True)
            check(block in out["blocked"] and "step-07" in out["blocked"])
            if block=="step-02":
                # Staff proof is independent when the scheduler's confirmation alone is withdrawn.
                if path==["confirmed"]:check("step-03" in out["completed"])
            if block=="step-03":check("step-02" in out["completed"])
            if block in STEPS[:5]:check(out["team_notice_candidate"] is None)
        bad=copy.deepcopy(f);bad["interruption"]["calendar_replacement"][1]["reservation_ref"]="wrong-next"
        check("step-05" in review(bad,True)["blocked"])
        bad=copy.deepcopy(f);bad["interruption"]["calendar_replacement"].append(copy.deepcopy(bad["initial"]["old_plan"]))
        check("step-05" in review(bad,True)["blocked"])
        bad=copy.deepcopy(f);bad["evidence"]["step-06"]["arrivals"].append(copy.deepcopy(bad["evidence"]["step-06"]["arrivals"][0]))
        check("step-06" in review(bad,True)["blocked"])
        if f["scenario"]=="correction":
            for key in ("late_replies","followups"):
                bad=copy.deepcopy(f);bad["evidence"]["step-07"][key]=[]
                check("step-07" in review(bad,True)["blocked"])
            bad=copy.deepcopy(f);bad["evidence"]["step-07"]["participants"][1]["admitted_at"]=bad["evidence"]["step-06"]["arrivals"][1]["at"]
            check("step-07" in review(bad,True)["blocked"])
            check(post["fixture_private_followups"]==2)
        results.append({"scenario":f["scenario"],"before":pre,"after":post})
    bad=copy.deepcopy(F["scenarios"][0]);bad["evidence"]["step-05"]["replies"][0]=copy.deepcopy(F["scenarios"][1]["evidence"]["step-05"]["replies"][0])
    check("step-05" in review(bad,True)["blocked"])
    check(len({f["initial"]["scope"] for f in F["scenarios"]})==3)
    n=F["notice_review"]
    check(not receipt_review(n["candidate"],n["initial_receipt"]))
    check(receipt_review(n["candidate"],n["replacement_receipt"]))
    check(not receipt_review(n["candidate"],{**n["replacement_receipt"],"attendance":["F1"]}))
    print(json.dumps({"assignment":"R090","status":"pass","scenarios":4,"fixture_checks":checks,
                      "results":results,"notice_receipt_review":"pass","native_effect":False},indent=2))


if __name__=="__main__":
    main()
