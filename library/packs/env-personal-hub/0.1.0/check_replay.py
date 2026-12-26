"""Fixed offline E001 scenario checks. No owner adapter, identity or publication engine."""
from copy import deepcopy
from hashlib import sha256
import json
import sys
from pathlib import Path
import unittest

ROOT=Path(__file__).parent
DATA=json.loads((ROOT/"rehearsal.json").read_text())
PACK=json.loads((ROOT/"pack.json").read_text())
FIXTURE_MARKER="allow_this_fixture_only"
ISSUER="fiction-municipality-public"
MODEL_IDS=[m["id"] for m in PACK["models"]]


def digest(o):
    return sha256(json.dumps(o,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def event_valid(e,uid,previous):
    r=e["record"]
    return (e["sha256"]==digest(r) and e["issuer_review"]=="fixture-confirmed-no-native-authority"
            and r["source_id"]==uid and r["issuer"]==ISSUER and r["classification"]=="fictional_public_notice"
            and r["rights"]=="fictional-reference-only" and r["review_date"]=="2026-12-23"
            and type(r["revision"]) is int and r["revision"]==(previous["record"]["revision"]+1 if previous else 1)
            and r["previous_sha256"]==(previous["sha256"] if previous else None)
            and r["status"] in ("active","withdrawn")
            and (r["status"]!="withdrawn" or (r["slot"] is None and r["location"] is None))
            and (r["status"]!="active" or (isinstance(r["slot"],str) and isinstance(r["location"],str))))


def public_sources(events,heads):
    """Per-source version chain and explicit current-head fixture. Fail closed, not fallback."""
    result={}
    for uid,head in heads.items():
        current=None;valid=True
        try:
            chain=[e for e in events if e.get("record",{}).get("source_id")==uid]
            for e in chain:
                if not event_valid(e,uid,current):
                    valid=False;break
                current=e
            if not (valid and current and head=={"revision":current["record"]["revision"],"sha256":current["sha256"],"issuer":ISSUER}):
                result[uid]={"status":"held","current":None}
            elif current["record"]["status"]=="withdrawn":
                result[uid]={"status":"withdrawn","current":None}
            else:
                result[uid]={"status":"active","current":current}
        except (KeyError,TypeError,ValueError):
            result[uid]={"status":"held","current":None}
    return result


def public_row(e):
    return {k:e["record"][k] for k in ("source_id","revision","issuer","title","slot","location")}


def municipality_view(events,heads,audience,marker):
    """Only issuer's fictional public records; takes no personal context input."""
    if (audience,marker)!=(ISSUER,FIXTURE_MARKER):return {}
    return {k:public_row(v["current"]) for k,v in public_sources(events,heads).items() if v["status"]=="active"}


def valid_receipt(receipt,scope,source_model,target_model,kind,ref,revision,payload):
    body={"classification":"fictional_candidate_receipt","scope":scope,"source_model":source_model,"target_model":target_model,
          "kind":kind,"source_ref":ref,"revision":revision,"payload":payload,"consent":"explicit-fixture-only","native_effect":False}
    return receipt==dict(body,sha256=digest(body))


def review_ok(obj,scope,actor,key,value):
    return obj=={"scope":scope,"actor":actor,key:value,"fictional":True}


def edge_count(tiles):
    cells={tuple(t) for t in tiles}
    if len(tiles)!=len(cells) or any(len(t)!=2 or any(type(n) is not int for n in t) for t in cells):
        return None
    return sum((x+dx,y+dy) not in cells for x,y in cells for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)))


def state(model,completed):
    steps=[s["id"] for m in PACK["models"] if m["id"]==model for s in m["scenarios"][0]["steps"]]
    return {"completed":[s for s in steps if s in completed],"blocked":[s for s in steps if s not in completed]}


def study_replay(ctx,recovered=True):
    scope=ctx["scope"];s=ctx["learning"];p=s["plan"];old=s["cached_page"];new=s["current_page"];peer=s["peer_review"];acc=s["learner_acceptance"]
    done=[];slot=None;sample=None;counts=None
    if s["scope"]==p["scope"]==old["scope"]==new["scope"]==scope and p["revision"]==2 and new["private_plan_ref"]==p["course_ref"] and old["id"]==new["id"]:
        done.append("save-question")
    if "save-question" in done and recovered and old["revision"]==1 and new["revision"]==2 and new["supersedes_revision"]==old["revision"] and new["question"]!=old["question"]:
        done.append("restore-page")
    if "save-question" in done and s["resource_check"]=={"scope":scope,"actor":"librarian","reference":"FIC-RESOURCE-"+("A" if ctx["recipe"]=="full-environment" else "B"),"status":"reference-checked","fictional":True}:
        done.append("check-resource")
    if {"restore-page","check-resource"}<=set(done):
        row,square=edge_count(new["row"]),edge_count(new["square"])
        if row==10 and square==8 and len(new["row"])==len(new["square"])==4 and peer=={"scope":scope,"actor":"study-partner","page":new["id"],"revision":new["revision"],"row_edges":row,"square_edges":square,"checked":True,"fictional":True}:
            done.append("peer-review");counts={"row_edges":row,"square_edges":square}
    if "peer-review" in done and acc=={"scope":scope,"actor":"adult-learner","page":new["id"],"revision":new["revision"],"accepted":True,"fictional":True}:
        done.append("accept-study")
        body={"block_id":p["block_id"],"start_min":p["start_min"],"end_min":p["end_min"]}
        if all(type(body[k]) is int for k in ("start_min","end_min")) and 0<=body["start_min"]<body["end_min"]<1440 and valid_receipt(s["slot_receipt"],scope,"learning-journal","personal-planning","availability",p["course_ref"],p["revision"],body):
            slot=body
        body={"sample_id":"FIC-SAMPLE-A","skill":"explain outside edge difference",**counts}
        if ctx["recipe"]=="full-environment" and valid_receipt(s["sample_receipt"],scope,"learning-journal","contribution-portfolio","selected-sample",new["id"],new["revision"],body):
            sample=body
    return dict(state("learning-journal",done),slot=slot,sample=sample,counts=counts)


def knowledge_replay(ctx,events,heads):
    k=ctx["knowledge"];scope=ctx["scope"];done=[];view={};receipt=None;status="held"
    if not k:return None
    if k["scope"]==scope and k["followed_ids"]==["N-LIB","N-READ"]:
        done.append("select-source")
    if "select-source" in done and review_ok(k["reader_ack"],scope,"reader","accepted",True):
        done.append("choose-private")
    currents=public_sources(events,heads)
    if "select-source" in done and review_ok(k["analyst_review"],scope,"analyst","verified",True):
        view={i:public_row(currents[i]["current"]) for i in k["followed_ids"] if i in currents and currents[i]["status"]=="active"}
        status=currents.get("N-LIB",{"status":"held"})["status"]
        if status!="held":done.append("verify-source")
    if {"choose-private","verify-source"}<=set(done):
        done.append("reconcile-current")
        if status=="withdrawn":done.append("ack-reference")
        else:
            e=currents["N-LIB"]["current"];r=e["record"]
            body={"source_sha256":e["sha256"],"source_id":r["source_id"],"slot":r["slot"],"location":r["location"]}
            matches=[rct for rct in k["notice_receipts"] if valid_receipt(rct,scope,"knowledge-follow-up","personal-planning","public-reference","N-LIB",r["revision"],body)]
            if len(matches)==1:
                receipt=body;done.append("ack-reference")
    # The source view is reader-private; a valid source may still lack a handoff receipt.
    return dict(state("knowledge-follow-up",done),view=view,notice_status=status,notice_receipt=receipt)


def planning_replay(ctx,learning,knowledge):
    p=ctx["planning"];scope=ctx["scope"];done=[]
    if p["scope"]==p["private_project"]["scope"]==p["affiliation"]["scope"]==scope and p["private_project"]["id"].startswith("PROJECT-") and p["affiliation"]["status"]=="self-recorded-unverified":
        done.append("choose-week")
    if "choose-week" in done and ((ctx["recipe"]=="lean-starter" and p["notice_id"] is None and knowledge is None)
            or (knowledge and p["notice_id"]=="N-LIB" and "ack-reference" in knowledge["completed"])):
        done.append("check-notice")
    if "choose-week" in done and learning["slot"] and learning["slot"]["block_id"]==p["slot_ref"]:
        done.append("check-study-slot")
    if {"check-notice","check-study-slot"}<=set(done) and review_ok(p["project_review"],scope,"job-seeker","accepted",True):
        done.append("review-week")
    if "review-week" in done and review_ok(p["acceptance"],scope,"resident","accepted",True):done.append("accept-week")
    reminder={"status":"not-selected","slot":None,"location":None}
    if knowledge:
        if "check-notice" in done and knowledge["notice_receipt"]:
            r=knowledge["notice_receipt"];reminder={"status":"active","slot":r["slot"],"location":r["location"]}
        else:reminder={"status":"held-withdrawn" if knowledge["notice_status"]=="withdrawn" else "held-unresolved","slot":None,"location":None}
    # Explicitly preserve independent items, including unverified self-recorded affiliation (not membership).
    return dict(state("personal-planning",done),notice_reminder=reminder,study_slot=learning["slot"] if "check-study-slot" in done else None,
                private_project=p["private_project"] if "choose-week" in done else None,affiliation=p["affiliation"] if "choose-week" in done else None)


def portfolio_replay(ctx,learning,recovered=True):
    p=ctx["portfolio"];scope=ctx["scope"];done=[];selected=[]
    if not p:return None
    if p["scope"]==p["project_claim"]["scope"]==ctx["planning"]["private_project"]["scope"]==scope and p["project_claim"]["source_ref"]==ctx["planning"]["private_project"]["id"]:
        done.append("select-claims")
    if "select-claims" in done and learning["sample"] and learning["sample"]["sample_id"]==p["sample_ref"] and p["selected_receipt_sha256"]==ctx["learning"]["sample_receipt"]["sha256"]:
        done.append("check-sample")
    if "select-claims" in done and recovered and p["project_claim"]["state"]=="disputed" and p["witness_review"]=={"scope":scope,"actor":"witness","claim_id":p["project_claim"]["id"],"decision":"omit-disputed","fictional":True}:
        done.append("check-credit")
    if {"check-sample","check-credit"}<=set(done):
        done.append("review-claims")
    if "review-claims" in done and review_ok(p["holder_acceptance"],scope,"job-seeker","accepted",True):
        done.append("accept-portfolio");selected=[learning["sample"]]
    return dict(state("contribution-portfolio",done),selected_claims=selected,disputed_claims_omitted=1 if "accept-portfolio" in done else None)


def replay(ctx,events,heads,study_recovered=True,portfolio_recovered=True):
    learning=study_replay(ctx,study_recovered);knowledge=knowledge_replay(ctx,events,heads)
    return {"learning-journal":learning,"knowledge-follow-up":knowledge,
            "personal-planning":planning_replay(ctx,learning,knowledge),
            "contribution-portfolio":portfolio_replay(ctx,learning,portfolio_recovered),
            "native_effect":False}


def personal_view(ctx,scope,model,audience,marker,events,heads):
    # Per-model scoped reader; no omnibus dashboard payload. Never municipality or foreign scope.
    if (scope,audience,marker)!=(ctx["scope"],"personal-owner",FIXTURE_MARKER) or model not in MODEL_IDS:return {}
    out=replay(ctx,events,heads)[model]
    if out is None:return {}
    if model=="learning-journal":
        return {"plan":deepcopy(ctx["learning"]["plan"]),"local_state":out} if "save-question" in out["completed"] else {}
    return deepcopy(out)


class TestRehearsal(unittest.TestCase):
    def fixtures(self):
        return deepcopy(DATA["contexts"])

    def phase(self,name):
        return deepcopy(DATA["public_source_stream"][name]),deepcopy(DATA["source_heads"][name])

    def test_complete_lifecycle(self):
        a,_=self.fixtures()
        for name in ("initial","corrected","withdrawn"):
            e,h=self.phase(name);res=replay(a,e,h);k,p,l,c=[res[n] for n in ("knowledge-follow-up","personal-planning","learning-journal","contribution-portfolio")]
            exp=DATA["expected"][name]
            self.assertEqual(k["notice_status"],exp["notice_status"]);self.assertEqual(sorted(k["view"]),exp["remaining_visible_sources"])
            self.assertEqual(p["notice_reminder"]["slot"],exp["reminder_slot"])
            if exp["notice_revision"]:self.assertEqual(k["view"]["N-LIB"]["revision"],exp["notice_revision"])
            else:self.assertIsNone(k["notice_receipt"]);self.assertEqual(p["notice_reminder"]["status"],"held-withdrawn")
            self.assertEqual(l["counts"],{"row_edges":10,"square_edges":8});self.assertEqual(len(c["selected_claims"]),1)
            self.assertEqual(c["disputed_claims_omitted"],1);self.assertEqual(p["affiliation"]["status"],"self-recorded-unverified")
            self.assertFalse(res["native_effect"])
            for m in MODEL_IDS:self.assertEqual(res[m]["blocked"],[])

    def test_scope_and_private_course(self):
        a,b=self.fixtures();e,h=self.phase("corrected")
        municipality=municipality_view(e,h,ISSUER,FIXTURE_MARKER)
        self.assertNotIn("PRIVATE",json.dumps(municipality));self.assertNotIn("COURSE",json.dumps(municipality))
        for model in MODEL_IDS:
            for scope,audience,mark in ((b["scope"],"personal-owner",FIXTURE_MARKER),(a["scope"],ISSUER,FIXTURE_MARKER),(a["scope"],"personal-owner","deny")):
                self.assertEqual(personal_view(a,scope,model,audience,mark,e,h),{})
        self.assertEqual(personal_view(a,a["scope"],"learning-journal","personal-owner",FIXTURE_MARKER,e,h)["plan"]["course_ref"],"COURSE-A")
        self.assertNotIn("COURSE",json.dumps(personal_view(a,a["scope"],"personal-planning","personal-owner",FIXTURE_MARKER,e,h)))
        self.assertNotIn("COURSE",json.dumps(personal_view(a,a["scope"],"contribution-portfolio","personal-owner",FIXTURE_MARKER,e,h)))
        a["learning"]["plan"]=b["learning"]["plan"]
        self.assertEqual(personal_view(a,a["scope"],"learning-journal","personal-owner",FIXTURE_MARKER,e,h),{})
        a["planning"]["private_project"]=b["planning"]["private_project"]
        self.assertIsNone(personal_view(a,a["scope"],"personal-planning","personal-owner",FIXTURE_MARKER,e,h)["private_project"])

    def test_stale_cache_and_no_fallback(self):
        a,_=self.fixtures();e,h=self.phase("withdrawn")
        e.pop();res=replay(a,e,h)
        self.assertEqual(res["knowledge-follow-up"]["notice_status"],"held")
        self.assertNotIn("N-LIB",res["knowledge-follow-up"]["view"])
        self.assertEqual(res["personal-planning"]["notice_reminder"]["status"],"held-unresolved")
        self.assertIsNotNone(res["personal-planning"]["study_slot"])

    def test_bad_public_chain(self):
        a,_=self.fixtures()
        for field,val in (("issuer","unknown"),("rights","denied"),("revision",1),("previous_sha256","0"*64),("status","contradictory")):
            e,h=self.phase("corrected");e[-1]["record"][field]=val;e[-1]["sha256"]=digest(e[-1]["record"])
            h["N-LIB"]["sha256"]=e[-1]["sha256"]
            res=replay(a,e,h)
            self.assertEqual(res["knowledge-follow-up"]["notice_status"],"held")
            self.assertEqual(list(res["knowledge-follow-up"]["view"]),["N-READ"])
            self.assertEqual(res["learning-journal"]["blocked"],[])

    def test_learning_exception_and_independent_work(self):
        a,_=self.fixtures();e,h=self.phase("corrected")
        l=replay(a,e,h,study_recovered=False)["learning-journal"]
        self.assertEqual(l["completed"],["save-question","check-resource"])
        self.assertEqual(l["blocked"],["restore-page","peer-review","accept-study"])
        self.assertIsNone(l["slot"]);a["learning"]["peer_review"]["row_edges"]=11
        self.assertIn("peer-review",replay(a,e,h)["learning-journal"]["blocked"])

    def test_receipt_scope_consent_and_revision(self):
        a,b=self.fixtures();e,h=self.phase("corrected");a["learning"]["slot_receipt"]=b["learning"]["slot_receipt"]
        res=replay(a,e,h);self.assertIn("check-study-slot",res["personal-planning"]["blocked"]);self.assertEqual(res["learning-journal"]["blocked"],[])
        for key,val in (("consent","deny"),("revision",1),("target_model","municipality")):
            a,_=self.fixtures();r=a["learning"]["sample_receipt"];r[key]=val;r["sha256"]=digest({k:v for k,v in r.items() if k!="sha256"})
            self.assertIn("check-sample",replay(a,e,h)["contribution-portfolio"]["blocked"])
        a,_=self.fixtures();a["knowledge"]["notice_receipts"].pop()
        self.assertIn("check-notice",replay(a,e,h)["personal-planning"]["blocked"])

    def test_disputed_claim(self):
        a,_=self.fixtures();e,h=self.phase("corrected")
        c=replay(a,e,h,portfolio_recovered=False)["contribution-portfolio"]
        self.assertEqual(c["completed"],["select-claims","check-sample"]);self.assertEqual(c["selected_claims"],[])
        c=replay(a,e,h)["contribution-portfolio"]
        self.assertEqual(c["disputed_claims_omitted"],1);self.assertNotIn("entire group",json.dumps(c))
        a["portfolio"]["witness_review"]["decision"]="accept-disputed"
        self.assertIn("review-claims",replay(a,e,h)["contribution-portfolio"]["blocked"])

    def test_independent_lean_context(self):
        a,b=self.fixtures();e,h=self.phase("withdrawn")
        beta=replay(b,e,h)
        self.assertIsNone(beta["knowledge-follow-up"]);self.assertIsNone(beta["contribution-portfolio"])
        self.assertEqual(beta["personal-planning"]["blocked"],[])
        self.assertEqual(beta["personal-planning"]["study_slot"]["block_id"],"SLOT-B")
        self.assertEqual(beta["personal-planning"]["notice_reminder"]["status"],"not-selected")
        self.assertEqual(replay(a,e,h)["personal-planning"]["study_slot"]["block_id"],"SLOT-A")

    def test_public_independent_of_private_content(self):
        a,_=self.fixtures();e,h=self.phase("withdrawn")
        first=municipality_view(e,h,ISSUER,FIXTURE_MARKER)
        a["learning"]["plan"]["title"]="another private course";a["planning"]["private_project"]["title"]="another private project"
        self.assertEqual(first,municipality_view(e,h,ISSUER,FIXTURE_MARKER));self.assertEqual(list(first),["N-READ"])
        self.assertEqual(municipality_view(e,h,"foreign-issuer",FIXTURE_MARKER),{})

    def test_model_mapping_and_dag(self):
        for m in PACK["models"]:
            seen=set()
            for t,mapping in zip(m["scenarios"][0]["steps"],DATA["source_to_local"][m["id"]],strict=True):
                self.assertEqual(t["id"],mapping["local_step"]);self.assertTrue(set(t["needs"])<=seen)
                st=next(k for k in DATA["source_workflows"][mapping["source_workflow"]]["steps"] if k["id"]==mapping["source_decision"])
                self.assertEqual(t["pattern_ref"],"pattern:"+st["pattern"]);seen.add(t["id"])


def report():
    rows=[]
    a,b=DATA["contexts"]
    for phase in ("initial","corrected","withdrawn"):
        events,heads=DATA["public_source_stream"][phase],DATA["source_heads"][phase]
        r=replay(a,events,heads)
        k,p,l,c=(r[n] for n in ("knowledge-follow-up","personal-planning","learning-journal","contribution-portfolio"))
        rows.append({"phase":phase,"visible_public_sources":municipality_view(events,heads,ISSUER,FIXTURE_MARKER),
            "notice_status":k["notice_status"],"notice_reminder":p["notice_reminder"],"study_slot":p["study_slot"],
            "private_course_revision":a["learning"]["plan"]["revision"],"private_project_retained":p["private_project"]["id"]=="PROJECT-A",
            "affiliation_status":p["affiliation"]["status"],"learning_counts":l["counts"],"portfolio_selected_count":len(c["selected_claims"]),
            "disputed_claims_omitted":c["disputed_claims_omitted"],"local_checkpoints":{m:{k:r[m][k] for k in ("completed","blocked")} for m in MODEL_IDS},
            "municipal_private_fields":0,"native_effect":False})
    beta=replay(b,DATA["public_source_stream"]["withdrawn"],DATA["source_heads"]["withdrawn"])
    return {"classification":"fictional_simulation","scope":a["scope"],"lifecycle":rows,
        "independent_lean_context":{"scope":b["scope"],"study_slot":beta["personal-planning"]["study_slot"],
            "notice_status":beta["personal-planning"]["notice_reminder"]["status"],"knowledge_selected":False,"portfolio_selected":False},
        "native_effect":False}


if __name__=="__main__":
    if sys.argv[1:]==["--report"]:
        print(json.dumps(report(),indent=2))
    else:
        unittest.main(verbosity=2)
