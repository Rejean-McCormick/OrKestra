"""R012-only assertions for authored fictional paper-log fixtures.

No native workflow, device, identity, school assessment, permission or network operation.
The peer counts are test expectations from fictional response rows, never real grades.
"""
import copy
import hashlib
import json
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
SCENARIOS = {s["id"]: s for s in PACK["models"][0]["scenarios"]}
FIXTURES = {f["scenario"]: f for f in REPLAY["scenarios"]}
MAPPING = {m["local_step"]: m for m in REPLAY["decision_mapping"]}
STEPS = tuple(f"step-{n:02}" for n in range(1, 7))
ROLES = {"Secondary school student": "secondary-school-student", "Lab partner": "lab-partner", "Peer reviewer": "peer-reviewer"}
PUBLIC_ROW = ("id", "symbol", "value", "unit", "minute")


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def minute(v):
    return type(v) is int and 0 <= v < 1440


def kind_of(row, field_map):
    """Derive the two fixture categories from original field + value shape, not the icon."""
    if row.get("field") == field_map["request"] and row.get("value") in ("on","off") and row.get("unit") is None:
        return "request"
    value = row.get("value")
    if (row.get("field") == field_map["reading"] and type(value) in (int,float)
            and math.isfinite(value) and row.get("unit") == field_map["unit"]):
        return "reading"
    return None


def valid_row(row, f, run, revision, expected_kind=None):
    return (isinstance(row,dict) and set(row) == {"fictional","scope","run","revision","id","field","value","unit","clock","minute","symbol"}
            and row.get("fictional") is True and row.get("scope") == f["scope"] and row.get("run") == run
            and row.get("revision") == revision and isinstance(row.get("id"),str) and bool(row["id"])
            and row.get("clock") in ("wall","elapsed") and minute(row.get("minute"))
            and bool(row.get("symbol")) and (kind_of(row,f["field_map"]) == expected_kind if expected_kind else kind_of(row,f["field_map"]) is not None))


def aligned_pair(f, recovered):
    """Check one declared time correspondence, never infer an absent clock origin."""
    if not recovered:
        return None
    r=f["recovery"]; scope=f["scope"]; run=f["current_run"]; rev=f["current_revision"]
    if not (r.get("fictional") is True and r.get("reviewed") is True and r.get("actor") == "lab-partner"
            and r.get("scope") == scope and r.get("run") == run and r.get("revision") == rev):
        return None
    m=r.get("marker",{}); rows=r.get("paired_records",[])
    if not (m.get("scope")==scope and m.get("run")==run and m.get("revision")==rev
            and isinstance(m.get("id"),str) and m["id"] == f["scenario"]+"-shared-start"
            and minute(m.get("wall_minute")) and m.get("elapsed_minute")==0
            and isinstance(rows,list) and len(rows)==2
            and valid_row(rows[0],f,run,rev,"request") and valid_row(rows[1],f,run,rev,"reading")
            and rows[0]["id"] != rows[1]["id"] and rows[0]["clock"]=="wall" and rows[1]["clock"]=="elapsed"):
        return None
    absolute=m["wall_minute"]+rows[1]["minute"]
    if not minute(absolute) or rows[0]["minute"] != absolute:
        return None
    if r.get("mode")=="recorded-marker":
        if not (r.get("historic_alignment")=="resolved-by-recorded-marker" and m.get("provenance")=="recorded-in-same-fictional-run"
                and run==f["initial_run"] and rev==f["initial_revision"] and rows==f["raw_records"]):
            return None
    elif r.get("mode")=="repeat":
        if not (r.get("historic_alignment")=="unknown" and m.get("provenance")=="new-shared-fictional-start"
                and run!=f["initial_run"] and rev!=f["initial_revision"]
                and not set(x["id"] for x in rows)&set(x["id"] for x in f["raw_records"])):
            return None
    else:
        return None
    if "withdrawn_export" in f:
        w=f["withdrawn_export"]; refusal=f["refusal"]
        if not (w.get("scope")==scope and w.get("run")==f["initial_run"] and w.get("status")=="withdrawn"
                and rev!=w.get("revision") and w.get("historic_missing_interval")=={"status":"unknown","value":None,"unit":f["field_map"]["unit"]}
                and refusal=={"fictional":True,"scope":scope,"revision":w["revision"],"actor":"lab-partner","status":"refused"}
                and digest(f["independent_note"])==f["independent_note_sha256"]):
            return None
    return {"pair_ids":[x["id"] for x in rows],"aligned_wall_minute":absolute,"captions":["REQUEST","READING"],
            "historic_alignment":r["historic_alignment"]}


def practice_preview(f):
    """Return only authored new practice rows, no source fields or private answer list."""
    k=f["key"]; rows=f["practice_source_private"]; rev=f["current_revision"]; run=f["current_run"]
    if not (k.get("revision")==rev and set(k)=={"revision","request","reading"}
            and k["request"]=={"word":"REQUEST","symbol":"[>]"} and k["reading"]=={"word":"READING","symbol":"[~]"}
            and isinstance(rows,list) and len(rows)==4 and all(valid_row(x,f,run,rev) for x in rows)):
        return None
    ids=[x["id"] for x in rows]; known=[x["id"] for x in f["raw_records"]+f["recovery"]["paired_records"]]
    if len(set(ids))!=4 or set(ids)&set(known):
        return None
    kinds=[kind_of(x,f["field_map"]) for x in rows]
    if kinds.count("request")!=2 or kinds.count("reading")!=2 or any(x["symbol"]!=k[t]["symbol"] for x,t in zip(rows,kinds,strict=True)):
        return None
    return {"key":copy.deepcopy(k),"unlabelled_examples":[{key:x[key] for key in PUBLIC_ROW} for x in rows]}


def peer_count(f):
    """Count exactly four authored unseen responses; prompted correctness does not count."""
    preview=practice_preview(f)
    if preview is None:
        return None
    a=f["peer_attempt_private"]; rows=f["practice_source_private"]
    if not (a.get("fictional") is True and a.get("actor")=="peer-reviewer" and a.get("scope")==f["scope"]
            and a.get("run")==f["current_run"] and a.get("revision")==f["current_revision"]):
        return None
    answers=a.get("answers")
    if not (isinstance(answers,list) and len(answers)==4 and all(isinstance(x,dict) and set(x)=={"id","label","prompted"} and x["label"] in ("request","reading") and type(x["prompted"]) is bool for x in answers)):
        return None
    ids=[x["id"] for x in answers]
    if len(set(ids))!=4 or set(ids)!={x["id"] for x in rows}:
        return None
    truth={x["id"]:kind_of(x,f["field_map"]) for x in rows}
    details=[{"id":x["id"],"correct":x["label"]==truth[x["id"]],"prompted":x["prompted"]} for x in answers]
    return {"unprompted_correct":sum(x["correct"] and not x["prompted"] for x in details),"total":4,
            "ambiguous_or_incorrect_ids":[x["id"] for x in details if not x["correct"]],
            "prompted_ids":[x["id"] for x in details if x["prompted"]]}


def inspect(f, recovered=False):
    """Check prerequisite and evidence acceptance for the fixed six-step source rehearsal."""
    s=SCENARIOS[f["scenario"]]; completed=[]; result=None
    raw=f["raw_records"]
    if len(raw)!=2 or digest(raw)!=f["raw_records_sha256"]:
        return {"completed":[],"blocked":list(STEPS),"peer_trial":None,"native_effect":False}
    for st in s["steps"]:
        sid=st["id"]; e=f["evidence"].get(sid,{})
        if not (e.get("id")==f["scenario"]+":"+sid and e.get("fictional") is True and e.get("scope")==f["scope"]
                and e.get("actor")==st["role"] and e.get("revision")== (f["initial_revision"] if sid in STEPS[:3] else f["current_revision"])
                and set(st["needs"]).issubset(completed)
                and (not MAPPING[sid]["source_guard"] or e.get("guard_reviewed") is True)):
            continue
        payload=e.get("payload")
        if sid==STEPS[0]:
            ok=(raw[0]["symbol"]==raw[1]["symbol"] and raw[0]["id"]!=raw[1]["id"]
                and payload=={"refs":[x["id"] for x in raw],"question":"What does each identical symbol mean?"})
        elif sid==STEPS[1]:
            ok=valid_row(raw[0],f,f["initial_run"],f["initial_revision"],"request") and payload=={"record":raw[0]}
        elif sid==STEPS[2]:
            ok=valid_row(raw[1],f,f["initial_run"],f["initial_revision"],"reading") and payload=={"record":raw[1],"alignment":"unknown-before-review"}
        elif sid==STEPS[3]:
            pair=aligned_pair(f,recovered)
            ok=pair is not None and payload==pair
        elif sid==STEPS[4]:
            preview=practice_preview(f)
            ok=preview is not None and payload==preview
        else:
            score=peer_count(f)
            ok=score is not None and payload=={"attempt":f["peer_attempt_private"]}
            if ok: result=score
        if ok: completed.append(sid)
    return {"completed":completed,"blocked":[s for s in STEPS if s not in completed],"peer_trial":result,"native_effect":False}


def classroom_projection(f, scope, revision, audience, recovered):
    """Fixed exercise projection; absence of real identity/policy intentionally retained."""
    if (scope!=f["scope"] or revision!=f["current_revision"] or audience!="fictional-classroom-peer" or "step-05" not in inspect(f,recovered)["completed"]):
        return {}
    return practice_preview(f)


def feedback_projection(f, source_scope, revision, recipient, audience, recovered):
    source=FIXTURES["correction"]; ref=f["attempt_reference"]
    if not (recovered and f.get("fictional") is True and audience=="fictional-individual"
            and recipient==f["recipient"] and source_scope==source["scope"]==f["source_scope"]==ref.get("scope")
            and revision==source["current_revision"]==f["current_revision"]==ref.get("revision") and revision!=f["withdrawn_revision"]
            and ref.get("run")==source["current_run"] and ref.get("digest")==digest(source["peer_attempt_private"])
            and ref.get("fictional") is True and ref.get("reviewed") is True and not inspect(source,True)["blocked"]):
        return {}
    return {"attempt_revision":revision,"feedback":f["feedback"]}


def inspect_feedback(f,recovered):
    completed=["inspect-reference"]
    if feedback_projection(f,f["source_scope"],f["current_revision"],f["recipient"],"fictional-individual",recovered):
        completed.append("prepare-feedback")
        if f.get("acknowledgement"):completed.append("revise-explanation")
    return {"completed":completed,"blocked":[x for x in ("inspect-reference","prepare-feedback","revise-explanation") if x not in completed],"native_effect":False}


class Checks(unittest.TestCase):
    def test_exact_source_graph_and_exception(self):
        self.assertEqual([MAPPING[s]["native_decision"] for s in STEPS],["D01","D02","D03","D04","D05","D06"])
        self.assertEqual([MAPPING[s]["pattern"] for s in STEPS],["M40","M38","M17","M23","M18","M54"])
        self.assertEqual([MAPPING[s]["source_guard"] for s in STEPS],[False,True,False,False,False,True])
        self.assertEqual([MAPPING[s]["needs"] for s in STEPS],[[],["step-01"],["step-01"],["step-02","step-03"],["step-04"],["step-05"]])
        self.assertEqual((REPLAY["source_exception"]["native_before"],REPLAY["source_exception"]["pattern"],REPLAY["source_exception"]["source_actor"]),("D04","M23","Lab partner"))
        for s in SCENARIOS.values():
            for st in s["steps"]:
                m=MAPPING[st["id"]]
                self.assertEqual((st["pattern_ref"],st["needs"],st["role"]),("pattern:"+m["pattern"],m["needs"],ROLES[m["actor"]]))

    def test_original_and_variants_hold_recover_count(self):
        for f in FIXTURES.values():
            with self.subTest(scenario=f["scenario"]):
                before=inspect(f); expected=f["expected_before_recovery"]
                self.assertEqual(before["completed"],expected["retained"]);self.assertEqual(before["blocked"],expected["blocked"])
                self.assertIsNone(before["peer_trial"])
                after=inspect(f,True);self.assertEqual(after["completed"],f["expected_after_recovery"]["completed"])
                self.assertFalse(after["blocked"]);self.assertEqual(after["peer_trial"]["unprompted_correct"],f["expected_after_recovery"]["unprompted_correct"])
                self.assertEqual(after["peer_trial"]["total"],4);self.assertFalse(after["native_effect"])
                self.assertEqual(digest(f["raw_records"]),f["raw_records_sha256"])

    def test_independent_branches(self):
        for f in FIXTURES.values():
            for affected,unaffected in (("step-02","step-03"),("step-03","step-02")):
                with self.subTest(scenario=f["scenario"],affected=affected):
                    n=copy.deepcopy(f);n["evidence"][affected]["scope"]="unrelated"
                    r=inspect(n,True);self.assertIn(affected,r["blocked"]);self.assertIn(unaffected,r["completed"]);self.assertIn("step-04",r["blocked"])

    def test_missing_clock_origin_and_forgery(self):
        for f in FIXTURES.values():
            for field,val in [("scope","other"),("run","other"),("revision","withdrawn"),("actor","secondary-school-student"),("reviewed",False),("fictional",False)]:
                with self.subTest(scenario=f["scenario"],field=field):
                    n=copy.deepcopy(f);n["recovery"][field]=val
                    self.assertEqual(inspect(n,True)["blocked"],list(STEPS[3:]))
            for field,val in [("scope","other"),("run","other"),("revision","stale"),("wall_minute",None),("elapsed_minute",1),("provenance","guessed")]:
                with self.subTest(scenario=f["scenario"],marker=field):
                    n=copy.deepcopy(f);n["recovery"]["marker"][field]=val
                    self.assertEqual(inspect(n,True)["blocked"],list(STEPS[3:]))
            n=copy.deepcopy(f);n["recovery"]["paired_records"][1]["minute"]+=1
            self.assertIn("step-04",inspect(n,True)["blocked"])
            n=copy.deepcopy(f);n["recovery"]["paired_records"][1]["unit"]="wrong"
            self.assertIn("step-04",inspect(n,True)["blocked"])

    def test_guard_actor_revision_and_raw_integrity(self):
        for f in FIXTURES.values():
            for sid in ("step-02","step-06"):
                for field,val in [("guard_reviewed",False),("actor","wrong"),("scope","other"),("revision","stale"),("fictional",False),("id","forged")]:
                    with self.subTest(scenario=f["scenario"],sid=sid,field=field):
                        n=copy.deepcopy(f);n["evidence"][sid][field]=val;self.assertIn(sid,inspect(n,True)["blocked"])
            n=copy.deepcopy(f);n["raw_records"][1]["value"]=0
            self.assertEqual(inspect(n,True)["blocked"], list(STEPS))

    def test_four_distinct_unseen_entries_and_count(self):
        f=FIXTURES["original"]
        for edit in ("duplicate","previously-seen","wrong-symbol","wrong-unit","wrong-scope"):
            with self.subTest(edit=edit):
                n=copy.deepcopy(f); rows=n["practice_source_private"]
                if edit=="duplicate":rows[1]["id"]=rows[0]["id"]
                elif edit=="previously-seen":rows[0]["id"]=n["raw_records"][0]["id"]
                elif edit=="wrong-symbol":rows[1]["symbol"]="[>]"
                elif edit=="wrong-unit":rows[1]["unit"]=None
                else:rows[1]["scope"]="elsewhere"
                self.assertIsNone(practice_preview(n));self.assertIn("step-05",inspect(n,True)["blocked"])
        for edit in ("duplicate","missing","extra","wrong-role","wrong-version"):
            with self.subTest(edit=edit):
                n=copy.deepcopy(f);a=n["peer_attempt_private"]
                if edit=="duplicate":a["answers"][1]["id"]=a["answers"][0]["id"]
                elif edit=="missing":a["answers"].pop()
                elif edit=="extra":a["answers"].append(copy.deepcopy(a["answers"][0]))
                elif edit=="wrong-role":a["actor"]="secondary-school-student"
                else:a["revision"]="stale"
                n["evidence"]["step-06"]["payload"]={"attempt":a}
                self.assertIsNone(peer_count(n));self.assertIn("step-06",inspect(n,True)["blocked"])
        self.assertEqual(peer_count(FIXTURES["transfer"])["ambiguous_or_incorrect_ids"],["transfer-unseen-2"])
        self.assertEqual(peer_count(FIXTURES["correction"])["prompted_ids"],["correction-unseen-2"])

    def test_refusal_and_missing_not_zero(self):
        f=copy.deepcopy(FIXTURES["correction"]);independent=f["independent_note_sha256"];history=f["raw_records_sha256"]
        self.assertFalse(inspect(f,True)["blocked"]);self.assertEqual(digest(f["independent_note"]),independent);self.assertEqual(digest(f["raw_records"]),history)
        f["withdrawn_export"]["historic_missing_interval"]["value"]=0
        self.assertEqual(inspect(f,True)["blocked"],list(STEPS[3:]))
        f=copy.deepcopy(FIXTURES["correction"]);f["refusal"]["status"]="accepted"
        self.assertEqual(inspect(f,True)["blocked"],list(STEPS[3:]));self.assertEqual(digest(f["independent_note"]),independent)
        f=copy.deepcopy(FIXTURES["correction"]);f["independent_note"]["status"]="changed"
        self.assertEqual(inspect(f,True)["blocked"],list(STEPS[3:]))

    def test_class_preview_does_not_leak_private(self):
        for f in FIXTURES.values():
            scope=f["scope"];rev=f["current_revision"]
            preview=classroom_projection(f,scope,rev,"fictional-classroom-peer",True)
            self.assertEqual(set(preview),set(REPLAY["projection"]["classroom_fields"]))
            for row in preview["unlabelled_examples"]: self.assertEqual(set(row),set(PUBLIC_ROW))
            content=json.dumps(preview)
            for sentinel in f["private"].values():self.assertNotIn(sentinel,content)
            for args in [(scope,rev,"fictional-classroom-peer",False),("other",rev,"fictional-classroom-peer",True),(scope,"withdrawn","fictional-classroom-peer",True),(scope,rev,"public",True)]:
                self.assertEqual(classroom_projection(f,*args),{})
        self.assertFalse(REPLAY["projection"]["public_release_authorized"])

    def test_private_feedback_scope_revision_and_digest(self):
        f=copy.deepcopy(REPLAY["feedback_fixture"]);args=(f["source_scope"],f["current_revision"],f["recipient"],"fictional-individual",True)
        self.assertEqual(set(feedback_projection(f,*args)),set(REPLAY["projection"]["individual_fields"]))
        self.assertEqual(inspect_feedback(f,False)["completed"], f["expected_before"])
        self.assertEqual(inspect_feedback(f,False)["blocked"], f["expected_blocked"])
        self.assertEqual(inspect_feedback(f,True)["completed"], f["expected_after"])
        for bad in [("other",*args[1:]),(args[0],"withdrawn",*args[2:]),(*args[:2],"other-learner",*args[3:]),(*args[:3],"fictional-classroom-peer",True),(*args[:4],False)]:
            self.assertEqual(feedback_projection(f,*bad),{})
        for field,val in [("digest","0"*64),("revision","withdrawn"),("reviewed",False),("scope","other")]:
            n=copy.deepcopy(f);n["attempt_reference"][field]=val
            self.assertEqual(inspect_feedback(n,True)["blocked"],f["expected_blocked"])

    def test_exact_pack_and_catalogue_pins(self):
        root=ROOT.parents[3];b=json.loads((ROOT/"bindings.json").read_text())
        sha=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
        self.assertEqual(sha(ROOT/"pack.json"),b["pack_sha256"])
        self.assertEqual(sha(root/"library/upstream/index.json"),PACK["upstream_sha256"])
        self.assertEqual(sha(root/"library/ecosystem/catalog.json"),b["ecosystem_sha256"])
        for c in json.loads((ROOT/"assembly.json").read_text())["contexts"]:
            self.assertEqual(c["pack_sha256"],b["pack_sha256"])
            self.assertEqual(c["bindings_sha256"],sha(ROOT/"bindings.json"))


if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Checks))
    if result.wasSuccessful():
        print(json.dumps({"assignment":"R012","status":"pass","test_methods":result.testsRun,"scenarios":{k:inspect(v,True) for k,v in FIXTURES.items()},"native_effect":False},indent=2))
    raise SystemExit(not result.wasSuccessful())
