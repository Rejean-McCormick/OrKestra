"""Static fictional evidence inspection; no owner execution, transport service or authorization."""
from pathlib import Path
from datetime import datetime
from copy import deepcopy
import json
import hashlib

BASE = Path(__file__).resolve().parent
STEPS = [f"step-{i:02}" for i in range(1, 7)]
ROLES = ["orderly", "receiving-clerk", "shift-coordinator", "orderly", "incoming-orderly", "receiving-clerk"]
PATTERNS = ["M39", "M26", "M11", "M27", "M31", "M53"]
GUARDS = [False, True, False, True, False, True]
NEEDS = [[], [STEPS[0]], [STEPS[0]], STEPS[1:3], [STEPS[3]], [STEPS[4]]]

class Rejected(ValueError):
    pass

def require(condition, message):
    if not condition:
        raise Rejected(message)

def read(name):
    return json.loads((BASE / name).read_text())

def resolve(ref, case, kind):
    require(set(ref) == {"path", "sha256"}, "exact raw pin required")
    path = (BASE / ref["path"]).resolve()
    require(path.parent == BASE / "fixtures" and path.suffix == ".json", "outside fixture scope")
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise Rejected("missing evidence") from exc
    require(hashlib.sha256(raw).hexdigest() == ref["sha256"], "raw digest mismatch")
    ob = json.loads(raw)
    require(ob["classification"] == "fictional_handoff_fixture" and ob["scope"] == case["scope"]
            and ob["trip_ref"] == case["trip_ref"] and ob["kind"] == kind, "foreign scope, trip or kind")
    return ob

def keys(ob, *fields):
    require(set(ob) == {"classification", "scope", "trip_ref", "kind", *fields}, "unexpected evidence fields")

def refs_ok(ob, **expected):
    require(all(ob.get(k) == v for k,v in expected.items()), "exact reference or field mismatch")

def pause_check(pause, initial, principal):
    keys(pause, "request", "last_stop", "status", "room_confirmation_requested", "recorded_by", "minute")
    refs_ok(pause, request=initial["original"], last_stop=initial["last_stop"], status="paused",
            room_confirmation_requested=True, recorded_by=principal)
    require(pause["minute"] >= 0, "invalid pause minute")

def destination_check(dest, initial, pause_ref, pause, principal):
    keys(dest, "request", "pause", "revision", "room", "arrival_contact", "confirmed_by", "minute", "withdrawn")
    refs_ok(dest, request=initial["original"], pause=pause_ref, revision=initial["current_destination_revision"],
            room=initial["destination"], arrival_contact=initial["arrival_contact"], confirmed_by=principal)
    require(dest["withdrawn"] is False and dest["minute"] >= pause["minute"], "withdrawn or untimely destination")

def cover_check(cover, initial, pause_ref, pause, principals):
    keys(cover, "request", "pause", "last_stop", "coordinator", "incoming", "accepted", "minute")
    refs_ok(cover, request=initial["original"], pause=pause_ref, last_stop=initial["last_stop"],
            coordinator=principals["shift-coordinator"], incoming=principals["incoming-orderly"])
    require(cover["accepted"] is True and cover["minute"] >= pause["minute"], "cover not accepted or untimely")
    # Deliberately no destination dependency: source D03 depends only on D01.

def handoff_check(hand, initial, refs, dest, cover, principals):
    keys(hand, "request", "pause", "destination", "cover", "room", "last_stop", "outgoing", "incoming", "acceptance", "minute")
    refs_ok(hand, request=initial["original"], pause=refs[0], destination=refs[1], cover=refs[2],
            room=initial["destination"], last_stop=initial["last_stop"], outgoing=principals["orderly"],
            incoming=principals["incoming-orderly"])
    require(hand["acceptance"] is True and hand["minute"] >= max(dest["minute"], cover["minute"]), "handoff not accepted after both branches")

def board_rows(trip, location, status):
    return [{"request_ref":trip,"location":location,"status":status}]

def duplicate_check(dup, initial, hand_ref, hand, trip):
    keys(dup, "original", "handoff", "duplicate_ref", "created_minute", "active_rows")
    refs_ok(dup, original=initial["original"], handoff=hand_ref)
    require(dup["duplicate_ref"] != trip and dup["created_minute"] >= hand["minute"], "duplicate identity/timing")
    require(dup["active_rows"] == board_rows(trip,initial["last_stop"],"paused") +
            board_rows(dup["duplicate_ref"],initial["last_stop"],"paused"), "duplicate not evidenced on active list")

def recovery_check(recovery, dup, dup_ref, hand_ref, initial, trip, principal):
    keys(recovery, "original", "duplicate", "duplicate_ref", "restored_handoff", "linked_to", "removed_from_active",
         "retained_history", "reviewed_by", "minute", "active_rows")
    refs_ok(recovery, original=initial["original"], duplicate=dup_ref, duplicate_ref=dup["duplicate_ref"],
            restored_handoff=hand_ref, linked_to=trip, removed_from_active=True, retained_history=True,
            reviewed_by=principal)
    require(recovery["minute"] >= dup["created_minute"] and recovery["active_rows"] == board_rows(trip, initial["last_stop"], "paused"),
            "duplicate still active, history lost or bad timing")

def continuation_check(cont, initial, hand_ref, hand, recovery_ref, recovery, trip, principal, duplicate_created=False):
    require(not duplicate_created or (recovery_ref is not None and recovery is not None), "duplicate must be reconciled before continuation")
    keys(cont, "request", "handoff", "restored_link", "from_stop", "destination", "accepted_by", "status", "minute",
         "active_rows", "arrival_requested")
    refs_ok(cont, request=initial["original"], handoff=hand_ref, restored_link=recovery_ref,
            from_stop=initial["last_stop"], destination=initial["destination"], accepted_by=principal,
            status="resumed", arrival_requested=True, active_rows=board_rows(trip, initial["last_stop"], "resumed"))
    require(cont["minute"] >= max(hand["minute"], recovery["minute"] if recovery else hand["minute"]), "continuation predates accepted evidence")

def arrival_check(arr, initial, cont_ref, cont, trip, principal):
    keys(arr, "request", "continuation", "room", "arrival_contact", "confirmed_by", "dated_receipt", "minute", "active_rows", "actual_arrival")
    refs_ok(arr, request=initial["original"], continuation=cont_ref, room=initial["destination"],
            arrival_contact=initial["arrival_contact"], confirmed_by=principal, actual_arrival=False,
            active_rows=board_rows(trip, initial["destination"], "completed"))
    require(arr["minute"] >= cont["minute"], "arrival predates continuation")
    try:
        timestamp = datetime.fromisoformat(arr["dated_receipt"].replace("Z","+00:00"))
    except (ValueError, AttributeError) as exc:
        raise Rejected("no dated receipt") from exc
    require(timestamp.tzinfo is not None and timestamp.minute == arr["minute"], "dated receipt inconsistent with fixture clock")

def projection(case, requester_scope, fixture_permission, rows):
    """Board fields only; caller must already have verified the fictional row evidence."""
    if requester_scope != case["scope"] or fixture_permission is not True:
        return []
    return [{"trip_ref":row["request_ref"],"location":row["location"],"status":row["status"]} for row in rows]

def creation_count(case, history, original, hand, initial, hand_ref, expected_duplicate_ref):
    require(history and history[0] == initial["original"], "missing original creation")
    require(history[1:] == ([expected_duplicate_ref] if expected_duplicate_ref else []), "missing or unexpected duplicate creation evidence")
    seen = {original["request_ref"]}
    for event in history[1:]:
        dup = resolve(event,case,"duplicate-open")
        duplicate_check(dup,initial,hand_ref,hand,case["trip_ref"])
        require(dup["duplicate_ref"] not in seen,"repeated creation event")
        seen.add(dup["duplicate_ref"])
    return len(seen)-1

def denied(fn, label):
    try:
        fn()
    except Rejected as exc:
        return {"check":label,"result":"rejected","reason":str(exc)}
    raise RuntimeError("negative fixture accepted: "+label)

def replay(case, foreign):
    i=case["initial"]; trip=case["trip_ref"]; principals=case["principals"]; e=case["evidence"]
    refs=[x["artifact"] for x in e]; intr=case["interruption"]; kind=intr["kind"]
    require(i["completed"]==[] and i["native_effect"] is False and len(e)==6, "invalid initial state")
    for j,entry in enumerate(e):
        refs_ok(entry,step=STEPS[j],scope=case["scope"],role=ROLES[j],principal=principals[ROLES[j]],source_guard=GUARDS[j])
    original=resolve(i["original"],case,"original-request")
    keys(original,"request_ref","destination","created_minute","actual_escort")
    refs_ok(original,request_ref=trip,actual_escort=False)
    require(original["destination"] != i["destination"],"destination did not change")
    pause=resolve(refs[0],case,"pause")
    pause_check(pause,i,principals["orderly"])
    require(pause["minute"]>=original["created_minute"],"pause predates request")
    dest=resolve(refs[1],case,"destination-confirmation"); cover=resolve(refs[2],case,"cover")
    hand=resolve(refs[3],case,"handoff")
    negatives=[]; completed={STEPS[0]}; dup=None; recovery=None; recovery_ref=None; dup_ref=None
    def add(step):
        require(set(NEEDS[STEPS.index(step)]) <= completed, "prerequisite not completed")
        completed.add(step)
    if kind=="declined-cover":
        destination_check(dest,i,refs[0],pause,principals["receiving-clerk"]);add(STEPS[1])
        refused=resolve(intr["rejected_artifact"],case,"cover")
        require(refused["accepted"] is False and refused["request"]==i["original"] and refused["pause"]==refs[0]
                and refused["last_stop"]==i["last_stop"] and refused["coordinator"]==principals["shift-coordinator"]
                and refused["minute"]<=cover["minute"],"no scoped cover refusal")
        negatives.append(denied(lambda:cover_check(refused,i,refs[0],pause,principals),"declined cover"))
        negatives.append(denied(lambda:add(STEPS[3]),"handoff without accepted cover"))
        require(set(intr["retained"])==completed and intr["before"]==STEPS[2] and intr["blocked"]==STEPS[2:]
                and intr["owner"]=="shift-coordinator" and intr["invalidated"]==[] and intr["recovery_artifact"]==refs[2],"cover branch interrupt mismatch")
        cover_check(cover,i,refs[0],pause,principals);add(STEPS[2])
    elif kind=="room-revision":
        # Verify the historic room in its own former revision, then invalidate only D02.
        old=resolve(intr["withdrawn_destination"],case,"destination-confirmation")
        require(old["withdrawn"] is False and old["revision"]==i["current_destination_revision"]-1
                and old["room"]!=i["destination"],"missing contrary prior room evidence")
        previous={**i,"current_destination_revision":old["revision"],"destination":old["room"],"arrival_contact":old["arrival_contact"]}
        destination_check(old,previous,refs[0],pause,principals["receiving-clerk"]);add(STEPS[1])
        cover_check(cover,i,refs[0],pause,principals);add(STEPS[2])
        withdrawal=resolve(intr["withdrawal"],case,"destination-withdrawal")
        keys(withdrawal,"request","pause","withdrawn_confirmation","replacement_confirmation","confirmed_by","minute")
        refs_ok(withdrawal,request=i["original"],pause=refs[0],withdrawn_confirmation=intr["withdrawn_destination"],replacement_confirmation=refs[1],confirmed_by=principals["receiving-clerk"])
        require(old["minute"]<=cover["minute"]<withdrawal["minute"]<dest["minute"],"cover does not span room revision")
        completed.remove(STEPS[1])
        stale=resolve(intr["rejected_artifact"],case,"handoff")
        require(stale["destination"]==intr["withdrawn_destination"] and stale["room"]==old["room"] and stale["cover"]==refs[2] and stale["minute"]>=withdrawal["minute"],
                "missing evidence of stale handoff proposal")
        negatives.append(denied(lambda:destination_check(old,i,refs[0],pause,principals["receiving-clerk"]),"withdrawn destination"))
        negatives.append(denied(lambda:handoff_check(stale,i,refs,dest,cover,principals),"stale room handoff"))
        negatives.append(denied(lambda:add(STEPS[3]),"handoff without current destination"))
        require(set(intr["retained"])==completed and intr["before"]==STEPS[3] and intr["blocked"]==STEPS[3:]
                and intr["owner"]=="orderly" and intr["invalidated"]==[STEPS[1]] and intr["recovery_artifact"]==refs[1],"room branch interrupt mismatch")
        destination_check(dest,i,refs[0],pause,principals["receiving-clerk"]);add(STEPS[1])
    else:
        require(kind=="duplicate","unknown interruption")
        destination_check(dest,i,refs[0],pause,principals["receiving-clerk"]);add(STEPS[1])
        cover_check(cover,i,refs[0],pause,principals);add(STEPS[2])
    handoff_check(hand,i,refs,dest,cover,principals);add(STEPS[3])
    cont=resolve(refs[4],case,"continuation")
    if kind=="duplicate":
        dup_ref=intr["rejected_artifact"];dup=resolve(dup_ref,case,"duplicate-open")
        duplicate_check(dup,i,refs[3],hand,trip)
        require(set(intr["retained"])==completed and intr["before"]==STEPS[4] and intr["blocked"]==STEPS[4:]
                and intr["owner"]=="shift-coordinator" and intr["invalidated"]==[],"duplicate interruption mismatch")
        negatives.append(denied(lambda:continuation_check({**cont,"request":dup_ref},i,refs[3],hand,None,None,trip,principals["incoming-orderly"]),"continue duplicate instead of original"))
        negatives.append(denied(lambda:continuation_check({**cont,"restored_link":None},i,refs[3],hand,None,None,trip,principals["incoming-orderly"],True),"unrestored handoff link"))
        recovery_ref=intr["recovery_artifact"];recovery=resolve(recovery_ref,case,"duplicate-recovery")
        recovery_check(recovery,dup,dup_ref,refs[3],i,trip,principals["shift-coordinator"])
        negatives.append(denied(lambda:recovery_check({**recovery,"active_rows":dup["active_rows"]},dup,dup_ref,refs[3],i,trip,principals["shift-coordinator"]),"duplicate remains active"))
        negatives.append(denied(lambda:recovery_check({**recovery,"restored_handoff":refs[0]},dup,dup_ref,refs[3],i,trip,principals["shift-coordinator"]),"wrong handoff restored"))
        negatives.append(denied(lambda:recovery_check({**recovery,"retained_history":False},dup,dup_ref,refs[3],i,trip,principals["shift-coordinator"]),"erased duplicate history"))
    continuation_check(cont,i,refs[3],hand,recovery_ref,recovery,trip,principals["incoming-orderly"],dup is not None);add(STEPS[4])
    arr=resolve(refs[5],case,"arrival")
    arrival_check(arr,i,refs[4],cont,trip,principals["receiving-clerk"]);add(STEPS[5])
    duplicates=creation_count(case,case["creation_history"],original,hand,i,refs[3],dup_ref)
    active_duplicates=sum(row["request_ref"]!=trip for row in arr["active_rows"])
    completed_trips=sum(row["status"]=="completed" for row in arr["active_rows"])
    board=projection(case,case["scope"],True,arr["active_rows"]);expected=case["expected"]
    require(completed==set(expected["completed"]) and duplicates==expected["duplicate_requests_created"]
            and active_duplicates==expected["active_duplicates_final"] and completed_trips==expected["completed_trips"]
            and board==expected["board"] and expected["native_effect"] is False,"final result mismatch")
    require(projection(case,foreign["scope"],True,arr["active_rows"])==expected["public_or_foreign_board"]==[]
            and projection(case,case["scope"],False,arr["active_rows"])==[]
            and projection(case,case["scope"],True,[{**arr["active_rows"][0],"arrival_contact":"PRIVATE","principal":"PRIVATE"}])==board
            and set(board[0])=={"trip_ref","location","status"},"board projection leaked")
    negatives.append(denied(lambda:resolve(foreign["initial"]["original"],case,"original-request"),"foreign original (display label may match)"))
    negatives.append(denied(lambda:resolve({**refs[3],"sha256":"0"*64},case,"handoff"),"invalid raw digest"))
    for label, altered in [("wrong room",{**dest,"room":"wrong"}),("withdrawn confirmation",{**dest,"withdrawn":True}),("wrong contact",{**dest,"arrival_contact":"wrong"}),("wrong room revision",{**dest,"revision":0})]:
        negatives.append(denied(lambda:destination_check(altered,i,refs[0],pause,principals["receiving-clerk"]),label))
    for label,altered in [("cover not accepted",{**cover,"accepted":False}),("wrong last stop",{**cover,"last_stop":"wrong"}),("wrong assignee",{**cover,"incoming":foreign["principals"]["incoming-orderly"]})]:
        negatives.append(denied(lambda:cover_check(altered,i,refs[0],pause,principals),label))
    for label,altered in [("handoff right branch missing",{**hand,"cover":None}),("handoff left branch missing",{**hand,"destination":None}),("handoff refused",{**hand,"acceptance":False})]:
        negatives.append(denied(lambda:handoff_check(altered,i,refs,dest,cover,principals),label))
    for label,altered in [("continuation wrong original",{**cont,"request":refs[3]}),("wrong starting stop",{**cont,"from_stop":"wrong"}),("foreign incoming",{**cont,"accepted_by":foreign["principals"]["incoming-orderly"]})]:
        negatives.append(denied(lambda:continuation_check(altered,i,refs[3],hand,recovery_ref,recovery,trip,principals["incoming-orderly"],dup is not None),label))
    for label,altered in [("two completed rows",{**arr,"active_rows":arr["active_rows"]*2}),("foreign arrival",{**arr,"confirmed_by":foreign["principals"]["receiving-clerk"]}),("wrong arrival room",{**arr,"room":"wrong"}),("undated arrival",{**arr,"dated_receipt":"missing"}),("actual arrival forbidden",{**arr,"actual_arrival":True})]:
        negatives.append(denied(lambda:arrival_check(altered,i,refs[4],cont,trip,principals["receiving-clerk"]),label))
    negatives.append(denied(lambda:creation_count(case,[],original,hand,i,refs[3],dup_ref),"missing original creation history"))
    if dup_ref: negatives.append(denied(lambda:creation_count(case,[i["original"]],original,hand,i,refs[3],dup_ref),"historical duplicate hidden"))
    return {"id":case["id"],"retained_at_interruption":intr["retained"],"invalidated":intr["invalidated"],"blocked_at_interruption":intr["blocked"],
            "final_completed":STEPS,"duplicate_requests_created":duplicates,"active_duplicates_final":active_duplicates,"completed_trips":completed_trips,
            "authorized_fictional_board":board,"public_and_foreign_board":[],"negative_checks":negatives,"native_effect":False}

def main():
    r=read("replay.json");pack=read("pack.json"); mapping=r["decision_mapping"]
    require(len(mapping)==6 and r["native_effect"] is False and r["source_exception"]["pattern"]=="M41","mapping")
    for j,item in enumerate(mapping):
        refs_ok(item,native_decision=f"D{j+1:02}",local_step=STEPS[j],pattern=PATTERNS[j],source_guard=GUARDS[j],needs=NEEDS[j])
    cases=r["scenarios"];scenarios=pack["models"][0]["scenarios"]
    require(len(cases)==len(scenarios)==3 and len({c["scope"] for c in cases})==3,"scenario boundary")
    results=[]
    for j,(case,scenario) in enumerate(zip(cases,scenarios)):
        require(case["id"]==scenario["id"] and len(scenario["steps"])==6 and scenario["interruption"]["before"]==case["interruption"]["before"],"pack/replay mismatch")
        for n,s in enumerate(scenario["steps"]):
            refs_ok(s,id=STEPS[n],role=ROLES[n],pattern_ref="pattern:"+PATTERNS[n],scope=case["scope"],needs=NEEDS[n])
        results.append(replay(case,cases[(j+2)%3]))
    print(json.dumps({"result":"passed","positive_scenarios":len(results),"negative_checks":sum(len(c["negative_checks"]) for c in results),
                      "cases":results,"native_qualification":False},indent=2))

if __name__=="__main__":
    main()
