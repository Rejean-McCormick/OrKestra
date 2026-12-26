"""Read-only finite assertions for fictional room/notice evidence.
Not a calendar engine, accessibility inspection, ACL, native executor or publication service."""
import copy,json,hashlib
from pathlib import Path

HERE=Path(__file__).resolve().parent
CHECKS=0


def require(c,m):
    global CHECKS
    CHECKS+=1
    if not c:
        raise ValueError(m)


def digest(record):
    return hashlib.sha256(json.dumps(record,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def match(record,**values):
    require(all(record.get(k)==v for k,v in values.items()),"record mismatch: "+str(record.get("ref")))


def overlaps(a,b):
    return max(a["start"],b["start"])<min(a["end"],b["end"])


def exact_ids(actual,expected,label):
    require(len(actual)==len(set(actual)) and set(actual)==set(expected),label)


def notice_projection(s,scope):
    require(scope==s["scope"],"foreign notice scope")
    notice=s["steps"]["step-05"];outage=s["initial"]["outage"];access=s["steps"]["step-04"]
    expected={"location":access["room"],"outage_period":{"date":s["date"],"start_minute":outage["start"],"end_minute":outage["end"]}}
    require(s["public_projection"]==expected and notice["payload"]==expected and notice["tenant_view"]==expected,
            "notice leak or mismatch")
    require(not (set(expected)&set(s["private_fields"])) and notice["payload_sha256"]==digest(expected),"notice digest or field mismatch")
    return expected


def tenant_projection(s,request_ref,recipient,private_scope):
    """Restricted synthetic record lookup, never an actual permission grant."""
    record=next((t for t in s["tenant_records"] if t["request"]["ref"]==request_ref),None)
    require(record is not None,"unknown private request")
    q,u,a=(record[k] for k in ("request","update","reply"))
    require(q["tenant_ref"]==recipient and q["private_scope"]==private_scope
            and u["tenant_ref"]==a["tenant_ref"]==recipient and u["private_scope"]==a["private_scope"]==private_scope,
            "cross-tenant or foreign private scope")
    return {"update":u,"reply":a}


def inspect(s):
    scope,event,date=(s[k] for k in ("scope","event_ref","date"))
    require(s["classification"]=="fictional_simulation" and s["native_effect"] is False,"nonfictional")
    init,steps,exc,rec=(s[k] for k in ("initial","steps","interruption","recovery"))
    booking,outage,conflict,withdrawn=(init[k] for k in ("booking","outage","conflict","withdrawn_route"))
    intake,verify,hold,access,notice,receipt=(steps["step-%02d"%i] for i in range(1,7))
    trs=s["tenant_records"]
    records=[x for x in init.values() if x is not None]+list(steps.values())+[exc]+list(rec.values())+[x for tr in trs for x in tr.values()]
    require(len({e["ref"] for e in records})==len(records),"duplicate evidence ref")
    for e in records:
        require(e["scope"]==scope and e["event_ref"]==event and e["date"]==date
                and e["fictional"] is True and type(e["minute"]) is int and 0<=e["minute"]<1440,"record scope/date/event mismatch")
    require([e["actor"] for e in steps.values()]==["building-superintendent","building-manager","club-organizer",
            "building-superintendent","building-superintendent","building-superintendent"],"source actor mismatch")
    match(booking,actor="club-organizer",floor="upper",status="confirmed")
    match(outage,actor="building-manager",affected_floor=booking["floor"],status="confirmed")
    require(booking["start"]<booking["end"] and outage["start"]<outage["end"] and overlaps(booking,outage),"no outage overlap")
    interval=(max(booking["start"],outage["start"]),min(booking["end"],outage["end"]))
    require(len(trs)>=2 and len(trs)==len({t["request"]["tenant_ref"] for t in trs})
            and len(trs)==len({t["request"]["private_scope"] for t in trs}),"tenant records not individually scoped")
    requests=[t["request"] for t in trs]
    common={"ref","scope","event_ref","actor","minute","date","fictional"}
    for q in requests:
        require(set(q)==common|{"tenant_ref","private_scope","booking_ref","need","classification"},"unexpected private request field")
        match(q,actor="tenant-fixture",booking_ref=booking["ref"],need="step-free-attendance",classification="restricted-tenant-record")
        require(q["private_scope"].startswith(scope+"-tenant-") and booking["minute"]<q["minute"]<=intake["minute"],"request not scoped or prior")
    match(intake,booking_ref=booking["ref"],status="restricted-linked")
    exact_ids(intake["request_refs"],[q["ref"] for q in requests],"missing request linkage")
    match(verify,booking_ref=booking["ref"],outage_ref=outage["ref"],overlap_start=interval[0],overlap_end=interval[1],
          affected_floor=booking["floor"],verified=True)
    require(outage["minute"]<verify["minute"] and intake["minute"]<verify["minute"]<exc["minute"],"unverified outage")
    match(hold,floor="ground",start=booking["start"],end=booking["end"],group_size=booking["group_size"],status="provisional-held")
    require(hold["capacity"]>=booking["group_size"] and intake["minute"]<hold["minute"]<exc["minute"],"invalid hold")
    match(exc,actor="building-manager",before="step-04",invalidated_ref=hold["ref"],status="held",
          affected=["step-03"],retained=["step-01","step-02"])
    wh=rec["hold_withdrawal"]
    match(wh,actor="club-organizer",hold_ref=hold["ref"],room=hold["room"],status="withdrawn-inactive")
    require(exc["minute"]<wh["minute"],"withdrawal missing")
    current,cal,club,route=(rec[k] for k in ("reservation","calendar_review","club_confirmation","route_record"))
    if s["id"]=="correction":
        require(conflict is None and withdrawn is not None, "correction lacks withdrawn route")
        match(withdrawn,actor="facility-access-reviewer-fixture",room=hold["room"],status="withdrawn")
        match(rec["route_withdrawal"],actor="facility-access-reviewer-fixture",route_record_ref=withdrawn["ref"],room=hold["room"],status="withdrawn")
        match(rec["organizer_refusal"],actor="club-organizer",room=hold["room"],hold_ref=hold["ref"],
              route_record_ref=withdrawn["ref"],decision="refuse-candidate")
        require(withdrawn["minute"]<exc["minute"]<rec["route_withdrawal"]["minute"]<rec["organizer_refusal"]["minute"]<wh["minute"]
                and current["room"]!=hold["room"] and route["ref"]!=withdrawn["ref"],"stale route/refused room reused")
        require(cal["other_active_reservations"]==[],"unexpected calendar entries")
    else:
        require(conflict is not None and withdrawn is None,"missing calendar conflict")
        match(conflict,actor="facility-calendar-fixture",room=hold["room"],status="confirmed")
        require(conflict["other_event_ref"]!=event and overlaps(conflict,hold) and hold["minute"]<conflict["minute"]<exc["minute"],"calendar conflict not observed")
        if s["id"]=="original":
            release=rec["conflict_release"]
            match(release,actor="other-organizer-fixture",other_reservation_ref=conflict["ref"],other_event_ref=conflict["other_event_ref"],
                  room=hold["room"],decision="voluntary-release-fixture",released=True)
            require(exc["minute"]<release["minute"]<wh["minute"] and current["room"]==hold["room"]
                    and cal["other_active_reservations"]==[],"other booking not voluntarily resolved")
        else:
            keep=rec["conflict_retained"]
            match(keep,actor="facility-calendar-fixture",other_reservation_ref=conflict["ref"],other_event_ref=conflict["other_event_ref"],
                  room=hold["room"],decision="preserve-other-booking",released=False)
            require(exc["minute"]<keep["minute"]<wh["minute"] and current["room"]!=hold["room"],"conflicting booking erased or room reused")
            require(cal["other_active_reservations"]==[{k:conflict[k] for k in ("ref","room","start","end")}],"other active event not preserved")
    match(current,actor="facility-calendar-fixture",floor="ground",start=booking["start"],end=booking["end"],group_size=booking["group_size"],
          status="confirmed-exclusive",supersedes=hold["ref"])
    require(current["capacity"]>=booking["group_size"] and current["ref"]!=hold["ref"],"room capacity or version wrong")
    match(cal,actor="building-manager",room=current["room"],reservation_ref=current["ref"],start=current["start"],end=current["end"],exclusive=True)
    require(all(other["room"]!=current["room"] or not overlaps(other,current) for other in cal["other_active_reservations"]),"reservation overlap")
    match(club,actor="club-organizer",room=current["room"],reservation_ref=current["ref"],start=current["start"],end=current["end"],
          group_size=booking["group_size"],accepted=True)
    match(route,actor="facility-access-reviewer-fixture",room=current["room"],reservation_ref=current["ref"],step_free_recorded=True,status="current-fixture")
    require(route["start"]<=interval[0]<interval[1]<=route["end"],"recorded step-free interval incomplete")
    require(wh["minute"]<current["minute"]<cal["minute"]<club["minute"]<route["minute"]<access["minute"],"confirmation order incorrect")
    match(access,room=current["room"],reservation_ref=current["ref"],calendar_review_ref=cal["ref"],club_confirmation_ref=club["ref"],
          route_record_ref=route["ref"],overlap_ref=verify["ref"],start=interval[0],end=interval[1],confirmed=True,actual_certification=False)
    require(verify["minute"]<access["minute"]<notice["minute"],"notice before access confirmation")
    match(notice,access_ref=access["ref"],state="fictional-preview-checked",actual_publication=False)
    notice_projection(s,scope)
    for t in trs:
        q,u,a=(t[k] for k in ("request","update","reply"))
        require(set(u)==common|{"tenant_ref","private_scope","request_ref","notice_ref","room","meeting_start","meeting_end","reservation_ref","classification"}
                and set(a)==common|{"tenant_ref","private_scope","request_ref","update_ref","reservation_ref","room","decision","classification"},"unexpected private payload field")
        match(u,actor="building-superintendent",tenant_ref=q["tenant_ref"],private_scope=q["private_scope"],request_ref=q["ref"],
              notice_ref=notice["ref"],room=current["room"],meeting_start=current["start"],meeting_end=current["end"],
              reservation_ref=current["ref"],classification="restricted-tenant-record")
        match(a,actor="tenant-fixture",tenant_ref=q["tenant_ref"],private_scope=q["private_scope"],request_ref=q["ref"],
              update_ref=u["ref"],reservation_ref=current["ref"],room=current["room"],decision="acknowledge",classification="restricted-tenant-record")
        require(notice["minute"]<u["minute"]<a["minute"]<receipt["minute"],"reply missing or out of order")
        tenant_projection(s,q["ref"],q["tenant_ref"],q["private_scope"])
    match(receipt,notice_ref=notice["ref"],reservation_ref=current["ref"],classification="restricted-coordinator-record",actual_effect=False)
    exact_ids(receipt["reply_refs"],[t["reply"]["ref"] for t in trs],"individual acknowledgements incomplete")
    minutes=access["minute"]-min(q["minute"] for q in requests)
    require(minutes>=0 and s["metric"]["name"]=="Minutes from the first access request to confirmation of an accessible meeting location."
            and s["metric"]["unit"]=="minutes","wrong measure")
    before={"retained":["step-01","step-02"],"blocked":["step-03","step-04","step-05","step-06"],"location_confirmed":False,
            "minutes_to_confirmation":None,"notice_preview":False}
    after={"retained":["step-%02d"%i for i in range(1,7)],"blocked":[],"location_confirmed":True,"minutes_to_confirmation":minutes,
           "notice_preview":True,"private_acknowledgements":len(trs),"actual_publication":False}
    require(s["expected"]=={"before":before,"after":after},"state mismatch")
    return {"scenario":s["id"],"before":before,"after":after,"final_room":current["room"],"native_effect":False}


def rejected(s,label,mutate,test=inspect):
    x=copy.deepcopy(s);mutate(x)
    try:test(x)
    except (ValueError,KeyError,StopIteration):
        return label
    raise AssertionError("invalid fixture accepted: "+label)


def main():
    r=json.loads((HERE/"replay.json").read_text());m=json.loads((HERE/"pack.json").read_text())["models"][0]
    require(r["workflow_ref"]=="workflow:W069" and len(r["decision_mapping"])==6,"source map")
    require(r["privacy_boundary"]=="Publish the location and outage period only. Keep individual requests and replies in private tenant records.","scope boundary")
    require(r["success_measure"]=="Minutes from the first access request to confirmation of an accessible meeting location.","source metric")
    roles={x["title"]:x["id"] for x in m["roles"]}
    require(roles["Tenant"]=="tenant" and r["supporting_actor_mapping"]["tenant-fixture"]["role_id"]=="tenant","supporting tenant role missing")
    require([x["id"] for x in r["scenarios"]]==[x["id"] for x in m["scenarios"]],"scenario mismatch")
    results=[];negatives=[]
    for s,p in zip(r["scenarios"],m["scenarios"]):
        for d,st in zip(r["decision_mapping"],p["steps"]):
            require(st["id"]==d["local_step"] and st["pattern_ref"]=="pattern:"+d["pattern"] and st["role"]==roles[d["actor"]]
                    and st["scope"]==s["scope"] and st["needs"]==d["needs"],"source step mismatch")
        results.append(inspect(s))
        for label,mutate in [
            ("public request field",lambda x:x["public_projection"].update(request_refs=["REJECTED_FIELD_MARKER"])),
            ("notice leaks tenant",lambda x:x["steps"]["step-05"]["tenant_view"].update(tenant_ref="REJECTED_FIELD_MARKER")),
            ("notice includes replies",lambda x:x["steps"]["step-05"]["payload"].update(reply_refs=["REJECTED_FIELD_MARKER"])),
            ("foreign outage",lambda x:x["initial"]["outage"].update(scope="foreign")),
            ("wrong overlap",lambda x:x["steps"]["step-02"].update(overlap_end=0)),
            ("room too small",lambda x:x["recovery"]["reservation"].update(capacity=1)),
            ("changed meeting slot",lambda x:x["recovery"]["reservation"].update(start=0)),
            ("nonexclusive room",lambda x:x["recovery"]["calendar_review"].update(exclusive=False)),
            ("route too short",lambda x:x["recovery"]["route_record"].update(end=1)),
            ("route wrong room",lambda x:x["recovery"]["route_record"].update(room="foreign-room")),
            ("notice premature",lambda x:x["steps"]["step-05"].update(minute=1)),
            ("missing reply",lambda x:x["steps"]["step-06"]["reply_refs"].pop()),
            ("crossed tenant reply",lambda x:x["tenant_records"][0]["reply"].update(tenant_ref=x["tenant_records"][1]["request"]["tenant_ref"])),
            ("stale private update",lambda x:x["tenant_records"][0]["update"].update(reservation_ref=x["steps"]["step-03"]["ref"])),
            ("erased independent branch",lambda x:x["interruption"]["retained"].pop()),
            ("actual certification",lambda x:x["steps"]["step-04"].update(actual_certification=True)),
        ]:
            negatives.append(rejected(s,s["id"]+":"+label,mutate))
        negatives.append(rejected(s,s["id"]+":foreign notice",lambda x:None,lambda x:notice_projection(x,"foreign")))
        q=s["tenant_records"][0]["request"];q2=s["tenant_records"][1]["request"]
        negatives.append(rejected(s,s["id"]+":cross-tenant private lookup",lambda x:None,
                                  lambda x:tenant_projection(x,q["ref"],q2["tenant_ref"],q2["private_scope"])))
        negatives.append(rejected(s,s["id"]+":cross-scope private lookup",lambda x:None,
                                  lambda x:tenant_projection(x,q["ref"],q["tenant_ref"],"foreign")))
    negatives.append(rejected(r["scenarios"][0],"conflict not released",lambda x:x["recovery"]["conflict_release"].update(released=False)))
    negatives.append(rejected(r["scenarios"][1],"other booking erased",lambda x:x["recovery"]["calendar_review"]["other_active_reservations"].clear()))
    negatives.append(rejected(r["scenarios"][2],"withdrawn route reused",lambda x:x["recovery"]["route_record"].update(status="withdrawn")))
    print(json.dumps({"assignment":"R069","status":"pass","fixture_checks":CHECKS,"scenarios":len(results),"negative_cases_rejected":negatives,"native_effect":False,"results":results},indent=2))


if __name__=="__main__":
    main()
