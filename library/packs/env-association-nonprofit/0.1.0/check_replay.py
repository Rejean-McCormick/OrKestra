"""Fixed E004 fictional conflict and accountability checks; no task/identity/publication engine."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import json
import sys
import unittest

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / "rehearsal.json").read_text())
PACK = json.loads((ROOT / "pack.json").read_text())
G,V,E,A = [m["id"] for m in PACK["models"]]
MARKER = "allow_this_fixture_only"


def digest(obj):
    return sha256(json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def decision(scope,actor,ref,rev,sha,kind,**extra):
    return {"scope":scope,"actor":actor,"ref":ref,"revision":rev,"sha256":sha,"decision":kind,"fictional":True,**extra}


def valid_receipt(r,scope,source,target,kind,ref,rev,payload):
    b={"classification":"fictional_candidate_receipt","scope":scope,"source_model":source,"target_model":target,"kind":kind,"source_ref":ref,"revision":rev,"payload":payload,"consent":"explicit-fixture-only","native_effect":False}
    return r==dict(b,sha256=digest(b))


def state(model,done):
    steps=next(m["scenarios"][0]["steps"] for m in PACK["models"] if m["id"]==model)
    return {"completed":[s["id"] for s in steps if s["id"] in done],"blocked":[s["id"] for s in steps if s["id"] not in done]}


def interval(s,e):
    return type(s) is int and type(e) is int and 0<=s<e<1440


def overlap(x,y):
    if x["day"]!=y["day"]:return 0
    return max(0,min(x["end_min"],y["end_min"])-max(x["start_min"],y["start_min"]))


def chain(records,scope,head,key,ref):
    previous=None
    try:
        for e in records:
            r=e["record"]
            if (r["scope"]!=scope or r[key]!=ref or type(r["revision"]) is not int
                or r["revision"]!=(previous["record"]["revision"]+1 if previous else 1)
                or r["previous_sha256"]!=(previous["sha256"] if previous else None)
                or e["sha256"]!=digest(r)):return None
            previous=e
        if previous and head=={"revision":previous["record"]["revision"],"sha256":previous["sha256"]}:return previous
    except (KeyError,TypeError,ValueError):return None
    return None


def chair_authority(ctx):
    g=ctx["governance"];scope=ctx["scope"]
    r={"classification":"fictional_institution_authority_port","scope":scope,"association":g["association"],"chair":g["chair"],"revision":1,"actions":["admit-membership","approve-mandate","approve-fictional-preview"],"authority":"fixture-board-only","native_effect":False}
    return g["scope"]==scope and g["chair_authority"]=={"record":r,"sha256":digest(r),"reviewed":True}


def governance(ctx,mandates=None):
    g=ctx["governance"];scope=ctx["scope"];done=[];receipt=None;people=set();mandate=None
    if chair_authority(ctx):
        refs=set()
        for item in g["invites"]:
            r=item["record"];ref=r["ref"];person=r["invitee"];sha=item["sha256"]
            if (r["scope"]!=scope or r["assoc"]!=g["association"] or r["revision"]!=1 or sha!=digest(r)
                or ref in refs or person in people or item["acceptance"]!=decision(scope,person,ref,1,sha,"accept-membership")
                or item["admission"]!=decision(scope,g["chair"],ref,1,sha,"admit-membership")):
                people=set();break
            people.add(person);refs.add(ref)
        if people=={g["coordinator"],g["member"],g["reviewer"]}:done.append("review-members")
    if g["scope"]==scope and g["disclosure"]["scope"]==scope and g["disclosure"]["member"]==g["member"] and g["disclosure"]["recused"] is True:done.append("record-disclosure")
    ref=g["mandates"][0]["record"]["ref"]
    current=chain(mandates if mandates is not None else g["mandates"],scope,g["head"],"ref",ref)
    if {"review-members","record-disclosure"}<=set(done) and current:
        r=current["record"];sha=current["sha256"];rev=r["revision"]
        if (rev==2 and r["coordinator"]==g["coordinator"] and r["recused"]==g["member"]
            and len({g["chair"],g["reviewer"],g["member"],g["coordinator"]})==4
            and r["action"]=="reassign-after-acceptance" and interval(r["start_min"],r["end_min"])
            and g["chair_accept"]==decision(scope,g["chair"],ref,rev,sha,"approve-mandate")):
            done.append("choose-mandate")
            if g["review_accept"]==decision(scope,g["reviewer"],ref,rev,sha,"independent-review"):
                done.append("review-mandate")
                if g["coordinator_accept"]==decision(scope,g["coordinator"],ref,rev,sha,"acknowledge-scope"):
                    body={k:r[k] for k in ("coordinator","shift_id","event_id","action","start_min","end_min")};body["mandate_sha256"]=sha
                    if valid_receipt(g["receipt"],scope,G,V,"delegation",ref,rev,body):
                        done.append("offer-delegation");receipt=g["receipt"];mandate=body
    return dict(state(G,done),members=sorted(people),chair_authority=chair_authority(ctx),receipt=receipt,mandate=mandate)


def tally_review(ctx,recovered=True):
    e=ctx["event"];scope=ctx["scope"];done=[];tally=None;receipt=None
    if e is None or e["scope"]!=scope:return done,tally,receipt
    q=e["tally"];r=q["record"];ref=r["ref"]
    if r["scope"]==scope and r["revision"]==1 and q["sha256"]==digest(r):
        rows=r["paper"]+r["tablet"]
        if all(set(x)=={"slip","choice"} and x["choice"] in ("Blue","Green") and (x["slip"] is None or x["slip"] in ("01","02","03","04")) for x in rows):
            done.append("collect-slips")
            if recovered:
                votes={};torn=0;repeat=0
                for x in rows:
                    if x["slip"] is None:torn+=1;continue
                    choices=votes.setdefault(x["slip"],[])
                    if x["choice"] in choices:repeat+=1
                    choices.append(x["choice"])
                resolved=[v[0] for v in votes.values() if len(set(v))==1]
                counts={"Blue":resolved.count("Blue"),"Green":resolved.count("Green"),"unresolved":torn+sum(len(set(v))>1 for v in votes.values()),"identical_repeats":repeat}
                done.append("reconcile-slips")
                if e["tally_review"]==decision(scope,"paper-steward",ref,1,q["sha256"],"review-aggregate",aggregate=counts):
                    done.append("accept-tally");tally=counts
                    if valid_receipt(e["tally_receipt"],scope,E,A,"anonymous-aggregate",ref,1,dict(counts,source_sha256=q["sha256"])):receipt=e["tally_receipt"]
    return done,tally,receipt


def booking(ctx,phase,records=None,recover_tally=True):
    full=ctx["recipe"]=="full-environment";src=ctx["event"] if full else ctx["booking_port"];scope=ctx["scope"]
    done,tally,tally_receipt=tally_review(ctx,recover_tally) if full else ([],None,None)
    result={"record":None,"desk_receipt":None,"summary_receipt":None,"tally":tally,"tally_receipt":tally_receipt,"port_only":not full}
    def finish():return dict(state(E,done),**result) if full else result
    if src is None or src["scope"]!=scope or (not full and src["classification"]!="fictional_external_booking_port"):return finish()
    head=src["heads"][phase];ref=src["bookings"][0]["record"]["event_id"]
    cur=chain(records if records is not None else src["bookings"][:head["revision"]],scope,head,"event_id",ref)
    if not cur:return finish()
    r=cur["record"];sha=cur["sha256"];rev=r["revision"]
    if not interval(r["start_min"],r["end_min"]) or not r["day"].startswith("FICTIONAL-"):return finish()
    done.append("select-booking")
    if cur["hall_accept"]==decision(scope,"hall",ref,rev,sha,"confirm-venue") and type(r["tables_available"]) is int and r["tables_available"]==2:done.append("confirm-venue")
    if cur["leader_accept"]==decision(scope,"activity-leader",ref,rev,sha,"confirm-resources") and type(r["tables_required"]) is int and 0<r["tables_required"]<=r["tables_available"]:done.append("confirm-activity")
    if cur["duty_accept"]==decision(scope,r["event_duty"],ref,rev,sha,"accept-event-duty"):done.append("confirm-duty")
    if {"confirm-venue","confirm-activity","confirm-duty"}<=set(done):
        result["record"]=dict(r,booking_sha256=sha)
        body={k:r[k] for k in ("event_id","day","start_min","end_min","event_duty")};body["booking_sha256"]=sha
        if valid_receipt(cur["desk_receipt"],scope,E if full else "fixture-booking-port",V,"booking-conflict-check",ref,rev,body):result["desk_receipt"]=cur["desk_receipt"]
        public={k:r[k] for k in ("event_id","title","day","start_min","end_min","venue","tables_available","tables_required")};public["booking_sha256"]=sha
        if full and valid_receipt(cur["summary_receipt"],scope,E,A,"booking-summary",ref,rev,public):result["summary_receipt"]=cur["summary_receipt"]
        if result["desk_receipt"] and (not full or result["summary_receipt"]):done.append("offer-booking")
    return finish()


def desk(ctx,phase,gov,book):
    d=ctx["desk"];scope=ctx["scope"];done=[];active=[];held=[];receipt=None;replacement_count=0;matched=[];historical_conflict=None
    def finish():
        covered=len(active);uncovered=sum(t["end_min"]-t["start_min"] for t in held) if historical_conflict is not None else None
        scheduled=None
        if historical_conflict is not None:
            scheduled=sum(overlap(t,u)>0 and (t["volunteer"]==u["volunteer"] or t["table"]==u["table"]) for i,t in enumerate(active) for u in active[i+1:])
            if book["record"]:
                scheduled+=sum(s["volunteer"]==book["record"]["event_duty"] and overlap(s,book["record"])>0 for s in active)
        return dict(state(V,done),active_shifts=active,held_shifts=held,confirmed_shifts=covered,
                    uncovered_minutes=uncovered,detected_conflict_minutes=historical_conflict,
                    replacement_count=replacement_count,scheduled_overlaps=scheduled,
                    matched_items=matched,coverage_receipt=receipt)
    if d["scope"]!=scope:return finish()
    shifts=d["shifts"];valid=[]
    for s in shifts:
        r=s["record"];sha=s["sha256"]
        if (r["scope"]!=scope or r["revision"]!=1 or sha!=digest(r) or not interval(r["start_min"],r["end_min"])
            or r["end_min"]-r["start_min"]!=60 or s["acceptance"]!=decision(scope,r["volunteer"],r["ref"],1,sha,"accept-shift")):return finish()
        valid.append(r)
    if len(valid)!=2 or valid[0]["ref"]==valid[1]["ref"]:return finish()
    if overlap(valid[0],valid[1]) and (valid[0]["volunteer"]==valid[1]["volunteer"] or valid[0]["table"]==valid[1]["table"]):return finish()
    first,second=valid;done.append("check-existing")
    if not book["record"] or not book["desk_receipt"]:
        # Current booking unknown: cannot safely classify conflict; retain original evidence, project no active shift.
        return finish()
    r=book["record"];rev=r["revision"];eid=r["event_id"];bsha=r["booking_sha256"]
    bbody={k:r[k] for k in ("event_id","day","start_min","end_min","event_duty","booking_sha256")}
    source=E if ctx["recipe"]=="full-environment" else "fixture-booking-port"
    if not valid_receipt(book["desk_receipt"],scope,source,V,"booking-conflict-check",eid,rev,bbody):return finish()
    done.append("read-booking")
    conflicts=[(s,overlap(s,r) if s["volunteer"]==r["event_duty"] else 0) for s in valid]
    historical_conflict=sum(minutes for _,minutes in conflicts);done.append("detect-conflict")
    active=[s for s,minutes in conflicts if not minutes];held=[s for s,minutes in conflicts if minutes]
    if held==[first]:
        # Validate the specific offer against current booking, original shift, governance scope and version.
        o=d["offer"];q=o["record"];osha=o["sha256"];m=gov["mandate"]
        expected={"scope":scope,"ref":first["ref"],"revision":2,"previous_sha256":shifts[0]["sha256"],"booking_sha256":bsha,"volunteer":q["volunteer"],"day":first["day"],"start_min":first["start_min"],"end_min":first["end_min"],"table":first["table"],"label":first["label"],"sequence":1,"mandate_sha256":m["mandate_sha256"] if m else None}
        if (m and gov["receipt"] and valid_receipt(gov["receipt"],scope,G,V,"delegation",gov["receipt"]["source_ref"],2,m)
            and m=={"coordinator":ctx["governance"]["coordinator"],"shift_id":first["ref"],"event_id":eid,"action":"reassign-after-acceptance","start_min":first["start_min"],"end_min":first["end_min"],"mandate_sha256":m["mandate_sha256"]}
            and q==expected and osha==digest(q) and q["volunteer"]!=r["event_duty"]
            and not (overlap(q,second) and (q["volunteer"]==second["volunteer"] or q["table"]==second["table"]))
            and d["offer_proposer"]==decision(scope,m["coordinator"],first["ref"],2,osha,"offer-relief",sequence=1,mandate_sha256=m["mandate_sha256"])):
            done.append("offer-relief")
            if phase=="conflict":
                # Pending main fixture; a separate decline variant is tested below.
                if d["conflict_response"]!="pending":return finish()
            elif phase in ("accepted","committed"):
                ac=decision(scope,q["volunteer"],first["ref"],2,osha,"accept-relief",sequence=2)
                if d["acceptance"]==ac:
                    done.append("accept-relief")
                    if phase=="committed" and d["commit"]==decision(scope,m["coordinator"],first["ref"],2,osha,"commit-reassignment",sequence=3,accepted_reply_sha256=digest(ac),mandate_sha256=m["mandate_sha256"]):
                        done.append("commit-reassignment");active.append(q);held=[];replacement_count=1
                        if d["claim_codes"]==["P1","P2","P3"] and d["ack"]==decision(scope,q["volunteer"],first["ref"],2,osha,"acknowledge-items",sequence=4,matched=d["claim_codes"]):
                            done.append("acknowledge-items");matched=d["claim_codes"]
    if len(active)==2 and not held and finish()["scheduled_overlaps"]==0 and (replacement_count==0 or "acknowledge-items" in done):
        body={"event_id":eid,"booking_sha256":bsha,"planned_shifts":2,"confirmed_shifts":len(active),"scheduled_overlaps":0,"uncovered_minutes":0,"replacement_count":replacement_count}
        matches=[q for q in d["coverage_receipts"] if valid_receipt(q,scope,V,A,"aggregate-coverage",eid,rev,body)]
        if len(matches)==1 and ctx["recipe"]=="full-environment":receipt=matches[0]
    return finish()


def accountability(ctx,phase,gov,book,desk_result,records=None):
    a=ctx["accountability"];scope=ctx["scope"];done=[];summary=None
    if a is None:return None
    def finish():return dict(state(A,done),summary=summary)
    if a["scope"]!=scope:return finish()
    br=book["record"];cr=desk_result["coverage_receipt"];tr=book["tally_receipt"];er=book["summary_receipt"]
    if not br:return finish()
    rev=br["revision"];eid=br["event_id"];bsha=br["booking_sha256"]
    public={k:br[k] for k in ("event_id","title","day","start_min","end_min","venue","tables_available","tables_required","booking_sha256")}
    if er and tr and valid_receipt(er,scope,E,A,"booking-summary",eid,rev,public):
        t=book["tally"]
        if t and valid_receipt(tr,scope,E,A,"anonymous-aggregate",tr["source_ref"],1,dict(t,source_sha256=tr["payload"]["source_sha256"])):done.append("read-current-event")
    body={"event_id":eid,"booking_sha256":bsha,"planned_shifts":2,"confirmed_shifts":desk_result["confirmed_shifts"],"scheduled_overlaps":desk_result["scheduled_overlaps"],"uncovered_minutes":desk_result["uncovered_minutes"],"replacement_count":desk_result["replacement_count"]}
    if cr and desk_result["confirmed_shifts"]==2 and valid_receipt(cr,scope,V,A,"aggregate-coverage",eid,rev,body):done.append("read-coverage")
    if {"read-current-event","read-coverage"}<=set(done):
        head=a["heads"][phase];ref=a["summaries"][0]["record"]["ref"]
        cur=chain(records if records is not None else a["summaries"][:head["revision"]],scope,head,"ref",ref)
        expected={"classification":"fictional_public_summary","event_title":br["title"],"day":br["day"],"start_min":br["start_min"],"end_min":br["end_min"],"planned_shifts":2,"confirmed_shifts":2,"scheduled_overlaps":0,"uncovered_minutes":0,"replacement_count":desk_result["replacement_count"],"design_totals":{"Blue":book["tally"]["Blue"],"Green":book["tally"]["Green"]},"unresolved_slips":book["tally"]["unresolved"]}
        if cur and cur["record"]["revision"]==rev and cur["record"]["booking_sha256"]==bsha and cur["record"]["coverage_receipt_sha256"]==cr["sha256"] and cur["record"]["tally_receipt_sha256"]==tr["sha256"] and cur["record"]["public"]==expected:
            done.append("prepare-summary");sha=cur["sha256"]
            if cur["review"]==decision(scope,ctx["governance"]["reviewer"],ref,rev,sha,"review-public-allowlist"):
                done.append("review-summary")
                if gov["chair_authority"] and ctx["governance"]["reviewer"] in gov["members"] and cur["chair"]==decision(scope,ctx["governance"]["chair"],ref,rev,sha,"approve-fictional-preview"):
                    done.append("approve-preview");summary=dict(expected,summary_revision=rev,native_effect=False)
    return finish()


def replay(ctx,phase,booking_records=None,mandates=None,recover_tally=True,summary_records=None):
    gov=governance(ctx,mandates)
    book=booking(ctx,phase,booking_records,recover_tally)
    vol=desk(ctx,phase,gov,book)
    acc=accountability(ctx,phase,gov,book,vol,summary_records)
    return {G:gov,E:book if ctx["event"] is not None else None,V:vol,A:acc,"booking_port_used":book["port_only"],"booking_revision":book["record"]["revision"] if book["record"] else None,"native_effect":False}


def public_view(ctx,scope,audience,marker,phase):
    if (scope,audience,marker)!=(ctx["scope"],"fictional-public-preview",MARKER):return {}
    a=replay(ctx,phase)[A]
    return a["summary"] if a and a["summary"] else {}


def desk_board(ctx,scope,audience,marker,phase,actor):
    if (scope,audience,marker)!=(ctx["scope"],"fixture-shift-coordinator",MARKER):return {}
    gov=governance(ctx)
    if not gov["mandate"] or actor!=gov["mandate"]["coordinator"]:return {}
    d=replay(ctx,phase)[V]
    return {"active":[{k:s[k] for k in ("ref","revision","start_min","end_min","table","volunteer")} for s in d["active_shifts"]],
            "held_count":len(d["held_shifts"]),"uncovered_minutes":d["uncovered_minutes"]}


class TestE004(unittest.TestCase):
    def fixtures(self):return deepcopy(DATA["contexts"])

    def test_mandatory_phases(self):
        a,_=self.fixtures();old=a["desk"]["shifts"][0]["record"];other=a["desk"]["shifts"][1]["record"]
        for phase,want in DATA["expected"]["phases"].items():
            x=replay(a,phase);d=x[V]
            self.assertEqual(x["booking_revision"],want["booking_revision"])
            for k in ("confirmed_shifts","uncovered_minutes","replacement_count"):self.assertEqual(d[k],want[k])
            self.assertEqual(bool(x[A]["summary"]),want["summary_visible"]);self.assertIn(other,d["active_shifts"]);self.assertFalse(x["native_effect"])
            self.assertEqual(d["scheduled_overlaps"],0)
            if phase in ("conflict","accepted"):
                self.assertIn(old,d["held_shifts"]);self.assertNotIn(old,d["active_shifts"]);self.assertEqual(d["detected_conflict_minutes"],60)
                self.assertNotIn("commit-reassignment",d["completed"])
        self.assertEqual(d["matched_items"],["P1","P2","P3"])
        self.assertNotIn(old,d["active_shifts"]);self.assertIn(a["desk"]["offer"]["record"],d["active_shifts"])
        self.assertEqual(x[A]["summary"]["summary_revision"],2)

    def test_acceptance_not_commit(self):
        a,_=self.fixtures();x=replay(a,"accepted");self.assertIn("accept-relief",x[V]["completed"]);self.assertFalse(x[A]["summary"])
        for case in ("decline","wrong_digest","sequence"):
            a,_=self.fixtures()
            if case=="decline":a["desk"]["acceptance"]=a["desk"]["decline_variant"]
            elif case=="wrong_digest":a["desk"]["commit"]["accepted_reply_sha256"]="0"*64
            else:a["desk"]["commit"]["sequence"]=1
            x=replay(a,"committed");self.assertEqual(x[V]["confirmed_shifts"],1);self.assertEqual(x[V]["replacement_count"],0);self.assertIsNone(x[A]["summary"])

    def test_mandate_and_permissions(self):
        a,_=self.fixtures()
        for mode in ("chair","reviewer","membership","mandate_scope","coordinator"):
            a,_=self.fixtures();g=a["governance"]
            if mode=="chair":g["chair_authority"]["reviewed"]=False
            if mode=="reviewer":g["review_accept"]["actor"]=g["member"]
            if mode=="membership":g["invites"][0]["acceptance"]["decision"]="decline-membership"
            if mode=="mandate_scope":g["receipt"]["scope"]="foreign"
            if mode=="coordinator":a["desk"]["commit"]["actor"]="OTHER"
            x=replay(a,"committed");self.assertEqual(x[V]["confirmed_shifts"],1);self.assertIsNone(x[A]["summary"])
        a,_=self.fixtures();self.assertEqual(replay(a,"committed",mandates=a["governance"]["mandates"][:1])[V]["confirmed_shifts"],1)

    def test_exact_slot_and_no_overlap(self):
        a,_=self.fixtures();q=a["desk"]["offer"]["record"];q["volunteer"]=a["desk"]["shifts"][0]["record"]["volunteer"];a["desk"]["offer"]["sha256"]=digest(q)
        self.assertEqual(replay(a,"committed")[V]["replacement_count"],0)
        a,_=self.fixtures();a["desk"]["offer"]["record"]["end_min"]=910
        self.assertEqual(replay(a,"committed")[V]["replacement_count"],0)

    def test_stale_booking_and_receipt(self):
        a,b=self.fixtures();x=replay(a,"committed",booking_records=a["event"]["bookings"][:1])
        self.assertIsNone(x["booking_revision"]);self.assertIsNone(x[A]["summary"]);self.assertEqual(x[E]["tally"]["Blue"],1)
        for key,value in (("scope",b["scope"]),("consent","deny"),("target_model","public-accountability"),("revision",1)):
            a,_=self.fixtures();q=a["event"]["bookings"][1]["desk_receipt"];q[key]=value;q["sha256"]=digest({k:v for k,v in q.items() if k!="sha256"})
            self.assertIsNone(replay(a,"committed")[A]["summary"])

    def test_event_confirmation_independent_tally(self):
        a,_=self.fixtures();a["event"]["bookings"][1]["hall_accept"]["revision"]=1
        x=replay(a,"committed");self.assertIsNone(x[E]["record"]);self.assertEqual(x[E]["tally"],DATA["expected"]["anonymous_tally"])
        a,_=self.fixtures();x=replay(a,"committed",recover_tally=False)
        self.assertTrue(x[E]["record"]);self.assertEqual(x[V]["confirmed_shifts"],2);self.assertIsNone(x[A]["summary"])

    def test_anonymous_tally(self):
        a,_=self.fixtures();x=replay(a,"committed");self.assertEqual(x[E]["tally"],DATA["expected"]["anonymous_tally"])
        a["event"]["tally"]["record"]["paper"][0]["name"]="FICTIONAL-NAME"
        a["event"]["tally"]["sha256"]=digest(a["event"]["tally"]["record"])
        self.assertIsNone(replay(a,"committed")[E]["tally"])

    def test_publication_exact_version(self):
        a,_=self.fixtures();self.assertIsNone(replay(a,"committed",summary_records=a["accountability"]["summaries"][:1])[A]["summary"])
        for record in ("review","chair"):
            a,_=self.fixtures();a["accountability"]["summaries"][1][record]["revision"]=1
            self.assertIsNone(replay(a,"committed")[A]["summary"])
        a,_=self.fixtures();a["accountability"]["summaries"][1]["record"]["public"]["private_contact"]="FICTIONAL-PRIVATE"
        a["accountability"]["summaries"][1]["sha256"]=digest(a["accountability"]["summaries"][1]["record"])
        a["accountability"]["heads"]["committed"]["sha256"]=a["accountability"]["summaries"][1]["sha256"]
        self.assertIsNone(replay(a,"committed")[A]["summary"])

    def test_privacy_and_scope(self):
        a,b=self.fixtures();s=a["scope"];view=public_view(a,s,"fictional-public-preview",MARKER,"committed")
        self.assertEqual(view["replacement_count"],1)
        for forbidden in ["PRIVATE","VOL-","COORD-","MEMBER-","SHIFT-","slip\"","sha256","scope","contact","reason","volunteer","receipt"]:
            self.assertNotIn(forbidden,json.dumps(view))
        self.assertEqual(public_view(a,b["scope"],"fictional-public-preview",MARKER,"committed"),{})
        self.assertEqual(public_view(a,s,"fictional-public-preview","deny","committed"),{})
        self.assertEqual(public_view(a,s,"fictional-public-preview",MARKER,"conflict"),{})
        board=desk_board(a,s,"fixture-shift-coordinator",MARKER,"committed",a["governance"]["coordinator"]);self.assertEqual(len(board["active"]),2)
        self.assertNotIn("PRIVATE",json.dumps(board));self.assertEqual(desk_board(a,s,"fixture-shift-coordinator",MARKER,"committed","OTHER"),{});self.assertEqual(desk_board(a,s,"fictional-public-preview",MARKER,"committed",a["governance"]["coordinator"]),{})

    def test_coverage_receipt_or_missing_ack(self):
        a,_=self.fixtures();a["desk"]["ack"]["matched"]=["P1","P2"]
        x=replay(a,"committed");self.assertEqual(x[V]["confirmed_shifts"],2);self.assertEqual(x[V]["matched_items"],[]);self.assertIsNone(x[A]["summary"])
        a,_=self.fixtures();a["desk"]["coverage_receipts"][1]["consent"]="deny"
        self.assertIsNone(replay(a,"committed")[A]["summary"])

    def test_lean_independent_port(self):
        a,b=self.fixtures();x=replay(b,"committed");self.assertIsNone(x[E]);self.assertIsNone(x[A]);self.assertTrue(x["booking_port_used"])
        self.assertEqual(x[V]["confirmed_shifts"],2);self.assertIsNone(x[V]["coverage_receipt"])
        self.assertEqual(x[V]["active_shifts"][-1]["ref"],"SHIFT-B1")
        b["booking_port"]["bookings"]=a["event"]["bookings"]
        self.assertIsNone(replay(b,"committed")["booking_revision"])

    def test_mapping_dag(self):
        for m in PACK["models"]:
            seen=set()
            for s,ref in zip(m["scenarios"][0]["steps"],DATA["source_to_local"][m["id"]],strict=True):
                src=next(t for t in DATA["source_workflows"][ref["source_workflow"]]["steps"] if t["id"]==ref["source_decision"])
                self.assertEqual(s["id"],ref["local_step"]);self.assertEqual(s["pattern_ref"],"pattern:"+src["pattern"]);self.assertTrue(set(s["needs"])<=seen);seen.add(s["id"])
        for phase in DATA["expected"]["phases"]:
            x=replay(DATA["contexts"][0],phase)
            for m in PACK["models"]:
                done=set(x[m["id"]]["completed"])
                for t in m["scenarios"][0]["steps"]:
                    if t["id"] in done:self.assertTrue(set(t["needs"])<=done)


def report():
    a,b=DATA["contexts"];rows=[]
    for phase in ("initial","conflict","accepted","committed"):
        x=replay(a,phase);vol=x[V]
        rows.append({"phase":phase,"booking_revision":x["booking_revision"],"confirmed_shifts":vol["confirmed_shifts"],"held_shift_count":len(vol["held_shifts"]),
                     "detected_conflict_minutes":vol["detected_conflict_minutes"],"uncovered_minutes":vol["uncovered_minutes"],"replacement_count":vol["replacement_count"],
                     "scheduled_overlaps":vol["scheduled_overlaps"],"matched_item_count":len(vol["matched_items"]),
                     "independent_shift_retained":a["desk"]["shifts"][1]["record"] in vol["active_shifts"],
                     "anonymous_aggregate":x[E]["tally"],"public_summary":public_view(a,a["scope"],"fictional-public-preview",MARKER,phase),
                     "local_checkpoints":{m:{k:x[m][k] for k in ("completed","blocked")} for m in (G,V,E,A)},"native_effect":False})
    lb=replay(b,"committed")
    return {"classification":"fictional_simulation","lifecycle":rows,"independent_lean":{"scope":b["scope"],"booking_port_only":lb["booking_port_used"],"confirmed_shifts":lb[V]["confirmed_shifts"],"event_selected":False,"accountability_selected":False},"native_effect":False}

if __name__=="__main__":
    if sys.argv[1:]==["--report"]:print(json.dumps(report(),indent=2))
    elif sys.argv[1:]==["--public-summary"]:print(json.dumps(public_view(DATA["contexts"][0],DATA["contexts"][0]["scope"],"fictional-public-preview",MARKER,"committed"),indent=2))
    else:unittest.main(verbosity=2)
