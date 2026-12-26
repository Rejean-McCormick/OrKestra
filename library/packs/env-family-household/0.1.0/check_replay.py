"""Fixed offline E002 scenario checks, not a family scheduler or permission engine."""
from copy import deepcopy
from hashlib import sha256
import json,sys
from pathlib import Path

import unittest

ROOT=Path(__file__).parent
DATA=json.loads((ROOT/"rehearsal.json").read_text())
PACK=json.loads((ROOT/"pack.json").read_text())
MARKER="allow_this_fixture_only"
MODELS=[m["id"] for m in PACK["models"]]


def digest(o):
    return sha256(json.dumps(o,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def actor(scope,role,ref,revision,decision,**extra):
    return {"scope":scope,"actor":role,"ref":ref,"revision":revision,"decision":decision,"fictional":True,**extra}


def valid_receipt(r,scope,source,target,kind,ref,rev,payload):
    b={"classification":"fictional_candidate_receipt","scope":scope,"source_model":source,"target_model":target,"kind":kind,"source_ref":ref,"revision":rev,"payload":payload,"consent":"explicit-fixture-only","native_effect":False}
    return r==dict(b,sha256=digest(b))


def state(model,done):
    steps=[s["id"] for m in PACK["models"] if m["id"]==model for s in m["scenarios"][0]["steps"]]
    return {"completed":[s for s in steps if s in done],"blocked":[s for s in steps if s not in done]}


def interval(start,end):
    return type(start) is int and type(end) is int and 0<=start<end<1440


def school_replay(ctx,recovered=True):
    s=ctx["school"];scope=ctx["scope"];ref=s["lesson_ref"];done=[];block=None
    if s["scope"]==s["request"]["scope"]==scope and s["request"]["learning_request"]=="One catch-up task":done.append("private-request")
    old,new=s["old_plan"],s["current_plan"]
    if ("private-request" in done and old["lesson_ref"]==new["lesson_ref"]==ref and new["scope"]==scope
        and old["revision"]==1 and new["revision"]==2 and new["supersedes_revision"]==1
        and s["teacher_review"]==actor(scope,"teacher",ref,2,"checked-copy")):done.append("prepare-plan")
    if "private-request" in done and s["class_review"]==actor(scope,"guardian",ref,2,"task-status-only"):done.append("check-class-view")
    if {"prepare-plan","check-class-view"}<=set(done) and recovered and old["link_status"]=="blank" and new["readable"] is True and new["sheet"].startswith("FICTIONAL PLAN B") and new["prompt"]:done.append("recover-copy")
    if "recover-copy" in done and s["guardian_receipt"]==actor(scope,"guardian",ref,2,"received-copy"):
        done.append("accept-task")
        suffix="A" if ctx["recipe"]=="full-environment" else "B";start=1080 if suffix=="A" else 1140
        body={"block_id":"FIC-SCHOOL-BLOCK-"+suffix,"start_min":start,"end_min":start+15,"label":"Private learning reminder"}
        if valid_receipt(s["slot_receipt"],scope,"parent-and-guardian-communication","household-coordination","reminder",ref,2,body):block=body
    return dict(state("parent-and-guardian-communication",done),block=block,task_revision=2 if "accept-task" in done else None,
                class_projection={"task_status":"received" if "accept-task" in done else "pending"} if "check-class-view" in done else {})


def home_replay(ctx,recovered=True):
    h=ctx["home"];scope=ctx["scope"];done=[];appointment=None;comparison=None
    if h is None:return None
    t=h["tenant_ticket"];ref=t["ticket_id"];w=h["wrong_note"];c=h["corrected_note"];sk=h["homeowner_sketch"];sr=sk["sketch_id"];rows=sk["lines"]
    if h["scope"]==t["scope"]==scope and t["record_scope"]=="tenant-A" and t["item"]=="cutlery-drawer" and interval(t["appointment_start_min"],t["appointment_end_min"]):done.append("tenant-request")
    if h["scope"]==sk["scope"]==scope and sk["record_scope"]=="homeowner-A" and sk["revision"]==2 and rows==["shelf-1","shelf-2","shelf-3","cupboard","remove-bookcase"]:done.append("scope-review")
    if ("tenant-request" in done and recovered and w["scope"]==scope and w["ticket_id"]==ref and w["record_scope"]=="tenant-A" and w["revision"]==1 and w["item"]!=t["item"]
        and c=={"scope":scope,"record_scope":"tenant-A","ticket_id":ref,"revision":2,"supersedes_revision":1,"item":t["item"],"result":"fictional-match-review"}
        and h["worker_review"]==actor(scope,"repair-worker",ref,2,"corrected-note")):done.append("correct-work-note")
    stale=h["stale_reply"];r1=h["reply_1"];r2=h["reply_2"]
    # Second reply remains independently available even when first is stale.
    def valid_reply(q,firm):
        return (q["scope"]==scope and q["record_scope"]=="homeowner-A" and q["sketch_id"]==sr and q["revision"]==2 and q["firm"]==firm
                and set(q["lines"])==set(rows) and all(v in ("included","excluded") for v in q["lines"].values()))
    second_ok="scope-review" in done and valid_reply(r2,"fictional-firm-2")
    if ("scope-review" in done and recovered and stale["scope"]==scope and stale["record_scope"]=="homeowner-A" and stale["sketch_id"]==sr and stale["revision"]==1 and stale["lines"]!=rows
        and valid_reply(r1,"fictional-firm-1") and second_ok and h["contractor_review"]==actor(scope,"contractor",sr,2,"replace-stale-reply")):done.append("correct-quote")
    if "correct-work-note" in done and h["tenant_acceptance"]==actor(scope,"tenant",ref,2,"accept-ticket"):
        done.append("accept-ticket")
        body={"block_id":"FIC-HOME-BLOCK-A","start_min":t["appointment_start_min"],"end_min":t["appointment_end_min"],"label":"Household appointment"}
        if valid_receipt(h["appointment_receipt"],scope,"home-projects","household-coordination","appointment-window",ref,2,body):appointment=body
    if "correct-quote" in done and h["homeowner_review"]==actor(scope,"homeowner",sr,2,"review-scope-only"):
        done.append("accept-scope")
        comparison={"differences":[k for k in rows if r1["lines"][k]!=r2["lines"][k]],"purchase_decision":"not-made"}
    return dict(state("home-projects",done),appointment=appointment,second_reply_retained=second_ok,
                tenant_review="fictional-accepted" if "accept-ticket" in done else "held",homeowner_comparison=comparison)


def current_event(ctx,phase,events=None):
    h=ctx["household"];scope=ctx["scope"];head=h["heads"][phase]
    events=events if events is not None else h["events"][:head["revision"]]
    previous=None;eid="EVENT-"+("A" if ctx["recipe"]=="full-environment" else "B")
    try:
        if h["scope"]!=scope:return None
        for e in events:
            r=e["record"];ed=digest(r);rev=r["revision"]
            if not (r["scope"]==scope and r["event_id"]==eid and type(rev) is int
                    and rev==(previous["record"]["revision"]+1 if previous else 1)
                    and r["previous_sha256"]==(previous["sha256"] if previous else None) and e["sha256"]==ed
                    and interval(r["start_min"],r["end_min"]) and type(r["headcount"]) is int and r["headcount"]>0
                    and r["day"]=="FICTIONAL-SATURDAY"
                    and e["host"]==actor(scope,"host",eid,rev,"accept-event",event_sha256=ed)
                    and e["guardian"]==actor(scope,"guardian",eid,rev,"accept-event",event_sha256=ed)):
                return None
            previous=e
        if previous and head=={"revision":previous["record"]["revision"],"sha256":previous["sha256"]}:return previous
    except (KeyError,TypeError,ValueError):
        return None
    return None


def household_replay(ctx,phase,school,home,events=None):
    h=ctx["household"];scope=ctx["scope"];done=[];event=current_event(ctx,phase,events)
    chores=[]
    if h["scope"]==scope:
        for c in h["chores"]:
            if c=={"scope":scope,"id":c["id"],"label":"Place shared materials on table","assignee":"guardian","acceptance":actor(scope,"guardian",c["id"],1,"accept-chore")}:
                chores.append({k:c[k] for k in ("id","label","assignee")})
    support={"status":"held-unresolved","caregiver_assigned":False,"covered_minutes":0,"uncovered_minutes":None}
    public_event=None;meal_ref=None
    if event:
        r=event["record"];rev=r["revision"];eid=r["event_id"];ed=event["sha256"];start,end=r["start_min"],r["end_min"]
        done+=["propose-event","check-host"];support["uncovered_minutes"]=end-start
        avail=[q for q in h["availability"] if q.get("revision")==rev]
        expected=actor(scope,"caregiver",eid,rev,"accept-support" if rev==1 else "decline-support",event_sha256=ed,start_min=start,end_min=end)
        if avail==[expected]:
            done.append("check-availability")
            if rev==1:
                support.update(status="accepted",caregiver_assigned=True,covered_minutes=end-start,uncovered_minutes=0);done.append("review-coverage")
            else:
                support["status"]="unassigned-declined"
                if phase=="recovered":
                    alt=h["alternate"];lo,hi=alt["start_min"],alt["end_min"]
                    if (alt["scope"]==scope and alt["event_id"]==eid and alt["revision"]==rev and alt["role"]=="visitor"
                        and interval(lo,hi) and start<=lo<hi<=end
                        and alt["host_acceptance"]==actor(scope,"host",eid,rev,"accept-shortened-support",event_sha256=ed,start_min=lo,end_min=hi)
                        and alt["visitor_acceptance"]==actor(scope,"visitor",eid,rev,"accept-shortened-support",event_sha256=ed,start_min=lo,end_min=hi)):
                        support.update(status="partial-alternate-accepted",covered_minutes=hi-lo,uncovered_minutes=(end-start)-(hi-lo));done.append("review-coverage")
                else:
                    # Calendar change accepted by host and guardian; support explicitly unassigned, not assigned by default.
                    done.append("review-coverage")
        if "review-coverage" in done:done.append("accept-event")
        public_event={k:r[k] for k in ("event_id","revision","day","title","start_min","end_min","headcount")}
        body={"event_id":eid,"event_sha256":ed,"start_min":start,"end_min":end,"headcount":r["headcount"]}
        # Meal roster uses accepted event only; count is planned, not proof of attendance or coverage.
        matches=[q for q in h["meal_receipts"] if valid_receipt(q,scope,"household-coordination","meal-planning","event-roster",eid,rev,body)]
        if len(matches)==1:meal_ref=body
    return dict(state("household-coordination",done),event=public_event,support=support,chores=chores,
                school_reminder=school["block"],home_appointment=home["appointment"] if home else None,meal_reference=meal_ref)


def meal_replay(ctx,household,recovered=True):
    m=ctx["meal"];scope=ctx["scope"];done=[];roster=None;observation=None
    if m is None:return None
    ref=m["recipe_ref"];pair=m["current_pair"];old=m["earlier_pair"];event=household["meal_reference"]
    if m["scope"]==scope and event:done.append("accept-event-ref")
    if m["scope"]==scope and m["recipe_revision"]==1 and old["source_recipe"]==ref and old["revision"]==1 and old["labels"]==["apple","pear"] and old["weights_g"]==[100,100]:done.append("prepare-trial")
    if ("prepare-trial" in done and recovered and old["wait_min"][0]!=old["wait_min"][1]
        and pair=={"scope":scope,"revision":2,"supersedes_revision":1,"source_recipe":ref,"weights_g":[100,100],"wait_min":[3,3],"labels":["apple","pear"]}
        and m["cook_review"]==actor(scope,"cook",ref,2,"matched-fictional-pair")):done.append("check-pair")
    obs="Fictional taster reports different texture in this pair only"
    if "check-pair" in done and m["taster_review"]==actor(scope,"taster",ref,2,"approve-observation",observation=obs):
        done.append("review-observation");observation={"recipe_ref":ref,"pair_revision":2,"weights_g":[100,100],"wait_min":[3,3],"attributed_observation":obs}
    if {"accept-event-ref","review-observation"}<=set(done):
        eid=event["event_id"];rev=household["event"]["revision"]
        if actor(scope,"cook",eid,rev,"accept-roster",event_sha256=event["event_sha256"]) in m["roster_review"]:
            done.append("accept-roster");roster={k:event[k] for k in ("event_id","start_min","end_min","headcount")}
    return dict(state("meal-planning",done),roster=roster,approved_observation=observation)


def replay(ctx,phase,school_recovered=True,home_recovered=True,meal_recovered=True,events=None):
    school=school_replay(ctx,school_recovered);home=home_replay(ctx,home_recovered)
    household=household_replay(ctx,phase,school,home,events);meal=meal_replay(ctx,household,meal_recovered)
    return {"household-coordination":household,"parent-and-guardian-communication":school,"home-projects":home,"meal-planning":meal,"native_effect":False}


def shared_view(ctx,scope,audience,marker,phase,events=None):
    if (scope,audience,marker)!=(ctx["scope"],"invited-household",MARKER):return {}
    out=replay(ctx,phase,events=events);h=out["household-coordination"];m=out["meal-planning"]
    # No raw model receipt, revision history, quote, task, note, underlying reason or contact.
    return {"event":h["event"],"support":h["support"],"chores":h["chores"],"school_reminder":h["school_reminder"],"home_appointment":h["home_appointment"],"meal_roster":m["roster"] if m else None}


def individual_note_view(ctx,scope,audience,marker):
    n=ctx["household"]["private_note"]
    if (scope,audience,marker)!=(ctx["scope"],"caregiver-individual",MARKER) or n["scope"]!=scope or n["holder"]!="caregiver" or n["visibility"]!="individual-only":return {}
    return {"note_id":n["note_id"],"text":n["text"]}


def class_view(ctx,scope,audience,marker):
    if (scope,audience,marker)!=(ctx["scope"],"class-task-view",MARKER):return {}
    return school_replay(ctx)["class_projection"]


def teacher_request_view(ctx,scope,audience,marker):
    if (scope,audience,marker)!=(ctx["scope"],"lesson-teacher",MARKER):return {}
    if "private-request" not in school_replay(ctx)["completed"]:return {}
    r=ctx["school"]["request"]
    return {k:r[k] for k in ("date","learning_request")}


def guardian_copy_view(ctx,scope,audience,marker):
    if (scope,audience,marker)!=(ctx["scope"],"lesson-guardian",MARKER):return {}
    if "accept-task" not in school_replay(ctx)["completed"]:return {}
    r=ctx["school"]["current_plan"]
    return {k:r[k] for k in ("lesson_ref","revision","sheet","prompt")}


class TestRehearsal(unittest.TestCase):
    def fixtures(self):return deepcopy(DATA["contexts"])

    def test_mandatory_lifecycle(self):
        a,_=self.fixtures()
        for phase in ("initial","changed","recovered"):
            r=replay(a,phase);h=r["household-coordination"];e=h["event"];s=h["support"];ex=DATA["expected"][phase]
            self.assertEqual((e["revision"],e["start_min"],e["end_min"],e["headcount"],s["status"],s["caregiver_assigned"]),(ex["event_revision"],ex["start_min"],ex["end_min"],ex["headcount"],ex["support_status"],ex["caregiver_assigned"]))
            self.assertEqual(r["meal-planning"]["roster"]["start_min"],e["start_min"]);self.assertEqual(r["meal-planning"]["roster"]["headcount"],e["headcount"])
            self.assertEqual(r["parent-and-guardian-communication"]["task_revision"],2);self.assertEqual(r["home-projects"]["homeowner_comparison"]["differences"],["remove-bookcase"])
            self.assertFalse(r["native_effect"])
        self.assertEqual((s["covered_minutes"],s["uncovered_minutes"]),(60,60))

    def test_decline_and_no_silent_assignment(self):
        a,_=self.fixtures()
        r=replay(a,"changed")["household-coordination"];self.assertEqual(r["support"]["covered_minutes"],0);self.assertFalse(r["support"]["caregiver_assigned"])
        for who in ("host_acceptance","visitor_acceptance"):
            a,_=self.fixtures();a["household"]["alternate"][who]["decision"]="decline"
            r=replay(a,"recovered")["household-coordination"]
            self.assertIn("review-coverage",r["blocked"]);self.assertEqual(r["support"]["status"],"unassigned-declined")
        a,_=self.fixtures();a["household"]["availability"].pop()
        self.assertEqual(replay(a,"changed")["household-coordination"]["support"]["status"],"held-unresolved")

    def test_stale_event_or_wrong_approval(self):
        a,_=self.fixtures();r=replay(a,"changed",events=a["household"]["events"][:1])
        self.assertIsNone(r["household-coordination"]["event"]);self.assertIsNone(r["meal-planning"]["roster"])
        self.assertIsNotNone(r["household-coordination"]["school_reminder"]);self.assertIsNotNone(r["meal-planning"]["approved_observation"])
        a,_=self.fixtures();e=a["household"]["events"][1];e["record"]["start_min"]+=10;e["sha256"]=digest(e["record"]);a["household"]["heads"]["changed"]["sha256"]=e["sha256"]
        self.assertIsNone(replay(a,"changed")["household-coordination"]["event"])

    def test_private_note_and_class(self):
        a,b=self.fixtures();v=shared_view(a,a["scope"],"invited-household",MARKER,"recovered")
        for forbidden in ("CONFIDENTIAL","PRIVATE-FAMILY","PRIVATE-SCHOOL","PRIVATE-ENTRY","PRIVATE-FOOD","NOTE-A","lesson_ref","ticket_id","scope","firm"):
            self.assertNotIn(forbidden,json.dumps(v))
        self.assertTrue(individual_note_view(a,a["scope"],"caregiver-individual",MARKER))
        self.assertEqual(individual_note_view(a,a["scope"],"invited-household",MARKER),{})
        self.assertEqual(class_view(a,a["scope"],"class-task-view",MARKER),{"task_status":"received"})
        self.assertEqual(teacher_request_view(a,a["scope"],"lesson-teacher",MARKER),{"date":"FICTIONAL-DAY","learning_request":"One catch-up task"})
        self.assertEqual(teacher_request_view(a,a["scope"],"invited-household",MARKER),{})
        self.assertEqual(guardian_copy_view(a,a["scope"],"lesson-guardian",MARKER)["revision"],2)
        self.assertEqual(guardian_copy_view(a,b["scope"],"lesson-guardian",MARKER),{})
        self.assertEqual(guardian_copy_view(a,a["scope"],"class-task-view",MARKER),{})
        for scope,aud,mark in ((b["scope"],"invited-household",MARKER),(a["scope"],"public",MARKER),(a["scope"],"invited-household","deny")):
            self.assertEqual(shared_view(a,scope,aud,mark,"changed"),{})
        a["household"]["private_note"]=b["household"]["private_note"]
        self.assertEqual(individual_note_view(a,a["scope"],"caregiver-individual",MARKER),{})

    def test_school_recovery(self):
        a,_=self.fixtures();r=replay(a,"changed",school_recovered=False);s=r["parent-and-guardian-communication"]
        self.assertEqual(s["completed"],["private-request","prepare-plan","check-class-view"]);self.assertIsNone(r["household-coordination"]["school_reminder"])
        self.assertEqual(s["class_projection"],{"task_status":"pending"})
        a["school"]["guardian_receipt"]["revision"]=1;self.assertIn("accept-task",school_replay(a)["blocked"])

    def test_home_separate_branches(self):
        a,_=self.fixtures();r=home_replay(a,False)
        self.assertEqual(r["completed"],["tenant-request","scope-review"]);self.assertTrue(r["second_reply_retained"]);self.assertIsNone(r["appointment"])
        a["home"]["corrected_note"]["item"]="pantry-drawer";r=home_replay(a)
        self.assertIn("accept-ticket",r["blocked"]);self.assertIsNotNone(r["homeowner_comparison"])
        a,_=self.fixtures();a["home"]["reply_1"]["revision"]=1;r=home_replay(a)
        self.assertIn("accept-scope",r["blocked"]);self.assertIsNotNone(r["appointment"]);self.assertTrue(r["second_reply_retained"])

    def test_meal_hold_and_recovery(self):
        a,_=self.fixtures();r=replay(a,"changed",meal_recovered=False)["meal-planning"]
        self.assertEqual(r["completed"],["accept-event-ref","prepare-trial"]);self.assertIsNone(r["roster"])
        a["meal"]["current_pair"]["wait_min"]=[3,8];self.assertIn("check-pair",replay(a,"changed")["meal-planning"]["blocked"])

    def test_receipt_scope_and_permission(self):
        a,b=self.fixtures()
        a["school"]["slot_receipt"]=b["school"]["slot_receipt"]
        self.assertIsNone(replay(a,"changed")["household-coordination"]["school_reminder"])
        for k,v in (("revision",1),("consent","deny"),("target_model","public")):
            a,_=self.fixtures();q=a["household"]["meal_receipts"][1];q[k]=v;q["sha256"]=digest({k:v for k,v in q.items() if k!="sha256"})
            self.assertIsNone(replay(a,"changed")["meal-planning"]["roster"])
        a,_=self.fixtures();a["home"]["appointment_receipt"]["scope"]="foreign"
        self.assertIsNone(replay(a,"changed")["household-coordination"]["home_appointment"])

    def test_lean_independent(self):
        a,b=self.fixtures();r=replay(b,"changed")
        self.assertIsNone(r["home-projects"]);self.assertIsNone(r["meal-planning"])
        self.assertEqual(r["household-coordination"]["event"]["event_id"],"EVENT-B")
        self.assertEqual(r["household-coordination"]["school_reminder"]["block_id"],"FIC-SCHOOL-BLOCK-B")
        self.assertEqual(replay(a,"changed")["household-coordination"]["event"]["event_id"],"EVENT-A")
        a["household"]["events"]=b["household"]["events"];self.assertIsNone(replay(a,"changed")["household-coordination"]["event"])

    def test_model_mapping_dag(self):
        for m in PACK["models"]:
            seen=set()
            for t,k in zip(m["scenarios"][0]["steps"],DATA["source_to_local"][m["id"]],strict=True):
                self.assertEqual(t["id"],k["local_step"]);self.assertTrue(set(t["needs"])<=seen)
                source=next(d for d in DATA["source_workflows"][k["source_workflow"]]["steps"] if d["id"]==k["source_decision"])
                self.assertEqual(t["pattern_ref"],"pattern:"+source["pattern"]);seen.add(t["id"])


def report():
    a,b=DATA["contexts"];rows=[]
    for phase in ("initial","changed","recovered"):
        result=replay(a,phase);v=shared_view(a,a["scope"],"invited-household",MARKER,phase)
        rows.append({"phase":phase,"shared_projection":v,"class_projection":class_view(a,a["scope"],"class-task-view",MARKER),
                    "local_checkpoints":{m:{k:result[m][k] for k in ("completed","blocked")} for m in MODELS},
                    "individual_note_visible_to_shared":False,"home_scope_differences":len(result["home-projects"]["homeowner_comparison"]["differences"]),
                    "meal_matched_wait_min":result["meal-planning"]["approved_observation"]["wait_min"][0],"native_effect":False})
    return {"classification":"fictional_simulation","scope":a["scope"],"lifecycle":rows,
            "independent_lean_context":{"scope":b["scope"],"projection":shared_view(b,b["scope"],"invited-household",MARKER,"changed"),"home_selected":False,"meal_selected":False},
            "native_effect":False}


if __name__=="__main__":
    if sys.argv[1:]==["--report"]:print(json.dumps(report(),indent=2))
    else:unittest.main(verbosity=2)
