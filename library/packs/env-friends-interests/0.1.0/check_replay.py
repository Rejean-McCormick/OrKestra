"""Run fixed E003 fictional evidence checks. Not a membership, workflow or permission engine."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import json
import sys
import unittest

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / "rehearsal.json").read_text())
PACK = json.loads((ROOT / "pack.json").read_text())
CIRCLE, INTEREST, EVENT, CONTRIB = [m["id"] for m in PACK["models"]]
MARKER = "allow_this_fixture_only"


def digest(obj):
    return sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


def decision(scope, actor, ref, rev, sha, action, **extra):
    return dict(scope=scope, actor=actor, ref=ref, revision=rev, sha256=sha,
                decision=action, fictional=True, **extra)


def receipt_valid(r, scope, source, target, kind, ref, rev, payload):
    body = dict(classification="fictional_candidate_receipt", scope=scope,
                source_model=source, target_model=target, kind=kind,
                source_ref=ref, revision=rev, payload=payload,
                consent="explicit-fixture-only", native_effect=False)
    return r == dict(body, sha256=digest(body))


def checkpoints(model, done):
    steps = next(m["scenarios"][0]["steps"] for m in PACK["models"] if m["id"] == model)
    return {"completed": [s["id"] for s in steps if s["id"] in done],
            "blocked": [s["id"] for s in steps if s["id"] not in done]}


def current_chain(records, scope, head, reference_key, ref):
    """Validate the injected source chain against a known fixture head. No owner freshness claim."""
    prev = None
    try:
        for e in records:
            r = e["record"]
            if (r["scope"] != scope or r[reference_key] != ref
                    or type(r["revision"]) is not int
                    or r["revision"] != (prev["record"]["revision"] + 1 if prev else 1)
                    or r["previous_sha256"] != (prev["sha256"] if prev else None)
                    or e["sha256"] != digest(r)):
                return None
            prev = e
        if prev and head == {"revision": prev["record"]["revision"], "sha256": prev["sha256"]}:
            return prev
    except (KeyError, TypeError, ValueError):
        return None
    return None


def membership(ctx):
    c = ctx["circle"]; scope = ctx["scope"]; people = set(); invitations = set()
    if c["scope"] != scope:
        return people
    for item in c["invitations"]:
        r = item["record"]; ref = r["invitation_id"]; invitee = r["invitee"]
        if (r["scope"] == scope and r["circle_id"] == c["circle_id"] and r["revision"] == 1
                and item["sha256"] == digest(r)
                and item["acceptance"] == decision(scope, invitee, ref, 1, item["sha256"], "accept-invitation")
                and item["admission"] == decision(scope, c["organizer"], ref, 1, item["sha256"], "admit-fixture-member")
                and ref not in invitations and invitee not in people):
            invitations.add(ref); people.add(invitee)
        else:
            # Corrupt or contradictory invitation set is held, not partly accepted.
            return set()
    return people


def circle_replay(ctx, phase, records=None):
    c = ctx["circle"]; scope = ctx["scope"]; done = []; people = membership(ctx)
    answer = {"proposal_revision": None, "event": None, "status": "held",
              "confirmed": [], "opted_out": [], "pending": [], "inherited_old_replies": 0,
              "membership": sorted(people), "receipt": None}
    def finish():
        return dict(checkpoints(CIRCLE, done), **answer)
    if not people:
        return finish()
    done.append("check-invitations")
    head = c["heads"][phase]; eid = "OUTING-" + ("A" if ctx["recipe"] == "full-environment" else "B")
    events = records if records is not None else c["events"][:head["revision"]]
    cur = current_chain(events, scope, head, "event_id", eid)
    if not cur:
        return finish()
    for e in events:
        r = e["record"]; re = r["revision"]
        proposer = e["proposal"]["actor"]
        if (type(r["start_min"]) is not int or type(r["end_min"]) is not int
                or not 0 <= r["start_min"] < r["end_min"] < 1440
                or not r["date"].startswith("FICTIONAL-")
                or (proposer != c["organizer"] if re == 1 else proposer not in people)
                or e["proposal"] != decision(scope, proposer, eid, re, e["sha256"], "propose-date")):
            return finish()
    r = cur["record"]; rev = r["revision"]; esha = cur["sha256"]
    answer["proposal_revision"] = rev; done.extend(["propose-outing", "review-new-date"])
    current = {}
    # Old RSVP rows remain history only. Scope, membership, exact revision, date digest and unique response are required.
    for reply in c["replies"][phase]:
        if type(reply["revision"]) is not int or reply["revision"] > rev:
            return finish()
        if reply["revision"] != rev:
            continue
        actor = reply["actor"]; action = reply["decision"]
        if actor not in people or actor in current or action not in ("accept-date", "opt-out-event"):
            return finish()
        optional = {"private_reason": reply["private_reason"]} if action == "opt-out-event" and "private_reason" in reply else {}
        if reply != decision(scope, actor, eid, rev, esha, action, **optional):
            return finish()
        current[actor] = action
    opted_out = {a for a, q in current.items() if q == "opt-out-event"}
    accepted = {a for a, q in current.items() if q == "accept-date"}
    answer.update(opted_out=sorted(opted_out), pending=sorted(people - opted_out - accepted),
                  confirmed=sorted(accepted))
    done.append("record-opt-out")
    # This fixture's policy requires a response from every invited member and at least two accepts.
    if answer["pending"] or len(accepted) < 2:
        return finish()
    done.append("confirm-current")
    body = dict(event_id=eid, event_sha256=esha, date=r["date"], start_min=r["start_min"],
                end_min=r["end_min"], planned_count=len(accepted))
    answer.update(status="confirmed", event=dict(body, revision=rev, title=r["title"]))
    matching = [q for q in c["circle_receipts"] if receipt_valid(q, scope, CIRCLE, EVENT,
                                                                "confirmed-date-count", eid, rev, body)]
    if len(matching) == 1 and ctx["recipe"] == "full-environment":
        done.append("offer-roster"); answer["receipt"] = matching[0]
    return finish()


def interest_replay(ctx, recovered=True):
    i = ctx["interest"]; scope = ctx["scope"]; done = []; topic = None; selected = None
    if i["scope"] == scope and i["topic"]["classification"] == "fictional_public_topic":
        topic = {k: i["topic"][k] for k in ("topic_id", "title")}
        done.append("select-topic")
    old, new = i["notes"]
    if i["scope"] == old["record"]["scope"] == scope and old["record"]["row_outer"] == 10 and old["record"]["square_outer"] is None:
        done.append("flag-old-note")
    ref = old["record"]["note_id"]
    current = current_chain(i["notes"] if recovered else i["notes"][:1], scope, i["head"], "note_id", ref)
    if "flag-old-note" in done and current and current["record"]["revision"] == 2 and current["record"]["row_outer"] == 10 and current["record"]["square_outer"] == 8:
        done.append("restore-note")
        if i["review"] == decision(scope, "reviewer", ref, 2, current["sha256"], "compare-selected-counts"):
            done.append("review-context")
            if i["artist"] == decision(scope, "artist", ref, 2, current["sha256"], "allow-selected-review", venue="collection-review-only"):
                done.append("accept-credit")
                selected = {k: current["record"][k] for k in ("note_id", "revision", "row_outer", "square_outer", "selected_question", "credit")}
    return dict(checkpoints(INTEREST, done), topic=topic, selected_note=selected)


def event_replay(ctx, circle, recovered=True):
    e = ctx["events"]; scope = ctx["scope"]; done = []; notice = None; receipt = None; source_ref = None
    if e is None:
        return None
    def finish():
        return dict(checkpoints(EVENT, done), notice=notice, receipt=receipt, source_ref=source_ref,
                    unrelated_next_occurrence=e["unrelated_next_occurrence"])
    if e["scope"] != scope or not circle["receipt"] or not circle["event"]:
        return finish()
    ev = circle["event"]; rev = ev["revision"]; eid = ev["event_id"]
    body = {k: ev[k] for k in ("event_id", "event_sha256", "date", "start_min", "end_min", "planned_count")}
    if not receipt_valid(circle["receipt"], scope, CIRCLE, EVENT, "confirmed-date-count", eid, rev, body):
        return finish()
    done.append("read-roster")
    rr = [x for x in e["records"] if x["revision"] == rev]
    if len(rr) != 1:
        return finish()
    row = rr[0]; bsha = digest(body); venue = e["venue"]
    if row["venue_accept"] == decision(scope, "scheduler", eid, rev, bsha, "accept-venue", venue=venue, capacity=4) and body["planned_count"] <= 4:
        done.append("check-venue")
    if row["helper_accept"] == decision(scope, "helper", eid, rev, bsha, "accept-helper"):
        done.append("check-helper")
    expected = dict(body, scope=scope, revision=rev, venue=venue); nsha = digest(expected)
    if {"check-venue", "check-helper"} <= set(done) and recovered and row["notice"] == {"record": expected, "sha256": nsha}:
        done.append("replace-notice")
        if row["notice_review"] == decision(scope, "coordinator", eid, rev, nsha, "verify-notice"):
            done.append("verify-notice")
            notice = {k: expected[k] for k in ("event_id", "revision", "date", "start_min", "end_min", "planned_count", "venue")}
            payload = {k: body[k] for k in ("event_id", "event_sha256", "date", "start_min", "end_min")}
            payload["notice_sha256"] = nsha
            source_ref = payload
            if receipt_valid(row["contribution_receipt"], scope, EVENT, CONTRIB, "checked-event", eid, rev, payload):
                receipt = row["contribution_receipt"]
    return finish()


def contribution_replay(ctx, event, relief_recovered=True, excerpt_recovered=True):
    c = ctx["contributions"]; scope = ctx["scope"]; done = []; matched = []; excerpt = None
    if c is None:
        return None
    if c["scope"] != scope:
        return dict(checkpoints(CONTRIB, done), matched_items=matched, excerpt=excerpt)
    if event and event["receipt"] and event["notice"]:
        r = event["receipt"]; body = r["payload"]; rev = event["notice"]["revision"]; eid = event["notice"]["event_id"]
        if body == event["source_ref"] and receipt_valid(r, scope, EVENT, CONTRIB, "checked-event", eid, rev, body):
            rows = [t for t in c["task_records"] if t["record"]["revision"] == rev]
            if len(rows) == 1:
                t = rows[0]; rec = t["record"]
                want = dict(scope=scope, task_id="TASK-A", event_id=eid, revision=rev,
                            event_sha256=body["event_sha256"], notice_sha256=body["notice_sha256"],
                            items={"P1":"ready", "P2":"ready", "P3":"unfinished"},
                            slot_start=body["start_min"], slot_end=body["start_min"]+30)
                ts = digest(want)
                if rec == want and t["sha256"] == ts and body["end_min"] >= want["slot_end"] and t["offer"] == decision(scope, "volunteer", "TASK-A", rev, ts, "offer-prep"):
                    done.extend(["request-prep", "label-items"])
                    if (relief_recovered and t["declined"] == decision(scope, "original-relief", "TASK-A", rev, ts, "decline-task")
                            and t["alternate"] == decision(scope, "relief", "TASK-A", rev, ts, "accept-task")
                            and t["coordinator"] == decision(scope, "coordinator", "TASK-A", rev, ts, "accept-alternate")):
                        done.append("accept-relief")
                        if t["takeover"] == decision(scope, "relief", "TASK-A", rev, ts, "acknowledge-items", matched=["P1", "P2", "P3"]):
                            done.append("accept-tray"); matched = ["P1", "P2", "P3"]
    # Independent excerpt branch; no real audio/video. Rehearse a bounded textual manifest only.
    old = c["excerpts"][0]; ref = old["record"]["excerpt_id"]
    if old["record"]["scope"] == scope and old["record"]["next_link"] == "FICTIONAL-NEXT-ACT":
        done.append("offer-excerpt")
    cur = current_chain(c["excerpts"] if excerpt_recovered else c["excerpts"][:1], scope, c["excerpt_head"], "excerpt_id", ref)
    if "offer-excerpt" in done and cur:
        rec = cur["record"]; es = cur["sha256"]
        if (rec["revision"] == 2 and rec["start_sec"] == 10 and rec["end_sec"] == 14
                and rec["next_link"] is None and rec["venue"] == "reading-room-review"
                and c["spectator"] == decision(scope,"spectator",ref,2,es,"allow-excerpt",start_sec=10,end_sec=14,venue="reading-room-review")
                and c["permissions"] == decision(scope,"permission-holder",ref,2,es,"allow-excerpt",start_sec=10,end_sec=14,venue="reading-room-review")
                and c["reviewer"] == decision(scope,"reviewer",ref,2,es,"review-standalone")):
            done.append("check-excerpt")
            excerpt = dict(excerpt_id=ref, revision=2, start_sec=10, end_sec=14, venue="reading-room-review", out_of_interval_seconds=0)
    return dict(checkpoints(CONTRIB, done), matched_items=matched, excerpt=excerpt)


def replay(ctx, phase, records=None, interest_recovered=True, event_recovered=True, relief_recovered=True, excerpt_recovered=True):
    circle = circle_replay(ctx, phase, records); interest = interest_replay(ctx, interest_recovered)
    event = event_replay(ctx, circle, event_recovered)
    contribution = contribution_replay(ctx, event, relief_recovered, excerpt_recovered)
    return {CIRCLE:circle, INTEREST:interest, EVENT:event, CONTRIB:contribution, "native_effect":False}


def public_topic_view(ctx, scope, audience, marker):
    if (scope,audience,marker) != (ctx["scope"],"public-topic",MARKER):return {}
    return interest_replay(ctx)["topic"] or {}


def own_follow_view(ctx, scope, actor, marker):
    if scope != ctx["scope"] or marker != MARKER:return {}
    topic = interest_replay(ctx)["topic"]
    if not topic:return {}
    matches = [f for f in ctx["interest"]["follows"] if f == {"scope":scope,"follower":actor,"topic_id":topic["topic_id"]}]
    return {"topic_id":topic["topic_id"],"following":True} if len(matches)==1 else {}


def circle_view(ctx, scope, actor, marker, phase):
    if scope != ctx["scope"] or marker != MARKER or actor not in membership(ctx):return {}
    c = circle_replay(ctx,phase)
    if not c["event"]:return {"status":"held"}
    return dict(status="confirmed", **{k:c["event"][k] for k in ("event_id","revision","date","start_min","end_min","title","planned_count")})


def event_view(ctx, scope, actor, marker, phase):
    if scope != ctx["scope"] or marker != MARKER:return {}
    c = circle_replay(ctx,phase)
    if actor not in c["confirmed"]:return {}
    e = event_replay(ctx,c)
    return e["notice"] if e and e["notice"] else {}


def collection_review_view(ctx, scope, audience, marker):
    if (scope,audience,marker) != (ctx["scope"],"collection-review-only",MARKER):return {}
    return interest_replay(ctx)["selected_note"] or {}


class TestE003(unittest.TestCase):
    def fixtures(self):
        return deepcopy(DATA["contexts"])

    def test_mandatory_outing(self):
        a,_ = self.fixtures(); members = a["circle"]["members_expected"]
        for phase,exp in DATA["expected"]["phases"].items():
            x = replay(a,phase);c=x[CIRCLE]
            self.assertEqual(c["proposal_revision"],exp["revision"])
            self.assertEqual(c["status"],exp["placement"])
            self.assertEqual(len(c["confirmed"]),exp["confirmed_count"])
            self.assertEqual(c["membership"],sorted(members))
            self.assertEqual(c["inherited_old_replies"],0)
            self.assertNotIn(a["outsider"], c["membership"])
            self.assertFalse(x["native_effect"])
            if phase=="proposed":
                self.assertIsNone(c["event"]);self.assertEqual(c["pending"],sorted(members[:2]))
                self.assertIsNone(x[EVENT]["notice"]);self.assertEqual(x[CONTRIB]["matched_items"],[])
                self.assertTrue(x[INTEREST]["selected_note"]);self.assertTrue(x[CONTRIB]["excerpt"])
            else:
                self.assertEqual(x[EVENT]["notice"]["planned_count"],exp["confirmed_count"])
                self.assertEqual(x[CONTRIB]["matched_items"],["P1","P2","P3"])
        self.assertEqual(c["opted_out"],[members[2]])

    def test_follow_not_membership(self):
        a,b=self.fixtures();scope=a["scope"];out=a["outsider"]
        self.assertTrue(public_topic_view(a,scope,"public-topic",MARKER))
        self.assertTrue(own_follow_view(a,scope,out,MARKER))
        self.assertEqual(own_follow_view(a,b["scope"],out,MARKER),{})
        self.assertEqual(own_follow_view(a,scope,out,"deny"),{})
        self.assertEqual(circle_view(a,scope,out,MARKER,"confirmed"),{})
        self.assertEqual(event_view(a,scope,out,MARKER,"confirmed"),{})
        a["interest"]["follows"].append({"scope":scope,"follower":"OTHER","topic_id":a["interest"]["topic"]["topic_id"]})
        self.assertEqual(len(membership(a)),3)
        inv=a["circle"]["invitations"][0];inv["acceptance"]["decision"]="decline-invitation"
        self.assertFalse(membership(a))
        self.assertEqual(circle_view(a,scope,a["circle"]["members_expected"][0],MARKER,"confirmed"),{})

    def test_date_change_proposal_not_acceptance(self):
        a,_=self.fixtures(); c=a["circle"]; people=c["members_expected"]
        c["replies"]["confirmed"]=[x for x in c["replies"]["confirmed"] if not(x["revision"]==2 and x["actor"]==people[1])]
        x=replay(a,"confirmed")[CIRCLE];self.assertEqual(x["status"],"held");self.assertIn(people[1],x["pending"])
        a,_=self.fixtures();c=a["circle"];r=c["replies"]["confirmed"][-1]
        c["replies"]["confirmed"].append(decision(a["scope"],a["outsider"],r["ref"],2,r["sha256"],"accept-date"))
        self.assertEqual(replay(a,"confirmed")[CIRCLE]["status"],"held")

    def test_stale_head_or_reply(self):
        a,_=self.fixtures();c=a["circle"]
        self.assertIsNone(replay(a,"confirmed",records=c["events"][:1])[CIRCLE]["event"])
        r=next(x for x in c["replies"]["confirmed"] if x["revision"]==2 and x["decision"]=="accept-date")
        r["sha256"]=c["events"][0]["sha256"]
        self.assertIsNone(replay(a,"confirmed")[CIRCLE]["event"])
        a,_=self.fixtures();e=a["circle"]["events"][1];e["record"]["date"]="FICTIONAL-CHANGED";e["sha256"]=digest(e["record"])
        a["circle"]["heads"]["confirmed"]["sha256"]=e["sha256"]
        self.assertIsNone(replay(a,"confirmed")[CIRCLE]["event"])

    def test_scope_and_projections(self):
        a,b=self.fixtures();scope=a["scope"];m=a["circle"]["members_expected"]
        view=circle_view(a,scope,m[0],MARKER,"confirmed");self.assertEqual(view["planned_count"],2)
        self.assertTrue(event_view(a,scope,m[0],MARKER,"confirmed"));self.assertEqual(event_view(a,scope,m[2],MARKER,"confirmed"),{})
        self.assertEqual(circle_view(a,b["scope"],m[0],MARKER,"confirmed"),{})
        self.assertEqual(circle_view(a,scope,m[0],"deny","confirmed"),{})
        self.assertEqual(collection_review_view(a,scope,"public-topic",MARKER),{})
        self.assertEqual(collection_review_view(a,b["scope"],"collection-review-only",MARKER),{})
        self.assertTrue(collection_review_view(a,scope,"collection-review-only",MARKER))
        outputs=[view,event_view(a,scope,m[0],MARKER,"confirmed"),public_topic_view(a,scope,"public-topic",MARKER),collection_review_view(a,scope,"collection-review-only",MARKER)]
        for forbidden in ["PRIVATE","FOLLOWER","MEM-","opted_out","pending","follows","original","rough_notebook","private_reason","scope","membership"]:
            self.assertNotIn(forbidden,json.dumps(outputs))

    def test_receipt_and_scope(self):
        a,b=self.fixtures();q=a["circle"]["circle_receipts"][1]
        for field,value in [("scope",b["scope"]),("consent","deny"),("target_model","public"),("revision",1)]:
            a,_=self.fixtures();q=a["circle"]["circle_receipts"][1];q[field]=value;q["sha256"]=digest({k:v for k,v in q.items() if k!="sha256"})
            x=replay(a,"confirmed");self.assertTrue(x[CIRCLE]["event"]);self.assertIsNone(x[EVENT]["notice"]);self.assertTrue(x[CONTRIB]["excerpt"])
        a,_=self.fixtures();q=a["events"]["records"][1]["contribution_receipt"];q["sha256"]="0"*64
        x=replay(a,"confirmed");self.assertTrue(x[EVENT]["notice"]);self.assertEqual(x[CONTRIB]["matched_items"],[])

    def test_collection_recovery(self):
        a,_=self.fixtures();x=replay(a,"confirmed",interest_recovered=False)
        self.assertTrue(x[INTEREST]["topic"]);self.assertIsNone(x[INTEREST]["selected_note"]);self.assertTrue(x[EVENT]["notice"])
        a["interest"]["artist"]["venue"]="public"
        self.assertIsNone(interest_replay(a)["selected_note"])

    def test_event_correction(self):
        a,_=self.fixtures();x=replay(a,"confirmed",event_recovered=False);e=x[EVENT]
        self.assertEqual(e["completed"],["read-roster","check-venue","check-helper"])
        self.assertIsNone(e["notice"]);self.assertEqual(e["unrelated_next_occurrence"],a["events"]["unrelated_next_occurrence"])
        self.assertTrue(x[INTEREST]["selected_note"]);self.assertTrue(x[CONTRIB]["excerpt"])
        a["events"]["records"][1]["helper_accept"]["revision"]=1
        self.assertIsNone(replay(a,"confirmed")[EVENT]["notice"])

    def test_contributions_independent(self):
        a,_=self.fixtures();x=replay(a,"confirmed",relief_recovered=False)[CONTRIB]
        self.assertEqual(x["matched_items"],[]);self.assertIn("label-items",x["completed"]);self.assertTrue(x["excerpt"])
        x=replay(a,"confirmed",excerpt_recovered=False)[CONTRIB]
        self.assertEqual(len(x["matched_items"]),3);self.assertIsNone(x["excerpt"])
        a["contributions"]["task_records"][1]["alternate"]["decision"]="decline-task"
        self.assertEqual(replay(a,"confirmed")[CONTRIB]["matched_items"],[])
        a["contributions"]["permissions"]["end_sec"]=15
        self.assertIsNone(replay(a,"confirmed")[CONTRIB]["excerpt"])

    def test_independent_lean(self):
        a,b=self.fixtures();x=replay(b,"confirmed");self.assertIsNone(x[EVENT]);self.assertIsNone(x[CONTRIB])
        self.assertEqual(x[CIRCLE]["event"]["event_id"],"OUTING-B");self.assertEqual(x[CIRCLE]["event"]["date"],"FICTIONAL-THURSDAY-1")
        self.assertEqual(x[INTEREST]["selected_note"]["note_id"],"NOTE-B");self.assertIsNone(x[CIRCLE]["receipt"])
        a["circle"]["events"]=b["circle"]["events"]
        self.assertIsNone(replay(a,"confirmed")[CIRCLE]["event"])

    def test_source_mapping_and_dag(self):
        for m in PACK["models"]:
            seen=set()
            for step,ref in zip(m["scenarios"][0]["steps"],DATA["source_to_local"][m["id"]],strict=True):
                s=next(s for s in DATA["source_workflows"][ref["source_workflow"]]["steps"] if s["id"]==ref["source_decision"])
                self.assertEqual(step["id"],ref["local_step"]);self.assertEqual(step["pattern_ref"],"pattern:"+s["pattern"])
                self.assertTrue(set(step["needs"])<=seen);seen.add(step["id"])
        for phase in DATA["expected"]["phases"]:
            r=replay(DATA["contexts"][0],phase)
            for m in PACK["models"]:
                done=set(r[m["id"]]["completed"])
                for s in m["scenarios"][0]["steps"]:
                    if s["id"] in done:self.assertTrue(set(s["needs"])<=done)


def report():
    a,b=DATA["contexts"];m=a["circle"]["members_expected"];rows=[]
    for phase in ("initial","proposed","confirmed"):
        x=replay(a,phase);c=x[CIRCLE]
        rows.append({"phase":phase,"current_revision":c["proposal_revision"],"circle_projection":circle_view(a,a["scope"],m[0],MARKER,phase),
                     "event_projection":event_view(a,a["scope"],m[0],MARKER,phase),
                     "membership_count":len(c["membership"]),"opt_out_count":len(c["opted_out"]),"pending_count":len(c["pending"]),
                     "current_accept_count":len(c["confirmed"]),"inherited_old_replies":c["inherited_old_replies"],
                     "public_topic_projection":public_topic_view(a,a["scope"],"public-topic",MARKER),
                     "outsider_circle_projection":circle_view(a,a["scope"],a["outsider"],MARKER,phase),
                     "matched_contribution_count":len(x[CONTRIB]["matched_items"]),
                     "excerpt_review":x[CONTRIB]["excerpt"],"collection_review":x[INTEREST]["selected_note"],
                     "local_checkpoints":{model:{k:x[model][k] for k in ("completed","blocked")} for model in (CIRCLE,INTEREST,EVENT,CONTRIB)},
                     "native_effect":False})
    return {"classification":"fictional_simulation","lifecycle":rows,
            "independent_lean_context":{"scope":b["scope"],"projection":circle_view(b,b["scope"],b["circle"]["members_expected"][0],MARKER,"confirmed"),"event_selected":False,"contribution_selected":False},
            "native_effect":False}

if __name__=="__main__":
    if sys.argv[1:]==["--report"]:print(json.dumps(report(),indent=2))
    else:unittest.main(verbosity=2)
