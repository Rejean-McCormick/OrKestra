"""Fixed W084 synthetic fixture checks. No media, native editing, approval, publish or generator."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).parent
STEPS = [f"step-{i:02}" for i in range(1, 7)]


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


def bound(f, obj, id, actor, revision):
    return (obj.get("fictional") is True and obj.get("scope") == f["scope"]
            and obj.get("item") == f["item"] and obj.get("id") == id
            and obj.get("owner") == actor and type(obj.get("revision")) is int
            and obj["revision"] == revision)


def box_valid(b):
    return (isinstance(b,list) and len(b)==4 and all(type(x) is int and 0<=x<=100 for x in b)
            and b[0]<b[2] and b[1]<b[3])


def overlaps(a,b):
    return max(a[0],b[0])<min(a[2],b[2]) and max(a[1],b[1])<min(a[3],b[3])


def layout_ok(cues, segments, start):
    """Typed fixture layout geometry, not actual video rendering or accessibility certification."""
    if not isinstance(cues,list) or len(cues)!=2:
        return False
    keys={"segment","speaker","start_ms","end_ms","lines","speaker_box","caption_box","credit_box"}
    for cue,seg in zip(cues,segments):
        if (set(cue)!=keys or cue["segment"]!=seg["id"] or cue["speaker"]!=seg["speaker"]
                or cue["start_ms"]!=seg["start_ms"]-start or cue["end_ms"]!=seg["end_ms"]-start):
            return False
        lines=cue["lines"]
        if not (isinstance(lines,list) and 1<=len(lines)<=2 and all(isinstance(x,str) and 0<len(x)<=24 for x in lines)
                and " ".join(lines)==seg["words"]):
            return False
        boxes=[cue[x] for x in ("speaker_box","caption_box","credit_box")]
        if not all(box_valid(x) for x in boxes) or any(overlaps(boxes[i],boxes[j]) for i,j in ((0,1),(0,2),(1,2))):
            return False
    return cues[0]["end_ms"]==cues[1]["start_ms"]


def state(f,recovered):
    completed=[]
    def result(candidate=None,seconds=None):
        return {"completed":sorted(completed),"blocked":sorted(set(STEPS)-set(completed)),
                "candidate":candidate,"findability_seconds":seconds,"native_effect":False}
    record,short,request=(f[k] for k in ("recording","short_clip","context_request"))
    short_link="fixture://"+f["scope"]+"/"+f["item"]+"/short"
    if not (bound(f,request,"context-request","artist",1) and bound(f,short,"short-clip","video-editor",1)
            and request.get("short_link")==short_link==short.get("link")
            and request.get("short_revision")==1 and request.get("short_sha256")==digest(short)
            and request.get("missing_segment")=="request" and request.get("description")
            and type(short.get("start_ms")) is int and type(short.get("end_ms")) is int
            and short["end_ms"]-short["start_ms"]==7000):
        return result()
    completed.append("step-01")
    source=f["source_match"]
    raw=record.get("segments",[])
    source_valid=(bound(f,record,"recording-descriptor","videographer",1)
                  and record.get("custody")=="contributor_review_space_only"
                  and record.get("actual_media_bytes_present") is False
                  and len(raw)==4 and [s.get("id") for s in raw]==["restricted-before","request","introduction","restricted-after"]
                  and all(type(s.get(k)) is int for s in raw for k in ("start_ms","end_ms"))
                  and all(s["end_ms"]>s["start_ms"] for s in raw)
                  and raw[0]["start_ms"]==0 and raw[-1]["end_ms"]==record.get("duration_ms")
                  and all(a["end_ms"]==b["start_ms"] for a,b in zip(raw,raw[1:]))
                  and raw[1].get("speaker")=="Artist" and raw[2].get("speaker")=="Introducer"
                  and raw[1].get("words") and raw[2].get("words")
                  and short.get("first_frame_ref")==record.get("first_frame_ref")
                  and short.get("recording_sha256")==digest(record)
                  and short["start_ms"]==raw[2]["start_ms"] and short["end_ms"]==raw[2]["end_ms"])
    if source_valid:
        start,end=raw[1]["start_ms"],raw[2]["end_ms"]
        if (bound(f,source,"source-match","videographer",1) and source.get("guard_reviewed") is True
                and source.get("recording_revision")==1 and source.get("recording_sha256")==digest(record)
                and source.get("short_sha256")==digest(short) and source.get("first_frame_ref")==short["first_frame_ref"]
                and source.get("interval_ms")==[start,end] and source.get("segments")==["request","introduction"]):
            completed.append("step-02")
    proposal=f["credit_scope"]
    interval=proposal.get("allowed_interval_ms")
    if (bound(f,proposal,"credit-scope","artist",1) and isinstance(proposal.get("credit"),str) and proposal["credit"]
            and isinstance(proposal.get("venue"),str) and proposal["venue"]
            and isinstance(interval,list) and len(interval)==2 and all(type(x) is int for x in interval)
            and interval[0]<interval[1] and proposal.get("wider_reuse") is False):
        completed.append("step-03")
    if set(completed)!=set(STEPS[:3]) or interval!=[start,end]:
        return result()
    v1,v2=f["preview_v1"],f["preview_v2"]
    def cut_base(cut,rev):
        return (bound(f,cut,"review-cut","video-editor",rev) and cut.get("recording_sha256")==digest(record)
                and cut.get("start_ms")==start and cut.get("end_ms")==end
                and cut.get("short_link")==short_link and cut.get("credit")==proposal["credit"]
                and cut.get("venue")==proposal["venue"] and cut.get("segments")==["request","introduction"]
                and cut.get("source_media_exported") is False
                and cut.get("public_link")==short_link+("/agreed-cut-2" if rev==2 else "/candidate-cut-1"))
    defect=f["interruption"]["affected"]
    # Draft existence can be accepted at D04 while layout still holds D05. A cut outside the allowed
    # interval or venue is not a valid D04 draft; retain the independent source and credit branches.
    if cut_base(v1,1):
        completed.append("step-04")
    if not recovered:
        return result()
    refusal,recovery=f["refusal"],f["recovery"]
    if not (bound(f,refusal,"artist-refusal","artist",1) and refusal.get("cut_revision")==1
            and refusal.get("cut_sha256")==digest(v1) and refusal.get("venue")==v1.get("venue")
            and refusal.get("decision")=="refused" and refusal.get("native_permission") is False
            and bound(f,recovery,"cut-recovery","video-editor",2) and recovery.get("reviewed") is True
            and recovery.get("previous_cut_sha256")==digest(v1) and recovery.get("replacement_cut_sha256")==digest(v2)
            and recovery.get("condition")==defect and cut_base(v2,2)
            and layout_ok(v2.get("cues"),raw[1:3],start)):
        return result()
    if defect=="caption_overlap":
        if not (cut_base(v1,1) and not layout_ok(v1.get("cues"),raw[1:3],start)):
            return result()
    elif defect=="extra_interval":
        if not (v1.get("start_ms",start)<start and "restricted-before" in v1.get("segments",[])):
            return result()
    elif defect=="wrong_venue":
        if v1.get("venue")==proposal["venue"]:
            return result()
    else:
        return result()
    if "step-04" not in completed: completed.append("step-04")
    consent=f["artist_consent"]
    if not (bound(f,consent,"artist-consent","artist",2) and consent.get("cut_revision")==2
            and consent.get("cut_sha256")==digest(v2) and consent.get("credit")==proposal["credit"]
            and consent.get("venue")==proposal["venue"] and consent.get("interval_ms")==[start,end]
            and consent.get("decision")=="fixture_agreement" and consent.get("wider_reuse") is False
            and consent.get("guard_reviewed") is True and consent.get("native_permission") is False):
        return result()
    completed.append("step-05")
    permission,release=f["contributor_permission"],f["release_preview"]
    public={"short_link":short_link,"agreed_cut_link":v2["public_link"],"cut_revision":2,"duration_ms":end-start,
            "credit":proposal["credit"],"venue":proposal["venue"],"cues":v2["cues"]}
    if not (bound(f,permission,"contributor-permission","videographer",1)
            and permission.get("recording_sha256")==digest(record) and permission.get("cut_sha256")==digest(v2)
            and permission.get("venue")==proposal["venue"] and permission.get("interval_ms")==[start,end]
            and permission.get("decision")=="fixture_agreement" and permission.get("original_retained") is True
            and permission.get("wider_reuse") is False and permission.get("native_permission") is False
            and bound(f,release,"release-preview","video-editor",1) and release.get("guard_reviewed") is True
            and release.get("cut_sha256")==digest(v2) and release.get("consent_sha256")==digest(consent)
            and release.get("contributor_permission_sha256")==digest(permission)
            and release.get("projection")==public and release.get("native_receipt","missing") is None
            and release.get("native_publication") is False and "SYNTHETIC_RESTRICTED" not in json.dumps(public)):
        return result()
    # Synthetic viewer path from the original short clip; exact media position and attribution must
    # land during the readable request cue. No actual observer or performance measurement is claimed.
    viewer=f["viewer_trace"];events=viewer.get("events",[])
    if not (bound(f,viewer,"viewer-trace","fictional-viewer",1) and viewer.get("native_observation") is False
            and len(events)==3 and [e.get("kind") for e in events]==["open_short","open_agreed_cut","identify_requester"]
            and all(type(e.get("at_ms")) is int and e["at_ms"]>=0 for e in events)
            and events[0]["link"]==short_link and events[0]["at_ms"]==0 and events[1]["link"]==v2["public_link"]
            and events[1]["at_ms"]>events[0]["at_ms"]):
        return result()
    last=events[2]
    if not (type(last.get("position_ms")) is int and 0<=last["position_ms"]<v2["cues"][0]["end_ms"]
            and last["at_ms"]==events[1]["at_ms"]+last["position_ms"]
            and last.get("speaker")=="Artist" and last.get("credit")==proposal["credit"]
            and last.get("request_words")==raw[1]["words"]):
        return result()
    completed.append("step-06")
    return result(deepcopy(public),(last["at_ms"]-events[0]["at_ms"])/1000)


def venue_state(f,reference):
    return "fixture_release_reference_preview_only" if reference==f["expected_reference"] and f["native_receipt"] is None else "blocked"


def main():
    p=json.loads((ROOT/"pack.json").read_text());r=json.loads((ROOT/"replay.json").read_text())
    scenarios={s["id"]:s for s in p["models"][0]["scenarios"]};mapping={m["local_step"]:m for m in r["decision_mapping"]}
    checks,results=0,[]
    def check(cond,label):
        nonlocal checks
        if not cond: raise AssertionError(label)
        checks+=1
    check(set(mapping)==set(STEPS),"source mapping")
    check([mapping[s]["native_decision"] for s in STEPS]==["D01","D02","D03","D04","D05","D06"],"decision keys")
    check([mapping[s]["source_guard"] for s in STEPS]==[False,True,False,False,True,True],"source guards")
    check(r["source_exception"]["native_before"]=="D05" and r["source_exception"]["pattern"]=="M24","source exception")
    check(set(scenarios)=={f["scenario"] for f in r["scenarios"]},"scenario coverage")
    check(len({f["scope"] for f in r["scenarios"]})==3,"separate scopes")
    for f in r["scenarios"]:
        sid=f["scenario"]
        for step in scenarios[sid]["steps"]:
            m=mapping[step["id"]]
            check(step["pattern_ref"]=="pattern:"+m["pattern"] and step["needs"]==m["needs"],sid+" graph "+step["id"])
        check(scenarios[sid]["interruption"]["owner"]==f["interruption"]["owner"] and f["interruption"]["before"]=="step-05",sid+" interruption")
        before,after=state(f,False),state(f,True)
        check(before["completed"]==f["expected_before"]["completed"] and before["candidate"] is None,sid+" local hold, independent retained work")
        check(after["completed"]==STEPS and not after["blocked"],sid+" exact recovery")
        check(after["findability_seconds"]==f["expected_after"]["findability_seconds"],sid+" simulated viewer seconds")
        check(after["candidate"]==f["expected_after"]["public_projection"] and not after["native_effect"],sid+" exact preview")
        check(set(after["candidate"])==set(r["projection"]["public_fields"]) and not set(after["candidate"])&set(r["projection"]["private_fields"]),sid+" public allowlist")
        mutations=[
            ("context_request","scope","other"),("context_request","short_sha256","0"*64),
            ("source_match","guard_reviewed",False),("source_match","first_frame_ref","wrong"),
            ("source_match","interval_ms",[0,7000]),("recording","actual_media_bytes_present",True),
            ("credit_scope","wider_reuse",True),("credit_scope","venue","other"),
            ("refusal","cut_sha256","0"*64),("recovery","reviewed",False),("recovery","scope","other"),
            ("preview_v2","source_media_exported",True),("preview_v2","start_ms",0),("preview_v2","venue","other"),
            ("artist_consent","cut_revision",1),("artist_consent","guard_reviewed",False),
            ("artist_consent","credit","wrong"),("artist_consent","venue","other"),("artist_consent","wider_reuse",True),
            ("artist_consent","native_permission",True),("contributor_permission","original_retained",False),
            ("contributor_permission","cut_sha256","0"*64),("contributor_permission","venue","other"),
            ("contributor_permission","wider_reuse",True),("release_preview","native_publication",True),
            ("release_preview","native_receipt","forged"),("release_preview","guard_reviewed",False),
            ("viewer_trace","native_observation",True),("viewer_trace","events",[])
        ]
        for k,field,val in mutations:
            bad=deepcopy(f);bad[k][field]=val
            check(state(bad,True)["candidate"] is None,sid+" rejects "+k+"."+field)
        bad=deepcopy(f);bad["release_preview"]["projection"]["recording"]=bad["recording"]
        check(state(bad,True)["candidate"] is None,sid+" denied original footage descriptor")
        bad=deepcopy(f);bad["preview_v2"]["cues"][0]["caption_box"]=[3,3,99,20]
        bad["recovery"]["replacement_cut_sha256"]=digest(bad["preview_v2"])
        check(state(bad,True)["candidate"] is None,sid+" overlapping caption despite re-pin")
        bad=deepcopy(f);bad["preview_v2"]["cues"][0]["lines"]=["wrong attribution"]
        bad["recovery"]["replacement_cut_sha256"]=digest(bad["preview_v2"])
        check(state(bad,True)["candidate"] is None,sid+" wrong request words despite re-pin")
        bad=deepcopy(f);bad["viewer_trace"]["events"][2]["speaker"]="Introducer"
        check(state(bad,True)["candidate"] is None,sid+" wrong viewer attribution")
        bad=deepcopy(f);bad["viewer_trace"]["events"][2]["position_ms"]=99999
        check(state(bad,True)["candidate"] is None,sid+" viewer outside request interval")
        bad=deepcopy(f);bad["source_match"]["guard_reviewed"]=False
        check(state(bad,True)["completed"]==["step-01","step-03"],sid+" independent credit branch survives source guard")
        bad=deepcopy(f);bad["credit_scope"]["wider_reuse"]=True
        check(state(bad,True)["completed"]==["step-01","step-02"],sid+" independent source survives credit failure")
        results.append({"scenario":sid,"before_recovery":before,"after_recovery":after})
    wrong=deepcopy(r["scenarios"][0]);wrong["artist_consent"]=deepcopy(r["scenarios"][1]["artist_consent"])
    check(state(wrong,True)["candidate"] is None,"cross-context consent denied")
    desk=r["venue_fixture"]
    check(p["models"][1]["scenarios"][0]["id"]==desk["scenario"],"venue fixture coverage")
    check(desk["expected_reference"]["excerpt_sha256"]==digest(results[1]["after_recovery"]["candidate"]),"venue exact excerpt reference")
    check(venue_state(desk,desk["wrong_reference"])=="blocked","copied venue denied")
    check(venue_state(desk,desk["corrected_reference"])=="fixture_release_reference_preview_only","correct venue preview")
    for change in ({"scope":"wrong"},{"venue":"unapproved"},{"credit":"wrong"},{"excerpt_sha256":"0"*64},{"rights":"native"},{"fictional":False},{"original_exported":True},{"recording":"DENIED"}):
        check(venue_state(desk,{**desk["corrected_reference"],**change})=="blocked","venue denied "+str(change))
    print(json.dumps({"assignment":"R084","status":"pass","scenarios":4,"fixture_checks":checks,"results":results,"native_effect":False},indent=2))


if __name__=="__main__":
    main()
