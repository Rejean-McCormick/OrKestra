"""W098 fixed fictional scheduling proof checker. No bank, calendar or notification operations."""
import copy
from datetime import datetime
import hashlib
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).parent
STEPS=[f"step-0{i}" for i in range(1,7)]
PATTERNS=["M01","M04","M07","M19","M32","M26"]
ROLES=["bank-customer-adviser","booking-clerk","bank-customer-adviser","booking-clerk","bank-customer-adviser","customer"]
GUARDS=[False,True,True,False,True,True]


def require(ok,msg):
    if not ok:
        raise ValueError(msg)


def digest(v):
    return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def timestamp(t):
    v=datetime.fromisoformat(t)
    require(v.tzinfo is not None,"Timestamp lacks offset")
    return v


def validate_mapping(pack,replay):
    roles={r["id"]:r["title"] for r in pack["models"][0]["roles"]}
    mapping=replay["decision_mapping"]
    require(len(mapping)==6,"Incomplete source graph")
    for i,m in enumerate(mapping):
        require((m["native_decision"],m["local_step"],m["pattern"],m["actor"],m["source_guard"],m["needs"])==
                (f"D0{i+1}",STEPS[i],PATTERNS[i],roles[ROLES[i]],GUARDS[i],[] if i==0 else [STEPS[i-1]]),
                "Source graph mismatch")
    require(replay["source_exception"]["pattern"]=="M45" and replay["source_exception"]["native_before"]=="D04",
            "Source exception mismatch")
    for scenario in pack["models"][0]["scenarios"]:
        require(len(scenario["steps"])==6,"Missing local steps")
        for i,s in enumerate(scenario["steps"]):
            require((s["id"],s["role"],s["pattern_ref"],s["needs"])==
                    (STEPS[i],ROLES[i],"pattern:"+PATTERNS[i],mapping[i]["needs"]),"Local graph mismatch")


def notice_matches(n,booking):
    return (n["booking_ref"],n["branch"],n["time"])==(booking["reference"],booking["branch"],booking["time"])


def unwanted(queue,booking,scope,case):
    """Count distinct queued notices beyond one correct notice for kept booking.

    Missing correct notice is separately rejected; an empty queue is not completion.
    Scope and receipt checks precede use of this fixed fixture diagnostic.
    """
    ids=[n["notice_id"] for n in queue]
    require(len(set(ids))==len(ids),"Duplicate notice identity")
    require(all(n["scope"]==scope and n["case"]==case for n in queue),"Cross-scope queue")
    active=[n for n in queue if n["status"]=="queued"]
    matches=sum(notice_matches(n,booking) for n in active)
    return len(active)-int(matches>0)


def validate_choice(reply,scope,case,request,customer,adviser,clerk,keep,release,version):
    require(reply=={"version":version,"scope":scope,"case":case,"change_id":request,"customer":customer,
                    "keep_ref":keep["reference"],"release_ref":release["reference"],
                    "keep_sha256":digest(keep),"release_sha256":digest(release),
                    "confirmed_at":reply["confirmed_at"],"decision":"confirm-one-visit",
                    "readers":[customer,adviser,clerk]},"Customer choice absent, stale, refused or overbroad")
    timestamp(reply["confirmed_at"])


def simulate(f,*,recovered):
    scope,case,request=f["scope"],f["case"],f["request"]
    actors=f["actors"]
    adviser,clerk,customer=(actors[k] for k in ("bank-customer-adviser","booking-clerk","customer"))
    require(len(set(actors.values()))==3 and all(a.startswith(scope+":") for a in actors.values()) and
            request==case+"-CHANGE","Actor or case scope mismatch")
    initial=f["initial"]
    require(set(initial)=={"completed","bookings","queue","unrelated_control","pending_release","native_effect"} and
            initial["completed"]==[] and initial["pending_release"]==[] and initial["native_effect"] is False,
            "Unexpected initial effect")
    bookings=initial["bookings"]
    require(len(bookings)==2,"Expected two held booking references")
    for i,b in enumerate(bookings):
        require(set(b)=={"reference","scope","case","branch","time","version","status"} and
                b["reference"]==f"{case}-BOOKING-{i+1}" and b["scope"]==scope and b["case"]==case and
                b["version"]==1 and b["status"]=="reserved" and b["branch"],
                "Initial booking version or scope mismatch")
        timestamp(b["time"])
    old,new=bookings
    require(timestamp(old["time"])<timestamp(new["time"]),"Invalid reschedule sequence")
    queue=initial["queue"]
    require(len(queue)>=2 and len({n["notice_id"] for n in queue})==len(queue),"Duplicate notice reference")
    for n in queue:
        require(set(n)=={"notice_id","scope","case","booking_ref","branch","time","status"} and
                n["scope"]==scope and n["case"]==case and n["notice_id"].startswith(case+"-NOTICE-") and
                n["status"]=="queued" and any(notice_matches(n,b) for b in bookings),"Invalid queued notice")
    require({n["booking_ref"] for n in queue}=={b["reference"] for b in bookings},"Missing notice for booking")
    other={"booking_reference":scope+":UNRELATED-BOOKING","booking_version":7,
           "notice_id":scope+":UNRELATED-NOTICE","notice_status":"queued"}
    require(initial["unrelated_control"]==other,"Unrelated control changed")
    e=f["evidence"]
    require(set(e)==set(STEPS),"Missing source proof")
    for sid,role in zip(STEPS,ROLES):
        v=e[sid]
        require(v["fictional"] is True and v["scope"]==scope and v["case"]==case and v["actor"]==actors[role],
                "Evidence actor, scope or case mismatch")
    intake,history,first,release,reminders,ack=[e[s]["body"] for s in STEPS]
    require(intake=={"requested_visits":1,"customer":customer,"booking_refs":[b["reference"] for b in bookings],
                     "notice_ids":[n["notice_id"] for n in queue]},"Not confirmed as one intended visit")
    require(history=={"change_id":request,"scope":scope,"case":case,"version":1,
                       "from_ref":old["reference"],"to_ref":new["reference"],"customer":customer,
                       "status":"rescheduled-pending-release","booking_sha256s":[digest(b) for b in bookings]},
            "Bookings not linked by one exact rescheduling history")
    validate_choice(first["reply"],scope,case,request,customer,adviser,clerk,new,old,1)
    require(first=={"reply":first["reply"],"reply_sha256":digest(first["reply"])},"Initial private confirmation mismatch")
    rec=f["interruption"]
    kind=rec["kind"]
    require(rec["scope"]==scope and rec["case"]==case and rec["fictional"] is True and rec["owner"]==clerk and
            rec["before"]=="step-04" and kind in ("offline-conflict","duplicate-queue","changed-choice") and
            timestamp(first["reply"]["confirmed_at"])<timestamp(rec["offline_at"])<timestamp(rec["reconnected_at"]),
            "Offline record scope or ordering mismatch")
    keep,drop=(old,new) if kind=="changed-choice" else (new,old)
    if kind=="duplicate-queue":
        require(sum(n["booking_ref"]==old["reference"] for n in queue)==2 and old["branch"]!=new["branch"],
                "Missing transfer and duplicate queue case")
    else:
        require(len(queue)==2,"Unexpected reminder scope")
    require(rec["offline_entry"]=={"entry_id":case+"-OFFLINE-ENTRY","scope":scope,"case":case,
            "source":"fictional-offline-note","action":"release","target_ref":keep["reference"],
            "based_on_choice_version":1,"status":"quarantined"},"Conflicting offline release not quarantined")
    if not recovered:
        return {"completed":STEPS[:3],"blocked":STEPS[3:],"measure_unwanted_reminders":None,"native_effect":False}
    # Reconnection must establish exact unchanged booking versions. No release while offline.
    require(rec["reconnected_bookings"]==bookings and rec["history_sha256"]==digest(history) and
            rec["no_later_change_to_kept"] is True and rec["kept_booking_sha256"]==digest(keep) and
            rec["unrelated_before"]==other,"Reconnected versions/history conflict")
    latest=rec["latest_choice"]
    validate_choice(latest,scope,case,request,customer,adviser,clerk,keep,drop,2)
    require(rec["reconfirmed_by"]==adviser and timestamp(latest["confirmed_at"])>timestamp(rec["reconnected_at"]),
            "Customer not reconfirmed after reconnect")
    pending={"reference":drop["reference"],"booking_sha256":digest(drop),"choice_sha256":digest(latest),
             "status":"pending","request_id":request+"-RELEASE-V2"}
    require(rec["pending_release"]==[pending],"Expected exactly one authorized candidate release")
    released={**drop,"version":2,"status":"available"}
    expected_bookings=[released if b["reference"]==drop["reference"] else b for b in bookings]
    rr=release["release_receipt"]
    require(release=={"release_receipt":rr,"bookings_after":expected_bookings,"unrelated_after":other} and
            rr=={"request_id":pending["request_id"],"choice_sha256":digest(latest),
                 "released_reference":drop["reference"],"previous_sha256":digest(drop),
                 "released_booking_sha256":digest(released),"kept_booking_sha256":digest(keep),
                 "change_history_sha256":digest(history),"released_at":rr["released_at"],"status":"released"} and
            timestamp(rr["released_at"])>timestamp(latest["confirmed_at"]),
            "Release receipt, version or kept booking mismatch")
    kept=next(n for n in queue if notice_matches(n,keep))
    expected_queue=[n if n["notice_id"]==kept["notice_id"] else {**n,"status":"cancelled"} for n in queue]
    require(reminders=={"release_receipt_sha256":digest(rr),"queue_after":expected_queue,
                        "cancelled_notice_ids":[n["notice_id"] for n in expected_queue if n["status"]=="cancelled"],
                        "active_notice_id":kept["notice_id"],"verified_at":reminders["verified_at"],
                        "unrelated_after":other} and timestamp(reminders["verified_at"])>timestamp(rr["released_at"]),
            "Queue not correctly reconciled; unrelated record or release receipt mismatch")
    active=[n for n in expected_queue if n["status"]=="queued"]
    require(len(active)==1 and notice_matches(active[0],keep),"Missing correct current reminder")
    projection=[{k:keep[k] for k in ("reference","branch","time")}]
    require(f["customer_projection"]==projection and ack=={"schedule_view":projection,"kept_ref":keep["reference"],
            "choice_sha256":digest(latest),"queue_sha256":digest(expected_queue),"acknowledged_at":ack["acknowledged_at"],
            "status":"confirmed","readers":[customer,adviser]} and
            timestamp(ack["acknowledged_at"])>timestamp(reminders["verified_at"]),"Private acknowledgement stale or not exact")
    return {"completed":STEPS,"kept_ref":keep["reference"],"released_ref":drop["reference"],
            "unwanted_before_cleanup":unwanted(queue,keep,scope,case),"active_notices":len(active),
            "measure_unwanted_reminders":unwanted(expected_queue,keep,scope,case),
            "unrelated_unchanged":True,"native_effect":False}


PACK=json.loads((ROOT/"pack.json").read_text())
REPLAY=json.loads((ROOT/"replay.json").read_text())
FIXTURES={f["scenario"]:f for f in REPLAY["scenarios"]}


class ReplayTests(unittest.TestCase):
    def test_source_map(self):
        validate_mapping(PACK,REPLAY)
        self.assertEqual(REPLAY["success_measure"],"Count unwanted reminders still queued after the customer confirms the appointment.")

    def test_three_rehearsals(self):
        for f in FIXTURES.values():
            with self.subTest(scenario=f["scenario"]):
                before=simulate(f,recovered=False)
                self.assertEqual({k:before[k] for k in f["expected_before"]},f["expected_before"])
                self.assertEqual(simulate(f,recovered=True),f["expected_after"])

    def reject(self,scenario,change):
        f=copy.deepcopy(FIXTURES[scenario])
        change(f)
        with self.assertRaises(ValueError):
            simulate(f,recovered=True)

    def test_same_request_and_scope(self):
        self.reject("original",lambda f:f["evidence"]["step-01"]["body"].update(requested_visits=2))
        self.reject("original",lambda f:f["evidence"]["step-02"]["body"].update(change_id="other-change"))
        self.reject("original",lambda f:f["evidence"].update({"step-02":FIXTURES["transfer"]["evidence"]["step-02"]}))
        self.reject("original",lambda f:f["evidence"]["step-03"].update(actor=f["actors"]["booking-clerk"]))
        self.reject("original",lambda f:f["initial"]["bookings"][1].update(scope="fiction-b"))

    def test_offline_and_latest_choice(self):
        self.reject("original",lambda f:f["interruption"]["offline_entry"].update(status="applied"))
        self.reject("original",lambda f:f["interruption"]["reconnected_bookings"][1].update(version=2))
        self.reject("original",lambda f:f["interruption"]["latest_choice"].update(confirmed_at="2026-01-05T09:20:00Z"))
        self.reject("correction",lambda f:f["interruption"].update(latest_choice=f["evidence"]["step-03"]["body"]["reply"]))
        self.reject("correction",lambda f:f["interruption"]["pending_release"][0].update(reference=f["initial"]["bookings"][0]["reference"]))
        self.reject("original",lambda f:f["interruption"]["pending_release"].append(f["interruption"]["pending_release"][0]))

    def test_release_receipt_and_unrelated_control(self):
        self.reject("original",lambda f:f["evidence"]["step-04"]["body"]["release_receipt"].update(released_at="2026-01-05T09:25:00Z"))
        self.reject("original",lambda f:f["evidence"]["step-04"]["body"]["bookings_after"][1].update(status="available"))
        self.reject("original",lambda f:f["evidence"]["step-04"]["body"]["unrelated_after"].update(booking_version=8))
        self.reject("original",lambda f:f["evidence"]["step-04"]["body"]["release_receipt"].update(change_history_sha256="0"*64))

    def test_queue_measure(self):
        f=FIXTURES["transfer"]
        self.assertEqual(simulate(f,recovered=True)["unwanted_before_cleanup"],2)
        n=copy.deepcopy(f["initial"]["queue"][1])
        n["notice_id"]=f["case"]+"-NOTICE-EXTRA"
        self.assertEqual(unwanted([f["initial"]["queue"][1],n],f["initial"]["bookings"][1],f["scope"],f["case"]),1)
        self.reject("transfer",lambda f:f["evidence"]["step-05"]["body"]["queue_after"][2].update(status="queued"))
        self.reject("original",lambda f:f["evidence"]["step-05"]["body"]["queue_after"][1].update(status="cancelled"))
        self.reject("original",lambda f:f["evidence"]["step-05"]["body"]["queue_after"][1].update(time="2026-01-15T13:00:00-05:00"))
        self.reject("original",lambda f:f["evidence"]["step-05"]["body"]["unrelated_after"].update(notice_status="cancelled"))

    def test_private_projection_and_ack(self):
        self.reject("original",lambda f:f["customer_projection"][0].update(account="FICTIONAL-EXCLUDED"))
        self.reject("original",lambda f:f["interruption"]["latest_choice"]["readers"].append("fiction-b:customer"))
        self.reject("original",lambda f:f["evidence"]["step-06"]["body"].update(status="refused"))
        self.reject("original",lambda f:f["evidence"]["step-06"]["body"].update(kept_ref=f["initial"]["bookings"][0]["reference"]))
        self.reject("original",lambda f:f["evidence"]["step-06"]["body"].update(queue_sha256="0"*64))


if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps({"assignment":"R098","test_methods":result.testsRun,"native_effect":False,
        "scenarios":[{"scenario":f["scenario"],"before":simulate(f,recovered=False),
                      "after":simulate(f,recovered=True)} for f in FIXTURES.values()]}))
