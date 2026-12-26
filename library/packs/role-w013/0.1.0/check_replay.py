"""R013-only checks of authored fictional observation maps and exhibit previews.

No real geographic inference, forecast, owner permissions, academic decision or publication.
A width in character cells is an explicit paper/text-display fixture, not browser qualification.
"""
import copy
import datetime
import hashlib
import json
import textwrap
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parent
PACK=json.loads((ROOT/"pack.json").read_text())
REPLAY=json.loads((ROOT/"replay.json").read_text())
SCENARIOS={s["id"]:s for s in PACK["models"][0]["scenarios"]}
FIXTURES={f["scenario"]:f for f in REPLAY["scenarios"]}
MAPPING={m["local_step"]:m for m in REPLAY["decision_mapping"]}
STEPS=tuple(f"step-{i:02}" for i in range(1,7))
ROLES={"University student":"university-student","Field partner":"field-partner","Peer reviewer":"peer-reviewer"}
GOOD="different-observation-windows-not-future-evidence"
GOOD_TEXT="The observations are from distinct dated windows; they do not tell us a future wait."
BAD="expects-same-wait-tomorrow"
BAD_TEXT="The same wait will occur tomorrow."


def digest(o):
    return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def valid_sheets(f):
    rows=f["raw_sheets"]
    if not isinstance(rows,list) or len(rows)!=2 or digest(rows)!=f["raw_sheets_sha256"]:
        return False
    for r in rows:
        if not (set(r)=={"fictional","scope","revision","id","location","date","start_minute","end_minute","aggregate_only"}
                and r["fictional"] is True and r["aggregate_only"] is True and r["scope"]==f["scope"]
                and r["revision"]==f["raw_revision"] and isinstance(r["id"],str) and isinstance(r["location"],str)
                and type(r["start_minute"]) is int and type(r["end_minute"]) is int
                and 0<=r["start_minute"]<r["end_minute"]<1440):
            return False
        try:
            if datetime.date.fromisoformat(r["date"]).isoformat()!=r["date"]:return False
        except (TypeError,ValueError):return False
    return (len({r["id"] for r in rows})==2 and len({r["location"] for r in rows})==2
            and (rows[0]["date"],rows[0]["start_minute"])!=(rows[1]["date"],rows[1]["start_minute"]))


def valid_sketch(f):
    s=f["sketch"]
    if not (digest(s)==f["sketch_sha256"] and s.get("fictional") is True and s.get("scope")==f["scope"] and s.get("size")==[9,5]
            and isinstance(s.get("positions"),list) and len(s["positions"])==2):
        return False
    positions=s["positions"]
    if {x.get("location") for x in positions}!={x["location"] for x in f["raw_sheets"]}:return False
    return all(isinstance(x.get("cell"),list) and len(x["cell"])==2 and all(type(n) is int for n in x["cell"])
               and 0<=x["cell"][0]<9 and 0<=x["cell"][1]<5 for x in positions) and positions[0]["cell"]!=positions[1]["cell"]


def expected_candidate(f):
    """Construct only the fixture's two observations and two agreed role credits."""
    if not (valid_sheets(f) and valid_sketch(f)):return None
    rows=f["raw_sheets"]; pos={x["location"]:x["cell"] for x in f["sketch"]["positions"]}; agreed=f["agreed_credits"]
    if not (isinstance(agreed,list) and len(agreed)==2 and {x.get("role") for x in agreed}=={"fieldwork","design"}):
        return None
    for c in agreed:
        if not (set(c)=={"role","wording","fictional","scope","revision","agreed"} and c.get("fictional") is True
                and c.get("scope")==f["scope"] and c.get("revision")==f["revision"] and c.get("agreed") is True
                and isinstance(c.get("wording"),str) and c["wording"].strip() and not any(v in c["wording"] for v in f["private"].values())):
            return None
    if "withdrawal" in f:
        w=f["withdrawal"]; refusal=f["refusal"]
        if not (w.get("fictional") is True and w.get("scope")==f["scope"] and w.get("status")=="withdrawn" and w.get("role")=="design"
                and w.get("revision")==f["draft_preview"]["revision"]!=f["revision"]
                and w.get("wording")==next(x["wording"] for x in f["draft_preview"]["credits"] if x["role"]=="design")
                and all(x["wording"]!=w["wording"] for x in agreed)
                and refusal=={"fictional":True,"scope":f["scope"],"revision":w["revision"],"actor":"field-partner","status":"refused-stale-credit"}):
            return None
    pts=[{"id":r["id"],"location":r["location"],"date":r["date"],"start_minute":r["start_minute"],"end_minute":r["end_minute"],
          "wait_minutes":r["end_minute"]-r["start_minute"],"cell":pos[r["location"]],"symbol":"OBS"} for r in rows]
    caveat=("Observed waits at different times; no prediction of a future wait." if rows[0]["date"]==rows[1]["date"]
            else "Observed waits on different dates and times; no prediction of a future wait.")
    return {"revision":f["revision"],"points":pts,"credits":[{"role":c["role"],"wording":c["wording"]} for c in agreed],"caveat":caveat}


def lines_for(f,bad=False):
    c=expected_candidate(f)
    width=f["recovery"]["width"]
    if c is None or type(width) is not int or not 32<=width<=80:return None
    pts=c["points"];out=["FICTIONAL OBSERVATION MAP","Schematic: A and B, not to scale"]
    for y in range(5):
        out.append(" ".join(next((letter for letter,t in zip("AB",pts) if t["cell"]==[x,y]),".") for x in range(9)))
    for letter,x in zip("AB",pts):
        out.extend([f"{letter}: {x['location']} ({x['cell'][0]},{x['cell'][1]})",
                    f"{x['date']} {x['start_minute']//60:02}:{x['start_minute']%60:02}-{x['end_minute']//60:02}:{x['end_minute']%60:02} | {x['wait_minutes']} min"])
    out.extend(textwrap.wrap(c["caveat"],width))
    if bad:
        out.append("Credits: "+" | ".join(q["role"]+": "+q["wording"] for q in f["draft_preview"]["credits"]))
        return [n[:width] for n in out]
    for q in c["credits"]:
        out.extend(textwrap.wrap("Credit "+q["role"]+": "+q["wording"],width,break_long_words=False,break_on_hyphens=False))
    # A corrected proof must be fully visible: no truncation allowed.
    return out if all(len(x)<=width for x in out) else None


def reader_count(f):
    rows=f["reader_trials"];c=expected_candidate(f)
    if c is None or not isinstance(rows,list) or len(rows)!=3:return None
    ids={x["id"] for x in c["points"]}; counts=[];seen=set()
    for r in rows:
        if not (set(r)=={"id","fictional","scope","revision","located_ids","forecast_explanation","explanation_text"}
                and r["fictional"] is True and r["scope"]==f["scope"] and r["revision"]==f["revision"]
                and isinstance(r["id"],str) and r["id"] not in seen and isinstance(r["located_ids"],list)
                and len(r["located_ids"])==len(set(r["located_ids"])) and set(r["located_ids"])<=ids
                and (r["forecast_explanation"],r["explanation_text"]) in ((GOOD,GOOD_TEXT),(BAD,BAD_TEXT))):return None
        seen.add(r["id"]);counts.append({"id":r["id"],"both_located":set(r["located_ids"])==ids,"limits_explained":r["forecast_explanation"]==GOOD})
    return {"readers_meeting_measure":sum(x["both_located"] and x["limits_explained"] for x in counts),"total_readers":len(counts),
            "needs_followup":[x["id"] for x in counts if not (x["both_located"] and x["limits_explained"])]}


def recovery_valid(f,recovered):
    if not recovered:return False
    r=f["recovery"];c=expected_candidate(f);preview=lines_for(f);bad=lines_for(f,True)
    d=f["draft_preview"]
    if c is None or preview is None or bad is None:return False
    # Initial footer is intentionally clipped; corrected caption must contain BOTH entire credit lines and both labeled points.
    if not (d.get("width")==r["width"] and d.get("placement")=="footer" and d.get("lines")==bad and d.get("revision")!=f["revision"]
            and not all(q["wording"] in " ".join(bad) for q in d["credits"])):
        return False
    if not (r.get("fictional") is True and r.get("scope")==f["scope"] and r.get("revision")==f["revision"]
            and r.get("actor")=="university-student" and r.get("placement")=="caption" and r.get("lines")==preview
            and all(("Credit "+q["role"]+": "+q["wording"]) in " ".join(preview) for q in c["credits"])
            and all(q["location"] in " ".join(preview) for q in c["points"])):
        return False
    if "withdrawal" in f and f["withdrawal"]["wording"] in " ".join(preview):return False
    return r.get("field_partner_review")=={"fictional":True,"scope":f["scope"],"revision":f["revision"],"actor":"field-partner",
                                          "accepted":True,"preview_sha256":digest(preview),"map_sha256":digest(c)}


def inspect(f,recovered=False):
    steps=SCENARIOS[f["scenario"]]["steps"]; completions=[]; count=None; candidate=expected_candidate(f)
    for st in steps:
        sid=st["id"];e=f["evidence"].get(sid,{})
        rev=f["raw_revision"] if sid=="step-02" else f["sketch"]["revision"] if sid=="step-03" else f["revision"]
        if not (e.get("id")==f["scenario"]+":"+sid and e.get("fictional") is True and e.get("scope")==f["scope"]
                and e.get("actor")==st["role"] and e.get("revision")==rev and set(st["needs"]).issubset(completions)
                and (not MAPPING[sid]["source_guard"] or e.get("guard_reviewed") is True)):continue
        payload=e.get("payload")
        if sid=="step-01":ok=payload=={"observation_ids":[x["id"] for x in f["raw_sheets"]],"claim_scope":"two-dated-observations-only"}
        elif sid=="step-02":ok=valid_sheets(f) and payload=={"rows":f["raw_sheets"]}
        elif sid=="step-03":ok=valid_sketch(f) and payload=={"sketch":f["sketch"]}
        elif sid=="step-04":ok=candidate is not None and f["candidate"]==candidate and payload=={"candidate":candidate}
        elif sid=="step-05":
            summary=reader_count(f);ok=summary is not None and payload=={"reader_trials":f["reader_trials"],"forecast_symbol_flagged":False,"note":candidate["caveat"]}
            if ok:count=summary
        else:ok=recovery_valid(f,recovered) and payload=={"candidate":candidate,"preview_sha256":digest(f["recovery"]["lines"]),"status":"fictional-exhibit-preview-only"}
        if ok:completions.append(sid)
    return {"completed":completions,"blocked":[s for s in STEPS if s not in completions],
            "reader_trial":count,"native_effect":False}


def exhibit_projection(f,scope,revision,audience,recovered):
    """A local exhibit-shaped allowlist, never actual public permission."""
    if (scope!=f["scope"] or revision!=f["revision"] or audience!="fictional-exhibit-reviewer" or inspect(f,recovered)["blocked"]):return {}
    return {**copy.deepcopy(expected_candidate(f)),"preview_lines":copy.deepcopy(f["recovery"]["lines"])}


def feedback_projection(f,scope,revision,recipient,audience,recovered):
    source=FIXTURES["correction"];ref=f["reference"]
    if not (recovered and f.get("fictional") is True and scope==source["scope"]==f["source_scope"]==ref.get("scope")
            and revision==source["revision"]==f["current_revision"]==ref.get("revision") and revision!=f["withdrawn_revision"]
            and recipient==f["recipient"] and audience=="fictional-individual" and ref.get("fictional") is True and ref.get("reviewed") is True
            and ref.get("map_sha256")==digest(source["candidate"]) and ref.get("sketch_sha256")==source["sketch_sha256"]
            and not inspect(source,True)["blocked"]):return {}
    return {"map_revision":revision,"feedback":f["feedback"]}


def inspect_feedback(f,recovered):
    completed=["inspect-reference"]
    if feedback_projection(f,f["source_scope"],f["current_revision"],f["recipient"],"fictional-individual",recovered):
        completed.append("prepare-feedback")
        if f.get("acknowledgement"):completed.append("acknowledge-feedback")
    return {"completed":completed,"blocked":[x for x in ("inspect-reference","prepare-feedback","acknowledge-feedback") if x not in completed],"native_effect":False}


class Checks(unittest.TestCase):
    def test_graph_and_original_exception(self):
        self.assertEqual([MAPPING[s]["native_decision"] for s in STEPS],["D01","D02","D03","D04","D05","D06"])
        self.assertEqual([MAPPING[s]["pattern"] for s in STEPS],["M03","M38","M20","M30","M33","M48"])
        self.assertEqual([MAPPING[s]["source_guard"] for s in STEPS],[False,True,False,False,True,True])
        self.assertEqual([MAPPING[s]["needs"] for s in STEPS],[[],["step-01"],["step-01"],["step-02","step-03"],["step-04"],["step-05"]])
        self.assertEqual((REPLAY["source_exception"]["native_before"],REPLAY["source_exception"]["pattern"],REPLAY["source_exception"]["source_actor"]),("D06","M24","University student"))
        for s in SCENARIOS.values():
            for st in s["steps"]:
                m=MAPPING[st["id"]]
                self.assertEqual((st["pattern_ref"],st["needs"],st["role"]),("pattern:"+m["pattern"],m["needs"],ROLES[m["actor"]]))

    def test_rehearsal_and_measure(self):
        for f in FIXTURES.values():
            with self.subTest(scenario=f["scenario"]):
                before=inspect(f);self.assertEqual(before["completed"],f["expected_before_recovery"]["retained"]);self.assertEqual(before["blocked"],f["expected_before_recovery"]["blocked"])
                after=inspect(f,True);self.assertEqual(after["completed"],f["expected_after_recovery"]["completed"]);self.assertFalse(after["blocked"]);self.assertFalse(after["native_effect"])
                self.assertEqual(after["reader_trial"]["readers_meeting_measure"],f["expected_after_recovery"]["readers_meeting_measure"])
                self.assertEqual(after["reader_trial"]["total_readers"],f["expected_after_recovery"]["total_readers"])
        self.assertEqual([x["wait_minutes"] for x in FIXTURES["original"]["candidate"]["points"]],[3,7])

    def test_independent_timing_and_location_branches(self):
        for f in FIXTURES.values():
            for affected,unaffected in (("step-02","step-03"),("step-03","step-02")):
                n=copy.deepcopy(f);n["evidence"][affected]["scope"]="other"
                result=inspect(n,True);self.assertIn(affected,result["blocked"]);self.assertIn(unaffected,result["completed"]);self.assertIn("step-04",result["blocked"])

    def test_windows_coordinates_and_no_forecast(self):
        for f in FIXTURES.values():
            for edit in ("negative-window","not-aggregate","duplicate-location","out-of-grid","tampered-duration","forecast"):
                n=copy.deepcopy(f)
                if edit=="negative-window":
                    n["raw_sheets"][0]["end_minute"]=n["raw_sheets"][0]["start_minute"]-1;n["raw_sheets_sha256"]=digest(n["raw_sheets"])
                elif edit=="not-aggregate":
                    n["raw_sheets"][0]["aggregate_only"]=False;n["raw_sheets_sha256"]=digest(n["raw_sheets"])
                elif edit=="duplicate-location":
                    n["raw_sheets"][0]["location"]=n["raw_sheets"][1]["location"];n["raw_sheets_sha256"]=digest(n["raw_sheets"])
                elif edit=="out-of-grid":
                    n["sketch"]["positions"][0]["cell"]=[10,2];n["sketch_sha256"]=digest(n["sketch"])
                elif edit=="tampered-duration":n["candidate"]["points"][0]["wait_minutes"]+=1
                else:n["candidate"]["caveat"]="Tomorrow's faster line is guaranteed."
                self.assertIn("step-04",inspect(n,True)["blocked"])

    def test_cropped_preview_and_partner_review(self):
        for f in FIXTURES.values():
            self.assertTrue(recovery_valid(f,True));self.assertFalse(recovery_valid(f,False))
            for key,value in [("lines",f["draft_preview"]["lines"]),("placement","footer"),("scope","other"),("revision","stale"),("actor","peer-reviewer"),("width",1),("fictional",False)]:
                n=copy.deepcopy(f);n["recovery"][key]=value;self.assertIn("step-06",inspect(n,True)["blocked"])
            for key,value in [("accepted",False),("actor","university-student"),("preview_sha256","0"*64),("map_sha256","0"*64),("revision","stale"),("scope","other")]:
                n=copy.deepcopy(f);n["recovery"]["field_partner_review"][key]=value;self.assertIn("step-06",inspect(n,True)["blocked"])

    def test_agreement_and_withdrawal(self):
        for f in FIXTURES.values():
            for key,value in [("agreed",False),("revision","stale"),("scope","other"),("wording",f["private"]["unagreed_identity"])]:
                n=copy.deepcopy(f);n["agreed_credits"][1][key]=value;self.assertIn("step-04",inspect(n,True)["blocked"])
        f=copy.deepcopy(FIXTURES["correction"]);sheet=f["raw_sheets_sha256"];sketch=f["sketch_sha256"]
        self.assertFalse(inspect(f,True)["blocked"])
        f["agreed_credits"][1]["wording"]=f["withdrawal"]["wording"]
        self.assertIn("step-04",inspect(f,True)["blocked"])
        self.assertEqual(digest(f["raw_sheets"]),sheet);self.assertEqual(digest(f["sketch"]),sketch)
        f=copy.deepcopy(FIXTURES["correction"]);f["refusal"]["status"]="accepted";self.assertIn("step-04",inspect(f,True)["blocked"])

    def test_reader_limit_and_distinct_responses(self):
        f=FIXTURES["original"]
        for edit in ("duplicate","wrong-scope","invalid-point","mismatched-explanation"):
            n=copy.deepcopy(f);a=n["reader_trials"]
            if edit=="duplicate":a[1]["id"]=a[0]["id"]
            elif edit=="wrong-scope":a[1]["scope"]="other"
            elif edit=="invalid-point":a[1]["located_ids"]=["invented"]
            else:a[1]["explanation_text"]=BAD_TEXT
            n["evidence"]["step-05"]["payload"]["reader_trials"]=a;self.assertIsNone(reader_count(n));self.assertIn("step-05",inspect(n,True)["blocked"])
        self.assertEqual(reader_count(FIXTURES["transfer"])["needs_followup"],["transfer-reader-2"])
        self.assertEqual(reader_count(FIXTURES["correction"])["needs_followup"],["correction-reader-2"])

    def test_guard_scope_actor_revision(self):
        for f in FIXTURES.values():
            for sid in ("step-02","step-05","step-06"):
                for key,value in [("guard_reviewed",False),("actor","wrong"),("scope","other"),("revision","stale"),("fictional",False),("id","forged")]:
                    n=copy.deepcopy(f);n["evidence"][sid][key]=value;self.assertIn(sid,inspect(n,True)["blocked"])

    def test_exhibit_privacy_and_context(self):
        for f in FIXTURES.values():
            s=f["scope"];v=f["revision"];preview=exhibit_projection(f,s,v,"fictional-exhibit-reviewer",True)
            self.assertEqual(set(preview),set(REPLAY["projection"]["exhibit_fields"]))
            for x in preview["points"]:self.assertEqual(set(x),{"id","location","date","start_minute","end_minute","wait_minutes","cell","symbol"})
            serialized=json.dumps(preview)
            for sentinel in f["private"].values():self.assertNotIn(sentinel,serialized)
            self.assertNotIn("reader_trials",preview);self.assertNotIn("raw_sheets",preview)
            for args in [(s,v,"fictional-exhibit-reviewer",False),("other",v,"fictional-exhibit-reviewer",True),(s,"stale","fictional-exhibit-reviewer",True),(s,v,"public",True)]:
                self.assertEqual(exhibit_projection(f,*args),{})
        self.assertFalse(REPLAY["projection"]["public_release_authorized"])

    def test_private_feedback_scope_and_pins(self):
        f=copy.deepcopy(REPLAY["feedback_fixture"]);args=(f["source_scope"],f["current_revision"],f["recipient"],"fictional-individual",True)
        self.assertEqual(set(feedback_projection(f,*args)),set(REPLAY["projection"]["individual_fields"]))
        self.assertEqual(inspect_feedback(f,False)["completed"],f["expected_before"]);self.assertEqual(inspect_feedback(f,False)["blocked"],f["expected_blocked"])
        self.assertEqual(inspect_feedback(f,True)["completed"],f["expected_after"])
        for bad in [("other",*args[1:]),(args[0],"withdrawn",*args[2:]),(*args[:2],"other-learner",*args[3:]),(*args[:3],"fictional-exhibit-reviewer",True),(*args[:4],False)]:
            self.assertEqual(feedback_projection(f,*bad),{})
        for key,val in [("map_sha256","0"*64),("sketch_sha256","0"*64),("revision","withdrawn"),("scope","other"),("reviewed",False)]:
            n=copy.deepcopy(f);n["reference"][key]=val;self.assertEqual(inspect_feedback(n,True)["blocked"],f["expected_blocked"])

    def test_exact_pins_and_preview_artifact(self):
        root=ROOT.parents[3];b=json.loads((ROOT/"bindings.json").read_text())
        sha=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
        self.assertEqual(sha(ROOT/"pack.json"),b["pack_sha256"]);self.assertEqual(sha(root/"library/upstream/index.json"),PACK["upstream_sha256"])
        self.assertEqual(sha(root/"library/ecosystem/catalog.json"),b["ecosystem_sha256"])
        for c in json.loads((ROOT/"assembly.json").read_text())["contexts"]:
            self.assertEqual(c["pack_sha256"],b["pack_sha256"]);self.assertEqual(c["bindings_sha256"],sha(ROOT/"bindings.json"))
        text="\n\n".join("FICTIONAL "+f["scenario"].upper()+"\nCROPPED DRAFT (WITHHOLD)\n"+"\n".join(lines_for(f,True))+"\nREVISED CAPTION (LOCAL PREVIEW ONLY)\n"+"\n".join(lines_for(f)) for f in FIXTURES.values())+"\n"
        self.assertEqual((ROOT/"exhibit-preview.txt").read_text(),text)


if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Checks))
    if result.wasSuccessful():
        print(json.dumps({"assignment":"R013","status":"pass","test_methods":result.testsRun,"scenarios":{k:inspect(v,True) for k,v in FIXTURES.items()},"native_effect":False},indent=2))
    raise SystemExit(not result.wasSuccessful())
