"""Read-only R034-specific fictional evidence assertions, not an owner runtime or photo inspector."""
import copy
import datetime
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).parent
STEPS = tuple(f"step-{n:02}" for n in range(1, 7))
ROUTE_FIELDS = {"ref", "revision", "street_entrance", "doorway", "lift", "corridor", "room"}
NOTICE_FIELDS = {"fictional", "meeting", "event_date", "audience", "venue", "room", "route", "entrance_scene", "access_contact", "decision_ref", "disclosure_summary"}
SCENE_FIELDS = {"fictional", "scope", "route_ref", "route_revision", "image_ref", "scene_revision", "description", "visible_elements", "contains_attendee_details", "captured_on", "sha256"}
CONTACT_FIELDS = {"ref", "revision", "label", "audience", "destination", "scope", "request_content_public"}
ROUTE_RECORD = ROUTE_FIELDS | {"venue_id", "venue", "observed_on", "event_date", "observed_step_free", "available_for_event"}
GUARDS = {"step-02", "step-03", "step-04", "step-06"}
QUESTIONS = {"entrance", "doorway", "lift", "room", "contact"}


def day(value):
    return datetime.date.fromisoformat(value)


def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def eligible(row):
    return row["observed_step_free"] is True and row["available_for_event"] is True


def route_matches(row, brief):
    return (set(row)==ROUTE_RECORD and type(row["revision"]) is int and row["revision"]>=1 and
            all(isinstance(row[k],str) and row[k] for k in ROUTE_RECORD-{"revision","observed_step_free","available_for_event"}) and
            row["event_date"]==brief["event_date"] and day(row["observed_on"])<=day(brief["event_date"]) and
            type(row["observed_step_free"]) is bool and type(row["available_for_event"]) is bool)


def scene_clean(scene, scope, chosen):
    return (set(scene)==SCENE_FIELDS and scene["fictional"] is True and scene["scope"]==scope and
            scene["route_ref"]==chosen["ref"] and scene["route_revision"]==chosen["revision"] and
            type(scene["scene_revision"]) is int and scene["scene_revision"]>=1 and
            scene["description"]=="Synthetic entrance-view surrogate, not a photo or pixel-level assessment." and
            scene["visible_elements"]==["street entrance","doorway","room direction sign"] and
            scene["contains_attendee_details"] is False and day(scene["captured_on"])>=day(chosen["observed_on"]) and day(scene["captured_on"])<=day(chosen["event_date"]) and
            scene["sha256"]==digest({k:v for k,v in scene.items() if k!="sha256"}))


def review_scene(review, scene):
    return review=={"scene_ref":scene["image_ref"],"scene_sha256":scene["sha256"],"reviewer":"access-coordinator","preview_reviewed":True,"attendee_details_absent":True}


def contact_ok(contact, scope, audience):
    return (set(contact)==CONTACT_FIELDS and contact["scope"]==scope and contact["audience"]==audience and
            contact["label"]=="Private access questions — access coordinator" and
            bool(contact["ref"]) and type(contact["revision"]) is int and contact["revision"]>=1 and contact["destination"]=="private-access-request-inbox" and
            contact["request_content_public"] is False)


def notice_matches(notice, brief, chosen, scene, contact, decision):
    """A candidate projection must match known fixture records exactly, including nested allowlists."""
    expected={"fictional":True,"meeting":brief["meeting"],"event_date":brief["event_date"],"audience":brief["audience"],
        "venue":chosen["venue"],"room":chosen["room"],"route":{k:chosen[k] for k in ROUTE_FIELDS},
        "entrance_scene":{"ref":scene["image_ref"],"sha256":scene["sha256"],"alt_text":"Entrance doorway and room direction sign"},
        "access_contact":{k:contact[k] for k in ("ref","revision","label")},
        "decision_ref":decision["ref"],"disclosure_summary":"Organizer declared a volunteer connection; independent chair made the room choice."}
    return set(notice)==NOTICE_FIELDS and notice==expected


def unanswered(walkthrough, notice):
    """Count missing, duplicate, unanswered or incorrect responses to the fixed five questions."""
    r=notice["route"]
    expected={"entrance":r["street_entrance"],"doorway":r["doorway"],"lift":r["lift"],
              "room":r["corridor"]+" → "+r["room"],"contact":notice["access_contact"]["label"]}
    return sum(1 for key in QUESTIONS if len([item for item in walkthrough if item.get("id")==key])!=1 or
               not any(item.get("id")==key and bool(item.get("question")) and item.get("expected")==expected[key] and
                       item.get("observed")==expected[key] for item in walkthrough))


def check_fixture(scenario, f, recovered):
    """Inspect only documented step records and localized recovery for this role."""
    done=[]
    scope=f["scope"]; init=f["initial"]; ev=f["evidence"]; brief=init["brief"]
    disclosure=ev["step-02"]["body"]["disclosure"]
    initial_routes=ev["step-03"]["body"]["routes"]
    routes=copy.deepcopy(initial_routes)
    decision=ev["step-04"]["body"]["decision"]
    initial_scene=init["route_scene"]; scene=initial_scene
    initial_contact=init["contact"]; contact=initial_contact
    recovery=f["interruption"]["recovery_evidence"]
    kind={"original":"photo","transfer":"contact","correction":"revision"}[f["scenario"]]
    valid_recovery=(recovered and recovery.get("fictional") is True and recovery.get("scope")==scope and
                    recovery.get("version")=="fixture-v2" and recovery.get("kind")==kind)
    if valid_recovery and kind=="revision":
        corrected=recovery.get("corrected_route",{})
        valid_recovery=(len(routes)==2 and recovery.get("reviewed_by")=="access-coordinator" and recovery.get("affected_route")==routes[1]["ref"] and
                        recovery.get("old_revision")==routes[1]["revision"] and recovery.get("unaffected_route")==routes[0] and
                        route_matches(corrected,brief) and corrected["ref"]==routes[1]["ref"] and corrected["venue_id"]==routes[1]["venue_id"] and
                        corrected["revision"]==routes[1]["revision"]+1 and day(corrected["observed_on"])>day(routes[1]["observed_on"]) and
                        corrected["available_for_event"] is False and corrected["observed_step_free"] is False and
                        corrected["lift"]=="Lift closed on meeting date" and bool(recovery.get("closure_ref")))
        if valid_recovery: routes[1]=corrected
    chosen=next((q for q in routes if q["ref"]==decision["chosen_route_ref"] and q["revision"]==decision["chosen_revision"]),None)
    if valid_recovery and kind=="photo":
        replacement=recovery.get("replacement_scene",{})
        valid_recovery=(chosen is not None and recovery.get("reviewed_by")=="access-coordinator" and
                        recovery.get("affected_route")==chosen["ref"] and initial_scene["contains_attendee_details"] is True and
                        "sign-in sheet" in initial_scene["visible_elements"] and initial_scene["sha256"]==digest({k:v for k,v in initial_scene.items() if k!="sha256"}) and
                        recovery.get("old_scene_sha256")==initial_scene["sha256"] and scene_clean(replacement,scope,chosen) and
                        replacement["scene_revision"]==initial_scene["scene_revision"]+1 and replacement["image_ref"]!=initial_scene["image_ref"] and
                        replacement["sha256"]!=initial_scene["sha256"] and day(replacement["captured_on"])>day(initial_scene["captured_on"]) and
                        review_scene(recovery["review"],replacement))
        if valid_recovery: scene=replacement
    if valid_recovery and kind=="contact":
        replacement=recovery.get("corrected_contact",{})
        valid_recovery=(recovery.get("reviewed_by")=="forum-chair" and recovery.get("private_endpoint_verified") is True and
                        initial_contact["destination"]=="public-group" and initial_contact["request_content_public"] is True and
                        recovery.get("old_contact")==initial_contact and contact_ok(replacement,scope,brief["audience"]) and
                        replacement["ref"]==initial_contact["ref"] and replacement["revision"]==initial_contact["revision"]+1)
        if valid_recovery: contact=replacement
    for st in scenario["steps"]:
        sid=st["id"]; record=ev[sid]; body=record["body"]
        if not set(st["needs"])<=set(done):continue
        if (record.get("fictional") is not True or record.get("scope")!=scope or record.get("version")!="fixture-v1" or
            record.get("actor")!=st["role"] or record.get("step")!=sid or st["scope"]!=scope):continue
        if sid in GUARDS and body.get("guard_reviewed") is not True:continue
        if sid==f["interruption"]["before"] and not valid_recovery:continue
        valid=False
        if sid=="step-01":
            valid=(body["brief"]==brief and brief["requirements"]==["step-free-route","private-access-questions"] and
                   brief["audience"] in {"public-candidate","members-only-candidate"})
        elif sid=="step-02":
            valid=(disclosure["brief_ref"]==brief["ref"] and disclosure["declared_by"]=="municipal-councillor" and
                   disclosure["venue_connection"]==init["affiliated_venue"] and disclosure["venue_connection"] in init["venue_ids"] and
                   disclosure["relationship"]=="volunteer" and disclosure["handoff_to"]=="forum-chair" and
                   disclosure["chair_acknowledged"] is True and disclosure["councillor_recused_from_choice"] is True and
                   disclosure["chair_has_venue_connection"] is False and
                   disclosure["chair_ref"]!=disclosure["organizer_ref"] and day(disclosure["date"])<=day(brief["event_date"]))
        elif sid=="step-03":
            valid=(len(initial_routes)==2 and [q["venue_id"] for q in initial_routes]==init["venue_ids"] and
                   len({q["ref"] for q in initial_routes})==2 and all(route_matches(q,brief) and q["revision"]==1 for q in initial_routes))
        elif sid=="step-04":
            comparisons=decision["comparison"]
            valid=(chosen is not None and eligible(chosen) and decision["brief_ref"]==brief["ref"] and
                   decision["decider"]=="forum-chair" and decision["decider_ref"]==disclosure["chair_ref"] and
                   decision["decider_ref"]!=disclosure["organizer_ref"] and decision["independent"] is True and
                   decision["chair_acknowledged"] is True and decision["disclosure_ref"]==disclosure["ref"] and
                   day(disclosure["date"])<=day(decision["date"])<=day(brief["event_date"]) and
                   len(comparisons)==2 and all(
                     (row["route_ref"],row["revision"],row["eligible"])==(q["ref"],q["revision"],eligible(q)) and
                     bool(row["reason"]) and day(q["observed_on"])<=day(decision["date"])
                     for row,q in zip(comparisons,routes)))
        elif sid=="step-05":
            # Contact-ref draft in the member rehearsal stays unapproved until D06 checks the correction.
            draft_contact=initial_contact if kind=="contact" else contact
            valid=(chosen is not None and scene_clean(scene,scope,chosen) and review_scene(body["photo_review"],scene) and
                   notice_matches(body["invitation"],brief,chosen,scene,draft_contact,decision))
        elif sid=="step-06":
            test=body["contact_test"]
            valid=(chosen is not None and contact_ok(contact,scope,brief["audience"]) and
                   test=={"scope":scope,"ref":contact["ref"],"revision":contact["revision"],"destination":contact["destination"],
                          "audience":contact["audience"],"resolved":True,"actual_message_sent":False} and
                   notice_matches(body["invitation"],brief,chosen,scene,contact,decision) and
                   (kind!="contact" or recovery.get("corrected_invitation")==body["invitation"]) and
                   body["publication_authorized"] is False and unanswered(body["walkthrough"],body["invitation"])==0)
        if valid:done.append(sid)
    retained=f["interruption"]["retained_independent_evidence"]
    independent_ok=(retained["disclosure"]==disclosure and retained["unaffected_route"] in initial_routes and
                    retained["unaffected_route"] in routes)
    return {"completed":done,"blocked":[s for s in STEPS if s not in done],"independent_retained":independent_ok,
            "native_effect":False,"publication_authorized":False}


def main():
    pack=json.loads((ROOT/"pack.json").read_text()); replay=json.loads((ROOT/"replay.json").read_text())
    scenarios={s["id"]:s for s in pack["models"][0]["scenarios"]}
    count=0
    def check(condition):
        nonlocal count
        if not condition:raise AssertionError(f"R034 assertion group {count+1} failed")
        count+=1
    def negative(s,f,transform,blocked):
        bad=copy.deepcopy(f);transform(bad);result=check_fixture(s,bad,True)
        check(blocked in result["blocked"] and "step-06" in result["blocked"])
    check(set(scenarios)=={"original","transfer","correction"})
    check(len({f["scope"] for f in replay["scenarios"]})==3)
    check(replay["projection"]["public_release_authorized"] is False)
    for f in replay["scenarios"]:
        s=scenarios[f["scenario"]]
        check([st["id"] for st in s["steps"]]==list(STEPS))
        check({x["local_step"] for x in replay["decision_mapping"] if x["source_guard"]}==GUARDS)
        before=check_fixture(s,f,False);after=check_fixture(s,f,True)
        check(before["completed"]==f["expected_before_recovery"]["completed"] and before["blocked"]==f["expected_before_recovery"]["blocked"])
        check(after["completed"]==f["expected_after_recovery"]["completed"] and after["blocked"]==[])
        check(set(before["completed"])<=set(after["completed"]) and before["independent_retained"] and after["independent_retained"])
        check(not after["publication_authorized"] and not after["native_effect"])
        notice=f["evidence"]["step-06"]["body"]["invitation"]
        check(notice["route"]["ref"]==f["expected_after_recovery"]["chosen_route_ref"] and notice["route"]["revision"]==f["expected_after_recovery"]["chosen_revision"])
        check(len(f["evidence"]["step-06"]["body"]["walkthrough"])==f["expected_after_recovery"]["question_count"])
        # No eligible invitation means the source measure is unavailable, not zero.
        if f["scenario"]=="transfer":
            check(unanswered(f["before_walkthrough"],notice)==f["expected_before_recovery"]["unanswered_questions"]==1)
        else:
            check(f["before_walkthrough"] is None and f["expected_before_recovery"]["unanswered_questions"] is None)
        check(unanswered(f["evidence"]["step-06"]["body"]["walkthrough"],notice)==f["expected_after_recovery"]["unanswered_questions"])
        target=f["interruption"]["before"]
        for key,value in [("scope","fiction-other"),("version","stale"),("actor","resident"),("fictional",False)]:
            negative(s,f,lambda x,k=key,v=value:x["evidence"][target].update({k:v}),target)
        for key,value in [("scope","fiction-other"),("version","stale"),("fictional",False),("kind","other")]:
            negative(s,f,lambda x,k=key,v=value:x["interruption"]["recovery_evidence"].update({k:v}),target)
        for g in sorted(GUARDS):
            negative(s,f,lambda x,k=g:x["evidence"][k]["body"].update(guard_reviewed=False),g)
        negative(s,f,lambda x:x["evidence"]["step-02"]["body"]["disclosure"].update(chair_acknowledged=False),"step-02")
        negative(s,f,lambda x:x["evidence"]["step-02"]["body"]["disclosure"].update(councillor_recused_from_choice=False),"step-02")
        negative(s,f,lambda x:x["evidence"]["step-02"]["body"]["disclosure"].update(chair_has_venue_connection=True),"step-02")
        negative(s,f,lambda x:x["evidence"]["step-04"]["body"]["decision"].update(decider="municipal-councillor"),"step-04")
        negative(s,f,lambda x:x["evidence"]["step-04"]["body"]["decision"].update(decider_ref=x["evidence"]["step-02"]["body"]["disclosure"]["organizer_ref"]),"step-04")
        negative(s,f,lambda x:x["evidence"]["step-04"]["body"]["decision"]["comparison"].pop(),"step-04")
        negative(s,f,lambda x:x["evidence"]["step-03"]["body"]["routes"].pop(),"step-03")
        negative(s,f,lambda x:x["evidence"]["step-05"]["body"]["invitation"].update(individual_access_requests=["FICTIONAL"]),"step-05")
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"]["invitation"]["route"].update(sign_in_sheet="FICTIONAL"),"step-06")
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"]["contact_test"].update(resolved=False),"step-06")
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"]["contact_test"].update(scope="fiction-other"),"step-06")
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"]["contact_test"].update(actual_message_sent=True),"step-06")
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"]["walkthrough"][0].update(observed=None),"step-06")
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"]["walkthrough"].append(copy.deepcopy(x["evidence"]["step-06"]["body"]["walkthrough"][0])),"step-06")
        negative(s,f,lambda x:x["evidence"]["step-06"]["body"].update(publication_authorized=True),"step-06")
        other=next(y for y in replay["scenarios"] if y["scope"]!=f["scope"])
        negative(s,f,lambda x:x["evidence"].update({"step-02":copy.deepcopy(other["evidence"]["step-02"])}),"step-02")
        if f["scenario"]=="original":
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"]["replacement_scene"].update(contains_attendee_details=True),target)
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"]["replacement_scene"]["visible_elements"].append("sign-in sheet"),target)
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"]["review"].update(preview_reviewed=False),target)
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"].update(old_scene_sha256="0"*64),target)
        elif f["scenario"]=="transfer":
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"]["corrected_contact"].update(audience="public-candidate"),target)
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"]["corrected_contact"].update(request_content_public=True),target)
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"]["corrected_contact"].update(revision=1),target)
        else:
            negative(s,f,lambda x:x["interruption"]["recovery_evidence"]["corrected_route"].update(revision=1),target)
            negative(s,f,lambda x:x["evidence"]["step-04"]["body"]["decision"]["comparison"][1].update(revision=1),target)
            negative(s,f,lambda x:x["evidence"]["step-04"]["body"]["decision"].update(chosen_route_ref=x["evidence"]["step-03"]["body"]["routes"][1]["ref"],chosen_revision=2),target)
    original=replay["scenarios"][0]; pr=replay["projection_review"]
    brief=original["initial"]["brief"]; decision=original["evidence"]["step-04"]["body"]["decision"]
    chosen=original["evidence"]["step-03"]["body"]["routes"][1]
    scene=original["interruption"]["recovery_evidence"]["replacement_scene"]; contact=original["initial"]["contact"]
    def review(candidate,scope,version):
        return (set(candidate)=={"scope","version","payload"} and candidate["scope"]==scope and candidate["version"]==version and
                notice_matches(candidate["payload"],brief,chosen,scene,contact,decision))
    check(not review(pr["initial_candidate"],pr["scope"],"notice-v1"))
    check(review(pr["revised_candidate"],pr["scope"],"notice-v2"))
    check(not review(pr["revised_candidate"],"fiction-coop","notice-v2"))
    check(not review(pr["revised_candidate"],pr["scope"],"notice-v1"))
    check(unanswered(original["evidence"]["step-06"]["body"]["walkthrough"],pr["revised_candidate"]["payload"])==0)
    check(not pr["public_release_authorized"] and not pr["native_effect"])
    print(json.dumps({"assignment":"R034","fixture_checks":count,"main_scenarios":len(scenarios),"notice_review_scenarios":1,"status":"pass","native_effect":False}))


if __name__=="__main__":
    main()
