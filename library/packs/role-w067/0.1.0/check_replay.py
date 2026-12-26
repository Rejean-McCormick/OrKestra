"""Finite, read-only service-visit evidence assertions; not an access controller,
schedule engine, electrical work guide, native executor or authenticator."""
import copy
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECKS = 0


def require(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise ValueError(message)


def digest(record):
    return hashlib.sha256(json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


BASE = set("ref scope actor minute fictional".split())
FIELDS = {
    "booking": "room_ref date available_start available_end request_ref",
    "designation": "host_ref host_label booking_ref room_ref date authority",
    "recipient": "recipient_ref recipient_role request_ref room_ref",
    "centre_ack": "appointment_ref request_ref room_ref host_ref date start_minute end_minute accepted",
    "request": "room_ref deadline_minute date signing_role signing_contact_ref service_kind",
    "proposal": "request_ref room_ref booking_ref start_minute end_minute date status",
    "window": "request_ref booking_ref room_ref host_ref host_label designation_ref available_start available_end date meeting_point_ref accepted",
    "appointment": "request_ref booking_ref room_ref proposal_ref host_window_ref host_ref host_label date start_minute end_minute status centre_acceptance_ref supersedes",
    "interruption": "appointment_ref before withdrawn_window_ref withdrawn_host_ref reason affected retained status",
    "withdrawal": "appointment_ref host_window_ref booking_ref status reason no_admission",
    "refusal": "appointment_ref room_ref offered_host_ref reason admission_confirmed status",
    "host_ack": "host_ref designation_ref request_ref booking_ref room_ref date start_minute end_minute accepted",
    "visitor_ack": "appointment_ref request_ref room_ref date start_minute end_minute accepted",
    "admission": "appointment_ref request_ref booking_ref room_ref host_ref designation_ref date confirmed",
    "report": "appointment_ref request_ref room_ref date classification summary technical_work_authorized",
    "attendance": "appointment_ref request_ref booking_ref room_ref host_ref date admission_ref admission_minute departure_minute report_ref report_sha256",
    "receipt": "appointment_ref request_ref booking_ref room_ref date attendance_ref report_ref report_sha256 signing_contact_ref signature_ref attendance_accepted report_received technical_acceptance",
}


def record(e, kind, scope, actor, additional=()):
    # Closed field sets for these specific synthetic messages. No entry credential
    # fields, attachments containing arbitrary documents, or extra private payloads.
    require(set(e) == BASE | set(FIELDS[kind].split()) | set(additional), "unexpected field in " + kind)
    require(e["scope"] == scope and e["actor"] == actor and e["fictional"] is True
            and type(e["minute"]) is int and 0 <= e["minute"] < 1440 and bool(e["ref"]),
            "record scope, actor, time or classification mismatch: " + kind)


def matching(e, **expected):
    require(all(e.get(k) == v for k, v in expected.items()), "record mismatch: " + str(e.get("ref")))


def check_window(booking, proposal, window, designation, request, scope, room, date):
    matching(booking, room_ref=room, date=date, request_ref=request["ref"])
    matching(proposal, request_ref=request["ref"], room_ref=room, booking_ref=booking["ref"], date=date, status="provisional")
    matching(designation, room_ref=room, booking_ref=booking["ref"], date=date, authority="host-for-booking-fixture-only")
    matching(window, request_ref=request["ref"], booking_ref=booking["ref"], room_ref=room, date=date,
             host_ref=designation["host_ref"], host_label=designation["host_label"], designation_ref=designation["ref"], accepted=True)
    require(window["meeting_point_ref"] == request["ref"].removesuffix("-request")+"-agreed-meeting-point",
            "meeting point not scoped to request")
    require(proposal["end_minute"] - proposal["start_minute"] == 30, "slot not 30 minutes")
    require(booking["available_start"] <= proposal["start_minute"] < proposal["end_minute"]
            <= booking["available_end"] and proposal["end_minute"] < request["deadline_minute"],
            "booking does not cover visit before deadline")
    require(window["available_start"] <= proposal["start_minute"] < proposal["end_minute"]
            <= window["available_end"], "host does not cover complete visit")
    require(booking["minute"] <= proposal["minute"] and designation["minute"] <= window["minute"]
            and proposal["minute"] < proposal["start_minute"] and window["minute"] <= proposal["start_minute"],
            "booking or host confirmation too late")


def check_appointment(a, ack, proposal, window, booking, request, room, date):
    matching(a, request_ref=request["ref"], booking_ref=booking["ref"], room_ref=room,
             proposal_ref=proposal["ref"], host_window_ref=window["ref"], host_ref=window["host_ref"],
             host_label=window["host_label"], date=date, start_minute=proposal["start_minute"],
             end_minute=proposal["end_minute"], status="accepted-fixture", centre_acceptance_ref=ack["ref"])
    matching(ack, appointment_ref=a["ref"], request_ref=request["ref"], room_ref=room, host_ref=window["host_ref"],
             date=date, start_minute=a["start_minute"], end_minute=a["end_minute"], accepted=True)
    require(max(proposal["minute"], window["minute"]) <= a["minute"] == ack["minute"] < a["start_minute"],
            "appointment acceptance absent or late")


def projection(s, requested_scope, recipient_role):
    require(requested_scope == s["scope"] and recipient_role == "centre-review-fixture", "projection denied")
    value = s["public_projection"]
    expected = {"scope": requested_scope,"case_ref":s["steps"]["step-01"]["ref"],
                "state":"attendance-and-report-received-fixture",
                "admission_delay_minutes":s["admission"]["minute"]-s["recovery"]["appointment"]["start_minute"],
                "original_schedule_delay_minutes":s["admission"]["minute"]-s["steps"]["step-04"]["start_minute"],
                "technical_acceptance":False}
    require(value == expected and not (set(value) & set(s["private_fields"])), "private or wrong projection")
    return value


def inspect(s):
    scope, room, date = (s[k] for k in ("scope", "room_ref", "date"))
    require(s["classification"] == "fictional_simulation" and s["native_effect"] is False, "not fictional")
    init, steps, exc, rec = (s[k] for k in ("initial", "steps", "interruption", "recovery"))
    book, designation, recipient, ack = (init[k] for k in ("booking", "host_designation", "report_recipient", "centre_acceptance"))
    req, prop, window, a1, att, receipt = (steps["step-%02d"%i] for i in range(1, 7))
    admission, report = s["admission"], s["report_attachment"]
    required = [(book,"booking","facility-owner-fixture"),(designation,"designation","facility-owner-fixture"),
                (recipient,"recipient","facility-owner-fixture"),(ack,"centre_ack","centre-coordinator"),
                (req,"request","electrician"),(prop,"proposal","electrician"),(window,"window","caretaker"),
                (a1,"appointment","electrician"),(exc,"interruption","centre-coordinator"),
                (rec["withdrawal"],"withdrawal","centre-coordinator"),(rec["designation"],"designation","facility-owner-fixture"),
                (rec["host_window"],"window","caretaker",("supersedes",)),(rec["host_acceptance"],"host_ack","authorized-host-fixture"),
                (rec["appointment"],"appointment","electrician"),(rec["centre_acceptance"],"centre_ack","centre-coordinator"),
                (rec["visitor_acceptance"],"visitor_ack","electrician"),(admission,"admission","authorized-host-fixture"),
                (report,"report","electrician"),(att,"attendance","electrician"),(receipt,"receipt","centre-coordinator")]
    if "booking" in rec:
        required.extend([(rec["booking"],"booking","facility-owner-fixture",("supersedes",)),
                         (rec["proposal"],"proposal","electrician",("supersedes",))])
    if "refusal" in rec:
        required.append((rec["refusal"],"refusal","centre-coordinator"))
    require(len({e[0]["ref"] for e in required}) == len(required), "duplicate evidence reference")
    for e,k,actor,*extra in required:
        record(e,k,scope,actor,extra[0] if extra else ())
    require(set(rec) == {"withdrawal","designation","host_window","host_acceptance","appointment","centre_acceptance","visitor_acceptance"}
            | ({"booking","proposal"} if s["id"] == "transfer" else set())
            | ({"refusal"} if s["id"] == "correction" else set()), "unexpected or missing recovery record")
    matching(req, room_ref=room,date=date,signing_role="centre-coordinator",service_kind="documentary-service-visit")
    matching(recipient, room_ref=room,request_ref=req["ref"],recipient_ref=req["signing_contact_ref"],recipient_role="centre-coordinator")
    require(recipient["minute"] <= req["minute"] < prop["minute"] and req["minute"] < window["minute"],
            "request not confirmed before planning")
    check_window(book,prop,window,designation,req,scope,room,date)
    check_appointment(a1,ack,prop,window,book,req,room,date)
    require(a1["supersedes"] is None, "initial appointment is not first")
    matching(exc, before="step-05",appointment_ref=a1["ref"],withdrawn_window_ref=window["ref"],
             withdrawn_host_ref=designation["host_ref"],status="held",
             reason="coverage-unavailable-substitute-refused" if s["id"]=="correction" else "coverage-unavailable")
    withdrawal=rec["withdrawal"]
    matching(withdrawal,appointment_ref=a1["ref"],host_window_ref=window["ref"],booking_ref=book["ref"],
             status="withdrawn-inactive",reason="coverage-unavailable",no_admission=True)
    require(a1["minute"] < exc["minute"] < withdrawal["minute"] < a1["start_minute"],
            "original acceptance not withdrawn before scheduled arrival")
    if s["id"] == "transfer":
        b2,p2=rec["booking"],rec["proposal"]
        matching(b2,supersedes=book["ref"])
        matching(p2,supersedes=prop["ref"])
        require(b2["ref"] != book["ref"] and p2["ref"] != prop["ref"] and p2["start_minute"] > prop["start_minute"]
                and withdrawal["minute"] < b2["minute"] <= p2["minute"], "rescheduling did not replace stale slot")
        retained, affected = ["step-01"], ["step-02","step-03","step-04"]
    else:
        b2,p2=book,prop
        retained, affected = ["step-01","step-02"], ["step-03","step-04"]
    require(exc["retained"] == retained and exc["affected"] == affected, "independent planning incorrectly erased")
    d2,w2,hack,a2,cack,vack=(rec[k] for k in ("designation","host_window","host_acceptance","appointment","centre_acceptance","visitor_acceptance"))
    require(d2["host_ref"] != designation["host_ref"] and d2["ref"] != designation["ref"]
            and d2["host_label"] != designation["host_label"] and withdrawal["minute"] < d2["minute"],
            "replacement host not independently designated")
    matching(w2,supersedes=window["ref"])
    require(w2["ref"] != window["ref"], "stale host coverage")
    check_window(b2,p2,w2,d2,req,scope,room,date)
    matching(hack,host_ref=d2["host_ref"],designation_ref=d2["ref"],request_ref=req["ref"],booking_ref=b2["ref"],
             room_ref=room,date=date,start_minute=p2["start_minute"],end_minute=p2["end_minute"],accepted=True)
    require(d2["minute"] <= w2["minute"] == hack["minute"] <= a2["minute"], "replacement has not accepted")
    if s["id"] == "correction":
        refused=rec["refusal"]
        matching(refused,appointment_ref=a1["ref"],room_ref=room,reason="no-matching-facility-designation",
                 admission_confirmed=False,status="refused")
        require(refused["offered_host_ref"] not in (d2["host_ref"],designation["host_ref"])
                and withdrawal["minute"] < refused["minute"] < d2["minute"], "unauthorized substitute not refused")
    check_appointment(a2,cack,p2,w2,b2,req,room,date)
    matching(a2,supersedes=a1["ref"])
    require(a2["ref"] != a1["ref"] and a2["centre_acceptance_ref"] != a1["centre_acceptance_ref"],
            "old appointment accepted as current")
    matching(vack,appointment_ref=a2["ref"],request_ref=req["ref"],room_ref=room,date=date,
             start_minute=a2["start_minute"],end_minute=a2["end_minute"],accepted=True)
    require(a2["minute"] <= vack["minute"] < a2["start_minute"], "visitor did not reconfirm")
    matching(admission,appointment_ref=a2["ref"],request_ref=req["ref"],booking_ref=b2["ref"],
             room_ref=room,host_ref=d2["host_ref"],designation_ref=d2["ref"],date=date,confirmed=True)
    require(a2["start_minute"] <= admission["minute"] < a2["end_minute"], "admission outside current agreed window")
    matching(att,appointment_ref=a2["ref"],request_ref=req["ref"],booking_ref=b2["ref"],room_ref=room,
             host_ref=d2["host_ref"],date=date,admission_ref=admission["ref"],admission_minute=admission["minute"],
             departure_minute=att["minute"],report_ref=report["ref"],report_sha256=digest(report))
    require(admission["minute"] < att["departure_minute"] <= a2["end_minute"] < req["deadline_minute"]
            and w2["available_start"] <= admission["minute"] < att["departure_minute"] <= w2["available_end"],
            "attendance timing not covered")
    matching(report,appointment_ref=a2["ref"],request_ref=req["ref"],room_ref=room,date=date,
             classification="fictional-visit-metadata",summary="Visit attendance documented; no technical findings or safety decision.",
             technical_work_authorized=False)
    require(report["minute"] == att["departure_minute"], "report timing mismatch")
    matching(receipt,appointment_ref=a2["ref"],request_ref=req["ref"],booking_ref=b2["ref"],room_ref=room,date=date,
             attendance_ref=att["ref"],report_ref=report["ref"],report_sha256=digest(report),
             signing_contact_ref=recipient["recipient_ref"],attendance_accepted=True,report_received=True,technical_acceptance=False)
    require(receipt["signature_ref"] == req["ref"].removesuffix("-request")+"-receipt-signature-fixture"
            and receipt["minute"] > att["minute"], "receipt not signed after attendance")
    delay=admission["minute"]-a2["start_minute"]
    original_delay=admission["minute"]-a1["start_minute"]
    require(s["metric"]["unit"] == "minutes" and s["metric"]["name"]=="Minutes between the scheduled appointment and confirmed admission to the booked room.", "wrong metric")
    before={"retained":retained,"blocked":affected+["step-05","step-06"],"admission_confirmed":False,
            "admission_delay_minutes":None,"state":"held"}
    after={"retained":["step-%02d"%i for i in range(1,7)],"blocked":[],"admission_confirmed":True,
           "admission_delay_minutes":delay,"original_schedule_delay_minutes":original_delay,
           "attendance_accepted":True,"report_received":True,"technical_acceptance":False}
    require(s["expected"] == {"before":before,"after":after}, "expected state mismatch")
    projection(s,scope,"centre-review-fixture")
    return {"scenario":s["id"],"before":before,"after":after,"native_effect":False}


def rejected(s, label, mutation, check=inspect):
    candidate=copy.deepcopy(s)
    mutation(candidate)
    try:
        check(candidate)
    except (ValueError, KeyError, StopIteration):
        return label
    raise AssertionError("invalid fixture accepted: "+label)


def main():
    fixture=json.loads((HERE/"replay.json").read_text())
    pack=json.loads((HERE/"pack.json").read_text())
    model=pack["models"][0]
    require(fixture["workflow_ref"]=="workflow:W067" and len(fixture["decision_mapping"])==6,"source mapping missing")
    require(fixture["success_measure"]=="Minutes between the scheduled appointment and confirmed admission to the booked room.","source metric changed")
    require(fixture["privacy_boundary"]=="Coordinate access and receipt of the visit report only. Keep entry credentials out of the appointment and its attachments.","boundary changed")
    roles={r["title"]:r["id"] for r in model["roles"]}
    require([s["id"] for s in fixture["scenarios"]]==[s["id"] for s in model["scenarios"]],"scenario mismatch")
    results,negatives=[],[]
    for s,p in zip(fixture["scenarios"],model["scenarios"]):
        for mapping,st in zip(fixture["decision_mapping"],p["steps"]):
            require(st["id"]==mapping["local_step"] and st["pattern_ref"]=="pattern:"+mapping["pattern"]
                    and st["role"]==roles[mapping["actor"]] and st["scope"]==s["scope"] and st["needs"]==mapping["needs"],
                    "source step mapping mismatch")
        results.append(inspect(s))
        for label,mutate in [
            ("credential field in accepted appointment",lambda x:x["recovery"]["appointment"].update(entry_credentials="REJECTED_FIELD_MARKER")),
            ("credential field in old appointment",lambda x:x["steps"]["step-04"].update(entry_credentials="REJECTED_FIELD_MARKER")),
            ("credential field in report attachment",lambda x:x["report_attachment"].update(entry_credentials="REJECTED_FIELD_MARKER")),
            ("foreign host designation",lambda x:x["recovery"]["designation"].update(scope="foreign")),
            ("host declined",lambda x:x["recovery"]["host_acceptance"].update(accepted=False)),
            ("short host window",lambda x:x["recovery"]["host_window"].update(available_end=x["recovery"]["appointment"]["start_minute"]+5)),
            ("stale appointment admitted",lambda x:x["admission"].update(appointment_ref=x["steps"]["step-04"]["ref"])),
            ("wrong room admission",lambda x:x["admission"].update(room_ref="different-room")),
            ("unauthorized host observation",lambda x:x["admission"].update(host_ref="unapproved-host")),
            ("host did not admit",lambda x:x["admission"].update(confirmed=False)),
            ("visitor did not confirm",lambda x:x["recovery"]["visitor_acceptance"].update(accepted=False)),
            ("stale receipt digest",lambda x:x["steps"]["step-06"].update(report_sha256="0"*64)),
            ("report not received",lambda x:x["steps"]["step-06"].update(report_received=False)),
            ("technical acceptance falsely claimed",lambda x:x["steps"]["step-06"].update(technical_acceptance=True)),
            ("private projection field",lambda x:x["public_projection"].update(host_ref="REJECTED_FIELD_MARKER")),
            ("erase independent planning",lambda x:x["interruption"]["retained"].pop()),
            ("missing withdrawal",lambda x:x["recovery"].pop("withdrawal")),
        ]:
            negatives.append(rejected(s,s["id"]+":"+label,mutate))
        negatives.append(rejected(s,s["id"]+":cross-scope projection",lambda x:None,lambda x:projection(x,"foreign","centre-review-fixture")))
        negatives.append(rejected(s,s["id"]+":wrong recipient",lambda x:None,lambda x:projection(x,x["scope"],"other")))
    negatives.append(rejected(fixture["scenarios"][1],"reschedule uses prior booking",lambda x:x["recovery"]["appointment"].update(booking_ref=x["initial"]["booking"]["ref"])))
    negatives.append(rejected(fixture["scenarios"][2],"refused host admitted",lambda x:x["recovery"]["refusal"].update(admission_confirmed=True)))
    print(json.dumps({"assignment":"R067","status":"pass","fixture_checks":CHECKS,"scenarios":len(results),
                      "negative_cases_rejected":negatives,"native_effect":False,"results":results},indent=2))


if __name__=="__main__":
    main()
