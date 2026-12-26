"""Read-only fictional W079 document/attachment checks, not a production controller."""
import copy
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
import unicodedata
from PIL import Image, ImageChops

ROOT=Path(__file__).resolve().parent
STEPS=[f"step-{i:02d}" for i in range(1,7)]
ACTORS=["production-machine-operator","content-editor","production-machine-operator","content-editor","production-machine-operator","quality-inspector"]
KEYS=("scope","order_id","run_id")


def pin(obj):
    return hashlib.sha256(json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def time(value):
    return datetime.fromisoformat(value)


def attachment(sample):
    return {k:sample[k] for k in ("sample_id","sample_version","image_sha256","closeup_sha256")} | {"sample_sha256":pin(sample)}


def resolve_attachment(request,viewer,scope,order,run,samples):
    """Reviewer-invoked fixed-fixture lookup; an opened attachment is NOT approval."""
    try:
        identity=(scope,order,run)
        assert tuple(request[k] for k in KEYS)==identity and request["viewer"]==viewer=="quality-inspector"
        assert request["fictional"] is True
        candidates=[s for s in samples if tuple(s[k] for k in KEYS)==identity and attachment(s)==request["attachment"]]
        assert len(candidates)==1
        return copy.deepcopy(candidates[0])
    except (AssertionError,KeyError,TypeError,ValueError):
        return None


def replay(f,recover,guards,allow):
    identity=tuple(f[k] for k in KEYS)
    def same(obj):
        return tuple(obj.get(k) for k in KEYS)==identity
    def stage(i):
        e=f["evidence"][STEPS[i]]
        assert same(e) and e["actor"]==ACTORS[i] and e["fictional"] is True
        assert e["version"]=="fixture-v1" and e["guard_reviewed"] is guards[STEPS[i]]
        assert same(e["data"])
        return e["data"]
    def check(fn):
        try:
            return bool(fn())
        except (AssertionError,KeyError,TypeError,ValueError,OSError,IndexError):
            return False
    initial=f["initial"]
    signed,first,second=[initial[k] for k in ("signed_reference","first_sample","second_sample")]
    events=initial["batch_event_history"]
    revised=f["scenario"]=="revision"
    prior_ref=initial["reference_history"]
    prior_proof=initial["proof_history"]
    prior_sample=initial["sample_history"]

    def sample_ok(s,stem):
        full=ROOT/"fixtures"/(f["scenario"]+"-"+stem+".png")
        crop=ROOT/"fixtures"/(f["scenario"]+"-"+stem+"-closeup.png")
        assert same(s) and s["classification"]=="synthetic_label_card_not_photo" and s["fictional"] is True
        assert s["image_path"]==full.relative_to(ROOT).as_posix() and s["closeup_path"]==crop.relative_to(ROOT).as_posix()
        assert hashlib.sha256(full.read_bytes()).hexdigest()==s["image_sha256"] and hashlib.sha256(crop.read_bytes()).hexdigest()==s["closeup_sha256"]
        box=s["crop_box"]
        assert box==[16,116,704,205]
        with Image.open(full) as a,Image.open(crop) as b:
            assert a.format==b.format=="PNG" and a.size==(720,360) and b.size==(688,89)
            return ImageChops.difference(a.convert("RGB").crop(box),b.convert("RGB")).getbbox() is None

    def log_ok():
        assert len({x["event_id"] for x in events})==len(events) and all(same(x) for x in events)
        assert all(x["kind"] in ("sample","production-label") for x in events)
        assert all(time(x["recorded_at"])>=time(first["recorded_at"]) for x in events)
        assert [time(x["recorded_at"]) for x in events]==sorted(time(x["recorded_at"]) for x in events)
        samples=[x for x in events if x["kind"]=="sample"]
        assert Counter(x["sample_id"] for x in samples)==Counter(["01","02"])
        for x,s in zip(samples,[first,second]):
            assert x["sample_id"]==s["sample_id"] and x["sample_sha256"]==pin(s) and x["recorded_at"]==s["recorded_at"]
        # Each fictitious additional label is an individual unique event; not a sample.
        ids=[x["label_id"] for x in events if x["kind"]=="production-label"]
        return len(set(ids))==len(ids) and all(bool(x) for x in ids)

    def hold_ok():
        e=stage(0);h=e["hold"]
        assert f["classification"]=="fictional_simulation" and initial["native_effect"] is False and initial["machine_authorized"] is False
        assert sample_ok(first,"sample01") and first["sample_id"]=="01" and first["sample_version"]==1
        assert first["proof_sha256"] is None and first["wording"]!=signed["wording"] and first["locale"]==signed["locale"]
        assert e["sample"]==first and e["recorded_by"]==ACTORS[0]
        assert same(h) and h["sample_sha256"]==pin(first) and h["status"]=="documentary_hold" and h["reason"]=="wording_mismatch"
        assert h["recorded_by"]==ACTORS[0] and h["fictional"] is True and h["machine_authorized"] is False
        return bool(h["hold_id"]) and time(first["recorded_at"])<=time(h["recorded_at"])

    def wording_ok():
        e=stage(1)
        assert e["reference"]==signed and e["reference_history"]==prior_ref and same(signed)
        assert signed["status"]=="approved-wording-fixture" and signed["fictional_signature"] is True and signed["signed_by"]==ACTORS[1]
        assert bool(signed["reference_id"]) and bool(signed["wording"]) and signed["locale"]==first["locale"]
        assert e["verified_by"]==ACTORS[1] and time(signed["issued_at"])<=time(stage(0)["hold"]["recorded_at"])<=time(e["verified_at"])
        if revised:
            assert len(prior_ref)==1
            old=prior_ref[0]
            assert same(old) and old["status"]=="superseded-wording-fixture" and old["fictional_signature"] is True
            assert old["signed_by"]==ACTORS[1] and old["reference_id"]==signed["reference_id"] and old["version"]+1==signed["version"]
            assert old["wording"]==signed["wording"] and old["locale"]==signed["locale"]
            assert time(old["issued_at"])<time(signed["issued_at"]) and signed["supersedes_sha256"]==pin(old)
        else:assert prior_ref==[] and "supersedes_sha256" not in signed
        return True

    def batch_ok():
        h=stage(0)["hold"];e=stage(2)
        assert log_ok()
        before=[x for x in events if time(x["recorded_at"])<=time(h["recorded_at"])]
        assert e["first_sample_sha256"]==pin(first) and e["hold_sha256"]==pin(h) and e["event_history_at_hold"]==before
        assert e["sample_count_at_hold"]==sum(x["kind"]=="sample" for x in before)==1
        assert e["production_label_count_at_hold"]==sum(x["kind"]=="production-label" for x in before)==0
        return e["checked_by"]==ACTORS[2] and time(h["recorded_at"])<=time(e["checked_at"])

    def proof_ok():
        e=stage(3);proof=e["proof"]
        assert same(proof) and proof["status"]=="corrected-proof-for-review" and proof["prepared_by"]==ACTORS[3]
        assert bool(proof["proof_id"]) and proof["wording"]==signed["wording"] and proof["locale"]==signed["locale"]
        assert e["source_reference_sha256"]==proof["signed_reference_sha256"]==pin(signed)
        assert proof["first_sample_sha256"]==pin(first) and e["batch_at_hold_sha256"]==pin(stage(2)) and e["proof_history"]==prior_proof
        assert max(time(stage(1)["verified_at"]),time(stage(2)["checked_at"]))<=time(proof["prepared_at"])<=time(e["editor_reviewed_at"])
        if revised:
            assert len(prior_proof)==1
            old=prior_proof[0]
            assert same(old) and old["status"]=="withdrawn-proof" and old["proof_id"]==proof["proof_id"]
            assert old["version"]+1==proof["version"] and old["signed_reference_sha256"]==pin(prior_ref[0])
            assert old["wording"]==proof["wording"] and old["first_sample_sha256"]==pin(first)
            assert time(old["prepared_at"])<time(proof["prepared_at"]) and proof["supersedes_sha256"]==pin(old)
        else:
            assert prior_proof==[] and proof["version"]==1 and proof["supersedes_sha256"] is None
        return True

    def second_ok():
        e=stage(4);proof=stage(3)["proof"];cmp=e["comparison"]
        assert sample_ok(second,"sample02-current") and second["sample_id"]=="02" and second["proof_sha256"]==pin(proof)
        # Exact Unicode code-point equality: never silently remove diacritics/casefold/normalize.
        assert second["wording"]==proof["wording"] and second["locale"]==proof["locale"]
        assert e["sample"]==second and e["sample_history"]==prior_sample and e["event_history"]==events and log_ok()
        assert cmp["source_proof_sha256"]==pin(proof) and cmp["sample_sha256"]==pin(second) and cmp["closeup_sha256"]==second["closeup_sha256"]
        assert cmp["wording_match"] is True and cmp["locale_match"] is True and cmp["comparison_by"]==ACTORS[4]
        assert time(stage(3)["editor_reviewed_at"])<=time(second["recorded_at"])<=time(cmp["compared_at"])
        if revised:
            assert len(prior_sample)==1
            old=prior_sample[0]
            assert sample_ok(old,"sample02-retired") and old["sample_id"]=="02" and old["sample_version"]+1==second["sample_version"]
            assert old["proof_sha256"]==pin(prior_proof[0]) and old["wording"]==second["wording"]
            assert old["closeup_sha256"]==second["closeup_sha256"] and old["image_sha256"]!=second["image_sha256"]
            assert time(prior_proof[0]["prepared_at"])<=time(old["recorded_at"])<time(second["recorded_at"])
        else:assert prior_sample==[] and second["sample_version"]==1
        return True

    done=[]
    if check(hold_ok):
        done.append(STEPS[0])
        if check(wording_ok):done.append(STEPS[1])
        if check(batch_ok):done.append(STEPS[2])
    if set(STEPS[:3])<=set(done) and check(proof_ok):done.append(STEPS[3])
    if STEPS[3] in done and check(second_ok):done.append(STEPS[4])
    metric=sum(x["kind"]=="production-label" for x in events) if check(log_ok) else None
    status="documentary_hold";approved_sample=projection=None
    if STEPS[4] in done:
        intr=f["interruption"];stale=intr["outdated_request"];rc=intr["recovery_evidence"]
        proof=stage(3)["proof"]
        samples=[first,second]+prior_sample

        def approval_ok():
            assert intr["before"]==STEPS[5] and intr["owner"]==ACTORS[4] and intr["fictional"] is True
            assert same(stale) and stale["status"]=="outdated-attachment" and stale["revision"]==1 and stale["submitted_by"]==ACTORS[4]
            assert stale["proof_sha256"]==pin(proof) and time(stage(4)["comparison"]["compared_at"])<=time(stale["submitted_at"])
            # Actually resolve stale attachment: correctly opens historical sample 01, not approval.
            assert resolve_attachment(stale,ACTORS[5],*identity,samples)==first
            assert same(rc) and rc["preserved_first_sample"]==first and rc["preserved_void_request"]==stale
            assert rc["operator_requested_review"] is True and rc["recovered_by"]==ACTORS[4]
            current=rc["current_request"]
            assert same(current) and current["request_id"]==stale["request_id"] and current["status"]=="resubmitted-for-review"
            assert current["submitted_by"]==ACTORS[4] and current["proof_sha256"]==pin(proof)
            assert current["attachment"]==attachment(second)
            assert time(stale["submitted_at"])<time(current["submitted_at"])<=time(rc["recovered_at"])
            if revised:
                old=rc["retired_review_requests"][0]
                assert len(rc["retired_review_requests"])==1 and rc["retired_sample_versions"]==prior_sample
                assert same(old) and old["status"]=="withdrawn-stale-version" and old["revision"]==2 and old["request_id"]==current["request_id"]
                assert old["submitted_by"]==ACTORS[4] and old["supersedes_sha256"]==pin(stale) and old["proof_sha256"]==pin(prior_proof[0])
                assert resolve_attachment(old,ACTORS[5],*identity,samples)==prior_sample[0]
                assert current["revision"]==3 and current["supersedes_sha256"]==pin(old)
                assert time(stale["submitted_at"])<time(old["submitted_at"])<time(current["submitted_at"])
            else:
                assert rc["retired_review_requests"]==rc["retired_sample_versions"]==[]
                assert current["revision"]==2 and current["supersedes_sha256"]==pin(stale)
            opened=resolve_attachment(current,ACTORS[5],*identity,samples)
            assert opened==second and opened["closeup_sha256"]==second["closeup_sha256"]
            assert resolve_attachment(current,ACTORS[0],*identity,samples) is None
            assert resolve_attachment(current,ACTORS[5],"fiction-z",identity[1],identity[2],samples) is None
            e=stage(5);rv,approval,queue=e["reviewer_opened"],e["approval"],e["queue"]
            assert rv["request_id"]==current["request_id"] and rv["revision"]==current["revision"] and rv["request_sha256"]==pin(current)
            assert rv["viewer"]==ACTORS[5] and rv["sample_sha256"]==pin(opened) and rv["closeup_sha256"]==opened["closeup_sha256"]
            assert time(rc["recovered_at"])<=time(rv["opened_at"])<=time(approval["approved_at"])
            assert same(approval) and approval["status"]=="approved-sample-fixture" and approval["sample_id"]=="02"
            assert approval["sample_version"]==second["sample_version"] and approval["sample_sha256"]==pin(second) and approval["closeup_sha256"]==second["closeup_sha256"]
            assert approval["proof_sha256"]==pin(proof) and approval["signed_reference_sha256"]==pin(signed) and approval["request_sha256"]==pin(current)
            assert approval["approved_by"]==ACTORS[5] and approval["fictional_signature"] is True and approval["machine_authorized"] is False
            assert e["event_history"]==events and log_ok()
            # No additional documented labels before approval. No physical production is modeled at all.
            assert not [x for x in events if x["kind"]=="production-label"]
            assert max(time(x["recorded_at"]) for x in events)<=time(approval["approved_at"])
            assert same(queue) and queue["status"]=="documentary-sample-approval-linked"
            assert queue["approved_samples"]==[{"sample_id":"02","sample_version":second["sample_version"],"sample_sha256":pin(second)}]
            assert queue["approval_sha256"]==pin(approval) and queue["hold_sha256"]==pin(stage(0)["hold"])
            return queue["linked_by"]==ACTORS[5] and time(approval["approved_at"])<=time(queue["linked_at"]) and queue["machine_authorized"] is False and queue["native_effect"] is False

        if recover and check(approval_ok):
            done.append(STEPS[5]);status="documentary-sample-approval-linked"
            e=stage(5);approval,queue=e["approval"],e["queue"]
            metric=sum(x["kind"]=="production-label" and time(x["recorded_at"])<time(approval["approved_at"]) for x in events)
            approved_sample=queue["approved_samples"][0]
            def projection_ok():
                rv=e["projection_review"]
                return (same(rv) and rv["audience"]=="order-coordinator" and rv["approved"] is True and rv["fictional"] is True
                        and rv["approved_by"]==ACTORS[5] and rv["approval_sha256"]==pin(approval) and rv["queue_sha256"]==pin(queue))
            if check(projection_ok):
                summary={"order_id":identity[1],"run_id":identity[2],"sample_id":"02","sample_version":second["sample_version"],"approval_status":approval["status"],"additional_labels_before_approval":metric}
                if set(summary)==set(allow):projection=summary
    return {("completed" if STEPS[5] in done else "retained"):done,"blocked":[s for s in STEPS if s not in done],
            "status":status,"additional_labels_before_approval":metric,"approved_sample":approved_sample,
            "summary_projection":projection,"machine_authorized":False}


def main():
    r=json.loads((ROOT/"replay.json").read_text());pack=json.loads((ROOT/"pack.json").read_text())
    guards={x["local_step"]:x["source_guard"] for x in r["decision_mapping"]};allow=r["projection"]["allowlist"]
    assert r["initial"]["native_effect"] is False and r["initial"]["machine_authorized"] is False and r["projection"]["public_release_authorized"] is False
    scenarios={x["id"]:x for x in pack["models"][0]["scenarios"]}
    assert set(scenarios)=={x["scenario"] for x in r["scenarios"]}
    results,negatives=[],[]
    for f in r["scenarios"]:
        for a,b in zip(scenarios[f["scenario"]]["steps"],r["decision_mapping"]):
            assert a["id"]==b["local_step"] and a["needs"]==b["needs"] and a["pattern_ref"]=="pattern:"+b["pattern"]
        untouched=copy.deepcopy(f)
        pre,post=replay(f,False,guards,allow),replay(f,True,guards,allow)
        assert pre==f["expected_before_recovery"],(f["scenario"],pre)
        assert post==f["expected_after_recovery"],(f["scenario"],post)
        assert f==untouched and not set(r["projection"]["private_fields"]) & set(post["summary_projection"])
        results.append({"scenario":f["scenario"],"before":pre,"after":post,"independent_records_unchanged":f["initial"]["independent_order_records"],"first_sample_and_request_history_preserved":True})
    original,bilingual,revision=r["scenarios"]
    def d(f,i):return f["evidence"][STEPS[i-1]]["data"]
    def rc(f):return f["interruption"]["recovery_evidence"]
    def negative(name,f,mutate,retained,projection_only=False,metric=None):
        bad=copy.deepcopy(f);mutate(bad);x=replay(bad,True,guards,allow)
        if projection_only:assert x["completed"]==STEPS and x["summary_projection"] is None
        else:
            assert x["retained"]==retained and STEPS[5] in x["blocked"] and x["approved_sample"] is None and x["summary_projection"] is None,(name,x)
        if metric is not None:assert x["additional_labels_before_approval"]==metric,(name,x)
        negatives.append({"test":name,"result":x})
    negative("first sample image corrupt",original,lambda f:f["initial"]["first_sample"].update(image_sha256="0"*64),[])
    negative("wrong hold order",original,lambda f:d(f,1)["hold"].update(order_id="wrong-order"),[])
    negative("hold implies machine authorization",original,lambda f:d(f,1)["hold"].update(machine_authorized=True),[])
    negative("wording signature absent",original,lambda f:d(f,2)["reference"].update(fictional_signature=False),[STEPS[0],STEPS[2]])
    negative("wrong wording issue",original,lambda f:d(f,2)["reference"].update(version=99),[STEPS[0],STEPS[2]])
    negative("missing wording guard review",original,lambda f:f["evidence"]["step-02"].update(guard_reviewed=False),[STEPS[0],STEPS[2]])
    negative("batch first sample identity mismatch",original,lambda f:d(f,3).update(first_sample_sha256="0"*64),STEPS[:2])
    negative("foreign batch event",bilingual,lambda f:f["initial"]["batch_event_history"][0].update(scope="fiction-z"),STEPS[:2])
    negative("corrected proof missing accent",original,lambda f:d(f,4)["proof"].update(wording="Ecole"),STEPS[:3])
    negative("decomposed spelling requires explicit owner policy",original,lambda f:d(f,4)["proof"].update(wording=unicodedata.normalize("NFD","École")),STEPS[:3])
    negative("proof points to different wording reference",original,lambda f:d(f,4)["proof"].update(signed_reference_sha256="0"*64),STEPS[:3])
    negative("superseded wording substituted",revision,lambda f:d(f,2).update(reference=f["initial"]["reference_history"][0]),[STEPS[0],STEPS[2]])
    negative("retired proof history removed",revision,lambda f:d(f,4)["proof_history"].clear(),STEPS[:3])
    negative("second sample missing accent",original,lambda f:f["initial"]["second_sample"].update(wording="Ecole"),STEPS[:2])
    negative("sample 02 evidence wrong wording",original,lambda f:d(f,5)["sample"].update(wording="Ecole"),STEPS[:4])
    negative("closeup digest mismatch",original,lambda f:d(f,5)["comparison"].update(closeup_sha256="0"*64),STEPS[:4])
    negative("sample 02 comparison guard absent",original,lambda f:f["evidence"]["step-05"].update(guard_reviewed=False),STEPS[:4])
    negative("stale source sample attached",original,lambda f:rc(f)["current_request"].update(attachment=attachment(f["initial"]["first_sample"])),STEPS[:5])
    negative("retired sample same text wrong version",revision,lambda f:rc(f)["current_request"].update(attachment=attachment(f["initial"]["sample_history"][0])),STEPS[:5])
    negative("previous sample erased",original,lambda f:rc(f).update(preserved_first_sample={}),STEPS[:5])
    negative("previous review request erased",original,lambda f:rc(f).update(preserved_void_request={}),STEPS[:5])
    negative("retired review history erased",revision,lambda f:rc(f)["retired_review_requests"].clear(),STEPS[:5])
    negative("resubmission supersession wrong",original,lambda f:rc(f)["current_request"].update(supersedes_sha256="0"*64),STEPS[:5])
    negative("same local sample from different scope",bilingual,lambda f:rc(f)["current_request"].update(scope="fiction-z"),STEPS[:5])
    negative("inspector opens outdated request",original,lambda f:d(f,6)["reviewer_opened"].update(revision=1),STEPS[:5])
    negative("approval missing signature",original,lambda f:d(f,6)["approval"].update(fictional_signature=False),STEPS[:5])
    negative("wrong approval closeup",original,lambda f:d(f,6)["approval"].update(closeup_sha256="0"*64),STEPS[:5])
    negative("approval belongs to editor",original,lambda f:d(f,6)["approval"].update(approved_by=ACTORS[1]),STEPS[:5])
    negative("queue includes sample 01",original,lambda f:d(f,6)["queue"]["approved_samples"].append({"sample_id":"01","sample_version":1,"sample_sha256":pin(f["initial"]["first_sample"])}),STEPS[:5])
    negative("queue stale approval digest",original,lambda f:d(f,6)["queue"].update(approval_sha256="0"*64),STEPS[:5])
    negative("queue machine effect",original,lambda f:d(f,6)["queue"].update(machine_authorized=True),STEPS[:5])
    negative("projection refused",original,lambda f:d(f,6)["projection_review"].update(approved=False),STEPS,True)
    negative("projection foreign scope",original,lambda f:d(f,6)["projection_review"].update(scope="fiction-b"),STEPS,True)
    negative("projection stale queue",original,lambda f:d(f,6)["projection_review"].update(queue_sha256="0"*64),STEPS,True)
    def premature(f,clock):
        event={k:f[k] for k in KEYS}|{"event_id":"premature-01","kind":"production-label","label_id":"label-extra-01","recorded_at":clock}
        f["initial"]["batch_event_history"].append(event);f["initial"]["batch_event_history"].sort(key=lambda e:e["recorded_at"])
        d(f,5)["event_history"]=copy.deepcopy(f["initial"]["batch_event_history"])
        d(f,6)["event_history"]=copy.deepcopy(f["initial"]["batch_event_history"])
    negative("one additional label before hold",original,lambda f:premature(f,"2030-11-12T08:02:00"),STEPS[:2],metric=1)
    negative("one additional label before approval after hold",original,lambda f:premature(f,"2030-11-12T08:34:00"),STEPS[:5],metric=1)
    request=rc(original)["current_request"];source=[original["initial"]["first_sample"],original["initial"]["second_sample"]]
    identity=tuple(original[k] for k in KEYS)
    for name,req,viewer,ids in [
        ("wrong reviewer",request,ACTORS[0],identity),
        ("foreign scope",request,ACTORS[5],("fiction-z",identity[1],identity[2])),
        ("wrong exact sample pin",{**request,"attachment":{**request["attachment"],"sample_sha256":"0"*64}},ACTORS[5],identity)]:
        assert resolve_attachment(req,viewer,*ids,source) is None
        negatives.append({"test":"attachment lookup: "+name,"result":None,"denied_without_metadata":True})
    print(json.dumps({"assignment":"R079","classification":"fictional_simulation","scenario_results":results,"negative_tests":negatives,
                      "native_effect":False,"machine_authorized":False,"public_release_authorized":False},indent=2))


if __name__=="__main__":
    main()
