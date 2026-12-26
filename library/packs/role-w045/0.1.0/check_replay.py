"""Inspect fixed W045 fictional evidence; no identity, CRM, message or workflow runtime."""
from copy import deepcopy
from datetime import datetime
from pathlib import Path
import json
import unittest

ROOT=Path(__file__).parent
PACK=json.loads((ROOT/"pack.json").read_text())
REPLAY=json.loads((ROOT/"replay.json").read_text())
MAP={r["local_step"]:r for r in REPLAY["decision_mapping"]}
FIXTURES=REPLAY["scenarios"]


def t(value):
    return datetime.fromisoformat(value.replace("Z","+00:00"))


def scoped(record,f,scope,case=None):
    return (isinstance(record,dict) and record.get("fictional") is True
            and record.get("organization_scope")==f["organization_scope"]
            and record.get("scope")==scope and record.get("case_id")== (case if case is not None else f["case_id"]))


def identity_valid(f,when):
    """Fixture-only assertion, not authentication or a real access decision."""
    identity=f["identity"];phone=f["private_call"];order=f["evidence"]["step-01"]["value"]
    return (scoped(identity,f,f["scopes"]["identity"]) and identity["status"]=="verified"
        and identity["channel"]==f["approved_private_channel"]=="approved-private-verification"
        and identity["policy_revision"]==1 and bool(identity["identity_ref"])
        and identity["identity_ref"]==phone["identity_ref"]==order["identity_ref"]
        and identity["subject_ref"]==phone["subject_ref"]==order["subject_ref"]
        and identity["order_ref"]==phone["order_ref"]==order["order_ref"]
        and t(identity["verified_at"])<=t(when)<=t(identity["valid_until"]))


def private_chat_valid(chat,f,order,source_case):
    """A scoped retrieval proof can relate to a different incident; never link on order alone."""
    sc=f["scopes"]["chat"]
    if (not scoped(chat,f,sc,source_case) or chat.get("retrieval_case_id")!=f["case_id"]
        or chat.get("order_ref")!=order["order_ref"] or chat.get("subject_ref")!=order["subject_ref"]
        or not chat.get("interrupted") or not chat.get("contact_ref") or not chat.get("first_account_ref")
        or not identity_valid(f,chat["retrieved_at"]) or t(chat["retrieved_at"])<t(order["retrieved_at"])
        or not any(x["line_ref"]==chat["line_ref"] and x["tag"]==chat["tag"] for x in order["items"])):
        return False
    photo=chat.get("attachment")
    return (scoped(photo,f,sc,source_case) and photo["status"]=="available" and bool(photo["attachment_ref"])
        and photo["revision"]==chat["revision"] and photo["kind"]=="synthetic photo observation reference; no captured photo"
        and all(photo[k]==chat[k] for k in ("line_ref","tag","part","incident_ref")))


def exact_match(chat,phone):
    return all(chat.get(k)==phone[k] for k in ("order_ref","subject_ref","line_ref","tag","part","incident_ref"))


def protected_reopen(f,ref,*,organization_scope,case_scope,subject_ref,identity_ref,when,accepted):
    """Fixture lookup from two specific accepted aliases; deny without same scoped identity."""
    p=f["private_call"];link=f["evidence"]["step-04"]["value"];reply=f["evidence"]["step-06"]["value"]
    if (not accepted or organization_scope!=f["organization_scope"] or case_scope!=f["scopes"]["case"]
        or subject_ref!=p["subject_ref"] or identity_ref!=f["identity"]["identity_ref"]
        or not identity_valid(f,when) or t(when)<t(reply["delivered_at"]) or ref not in link["contact_refs"]):
        return None
    return {"case_id":f["case_id"],"incident_ref":p["incident_ref"],"response_ref":reply["response_ref"]}


def queue_projection(record,*,tenant,scope,revision,reviewed=False,accepted=False):
    """Minimal fictional queue view, not public authorization."""
    if (not reviewed or not accepted or record.get("fictional") is not True or record.get("organization_scope")!=tenant
        or record.get("scope")!=scope or record.get("revision")!=revision or record.get("status")!="accepted"):
        return {}
    return {k:record[k] for k in REPLAY["projection"]["allowed_candidate_fields"]}


def inspect(f,recovered=False,withheld=()):
    rows=f["evidence"];sc=f["scopes"];phone=f["private_call"];choice=f["customer_channel_choice"];i=f["interruption"]
    order,callback,chat,link,handoff,reply=[rows[s]["value"] for s in MAP]
    initial=i["candidate_chat"];current=i["corrected_chat"] if recovered else initial
    other=f["independent_case_before"];independent_ok=(other==f["independent_case_after"] and other["case_id"]!=f["case_id"]
        and other["incident_ref"]!=phone["incident_ref"] and other["status"]=="independent-pending"
        and scoped(other,f,sc["case"],other["case_id"]))
    done=[]
    def verified(sid,scope):
        row=rows[sid];m=MAP[sid]
        return (sid not in withheld and set(m["needs"])<=set(done) and row.get("fictional") is True
            and row.get("case_id")==f["case_id"] and row.get("organization_scope")==f["organization_scope"]
            and row.get("scope")==scope and row.get("version")==1 and row.get("actor")==m["actor"]
            and (not m["source_guard"] or row.get("guard_reviewed") is True))
    if (verified("step-01",sc["phone"]) and scoped(order,f,sc["phone"]) and scoped(phone,f,sc["phone"])
        and identity_valid(f,order["retrieved_at"]) and identity_valid(f,phone["recorded_at"])
        and t(phone["switched_at"])<=t(f["identity"]["verified_at"])<=t(order["retrieved_at"])
        and len({x["line_ref"] for x in order["items"]})==len(order["items"])
        and len({x["tag"] for x in order["items"]})==len(order["items"])
        and any(x["line_ref"]==phone["line_ref"] and x["tag"]==phone["tag"] for x in order["items"])):
        done.append("step-01")
    if (verified("step-02",sc["case"]) and scoped(callback,f,sc["case"]) and scoped(choice,f,sc["phone"])
        and choice["subject_ref"]==phone["subject_ref"] and choice["contact_ref"]==phone["contact_ref"]
        and choice["consent"]=="fixture-choice" and choice["choice_ref"]==callback["channel_choice_ref"]
        and callback["contact_ref"]==phone["contact_ref"] and callback["status"]=="accepted"
        and bool(callback["owner_id"]) and bool(callback["task_ref"]) and callback["active_callback_count"]==1
        and callback["chosen_channel"]==choice["channel"] and callback["chosen_channel"] in ("private-inbox","private-callback")
        and t(order["retrieved_at"])<=t(choice["recorded_at"])<=t(callback["accepted_at"])):
        done.append("step-02")
    source_case=f["case_id"] if current["incident_ref"]==phone["incident_ref"] else other["case_id"]
    if verified("step-03",sc["chat"]) and private_chat_valid(current,f,order,source_case) and (not recovered or current==chat):
        done.append("step-03")
    refusal=i["refused_link"];confirm=i["tag_confirmation"]
    # Candidate lookup before D04 is historical: a mismatched or incomplete candidate may never authorize link.
    changed_ok=(
        recovered and scoped(refusal,f,sc["case"]) and refusal["status"]=="link-refused"
        and refusal["candidate_contact_ref"]==initial["contact_ref"] and refusal["candidate_revision"]==initial["revision"]
        and refusal["independent_case_ref"]==other["case_id"] and independent_ok
        and (not exact_match(initial,phone) or initial["attachment"] is None)
        and t(initial["retrieved_at"])<=t(refusal["recorded_at"])<=t(confirm["confirmed_at"])<=t(current["retrieved_at"])
        and scoped(confirm,f,sc["phone"]) and confirm["identity_ref"]==f["identity"]["identity_ref"]
        and confirm["contact_ref"]==phone["contact_ref"] and all(confirm[k]==phone[k] for k in ("order_ref","line_ref","tag","part","incident_ref"))
        and current["revision"]==initial["revision"]+1 and current["case_id"]==f["case_id"] and exact_match(current,phone))
    if (verified("step-04",sc["case"]) and changed_ok and scoped(link,f,sc["case"])
        and len(f["accepted_links"])==1 and f["accepted_links"][0]==link
        and link["status"]=="accepted" and bool(link["link_ref"]) and link["identity_ref"]==f["identity"]["identity_ref"]
        and identity_valid(f,link["accepted_at"]) and t(current["retrieved_at"])<=t(link["accepted_at"])
        and all(link[k]==phone[k] for k in ("order_ref","line_ref","tag","part","incident_ref"))
        and link["contact_refs"]==[phone["contact_ref"],current["contact_ref"]]
        and len(set(link["contact_refs"]))==2 and other["contact_ref"] not in link["contact_refs"]
        and link["chat_revision"]==current["revision"] and link["first_account_ref"]==current["first_account_ref"]):
        done.append("step-04")
    if (verified("step-05",sc["case"]) and scoped(handoff,f,sc["case"])
        and bool(handoff["handoff_ref"]) and handoff["status"]=="accepted" and handoff["link_ref"]==link["link_ref"]
        and handoff["attachment_ref"]==current["attachment"]["attachment_ref"] and handoff["attachment_revision"]==current["attachment"]["revision"]
        and handoff["accepted_owner_id"]==callback["owner_id"] and handoff["task_ref"]==callback["task_ref"]
        and handoff["active_response_tasks"]==[callback["task_ref"]]
        and handoff["chat_task"]=={"contact_ref":current["contact_ref"],"status":"covered","covered_by":callback["task_ref"]}
        and identity_valid(f,handoff["recorded_at"]) and t(link["accepted_at"])<=t(handoff["recorded_at"])
        and not ({"transcript","private_contact","private_verification_note"}&set(handoff))):
        done.append("step-05")
    deliveries=f["delivery_receipts"];reopens=f["reopen_checks"]
    reply_ok=(verified("step-06",sc["reply"]) and scoped(reply,f,sc["reply"]) and len(deliveries)==1 and deliveries[0]==reply
        and reply["status"]=="delivered" and bool(reply["idempotency_ref"]) and bool(reply["response_ref"])
        and reply["task_ref"]==callback["task_ref"] and reply["owner_id"]==callback["owner_id"]
        and reply["link_ref"]==link["link_ref"] and reply["incident_ref"]==phone["incident_ref"]
        and reply["channel"]==callback["chosen_channel"] and t(handoff["recorded_at"])<=t(reply["delivered_at"])
        and identity_valid(f,reply["delivered_at"]))
    if reply_ok:
        reopen_ok=(len(reopens)==2 and [q["contact_ref"] for q in reopens]==link["contact_refs"]
            and all(scoped(q,f,sc["case"]) and q["status"]=="authorized-fixture-match"
                and q["order_ref"]==order["order_ref"]
                and protected_reopen(f,q["contact_ref"],organization_scope=q["organization_scope"],case_scope=q["scope"],
                    subject_ref=q["subject_ref"],identity_ref=q["identity_ref"],when=q["checked_at"],accepted=True)
                    =={"case_id":q["resolved_case_id"],"incident_ref":q["incident_ref"],"response_ref":q["response_ref"]} for q in reopens))
        if reopen_ok:done.append("step-06")
    # Count a repeated damage-description event, not tag/part confirmation or the original first account.
    events=f["account_events"];starts=[v for v in events if v["kind"]=="initial-description"]
    original_preserved=(len(starts)==1 and starts[0]["fictional"] is True and starts[0]["incident_ref"]==phone["incident_ref"]
        and starts[0]["account_ref"]==chat["first_account_ref"] and t(starts[0]["recorded_at"])<t(phone["switched_at"]))
    if "step-06" in done and not original_preserved:done.remove("step-06")
    repeats=sum(v["kind"]=="description-repeated" and v["fictional"] is True and v["incident_ref"]==phone["incident_ref"]
        and t(phone["switched_at"])<=t(v["recorded_at"])<=t(reply["delivered_at"]) for v in events)
    return {"completed":done,"blocked":[sid for sid in MAP if sid not in done],
            "response_count":int("step-06" in done),"active_task_count":int("step-05" in done),
            "reopen_count":2 if "step-06" in done else 0,"description_repetitions":repeats if "step-06" in done else None,
            "independent_case_unchanged":independent_ok,"native_effect":False}


class ReplayTests(unittest.TestCase):
    def test_source_graph(self):
        self.assertEqual([m["native_decision"] for m in MAP.values()],["D01","D02","D03","D04","D05","D06"])
        self.assertEqual(REPLAY["source_exception"]["pattern"],"M37")
        self.assertEqual(REPLAY["source_exception"]["native_before"],"D04")
        for s in PACK["models"][0]["scenarios"]:
            self.assertEqual(s["interruption"]["before"],"step-04")
            for step in s["steps"]:
                m=MAP[step["id"]];self.assertEqual(step["pattern_ref"],"pattern:"+m["pattern"])
                self.assertEqual(step["needs"],m["needs"]);self.assertEqual(step["role"],m["actor"].lower().replace(" ","-"))

    def test_original_and_variants(self):
        for f in FIXTURES:
            with self.subTest(case=f["scenario"]):
                before=inspect(f);after=inspect(f,True)
                self.assertEqual(before["completed"],f["expected_before"]["retained"])
                self.assertEqual(before["blocked"],f["expected_before"]["blocked"])
                self.assertEqual(before["response_count"],0)
                for k,v in f["expected_after"].items():self.assertEqual(after[k],v,k)
                self.assertFalse(after["native_effect"])

    def test_identity_private_and_prior(self):
        for f in FIXTURES:
            for k,v in [("status","unverified"),("channel","public-chat"),("organization_scope","other-tenant"),("scope","wrong"),("order_ref","wrong"),("subject_ref","wrong"),("verified_at","2032-01-01T00:00:00Z"),("valid_until","2030-01-01T00:00:00Z"),("policy_revision",2)]:
                b=deepcopy(f);b["identity"][k]=v;self.assertEqual(inspect(b,True)["completed"],[])
            b=deepcopy(f);b["evidence"]["step-01"]["value"]["retrieved_at"]="2030-01-01T00:00:00Z";self.assertEqual(inspect(b,True)["completed"],[])

    def test_parallel_callback_and_chat(self):
        for f in FIXTURES:
            for withheld,retained in [("step-02","step-03"),("step-03","step-02")]:
                x=inspect(f,True,withheld=(withheld,));self.assertIn(retained,x["completed"]);self.assertIn("step-04",x["blocked"])
            b=deepcopy(f);b["evidence"]["step-02"]["value"]["active_callback_count"]=2;self.assertIn("step-02",inspect(b,True)["blocked"])
            b=deepcopy(f);b["evidence"]["step-02"]["value"]["chosen_channel"]="public-chat";self.assertIn("step-02",inspect(b,True)["blocked"])

    def test_exact_incident_and_separate_records(self):
        for f in FIXTURES:
            for k,v in [("tag","wrong-tag"),("line_ref","wrong-line"),("part","wrong-part"),("incident_ref","other-incident"),("case_id","other-case"),("subject_ref","other-subject"),("order_ref","wrong-order"),("revision",1),("retrieval_case_id","other"),("contact_ref",f["independent_case_before"]["contact_ref"])]:
                b=deepcopy(f);b["interruption"]["corrected_chat"][k]=v;b["evidence"]["step-03"]["value"]=b["interruption"]["corrected_chat"]
                self.assertIn("step-04",inspect(b,True)["blocked"])
            b=deepcopy(f);b["interruption"]["corrected_chat"]["attachment"]=None;b["evidence"]["step-03"]["value"]=b["interruption"]["corrected_chat"]
            self.assertIn("step-03",inspect(b,True)["blocked"])
            b=deepcopy(f);b["independent_case_after"]["status"]="merged";self.assertIn("step-04",inspect(b,True)["blocked"])
            b=deepcopy(f);b["accepted_links"].append(deepcopy(b["accepted_links"][0]));self.assertIn("step-04",inspect(b,True)["blocked"])

    def test_scope_actor_guard(self):
        for f in FIXTURES:
            for sid,m in MAP.items():
                for k,v in [("scope","wrong-scope"),("organization_scope","other-tenant"),("case_id","other-case"),("version",2),("actor","other-actor"),("fictional",False)]+([("guard_reviewed",False)] if m["source_guard"] else []):
                    b=deepcopy(f);b["evidence"][sid][k]=v;self.assertIn(sid,inspect(b,True)["blocked"])

    def test_one_task_response_and_authorized_reopens(self):
        for f in FIXTURES:
            for k,v in [("attachment_ref","wrong-photo"),("attachment_revision",1),("accepted_owner_id","wrong-owner"),("active_response_tasks",["task-a","task-b"]),("chat_task",{"status":"active"}),("transcript","PRIVATE")]:
                b=deepcopy(f);b["evidence"]["step-05"]["value"][k]=v;self.assertIn("step-05",inspect(b,True)["blocked"])
            for k,v in [("status","pending"),("channel","wrong-channel"),("owner_id","wrong-owner"),("incident_ref","other"),("task_ref","other-task")]:
                b=deepcopy(f);b["evidence"]["step-06"]["value"][k]=v;b["delivery_receipts"]=[b["evidence"]["step-06"]["value"]];self.assertIn("step-06",inspect(b,True)["blocked"])
            b=deepcopy(f);b["delivery_receipts"].append(deepcopy(b["delivery_receipts"][0]));self.assertIn("step-06",inspect(b,True)["blocked"])
            b=deepcopy(f);b["reopen_checks"][1]["resolved_case_id"]=f["independent_case_before"]["case_id"];self.assertIn("step-06",inspect(b,True)["blocked"])
            q=f["reopen_checks"][0]
            args=dict(organization_scope=f["organization_scope"],case_scope=f["scopes"]["case"],subject_ref=q["subject_ref"],identity_ref=q["identity_ref"],when=q["checked_at"],accepted=True)
            self.assertEqual(protected_reopen(f,q["contact_ref"],**args)["case_id"],f["case_id"])
            for k,v in [("organization_scope","other-tenant"),("case_scope","wrong"),("subject_ref","wrong"),("identity_ref","wrong"),("when","2032-01-01T00:00:00Z"),("accepted",False)]:
                self.assertIsNone(protected_reopen(f,q["contact_ref"],**{**args,k:v}))
            self.assertIsNone(protected_reopen(f,f["independent_case_before"]["contact_ref"],**args))

    def test_description_repetitions_and_protected_queue(self):
        for f in FIXTURES:
            q=f["queue_record"];args=dict(tenant=f["organization_scope"],scope=f["scopes"]["queue"],revision=1,reviewed=True,accepted=True)
            result=queue_projection(q,**args);self.assertEqual(set(result),set(REPLAY["projection"]["allowed_candidate_fields"]))
            self.assertFalse(set(result)&set(REPLAY["projection"]["private_fields"]))
            for k,v in [("tenant","other"),("scope","wrong"),("revision",2),("reviewed",False),("accepted",False)]:
                self.assertEqual(queue_projection(q,**{**args,k:v}),{})
            self.assertEqual(queue_projection({**q,"transcript":"PRIVATE","private_contact":"PRIVATE","attachment_ref":"PRIVATE"},**args),result)
            b=deepcopy(f);b["account_events"].append({"fictional":True,"kind":"description-repeated","incident_ref":f["private_call"]["incident_ref"],"recorded_at":f["private_call"]["recorded_at"]})
            self.assertEqual(inspect(b,True)["description_repetitions"],f["expected_after"]["description_repetitions"]+1)
            b=deepcopy(f);b["account_events"][0]["account_ref"]="wrong";self.assertIn("step-06",inspect(b,True)["blocked"])
        self.assertFalse(REPLAY["projection"]["public_release_authorized"])
        self.assertEqual(PACK["models"][1]["scenarios"][0]["id"],REPLAY["handoff_model_fixture"]["scenario"])
        f=FIXTURES[2];mapping={"step-03":"retrieve-chat","step-04":"compare-incident","step-05":"accept-handoff"}
        self.assertEqual([mapping[s] for s in inspect(f)["completed"] if s in mapping],REPLAY["handoff_model_fixture"]["expected_before"])
        self.assertEqual([mapping[s] for s in inspect(f,True)["completed"] if s in mapping],REPLAY["handoff_model_fixture"]["expected_after"])


if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if not result.wasSuccessful():raise SystemExit(1)
    print(json.dumps({"assignment":"R045","fixture_checks":result.testsRun,"scenarios":3,"handoff_model_fixture":1,
                      "status":"pass","native_effect":False,"description_repetitions":{f["scenario"]:inspect(f,True)["description_repetitions"] for f in FIXTURES}}))
