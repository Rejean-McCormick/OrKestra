"""W095 bounded, fictional support-ticket replay; no OS, Orgo or print service calls."""
from datetime import date, timedelta
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).parent
ISSUE = "view-works-print-fails"
ACTIONS = ["D01", "D02", "D03", "D04", "M04", "D05", "D06"]
ACTORS = {"D01":"desk-agent", "D02":"desk-agent", "D03":"technician",
          "D04":"technician", "M04":"technician", "D05":"requester", "D06":"technician",
          "repeat-problem":"requester"}
GUARDS = {"D03", "D05", "D06"}
EVENT_FIELDS = {"action","actor","sequence","ticket","scope","context_sha256",
                "prior_sha256","guard_reviewed","body"}
CONTEXT_FIELDS = {"classification","scope","ticket","week_start","schedule","desk","room",
                  "directory","days_per_page","checks"}


def require(ok, why):
    if not ok:
        raise ValueError(why)


def clone(d):
    return json.loads(json.dumps(d))


def digest(d):
    """Stable local JSON fingerprint, not an adopted owner signature."""
    return hashlib.sha256(json.dumps(d,sort_keys=True,separators=(",",":"),ensure_ascii=False,
                                    allow_nan=False).encode()).hexdigest()


def same(left, right):
    """Compare JSON identity, including boolean versus numeric types."""
    return digest(left)==digest(right)


def fictional_id(value, prefix):
    return (isinstance(value,str) and value.startswith(prefix) and len(value)<=64
            and all(c.isascii() and (c.isalnum() or c=="-") for c in value))


def validate_context(c):
    require(isinstance(c,dict) and set(c)==CONTEXT_FIELDS and c["classification"]=="fictional_simulation",
            "closed fictional context only")
    require(fictional_id(c["scope"],"fictional-") and fictional_id(c["ticket"],"F-TICKET-")
            and fictional_id(c["desk"],"F-DESK-") and fictional_id(c["room"],"F-ROOM-"),"synthetic identity")
    start=date.fromisoformat(c["week_start"])
    require(start.weekday()==0 and c["schedule"]==[
        {"date":(start+timedelta(days=i)).isoformat(),"marker":"sample-slot"} for i in range(7)],
        "exact seven synthetic dates; no participant names or meeting details")
    require(type(c["days_per_page"]) is int and 1<=c["days_per_page"]<=7,"page size")
    require(c["checks"]=={"calendar_view":"works","weekly_print":"fails"},"sample task")
    directory=c["directory"]
    require(isinstance(directory,list) and 2<=len(directory)<=8,"bounded synthetic directory")
    require(all(isinstance(d,dict) and set(d)=={"device_id","scope","room","display_name"}
                and fictional_id(d["device_id"],"F-PRINTER-") and d["scope"]==c["scope"]
                and fictional_id(d["room"],"F-ROOM-") and d["display_name"]=="Fictional Schedule Printer"
                for d in directory),"directory scope/shape")
    require(len({d["device_id"] for d in directory})==len(directory),"duplicate device identity")
    require(len([d for d in directory if d["room"]==c["room"]])==1,"room must resolve uniquely")
    return c


def correct_device(c):
    validate_context(c)
    return next(d for d in c["directory"] if d["room"]==c["room"])


def render_trial(c, device_id):
    """Purely render data in memory: no spooler, driver, file or hardware effects."""
    validate_context(c)
    matches=[d for d in c["directory"] if d["device_id"]==device_id]
    require(len(matches)==1,"unresolved fictional device")
    d=matches[0]
    pages=[c["schedule"][i:i+c["days_per_page"]] for i in range(0,7,c["days_per_page"])]
    return {"device_id":d["device_id"],"room":d["room"],"display_name":d["display_name"],
            "week_start":c["week_start"],"sample_sha256":digest(c["schedule"]),
            "pages":clone(pages),"page_count":len(pages),"simulation_only":True,"native_effect":False}


def simulate_print(c, state, device_id):
    """Model the exercise-only print availability gate before rendering."""
    require(state["service"]["print_available"] is True, "synthetic print service unavailable")
    return render_trial(c,device_id)


def valid_destination(c, trial):
    return same(trial,render_trial(c,correct_device(c)["device_id"]))


def initial(c):
    validate_context(c)
    return {"ticket":c["ticket"],"scope":c["scope"],"context_sha256":digest(c),
            "status":"unopened","active_owner":None,"pending_owner":None,"history":[],
            "active_trial":None,"superseded_trials":[],"confirmation":None,"closure":None,
            "completed":[],"service":{"view_available":True,"print_available":False},"native_effect":False}


def event(state, action, body, **overrides):
    """Form a synthetic event for local fixtures, not an authorization token."""
    e={"action":action,"actor":ACTORS[action],"sequence":len(state["history"])+1,
       "ticket":state["ticket"],"scope":state["scope"],"context_sha256":state["context_sha256"],
       "prior_sha256":digest(state["history"]),"guard_reviewed":action in GUARDS,"body":clone(body)}
    e.update(overrides)
    return e


def intake(c):
    return {"issue":ISSUE,"sample_sha256":digest(c["schedule"]),"week_start":c["week_start"],
            "checks":c["checks"],"desk":c["desk"],"category":"print-support"}


def transfer_body(s):
    return {"from":"desk-agent","pending":"technician","intake_sha256":digest(s["history"][0]),
            "history_sha256":digest(s["history"])}


def accept_body(s):
    return {"pending":"technician","transfer_sha256":digest(next(e for e in s["history"] if e["action"]=="D02")),
            "follow_reference":s["ticket"]}


def confirmation_body(c,s):
    require(s["active_trial"] is not None,"no trial")
    trial=simulate_print(c,s,correct_device(c)["device_id"])
    return {"trial_sha256":digest(s["active_trial"]),"desk":c["desk"],
            "observed":trial,"confirmed":True,"follow_reference":c["ticket"]}


def closure_body(s):
    return {"follow_reference":s["ticket"],"trial_sha256":digest(s["active_trial"]),
            "confirmation_sha256":digest(s["confirmation"]),"status":"fictional-closed",
            "native_effect":False}


def apply(c, state, e):
    """One local exercise transition. Invalid event raises; input state remains unchanged."""
    validate_context(c)
    require(isinstance(e,dict) and set(e)==EVENT_FIELDS,"closed event")
    a=e["action"]
    require(a in ACTORS and e["actor"]==ACTORS[a],"wrong fictional actor")
    require(e["scope"]==c["scope"]==state["scope"] and e["ticket"]==c["ticket"]==state["ticket"]
            and e["context_sha256"]==digest(c)==state["context_sha256"],"ticket/context scope mismatch")
    require(type(e["sequence"]) is int and e["sequence"]==len(state["history"])+1
            and e["prior_sha256"]==digest(state["history"]),"stale/duplicate event or changed history")
    require(e["guard_reviewed"] is (a in GUARDS),"fictional guard review")
    s=clone(state); b=e["body"]
    require(s["status"]!="closed","closed ticket immutable in exercise")
    done=s["completed"]
    if a=="D01":
        require(s["status"]=="unopened" and s["service"]=={"view_available":True,"print_available":False} and same(b,intake(c)),"invalid intake")
        s.update(status="open",active_owner="desk-agent")
    elif a=="D02":
        require(done==["D01"] and s["active_owner"]=="desk-agent" and s["pending_owner"] is None
                and same(b,transfer_body(s)),"invalid handoff")
        s.update(status="pending-acceptance",pending_owner="technician")
    elif a=="D03":
        require(done==["D01","D02"] and s["status"]=="pending-acceptance"
                and s["active_owner"]=="desk-agent" and s["pending_owner"]=="technician"
                and same(b,accept_body(s)),"invalid acceptance")
        s.update(status="in-progress",active_owner="technician",pending_owner=None)
    elif a=="D04":
        require(done==["D01","D02","D03"] and s["active_owner"]=="technician"
                and isinstance(b,dict) and set(b)=={"trial","exercise_restored"}
                and b["exercise_restored"] is True,"invalid trial")
        trial=b["trial"]
        require(s["service"]["print_available"] is False,"service already restored")
        s["service"]["print_available"]=True
        require(same(trial,simulate_print(c,s,trial["device_id"])),"trial must show exact seven days")
        # A provisional trial can be wrong: M04 checks the actual desk/room destination before D05.
        s.update(status="trial-pending-destination-review",active_trial=trial)
    elif a=="M04":
        require(done==["D01","D02","D03","D04"] and s["status"]=="trial-pending-destination-review"
                and s["active_owner"]=="technician" and not valid_destination(c,s["active_trial"]),
                "no pending destination interruption")
        expected={"prior_trial_sha256":digest(s["active_trial"]),
                  "replacement_trial":simulate_print(c,s,correct_device(c)["device_id"]),
                  "room_checked":c["room"],"desk_checked":c["desk"]}
        require(same(b,expected),"wrong replacement pin, room or output")
        require(s["active_trial"]["display_name"]==b["replacement_trial"]["display_name"]
                and s["active_trial"]["device_id"]!=b["replacement_trial"]["device_id"],"distinct same-name devices")
        s["superseded_trials"].append(clone(s["active_trial"]))
        s.update(status="awaiting-requester",active_trial=clone(b["replacement_trial"]))
    elif a=="D05":
        require(done==["D01","D02","D03","D04"] and s["status"]=="awaiting-requester"
                and s["active_owner"]=="technician" and valid_destination(c,s["active_trial"])
                and same(b,confirmation_body(c,s)),"requester confirmation missing, stale, wrong desk, or incomplete")
        s.update(status="confirmed",confirmation=clone(b))
    elif a=="D06":
        require(done==["D01","D02","D03","D04","D05"] and s["status"]=="confirmed"
                and s["active_owner"]=="technician" and same(b,closure_body(s)),"closure requires exact requester reply")
        s.update(status="closed",closure=clone(b))
    elif a=="repeat-problem":
        require("D02" in done and b=={"original_problem":ISSUE,"follow_reference":s["ticket"]},
                "repeat only after reassignment on same reference")
    if a.startswith("D"):
        done.append(a)
    s["history"].append(clone(e))
    return s


def measure(s):
    """Count explicit repeated-original-problem events after transfer; confirmation is not repetition."""
    transferred=False
    repeats=0
    for e in s["history"]:
        if e["action"]=="D02":transferred=True
        if transferred and e["action"]=="repeat-problem":repeats+=1
    return repeats


def requester_view(s, scope, ticket, actor):
    """Only a synthetic scoped view, never a real access decision."""
    if scope!=s["scope"] or ticket!=s["ticket"] or actor!="requester":
        return {}
    view={"ticket":s["ticket"],"active_owner":s["active_owner"],
          "status":s["status"],"native_effect":False}
    if s["status"]=="closed":
        view["closure_note"]={"follow_reference":s["ticket"],"status":"fictional-closed",
                              "closure_sha256":digest(s["closure"]),"simulation_only":True}
    return view


def candidate_projection(s, permit):
    expected={"fictional_permit":True,"scope":s["scope"],"ticket":s["ticket"],
              "closure_sha256":digest(s["closure"]),"public_release_authorized":False}
    if (s["status"]!="closed" or not isinstance(permit,dict) or permit!=expected
            or permit["fictional_permit"] is not True or permit["public_release_authorized"] is not False):
        return {}
    return {"scope":s["scope"],"ticket":s["ticket"],"status":"fictional-closed",
            "closure_sha256":digest(s["closure"]),"repetitions_after_reassignment":measure(s)}


def reproduce(f):
    c=f["context"]; s=initial(c); snapshots={}
    for e in f["events"]:
        s=apply(c,s,e)
        snapshots[e["action"]]=s
    return snapshots


def checks(pack,replay):
    total=0
    def check(ok, why):
        nonlocal total
        require(ok,why);total+=1
    def denied(c,s,e,why):
        before=digest(s)
        try:
            apply(c,s,e)
        except (ValueError,TypeError,KeyError,AttributeError):
            check(digest(s)==before,why+" (no mutation)")
            return
        raise ValueError("unexpected acceptance: "+why)
    mapping=replay["decision_mapping"]
    check([m["native_decision"] for m in mapping]==[f"D{i:02}" for i in range(1,7)],"source decisions")
    check([m["pattern"] for m in mapping]==["M02","M25","M26","M50","M54","M59"],"source patterns")
    check([m["source_guard"] for m in mapping]==[False,False,True,False,True,True],"source guards")
    check(replay["source_exception"]["native_before"]=="D05" and replay["source_exception"]["pattern"]=="M04","source interruption")
    summaries=[]
    for f in replay["scenarios"]:
        c=f["context"]
        sc=next(x for x in pack["models"][0]["scenarios"] if x["id"]==f["scenario"])
        check(len(sc["steps"])==6 and all(x["id"]==m["local_step"] and x["pattern_ref"]=="pattern:"+m["pattern"]
                 and x["needs"]==m["needs"] for x,m in zip(sc["steps"],mapping)),"source-local graph")
        check([e["action"] for e in f["events"]]==ACTIONS,"event route")
        check(same(f["initial_state"],initial(c)) and f["context_sha256"]==digest(c),"exact initial state and context")
        check(f["classification"]=="fictional_simulation" and sc["classification"]=="fictional_simulation","fictional-only")
        snap=reproduce(f)
        d1,d2,d3,d4,rec,d5,final=[snap[k] for k in ACTIONS]
        check(d2["active_owner"]=="desk-agent" and d2["pending_owner"]=="technician","pending not active")
        check(d3["active_owner"]=="technician" and d3["pending_owner"] is None,"one accepted owner")
        try: simulate_print(c,d3,correct_device(c)["device_id"])
        except ValueError:check(d3["service"]["view_available"] is True,"view works; print unavailable before D04")
        else:raise ValueError("printing unexpectedly available before D04")
        check(d4["service"]=={"view_available":True,"print_available":True},"exercise-only service restored with actual page rendering")
        check(d3["history"][:2]==d2["history"] and d2["history"][:1]==d1["history"],"original history retained")
        check(requester_view(d3,c["scope"],c["ticket"],"requester")["active_owner"]==d3["active_owner"],"same reference and owner")
        check(requester_view(d3,"fictional-other",c["ticket"],"requester")=={} and requester_view(d3,c["scope"],"F-TICKET-OTHER","requester")=={},"scope isolation")
        check(requester_view(d3,c["scope"],c["ticket"],"other")=={},"actor isolation")
        check(d4["completed"]==f["expected_before_recovery"]["completed"] and d4["status"]==f["expected_before_recovery"]["status"]
              and not valid_destination(c,d4["active_trial"]),"real wrong destination detected after provisional D04")
        check(d4["active_trial"]["page_count"]==f["expected_page_count"] and
              [x["date"] for page in d4["active_trial"]["pages"] for x in page]==f["expected_dates"],"seven dates before recovery, wrong printer")
        denied(c,d4,event(d4,"D05",confirmation_body(c,d4)),"no confirmation before recovery")
        denied(c,d4,event(d4,"D06",closure_body(d4)),"no premature closure")
        check(rec["superseded_trials"]==[d4["active_trial"]] and rec["history"][:4]==d4["history"]
              and valid_destination(c,rec["active_trial"]),"correct destination replaces note, prior retained")
        check(rec["active_trial"]["display_name"]==d4["active_trial"]["display_name"]
              and rec["active_trial"]["room"]==c["room"] and rec["active_trial"]["device_id"]!=d4["active_trial"]["device_id"],"same name is not identity")
        check(rec["active_trial"]["page_count"]==f["expected_page_count"] and
              [x["date"] for page in rec["active_trial"]["pages"] for x in page]==f["expected_dates"],"expected page contents")
        check(d5["confirmation"]["desk"]==c["desk"] and d5["confirmation"]["observed"]==rec["active_trial"]
              and final["closure"]["confirmation_sha256"]==digest(d5["confirmation"]),"actual requester reply linked")
        check(final["completed"]==f["expected_after_recovery"]["completed"] and final["status"]=="closed"
              and final["closure"]["follow_reference"]==c["ticket"] and final["ticket"]==d1["ticket"],"single closed ticket")
        check(measure(final)==f["expected_repetitions"]==0,"no repeated original problem")
        check(requester_view(final,c["scope"],c["ticket"],"requester")["closure_note"]==
              {"follow_reference":c["ticket"],"status":"fictional-closed","closure_sha256":digest(final["closure"]),"simulation_only":True},
              "requester receives simulated closure note on original reference")
        check(final["native_effect"] is False and final["closure"]["native_effect"] is False,"no native effect")
        check(f["interruption"]["prior_trial_sha256"]==digest(d4["active_trial"]) and f["interruption"]["recovery_device"]==rec["active_trial"]["device_id"],
              "interruption metadata matches actual recovery")
        peer=next(other for other in replay["scenarios"] if other["scenario"]!=f["scenario"])
        check(peer["context"]["ticket"]==c["ticket"] and peer["context"]["scope"]!=c["scope"],"same display reference, separate scopes")
        denied(c,initial(c),peer["events"][0],"actual peer scope event cannot enter local queue")
        repeated=apply(c,d3,event(d3,"repeat-problem",{"original_problem":ISSUE,"follow_reference":c["ticket"]}))
        check(measure(repeated)==1 and repeated["completed"]==d3["completed"],"metric detects repeated problem")
        repeated_pending=apply(c,d2,event(d2,"repeat-problem",{"original_problem":ISSUE,"follow_reference":c["ticket"]}))
        accepted_after_repeat=apply(c,repeated_pending,event(repeated_pending,"D03",accept_body(repeated_pending)))
        check(measure(accepted_after_repeat)==1 and accepted_after_repeat["active_owner"]=="technician"
              and accepted_after_repeat["history"][:2]==d2["history"],"repetition does not discard handoff")
        denied(c,d2,event(d2,"D03",accept_body(d2),actor="desk-agent"),"wrong actor cannot accept")
        denied(c,d2,event(d2,"D03",accept_body(d2),guard_reviewed=False),"no implicit acceptance")
        denied(c,d2,event(d2,"D03",accept_body(d2),scope="fictional-other"),"cross-scope acceptance")
        denied(c,d2,event(d2,"D03",accept_body(d2),ticket="F-TICKET-OTHER"),"wrong ticket")
        denied(c,d2,event(d2,"D03",accept_body(d2),prior_sha256="0"*64),"wrong history")
        denied(c,d3,f["events"][2],"duplicate acceptance event")
        bad=clone(f["events"][4]);bad["body"]["replacement_trial"]=d4["active_trial"]
        denied(c,d4,bad,"duplicate display name cannot resolve room")
        wrong=confirmation_body(c,rec);wrong["trial_sha256"]=digest(d4["active_trial"])
        denied(c,rec,event(rec,"D05",wrong),"stale trial despite matching dates")
        wrong=confirmation_body(c,rec);wrong["desk"]="F-DESK-OTHER"
        denied(c,rec,event(rec,"D05",wrong),"wrong desk")
        wrong=confirmation_body(c,rec);wrong["observed"]["pages"][-1].pop()
        denied(c,rec,event(rec,"D05",wrong),"missing date/page content")
        wrong=confirmation_body(c,rec);wrong["confirmed"]=1
        denied(c,rec,event(rec,"D05",wrong),"numeric value is not confirmation")
        wrong=confirmation_body(c,rec);wrong["observed"]["page_count"]+=1
        denied(c,rec,event(rec,"D05",wrong),"wrong reported page count")
        denied(c,rec,event(rec,"D05",confirmation_body(c,rec),guard_reviewed=False),"requester refusal/absence")
        denied(c,d5,event(d5,"D06",closure_body(d5),guard_reviewed=False),"no unreviewed closure")
        denied(c,final,event(final,"repeat-problem",{"original_problem":ISSUE,"follow_reference":c["ticket"]}),"closed ticket")
        bad=clone(f["events"][0]);bad["body"]["participant_name"]="fictional extra field"
        denied(c,initial(c),bad,"privacy closed intake")
        polluted=clone(c);polluted["schedule"][0]["meeting_details"]="fictional extra field"
        try: initial(polluted)
        except ValueError:check(True,"privacy closed sample")
        else:raise ValueError("unexpected schedule detail")
        permit={"fictional_permit":True,"scope":c["scope"],"ticket":c["ticket"],
                "closure_sha256":digest(final["closure"]),"public_release_authorized":False}
        p=candidate_projection(final,permit)
        check(set(p)==set(replay["projection"]["allowed_candidate_fields"])
              and not set(p)&set(replay["projection"]["private_fields"]),"candidate allowlist")
        for invalid in (None,{**permit,"scope":"fictional-other"},{**permit,"ticket":"F-TICKET-OTHER"},
                        {**permit,"closure_sha256":"0"*64},{**permit,"public_release_authorized":True}):
            check(candidate_projection(final,invalid)=={},"no unauthorized disclosure")
        check(candidate_projection(rec,permit)=={},"no partial projection")
        if f["scenario"]=="correction":
            rejected=f["withdrawn_confirmation"]
            check(rejected["observed"]["page_count"]==rec["active_trial"]["page_count"] and
                  rejected["trial_sha256"]!=digest(rec["active_trial"]),"withdrawn reply same count, wrong trial")
            denied(c,rec,event(rec,"D05",rejected),"withdrawn reply cannot authorize closure")
        summaries.append({"scenario":f["scenario"],"ticket":c["ticket"],"interruption_before":"D05",
                         "before":{"completed_provisional":d4["completed"],"blocked":["D05","D06"],"wrong_device":d4["active_trial"]["device_id"]},
                         "after":{"completed":final["completed"],"status":final["status"],"correct_device":rec["active_trial"]["device_id"],
                                  "page_count":rec["active_trial"]["page_count"],"dates":f["expected_dates"],
                                  "repetitions_after_reassignment":measure(final),"active_owner":final["active_owner"]}})
    return {"assignment":"R095","fixture_checks":total,"scenarios":summaries,"status":"pass","native_effect":False}


def main():
    pack,replay=[json.loads((ROOT/name).read_text(encoding="utf-8")) for name in ("pack.json","replay.json")]
    result=checks(pack,replay)
    if len(sys.argv)==3 and sys.argv[1]=="--scenario":
        result={**result,"scenarios":[s for s in result["scenarios"] if s["scenario"]==sys.argv[2]]}
        require(bool(result["scenarios"]),"unknown scenario")
    else:
        require(len(sys.argv)==1,"use --scenario original|transfer|correction")
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
