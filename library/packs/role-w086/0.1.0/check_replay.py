"""Fixed W086 fictional evidence checks; no real media, engine, authority or playback."""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
F = json.loads((ROOT / "replay.json").read_text())
PACK = json.loads((ROOT / "pack.json").read_text())
STEPS = ["step-%02d" % n for n in range(1, 7)]
CHANNELS = {"audio", "video"}
INDEX = {"title", "date"}


def interval_valid(interval, duration):
    return (isinstance(interval, list) and len(interval) == 2
            and all(type(x) is int for x in interval)
            and 0 <= interval[0] < interval[1] <= duration)


def intersect(*intervals):
    return [max(x[0] for x in intervals), min(x[1] for x in intervals)]


def trace_outside_ms(trace, item, allowed, duration):
    """Measure union of unauthorized presentation intervals, not sum of channels.

    Synthetic 1:1 segments map presentation ms to source ms. Every nonmatching
    source is outside permission. No actual media decoding is implied.
    """
    if not trace or not interval_valid(allowed, duration):
        raise ValueError("missing trace or invalid allowed interval")
    outside = []
    for seg in trace:
        if set(seg) != {"channel", "recording", "start_ms", "end_ms", "source_start_ms"}:
            raise ValueError("unexpected trace fields")
        t0, t1, s0 = (seg[k] for k in ("start_ms", "end_ms", "source_start_ms"))
        if (seg["channel"] not in CHANNELS or not isinstance(seg["recording"], str)
                or any(type(v) is not int for v in (t0,t1,s0))
                or not 0 <= t0 < t1 or s0 < 0):
            raise ValueError("invalid synthetic trace segment")
        if seg["recording"] != item:
            outside.append((t0,t1))
            continue
        s1 = s0 + t1 - t0
        if s1 > duration:
            raise ValueError("source trace outside recording")
        # Translate permitted overlap to presentation-clock positions.
        a, b = max(s0,allowed[0]), min(s1,allowed[1])
        if a >= b:
            outside.append((t0,t1))
        else:
            if a > s0:
                outside.append((t0,t0+a-s0))
            if b < s1:
                outside.append((t0+b-s0,t1))
    merged = []
    for a,b in sorted(outside):
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0],max(merged[-1][1],b))
        else:
            merged.append((a,b))
    return sum(b-a for a,b in merged)


def standalone_exact(trace, item, interval, duration):
    if trace_outside_ms(trace,item,interval,duration) != 0:
        return False
    expected = [{"channel":ch,"recording":item,"start_ms":0,
                 "end_ms":interval[1]-interval[0],"source_start_ms":interval[0]}
                for ch in sorted(CHANNELS)]
    # Exact full interval in both streams, not merely an empty/missing stream.
    return sorted(trace,key=lambda s:s["channel"]) == expected


def review(f, recovered=False):
    i=f["initial"]; e=copy.deepcopy(f["evidence"])
    if recovered:
        for key,new in f["interruption"]["replacements"].items():
            e[key]=new
    completed=[]
    item,scope,station,duration=(i[k] for k in ("item","scope","station","source_duration_ms"))
    def same(record):
        return record.get("fictional") is True and record.get("scope")==scope and record.get("item")==item
    def ok(step, condition):
        needs=next(m["needs"] for m in F["decision_mapping"] if m["local_step"]==step)
        if condition and same(e[step]) and set(needs)<=set(completed):
            completed.append(step)
    d1,d2,d3,d4,d5,d6=(e[s] for s in STEPS)
    def grant(g, role, rev, contributors):
        return (same(g) and g["grantor"]==role and g["revision"]==rev
                and g["station"]==station and g["confirmed"] is True
                and g["use"]=="reading-room-only" and set(g["channels"])==CHANNELS
                and g["contributors"]==contributors and interval_valid(g["interval_ms"],duration))
    g1,g2=d1["offer_permission"],d3["permission"]
    ok(STEPS[0], d1["station"]==station and bool(d1["show"] and d1["date"] and d1["adjacent_material"])
       and grant(g1,"spectator",1,["fiction-spectator"]) and not i["full_recording_in_archive"])
    ok(STEPS[1], interval_valid(d2["interval_ms"],duration) and d2["adjacent_material_noted"] is True
       and d2["recording_retained_by_spectator"] is True)
    ok(STEPS[2], grant(g2,"permissions-lead",i["current_permission_revision"],[i["required_contributor"]])
       and d3["written_answer_ref"]==item+"-ANSWER-v"+str(g2["revision"])
       and g2["interval_ms"]==i["current_interval_ms"])
    agreed=intersect(g1["interval_ms"],g2["interval_ms"],d2["interval_ms"])
    card={"title":d1["show"],"date":d1["date"]}
    current_agreed=intersect(g1["interval_ms"],i["current_interval_ms"],d2["interval_ms"])
    try: diagnostic=trace_outside_ms(d4["trace"],item,current_agreed,duration)
    except ValueError: diagnostic=None
    try: trace_exact=standalone_exact(d4["trace"],item,agreed,duration)
    except ValueError: trace_exact=False
    ok(STEPS[3], interval_valid(agreed,duration) and d4["interval_ms"]==agreed
       and d4["grants"]==[g1["revision"],g2["revision"]]
       and d4["revision"]==2 and d4["export_ref"]==item+"-EXCERPT-v2"
       and d4["standalone"] is True and d4["next_suggestion"] is False
       and d4["source_link_present"] is False and d4["end_verified"] is True
       and d4["context_card"]==card and trace_exact and not i["full_recording_in_archive"])
    ok(STEPS[4], d5["confirmed"] is True and d5["export_ref"]==d4["export_ref"]
       and d5["grant_revisions"]==d4["grants"] and d5["audio_checked"] is True
       and d5["video_checked"] is True and d5["signed_fixture_review"] is True
       and d5["expected_outside_ms"]==0 and diagnostic==0)
    try: visitor_exact=standalone_exact(d6["visitor_trace"],item,agreed,duration)
    except ValueError:visitor_exact=False
    ok(STEPS[5], d6["confirmed"] is True and d6["station"]==station
       and d6["export_ref"]==d4["export_ref"] and d6["public_index"]==card
       and d6["visitor_card"]==card and d6["reading_room_only"] is True
       and d6["no_download"] is True and visitor_exact)
    visitor_enabled=STEPS[5] in completed
    measured=trace_outside_ms(d6["visitor_trace"],item,agreed,duration) if visitor_enabled else None
    return {"completed":completed,"blocked":[s for s in STEPS if s not in completed],
            "diagnostic_outside_ms":diagnostic,"fixture_visitor_enabled":visitor_enabled,
            "seconds_outside_agreed_interval": measured/1000 if measured is not None else None,
            "public_index_candidate":card if visitor_enabled else None,
            "station_candidate": {"station":station,"excerpt_ref":d4["export_ref"],"card":card} if visitor_enabled else None,
            "native_effect":False,"public_release_authorized":False}


def receipt_review(candidate, receipt):
    required=("scope","station","excerpt_ref","revision")
    return (receipt.get("fictional") is True and all(receipt.get(k)==candidate[k] for k in required)
            and set(candidate["public_index"])==INDEX
            and set(receipt)==set(required)|{"fictional"})


def main():
    results=[]
    checks=0
    def check(condition):
        nonlocal checks
        assert condition
        checks+=1
    for f,scenario in zip(F["scenarios"],PACK["models"][0]["scenarios"],strict=True):
        check(f["scenario"]==scenario["id"])
        check(all((s["id"],s["pattern_ref"],s["needs"])==(m["local_step"],"pattern:"+m["pattern"],m["needs"])
            for s,m in zip(scenario["steps"],F["decision_mapping"],strict=True)))
        pre,post=review(f),review(f,True)
        check(pre["blocked"]==f["expected_before_recovery"]["blocked"])
        check(pre["completed"]==f["expected_before_recovery"]["retained"])
        check(pre["diagnostic_outside_ms"]==f["expected_before_recovery"]["diagnostic_outside_ms"])
        check(not pre["fixture_visitor_enabled"] and pre["seconds_outside_agreed_interval"] is None)
        check(post["completed"]==f["expected_after_recovery"]["completed"])
        check(post["seconds_outside_agreed_interval"]==0)
        check(post["fixture_visitor_enabled"] and not post["native_effect"] and not post["public_release_authorized"])
        check(set(post["public_index_candidate"])==INDEX and set(post["station_candidate"])=={"station","excerpt_ref","card"})
        # Mutations preserve unrelated branches but hold downstream review.
        mutations=[
            ("step-01",["offer_permission","confirmed"],False,"step-01"),
            ("step-02",["adjacent_material_noted"],False,"step-02"),
            ("step-03",["permission","confirmed"],False,"step-03"),
            ("step-03",["permission","station"],"wrong-room","step-03"),
            ("step-03",["permission","contributors"],[],"step-03"),
            ("step-03",["permission","channels"],["video"],"step-03"),
            ("step-03",["permission","scope"],"other-scope","step-03"),
            ("step-04",["next_suggestion"],True,"step-04"),
            ("step-04",["source_link_present"],True,"step-04"),
            ("step-04",["grants"],[1,0],"step-04"),
            ("step-04",["context_card","source_uri"],"FICTION-PRIVATE","step-04"),
            ("step-05",["audio_checked"],False,"step-05"),
            ("step-05",["signed_fixture_review"],False,"step-05"),
            ("step-06",["station"],"wrong-room","step-06"),
            ("step-06",["public_index","video"],"FICTION-FORBIDDEN","step-06"),
            ("step-06",["visitor_card","source_uri"],"FICTION-PRIVATE","step-06"),
            ("step-06",["no_download"],False,"step-06")]
        for step,path,value,block in mutations:
            bad=copy.deepcopy(f)
            target=bad["interruption"]["replacements"].get(step,bad["evidence"][step])
            for key in path[:-1]:target=target[key]
            target[path[-1]]=value
            out=review(bad,True)
            check(block in out["blocked"] and not out["fixture_visitor_enabled"])
            if block=="step-03":check("step-02" in out["completed"])
            if block=="step-02":check("step-03" in out["completed"])
        for step,channel in [("step-04","audio"),("step-04","video"),("step-06","audio")]:
            bad=copy.deepcopy(f)
            target=bad["interruption"]["replacements"].get(step,bad["evidence"][step])
            key="trace" if step=="step-04" else "visitor_trace"
            target[key]=[s for s in target[key] if s["channel"]!=channel]
            check(not review(bad,True)["fixture_visitor_enabled"])
        # Unknown additional track must not leak even when permitted data remain.
        bad=copy.deepcopy(f);trace=bad["evidence"]["step-06"]["visitor_trace"]
        trace.append({"channel":"audio","recording":"FICTION-OTHER","start_ms":0,"end_ms":500,"source_start_ms":0})
        check(not review(bad,True)["fixture_visitor_enabled"])
        results.append({"scenario":f["scenario"],"before":pre,"after":post})
    # Distinguish overlapping audio and video leakage from disjoint leaks.
    seg=lambda ch,t0,t1,s0,src="fixture":dict(channel=ch,recording=src,start_ms=t0,end_ms=t1,source_start_ms=s0)
    check(trace_outside_ms([seg("audio",0,2000,4000),seg("video",1000,3500,4000)],"fixture",[1000,4000],10000)==3500)
    check(trace_outside_ms([seg("audio",0,1000,0),seg("video",2000,3000,4000)],"fixture",[1000,4000],10000)==2000)
    check(trace_outside_ms([seg("audio",0,4000,0)],"fixture",[1000,3000],10000)==2000)
    check(trace_outside_ms([seg("video",0,1000,1000,"other")],"fixture",[1000,4000],10000)==1000)
    for trace in [[],[seg("audio",0,0,0)],[seg("video",0,1000,10000)]]:
        try:trace_outside_ms(trace,"fixture",[1000,4000],10000)
        except ValueError:check(True)
        else:check(False)
    check(len({f["initial"]["scope"] for f in F["scenarios"]})==3)
    bad=copy.deepcopy(F["scenarios"][0])
    bad["evidence"]["step-03"]=copy.deepcopy(F["scenarios"][1]["evidence"]["step-03"])
    check(not review(bad,True)["fixture_visitor_enabled"])
    n=F["station_review"]
    check(not receipt_review(n["candidate"],n["initial_receipt"]))
    check(receipt_review(n["candidate"],n["replacement_receipt"]))
    check(not receipt_review(n["candidate"],{**n["replacement_receipt"],"source_uri":"FICTION-PRIVATE"}))
    print(json.dumps({"assignment":"R086","status":"pass","scenarios":4,"fixture_checks":checks,
                      "results":results,"station_receipt_review":"pass","native_effect":False},indent=2))


if __name__=="__main__":
    main()
