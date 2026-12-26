"""Inspect synthetic W030 artifacts offline; not Workflow Studio or owner execution."""
from pathlib import Path, PurePosixPath
from copy import deepcopy
import hashlib
import json
import wave

BASE = Path(__file__).resolve().parent
STEPS = [f"step-{i:02}" for i in range(1, 7)]
ROLES = ["interpreter", "travel-coordinator", "traveller", "interpreter", "language-reviewer", "interpreter"]
PATTERNS = ["M40", "M38", "M01", "M24", "M33", "M37"]
NEEDS = [[], STEPS[:1], STEPS[:1], STEPS[1:3], [STEPS[3]], [STEPS[4]]]
GUARDS = [False, True, False, False, True, True]
FIELDS = {"door", "departure", "landmark", "language_variety"}
PICKUP = FIELDS - {"language_variety"}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def read_json(p):
    return json.loads(p.read_text())

def raw(ref):
    require(type(ref) is dict and set(ref) == {"path", "sha256"}, "closed pin")
    path = PurePosixPath(ref["path"])
    require(not path.is_absolute() and ".." not in path.parts and path.parts[0] == "fixtures", "fixture path")
    full = BASE / path
    require(full.is_file() and full.resolve().is_relative_to(BASE / "fixtures") and not full.is_symlink(), "missing/unsafe fixture")
    require(hashlib.sha256(full.read_bytes()).hexdigest() == ref["sha256"], "raw digest mismatch")
    return full

def check(s, other, override=None):
    # Overrides are an explicitly test-only injection for semantic negative cases.
    override = override or {}
    scope, trip, principals = s["scope"], s["trip_ref"], s["principals"]
    require(set(principals) == set(ROLES) and all(v == scope + ":" + k for k,v in principals.items()), "principal scope")
    require(scope != other["scope"], "independent scope")
    def load(ref, kind=None):
        path = raw(ref)
        o = deepcopy(override.get(ref["path"], read_json(path)))
        require(o["classification"] == "fictional_audio_fixture" and o["scope"] == scope and o["trip_ref"] == trip, "artifact scope")
        require(kind is None or o["kind"] == kind, "artifact kind")
        return o
    def actor(o, field, role):
        require(o[field] == principals[role], "role-bound evidence: " + field)
    def track(ref):
        o = load(ref, "track")
        require(o["media_kind"] == "nonlinguistic_test_tone" and o["language_realization"] == "not_performed" and o["actual_release"] is False, "media not linguistic qualification")
        require(set(o["semantic_fixture"]) == FIELDS and all(isinstance(x,str) and x for x in o["semantic_fixture"].values()), "closed semantic projection")
        actor(o, "recorded_by", "interpreter")
        with wave.open(str(raw(o["media"])), "rb") as audio:
            require(audio.getnchannels() == 1 and audio.getsampwidth() == 2 and audio.getframerate() == 8000 and audio.getnframes()*1000//audio.getframerate() == o["duration_ms"] and audio.getnframes()>0, "actual WAV duration")
        return o
    def project(ref, requester, requester_scope, grant):
        # Strictly an illustrative scoped projection; not a policy engine or authorization.
        if requester_scope != scope or requester != principals["traveller"] or grant != "fictional-consumer-only":
            return {}
        return {k:track(ref)["semantic_fixture"][k] for k in sorted(FIELDS)}
    rows = s["evidence"]
    require([e["step"] for e in rows] == STEPS and [e["role"] for e in rows] == ROLES and [e["source_guard"] for e in rows] == GUARDS, "decision mapping")
    require(all(e["scope"]==scope and e["principal"]==principals[e["role"]] for e in rows), "step scope/principal")
    refs = [e["artifact"] for e in rows]
    flag, carrier, preference, current, review, response = [load(a,k) for a,k in zip(refs,["stale-flag","carrier-reply","preference","track","language-review","offline-check"])]
    require(s["initial"]["completed"] == [] and s["initial"]["native_effect"] is False, "empty initial state")
    old_ref = s["initial"]["old_track"]; old = track(old_ref); current = track(refs[3])
    actor(flag,"flagged_by","interpreter")
    require(flag["old_track"] == old_ref and flag["suspended_fixture"] is True, "stale flag")
    actor(carrier,"confirmed_by","travel-coordinator")
    require(carrier["actual_confirmation"] is False and carrier["dated"].endswith("Z") and carrier["revision"]==2, "dated fictional carrier")
    printed = load(s["printed"],"printed-itinerary")
    require(printed["carrier"] == refs[1] and all(printed[k]==carrier[k] for k in ("itinerary","revision","door","departure")), "carrier-print equality")
    actor(preference,"provided_by","traveller")
    require(preference["accepted_fixture"] is True, "explicit preference")
    fields = {**{k:printed[k] for k in ("door","departure")}, **{k:preference[k] for k in ("landmark","language_variety")}}
    require(current["semantic_fixture"] == fields and current["print_ref"] == s["printed"] and current["preference"] == refs[2] and current["display_title"]==printed["itinerary"] and current["revision"]>old["revision"] and current["media"]!=old["media"], "draft continuity")
    actor(review,"reviewed_by","language-reviewer")
    require(review["track"] == refs[3] and review["print_ref"]==s["printed"] and review["preference"]==refs[2] and set(review["checked_fields"])==FIELDS and review["matches_fixture"] is True and review["actual_language_review"] is False and review["actual_release"] is False, "independent exact review")
    before = load(s["cache_before"],"cache")
    after = load(s["cache_after"],"cache")
    recover = load(s["recovery"],"cache-recovery")
    actor(recover,"verified_by","interpreter")
    require(recover["before"]==s["cache_before"] and recover["after"]==s["cache_after"] and recover["review"]==refs[4] and recover["actual_device_change"] is False, "cache recovery proof")
    require(after["offline"] is True and after["tracks"]==[refs[3]] and after["active"]==refs[3] and track(after["active"])["duration_ms"]==current["duration_ms"], "unique reviewed local track")
    require(before["offline"] is True, "initial cache offline")
    it = s["interruption"]; kind=it["kind"]
    if kind=="duplicate-title":
        require(it["before"]==STEPS[5] and it["owner"]=="interpreter" and it["rejected_artifact"]==s["cache_before"] and it["recovery_artifact"]==s["recovery"], "source M04 mapping")
        require(before["tracks"]==[old_ref,refs[3]] and before["active"] is None and old["display_title"]==current["display_title"] and old["duration_ms"]!=current["duration_ms"] and old["semantic_fixture"]!=fields and recover["removed"]==[old_ref], "stale duplicate rejection")
        retained,invalidated,blocked=STEPS[:5],[],STEPS[5:]
    elif kind=="landmark-refusal":
        rejected=load(it["rejected_artifact"],"preference"); actor(rejected,"provided_by","traveller")
        require(it["before"]==STEPS[2] and it["owner"]=="traveller" and rejected["accepted_fixture"] is False and rejected["landmark"]!=preference["landmark"] and it["recovery_artifact"]==refs[2], "landmark refusal")
        retained,invalidated,blocked=STEPS[:2],[],STEPS[2:]
        require(before["tracks"]==[refs[3]] and recover["removed"]==[], "unaffected cache")
    elif kind=="review-refusal":
        rejected=load(it["rejected_artifact"],"language-review");actor(rejected,"reviewed_by","language-reviewer")
        wrong=track(rejected["track"])
        require(it["before"]==STEPS[4] and it["owner"]=="language-reviewer" and rejected["matches_fixture"] is False and rejected["actual_language_review"] is False and wrong["semantic_fixture"]["departure"]!=fields["departure"] and wrong["print_ref"]==s["printed"] and wrong["preference"]==refs[2] and wrong["revision"]<current["revision"] and it["recovery_artifact"]==refs[4], "review refusal and supersession")
        retained,invalidated,blocked=STEPS[:3],[STEPS[3]],STEPS[4:]
        require(before["tracks"]==[refs[3]] and recover["removed"]==[], "unaffected cache")
    else: raise ValueError("unknown interruption")
    require(it["retained"]==retained and it["invalidated"]==invalidated and it["blocked"]==blocked, "scoped interruption partition")
    # Dependency assertions on each retained and resumed decision; interrupted step cannot complete on stale proof.
    for x in retained:
        require(set(NEEDS[STEPS.index(x)])<=set(retained), "unaffected prerequisite")
    completed = list(retained)
    before_ready = [x for x in STEPS if x not in completed and set(NEEDS[STEPS.index(x)])<=set(completed)]
    require(it["before"] not in completed, "no interrupted completion")
    for x in STEPS:
        if x not in completed:
            require(set(NEEDS[STEPS.index(x)])<=set(completed), "recovery prerequisites")
            completed.append(x)
    actor(response,"participant","traveller");actor(response,"facilitator","interpreter")
    require(response["cache"]==s["cache_after"] and response["track"]==refs[3] and response["review"]==refs[4] and response["print_ref"]==s["printed"] and response["recovery"]==s["recovery"] and response["actual_playback"] is False and response["actual_traveller_response"] is False, "offline check reference")
    pickup={k:fields[k] for k in PICKUP}; replays=helps=0; success=False
    for e in response["events"]:
        require(not success and e["offline"] is True and e["track"]==refs[3], "offline exact track and stop at first success")
        if e["kind"]=="replay":
            replays+=1; success=e["response"]==pickup
        elif e["kind"]=="help-request":
            require(e["response"] is None and replays>0,"help request chronology");helps+=1
        else: raise ValueError("unexpected event")
    require(success,"no exact teach-back")
    private=load(s["private_context"],"private-context")
    require(private["preference"]==refs[2] and "trip_purpose" in private and "personal_identity" in private,"private context separation")
    allowed=project(refs[3],principals["traveller"],scope,"fictional-consumer-only")
    require(set(allowed)==FIELDS and project(refs[3],other["principals"]["traveller"],other["scope"],"fictional-consumer-only")=={} and project(refs[3],principals["traveller"],scope,None)=={} and project(refs[3],principals["interpreter"],scope,"fictional-consumer-only")=={} and project(refs[3],"public",scope,"fictional-consumer-only")=={}, "deny foreign, public, role label, no grant")
    result={"completed":completed,"pickup":pickup,"replays":replays,"help_requests":helps,"permitted_traveller_projection":allowed,"public_or_foreign_projection":{},"native_effect":False}
    require(result==s["expected"], "fixture expectation mismatch")
    return {**result,"held_before_recovery":blocked,"retained":retained,"invalidated":invalidated,"prerequisite_ready_but_held":before_ready,"wav_duration_ms":current["duration_ms"],"actual_audio_playback":False}

def main():
    r=read_json(BASE/"replay.json");p=read_json(BASE/"pack.json");model=p["models"][0]
    require(r["native_effect"] is False and r["measure"]=="Count replays and requests for help before the traveller can identify the revised pickup point.", "source measure")
    require([(x["native_decision"],x["local_step"],x["pattern"],x["source_guard"],x["needs"]) for x in r["decision_mapping"]]==[(f"D{i+1:02}",STEPS[i],PATTERNS[i],GUARDS[i],NEEDS[i]) for i in range(6)],"source graph")
    require(r["source_exception"]["before"]=="D06" and r["source_exception"]["pattern"]=="M04","source exception")
    results=[];negative=0
    cases=r["scenarios"]
    for i,s in enumerate(cases):
        other=cases[(i+1)%len(cases)]
        modelcase=model["scenarios"][i]
        require(modelcase["id"]==s["id"] and [x["pattern_ref"] for x in modelcase["steps"]]==["pattern:"+x for x in PATTERNS] and [x["needs"] for x in modelcase["steps"]]==NEEDS and [x["role"] for x in modelcase["steps"]]==ROLES and all(x["scope"]==s["scope"] for x in modelcase["steps"]), "pack graph match")
        require(modelcase["interruption"]["before"]==s["interruption"]["before"] and modelcase["interruption"]["owner"]==s["interruption"]["owner"],"pack exception")
        results.append({"id":s["id"],**check(s,other)})
        def reject(mutant, overrides=None):
            nonlocal negative
            try: check(mutant,other,overrides)
            except (ValueError,KeyError,TypeError,IndexError,wave.Error): negative+=1
            else: raise AssertionError("invalid fixture accepted")
        def edit(pin, key, value):
            obj=read_json(raw(pin));obj[key]=value;reject(s,{pin["path"]:obj})
        # Cross-context evidence, wrong hash and absent or wrong-role evidence at every step.
        for j,e in enumerate(s["evidence"]):
            for mode in ("scope","digest","principal","foreign"):
                bad=deepcopy(s)
                if mode=="scope":bad["evidence"][j]["scope"]=other["scope"]
                if mode=="digest":bad["evidence"][j]["artifact"]["sha256"]="0"*64
                if mode=="principal":bad["evidence"][j]["principal"]="interpreter"
                if mode=="foreign":bad["evidence"][j]["artifact"]=other["evidence"][j]["artifact"]
                reject(bad)
        refs=[x["artifact"] for x in s["evidence"]]
        edit(refs[1],"door","WRONG-DOOR");edit(refs[2],"accepted_fixture",False)
        edit(refs[3],"duration_ms",999);edit(refs[3],"actual_release",True)
        edit(refs[3],"semantic_fixture",{"trip_purpose":"not permitted"})
        edit(refs[4],"matches_fixture",False);edit(refs[4],"reviewed_by",s["principals"]["interpreter"])
        edit(s["cache_after"],"tracks",[s["initial"]["old_track"],refs[3]])
        edit(s["cache_after"],"offline",False)
        edit(refs[5],"events",[]);edit(refs[5],"actual_playback",True)
        bad_events=read_json(raw(refs[5]))["events"];bad_events[-1]["offline"]=False
        edit(refs[5],"events",bad_events)
        bad=deepcopy(s);bad["interruption"]["retained"]=STEPS;reject(bad)
        bad=deepcopy(s);bad["expected"]["help_requests"]+=1;reject(bad)
        bad=deepcopy(s);bad["recovery"]=other["recovery"];reject(bad)
        bad=deepcopy(s);bad["private_context"]=other["private_context"];reject(bad)
        bad=deepcopy(s);bad["evidence"][3]["artifact"]["path"]="../pack.json";reject(bad)
        if s["interruption"]["kind"]=="duplicate-title":edit(s["cache_before"],"tracks",[refs[3]])
        if s["interruption"]["kind"]=="landmark-refusal":edit(s["interruption"]["rejected_artifact"],"accepted_fixture",True)
        if s["interruption"]["kind"]=="review-refusal":edit(s["interruption"]["rejected_artifact"],"matches_fixture",True)
    print(json.dumps({"classification":"tested_local_fictional_fixture_inspection_only","scenarios":results,"negative_checks_passed":negative,"native_effect":False,"language_realization":False},indent=2))
if __name__=="__main__":main()
