"""Manually run assertions for W007 fictional evidence; not a player, app, grant service or native executor."""
from pathlib import Path, PurePosixPath
from hashlib import sha256
from copy import deepcopy
import json
import re

ROOT = Path(__file__).parent
STEPS = [f"step-{i:02}" for i in range(1, 7)]
MEDIA_FIELDS = {"classification","kind","scope","trip_ref","itinerary_revision","departure","door",
                "language_choice","artifact_revision","format","date_label","content_limit"}
SAFE_FIELDS = {"trip_ref","itinerary_revision","departure","door","language_choice","backup_format"}


def media(ref):
    """Resolve only exact raw fixture bytes within the local namespace, with closed metadata fields."""
    if not isinstance(ref, dict) or set(ref) != {"path", "sha256"} or not isinstance(ref["path"], str):
        return None
    rel = PurePosixPath(ref["path"])
    if len(rel.parts) != 2 or rel.parts[0] != "fixtures" or not re.fullmatch(r"[a-z0-9-]+\.json", rel.name):
        return None
    path = ROOT / rel
    if path.parent.is_symlink() or path.is_symlink() or not path.is_file():
        return None
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != ref["sha256"]:
        return None
    try:
        value = json.loads(raw)
    except (ValueError, UnicodeError):
        return None
    if not isinstance(value, dict) or set(value) != MEDIA_FIELDS or value["classification"] != "fictional_mock_media_metadata":
        return None
    return value


def is_current(ref, booking, language, kind, fmt, artifact_revision):
    m = media(ref)
    return bool(m and all(m.get(k) == v for k,v in booking.items())
                and m["language_choice"] == language and m["kind"] == kind and m["format"] == fmt
                and type(m["artifact_revision"]) is int and m["artifact_revision"] == artifact_revision
                and m["date_label"] == "fictional-day-02")


def match_details(report, booking):
    return report == {"departure":booking["departure"], "door":booking["door"]}


def first_lookup(attempts, booking, language, checked, content_revision):
    """Return first correctly reported offline result on the exact current saved mock bytes.

    Times in the fixture are synthetic elapsed milliseconds. A connected event is not an
    offline-only trial: fail closed and require a new trial. No elapsed real time is measured.
    """
    last = -1
    first = None
    if not isinstance(attempts,list):
        return None
    for a in attempts:
        when = a.get("elapsed_ms")
        if type(when) is not int or when < 0 or when <= last or a.get("connection") != "offline":
            return None
        last = when
        if (first is None and a.get("saved_local") is True and a.get("artifact") == checked
                and is_current(checked,booking,language,"audio-manifest","audio",content_revision)
                and a.get("language_report") == language and a.get("disposition") == "matched"
                and match_details(a.get("patient_report"), booking)):
            first = when
    return first


def replay(scenario, fixture, mapping, phase):
    scope,trip = fixture["scope"],fixture["trip_ref"]
    principals=fixture["principals"]; recovery=fixture["recovery"]
    if phase == "initial":
        evidence=fixture["evidence_before_interruption"]
    elif phase == "held":
        evidence=fixture["interruption"]["held_evidence"]
    else:
        evidence=fixture["evidence"]
    expected_revisions={k:1 for k in STEPS}
    if phase=="recovered":
        expected_revisions["step-03"]=recovery["expected_audio_evidence_revision"]
    content_rev=recovery["expected_audio_content_revision"] if phase=="recovered" else 1
    done=[]; payloads={}; measure=None
    for step in scenario["steps"]:
        key=step["id"]; e=evidence.get(key,{})
        if (not set(step["needs"]) <= set(done) or step["scope"]!=scope
                or e.get("scope")!=scope or e.get("trip_ref")!=trip or e.get("fictional") is not True
                or e.get("role")!=step["role"] or e.get("principal")!=principals[step["role"]]
                or type(e.get("evidence_revision")) is not int or e["evidence_revision"]!=expected_revisions[key]
                or (mapping[key]["source_guard"] and e.get("confirmed") is not True)):
            continue
        p=e.get("payload",{})
        if key=="step-01":
            valid=(p.get("chosen_by")==principals["patient"] and p.get("language_choice")==fixture["initial"]["language_choice"]
                   and bool(p.get("language_choice")) and p.get("audio_requested") is True
                   and p.get("backup_format")==fixture["initial"]["backup_format"] and p.get("request_ref")==trip+"-request")
        elif key=="step-02":
            b=p.get("booking",{}); old=fixture["initial"]["prior_booking"]
            valid=(set(b)=={"scope","trip_ref","itinerary_revision","departure","door"} and b["scope"]==scope
                   and b["trip_ref"]==trip and b["itinerary_revision"]==2 and old["itinerary_revision"]==1
                   and isinstance(b["door"],str) and bool(b["door"]) and isinstance(b["departure"],str)
                   and bool(re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d",b["departure"]))
                   and b["departure"]>old["departure"] and p.get("seat_confirmed_fixture") is True
                   and p.get("booking_receipt")==trip+"-synthetic-booking-r2")
        elif key in ("step-03","step-04"):
            b=payloads["step-02"]["booking"]; lang=payloads["step-01"]["language_choice"]
            if key=="step-03":
                valid=(p.get("checked_booking")==b and p.get("language_choice")==lang
                       and p.get("door_name_reviewed_fixture") is True and p.get("withdrawn") is False
                       and is_current(p.get("artifact"),b,lang,"audio-manifest","audio",content_rev))
            else:
                fmt=payloads["step-01"]["backup_format"]
                valid=(p.get("checked_booking")==b and p.get("dated_fixture") is True and p.get("format")==fmt
                       and is_current(p.get("artifact"),b,lang,"pocket-card",fmt,1))
        elif key=="step-05":
            if phase!="recovered":
                continue
            b=payloads["step-02"]["booking"];lang=payloads["step-01"]["language_choice"]
            checked=payloads["step-03"]["artifact"]; card=payloads["step-04"]["artifact"]
            receipt=recovery.get("receipt",{})
            valid=(receipt.get("classification")=="fictional_resend_receipt" and receipt.get("scope")==scope
                   and receipt.get("trip_ref")==trip and receipt.get("itinerary_revision")==b["itinerary_revision"]
                   and receipt.get("sender")==principals["travel-coordinator"] and receipt.get("recipient")==principals["patient"]
                   and receipt.get("artifact")==checked and receipt.get("local_saved_fixture") is True
                   and receipt.get("previous_copy_superseded_fixture") is True
                   and p.get("audio")==checked and p.get("card")==card and p.get("patient_accepts_fixture") is True
                   and p.get("language_report")==lang and match_details(p.get("patient_report"),b))
        else:
            b=payloads["step-02"]["booking"];lang=payloads["step-01"]["language_choice"]
            checked=payloads["step-03"]["artifact"]
            if p.get("start_elapsed_ms")==0:
                measure=first_lookup(p.get("attempts"),b,lang,checked,content_rev)
            valid=measure is not None and measure==p.get("expected_first_success_ms")
        if valid:
            done.append(key);payloads[key]=p
    return {"completed":done,"blocked":[k for k in STEPS if k not in done],
            "first_offline_lookup_ms":measure if "step-06" in done else None,"native_effect":False}


def project(fixture, principal, scope, trip_ref, revision):
    """Evaluate explicit fictional field allowances for one scoped trip, never a real grant."""
    policy=fixture["fixture_policy"]
    record=fixture["private_record"]
    declared=(fixture["scope"],fixture["trip_ref"],2)
    if ((scope,trip_ref,revision)!=declared or declared!=(policy["scope"],policy["trip_ref"],policy["itinerary_revision"])
            or declared!=(record["scope"],record["trip_ref"],record["itinerary_revision"])):
        return {}
    grants=[g for g in policy["grants"] if g.get("principal")==principal and g.get("allowed") is True]
    if len(grants)!=1:
        return {}
    fields=grants[0].get("fields",[])
    if not set(fields)<=SAFE_FIELDS:
        return {}  # reject the entire malformed permit rather than leaking a canary
    return {k:fixture["private_record"][k] for k in fields}


def main():
    pack=json.loads((ROOT/"pack.json").read_text())
    data=json.loads((ROOT/"replay.json").read_text())
    scenarios={s["id"]:s for s in pack["models"][0]["scenarios"]}
    mapping={s["local_step"]:s for s in data["decision_mapping"]}
    fixtures=data["scenarios"]
    assert set(scenarios)=={f["scenario"] for f in fixtures} and len({f["scope"] for f in fixtures})==3
    checks=1; results=[]
    for f in fixtures:
        s=scenarios[f["scenario"]];scope,trip=f["scope"],f["trip_ref"]
        def run(phase,fixture=f):return replay(s,fixture,mapping,phase)
        for step in s["steps"]:
            md=mapping[step["id"]]
            assert step["pattern_ref"]=="pattern:"+md["pattern"] and step["needs"]==md["needs"]
            checks+=1
        assert run("initial")["completed"]==f["interruption"]["expected_historical"]
        assert run("held")["completed"]==f["interruption"]["expected_current"]
        assert run("held")["blocked"]==f["interruption"]["expected_blocked"] and run("held")["first_offline_lookup_ms"] is None
        # The independent paper branch is byte-identical through the recovery.
        assert f["evidence"]["step-04"]==f["evidence_before_interruption"]["step-04"]==f["interruption"]["held_evidence"]["step-04"]
        observed=f["interruption"]["observed_attempt"]
        assert observed["connection"]=="offline" and observed["disposition"]!="matched"
        b=f["evidence"]["step-02"]["payload"]["booking"];lang=f["initial"]["language_choice"]
        assert media(f["initial"]["prior_audio"])["itinerary_revision"]==1
        assert not is_current(f["initial"]["prior_audio"],b,lang,"audio-manifest","audio",1)
        checks+=2
        if f["scenario"]=="original":
            assert media(observed["artifact"])["itinerary_revision"]==1 and not is_current(observed["artifact"],b,lang,"audio-manifest","audio",1)
        elif f["scenario"]=="transfer":
            assert observed["saved_local"] is False and observed["artifact"] is None
        else:
            assert f["interruption"]["held_evidence"]["step-03"]["payload"]["withdrawn"] is True
            assert f["recovery"]["patient_refusal_preserved"] is True and media(observed["artifact"])["language_choice"]!=lang
        result=run("recovered")
        assert result["completed"]==f["expected_after_recovery"]["completed"] and not result["blocked"]
        assert result["first_offline_lookup_ms"]==f["expected_after_recovery"]["first_offline_lookup_ms"]
        assert result["native_effect"] is False and b["departure"]==f["expected_after_recovery"]["departure"] and b["door"]==f["expected_after_recovery"]["door"]
        checks+=9
        def mutate_step(key,field,bad):
            changed=deepcopy(f);changed["evidence"][key][field]=bad
            assert key in run("recovered",changed)["blocked"]
        for step in STEPS:
            for field,bad in (("scope","wrong-scope"),("trip_ref","wrong-trip"),("evidence_revision",99),
                              ("principal","unassigned-principal"),("fictional",False),("role","unassigned-role")):
                mutate_step(step,field,bad);checks+=1
            if mapping[step]["source_guard"]:
                mutate_step(step,"confirmed",False);checks+=1
        # Wrong checked media bytes, path, language, or cross-context artifact cannot complete D03/D04.
        other=next(x for x in fixtures if x["scope"]!=scope)
        for key in ("step-03","step-04"):
            for bad in ({"path":"../pack.json","sha256":"0"*64},
                        {"path":f["evidence"][key]["payload"]["artifact"]["path"],"sha256":"0"*64},
                        other["evidence"][key]["payload"]["artifact"]):
                changed=deepcopy(f);changed["evidence"][key]["payload"]["artifact"]=bad
                assert key in run("recovered",changed)["blocked"];checks+=1
        # The old/refused media, even if internally hash-valid, is not current.
        if observed["artifact"] is not None:
            changed=deepcopy(f);changed["evidence"]["step-03"]["payload"]["artifact"]=observed["artifact"]
            assert "step-03" in run("recovered",changed)["blocked"];checks+=1
        for field,bad in (("scope","wrong-scope"),("trip_ref","wrong-trip"),("itinerary_revision",1),
                          ("sender","patient"),("recipient","foreign-patient"),("local_saved_fixture",False),
                          ("previous_copy_superseded_fixture",False),("artifact",other["recovery"]["receipt"]["artifact"])):
            changed=deepcopy(f);changed["recovery"]["receipt"][field]=bad
            assert "step-05" in run("recovered",changed)["blocked"];checks+=1
        for field,bad in (("language_report","unselected"),("patient_accepts_fixture",False),("patient_report",{"departure":b["departure"],"door":"wrong"}),
                          ("card",other["evidence"]["step-04"]["payload"]["artifact"])):
            changed=deepcopy(f);changed["evidence"]["step-05"]["payload"][field]=bad
            assert "step-05" in run("recovered",changed)["blocked"];checks+=1
        # Timing is computed, not copied from the expected result. Online, missing, wrong or stale playback fails.
        for field,bad in (("connection","online"),("saved_local",False),("language_report","unselected"),
                          ("patient_report",{"departure":b["departure"],"door":"wrong"}),("elapsed_ms",-1),
                          ("artifact",other["recovery"]["receipt"]["artifact"])):
            changed=deepcopy(f);changed["evidence"]["step-06"]["payload"]["attempts"][-1][field]=bad
            assert "step-06" in run("recovered",changed)["blocked"];checks+=1
        changed=deepcopy(f);changed["evidence"]["step-06"]["payload"]["expected_first_success_ms"]+=1
        assert "step-06" in run("recovered",changed)["blocked"];checks+=1
        attempts=deepcopy(f["evidence"]["step-06"]["payload"]["attempts"])
        final=deepcopy(attempts[-1]);final["elapsed_ms"]=1
        assert first_lookup([final,*attempts],b,lang,final["artifact"],f["recovery"]["expected_audio_content_revision"])==1
        checks+=1
        # Context-specific principal, trip and exact revision; no implicit role or language authority.
        for role,principal in f["principals"].items():
            got=project(f,principal,scope,trip,2)
            assert got and set(got)<=SAFE_FIELDS and "clinical_note_canary" not in got and "trip_purpose_canary" not in got
            assert not project(f,principal,scope,trip,1)
            assert not project(f,principal,other["scope"],trip,2)
            assert not project(f,principal,scope,other["trip_ref"],2)
            assert not project(f,role,scope,trip,2)
            changed=deepcopy(f)
            next(g for g in changed["fixture_policy"]["grants"] if g["principal"]==principal)["allowed"]=False
            assert not project(changed,principal,scope,trip,2)
            changed=deepcopy(f)
            next(g for g in changed["fixture_policy"]["grants"] if g["principal"]==principal)["fields"].append("clinical_note_canary")
            assert not project(changed,principal,scope,trip,2)
            checks+=7
        assert not project(f,"public",scope,trip,2) and not project(f,other["principals"]["patient"],scope,trip,2)
        changed=deepcopy(f);changed["fixture_policy"]["scope"]=other["scope"]
        assert not project(changed,f["principals"]["patient"],other["scope"],trip,2)
        changed=deepcopy(f);changed["private_record"]["trip_ref"]=other["trip_ref"]
        assert not project(changed,f["principals"]["patient"],scope,trip,2)
        checks+=4
        results.append({"scenario":f["scenario"],"held":run("held")["completed"],"departure":b["departure"],"door":b["door"],**result})
    print(json.dumps({"assignment":"R007","fixture_checks":checks,"scenarios":len(results),"status":"pass",
                      "timing_basis":"synthetic elapsed milliseconds, not a measured human/audio playback trial",
                      "native_effect":False,"results":results},indent=2))


if __name__=="__main__":
    main()
