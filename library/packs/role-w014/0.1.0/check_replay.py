"""R014-specific checks for fictional notebook continuation and paper square tiles.

No actual notebook/navigation engine, student identity, assessment, policy, or native execution.
"""
import copy
import hashlib
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parent
PACK=json.loads((ROOT/"pack.json").read_text())
REPLAY=json.loads((ROOT/"replay.json").read_text())
SCENARIOS={s["id"]:s for s in PACK["models"][0]["scenarios"]}
FIXTURES={f["scenario"]:f for f in REPLAY["scenarios"]}
MAPPING={m["local_step"]:m for m in REPLAY["decision_mapping"]}
STEPS=tuple(f"step-{i:02}" for i in range(1,6))
ROLES={"Adult learner":"adult-learner","Study partner":"study-partner"}


def digest(o):
    return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def edge_counts(cells):
    """Count canonical unit segments in tiny paper diagrams; no physical construction."""
    if not isinstance(cells,list) or not 1<=len(cells)<=6:return None
    if not all(isinstance(p,list) and len(p)==2 and all(type(x)is int and 0<=x<=6 for x in p) for p in cells):return None
    if len({tuple(p) for p in cells})!=len(cells):return None
    edges={}
    for x,y in cells:
        for e in [((x,y),(x+1,y)),((x+1,y),(x+1,y+1)),((x,y+1),(x+1,y+1)),((x,y),(x,y+1))]:
            e=tuple(sorted(e));edges[e]=edges.get(e,0)+1
    return {"cells":cells,"outside_edges":[[list(a),list(b)] for a,b in sorted(k for k,v in edges.items() if v==1)],
            "shared_edges":[[list(a),list(b)] for a,b in sorted(k for k,v in edges.items() if v==2)]}


def valid_diagrams(f):
    n=f["tile_count"];row=f["row"];comparison=f["comparison"]
    if n not in (4,6):return False
    if row.get("cells")!=[[x,0] for x in range(n)] or comparison.get("cells")!=[[x,y] for y in range(2) for x in range(n//2)]:return False
    return (edge_counts(row["cells"])==row and edge_counts(comparison["cells"])==comparison
            and len(row["outside_edges"])==4*n-2*len(row["shared_edges"])
            and len(comparison["outside_edges"])==4*n-2*len(comparison["shared_edges"]))


def saved_marked_page(f):
    pages=f["saved_pages"]
    if not (isinstance(pages,list) and len(pages) in (2,3) and digest(pages)==f["saved_pages_sha256"]
            and all(x.get("fictional") is True and x.get("scope")==f["scope"] for x in pages)):return None
    ids=[x.get("id") for x in pages]
    if len(set(ids))!=len(pages):return None
    match=[x for x in pages if x.get("id")==f["saved_marked_page_id"] and x.get("status")=="verified-marked-row"]
    if len(match)!=1:return None
    page=match[0]
    return page if page.get("row")==f["row"] and page.get("question")==f["selected_question"] and page.get("revision")==f["initial_revision"] else None


def resume_metric(f,recovered):
    """Check a fixed narrated event list; count previous-page reopen events before unaided resume."""
    if not recovered or not valid_diagrams(f):return None
    saved=saved_marked_page(f); r=f["recovery"]; fresh=r.get("fresh_entry",{}); scope=f["scope"]; rev=f["revision"]; pages={p["id"]:p for p in f["saved_pages"]}
    if saved is None or not (r.get("fictional") is True and r.get("scope")==scope and r.get("revision")==rev and r.get("actor")=="adult-learner"
            and r.get("fresh_entry_sha256")==digest(fresh) and fresh.get("fictional") is True and fresh.get("scope")==scope
            and fresh.get("revision")==rev and fresh.get("id") not in pages and rev not in {x["revision"] for x in pages.values()}
            and fresh.get("status")=="fresh-linked-entry" and fresh.get("row")==f["row"] and fresh.get("question")==f["selected_question"]
            and fresh.get("source_page")=={"id":saved["id"],"revision":saved["revision"],"sha256":digest(saved)}):return None
    stale=f["stale_attempt"]; earlier=pages.get(stale.get("id"))
    if not (earlier and stale=={"scope":scope,"id":earlier["id"],"revision":earlier["revision"],"fictional":True,"status":"mismatch"}
            and earlier["status"]=="historic-not-selected" and earlier["row"]!=f["row"]
            and fresh.get("older_link")=={"id":earlier["id"],"revision":earlier["revision"],"sha256":digest(earlier)}):return None
    if "refusal" in f:
        refusal=f["refusal"]; rejected=pages.get(refusal.get("id"))
        if not (rejected and rejected.get("status")=="rejected" and rejected["row"]!=f["row"]
                and edge_counts(rejected["row"]["cells"])!=rejected["row"]
                and refusal=={"fictional":True,"scope":scope,"revision":rejected["revision"],"id":rejected["id"],"actor":"adult-learner","status":"refused-incorrect-marks"}
                and digest(f["independent_completed_note"])==f["independent_note_sha256"]):return None
    events=r.get("navigation_events")
    if not isinstance(events,list) or len(events)<4:return None
    previous=[]; opened_fresh=False; resumed=False; peer_after=False
    for e in events:
        if not (e.get("fictional") is True and e.get("scope")==scope):return None
        typ=e.get("event")
        if typ=="reopen-earlier":
            page=pages.get(e.get("page_id"))
            if opened_fresh or resumed or page is None or e.get("revision")!=page["revision"] or e.get("actor")!="adult-learner":return None
            previous.append(page["id"])
        elif typ=="open-fresh":
            if opened_fresh or resumed or not previous or e.get("page_id")!=fresh["id"] or e.get("revision")!=rev or e.get("actor")!="adult-learner":return None
            opened_fresh=True
        elif typ=="resume-comparison":
            if not opened_fresh or resumed or e.get("page_id")!=fresh["id"] or e.get("revision")!=rev or e.get("actor")!="adult-learner" or e.get("unaided") is not True:return None
            resumed=True
        elif typ=="peer-feedback-after-resume":
            if not resumed or peer_after or e.get("page_id")!=fresh["id"] or e.get("revision")!=rev or e.get("actor")!="study-partner":return None
            peer_after=True
        else:return None  # Unknown/prompted event is not silently ignored.
    if not (resumed and peer_after and previous[0]==earlier["id"] and saved["id"] in previous):return None
    if "refusal" in f and f["refusal"]["id"] not in previous:return None
    return {"earlier_page_reopen_events":len(previous),"distinct_earlier_pages":len(set(previous)),"unaided":True}


def recount(f):
    if not valid_diagrams(f):return None
    a,b=f["row"],f["comparison"];diff=len(b["shared_edges"])-len(a["shared_edges"]);review=f["peer_recount"]
    expected={"fictional":True,"scope":f["scope"],"revision":f["revision"],"actor":"study-partner","row_sha256":digest(a),"comparison_sha256":digest(b),
              "row_outside":len(a["outside_edges"]),"comparison_outside":len(b["outside_edges"]),"row_shared":len(a["shared_edges"]),"comparison_shared":len(b["shared_edges"]),
              "extra_shared":diff,"recount_marks":{"row":a["outside_edges"],"comparison":b["outside_edges"]}}
    return expected if review==expected and diff>0 else None


def inspect(f,recovered=False):
    completed=[];metric=None;counts=None;saved=saved_marked_page(f)
    for st in SCENARIOS[f["scenario"]]["steps"]:
        sid=st["id"];e=f["evidence"].get(sid,{})
        if not (e.get("id")==f["scenario"]+":"+sid and e.get("fictional") is True and e.get("scope")==f["scope"]
                and e.get("actor")==st["role"] and e.get("revision")==(f["initial_revision"] if sid in STEPS[:2] else f["revision"])
                and set(st["needs"]).issubset(completed) and (not MAPPING[sid]["source_guard"] or e.get("guard_reviewed") is True)):continue
        payload=e.get("payload")
        if sid=="step-01":
            ok=(saved is not None and edge_counts(f["row"]["cells"])==f["row"] and payload=={"row":f["row"],"question":f["selected_question"],"saved_page":{"id":saved["id"],"revision":saved["revision"],"sha256":digest(saved)}})
        elif sid=="step-02":
            ok=valid_diagrams(f) and payload=={"comparison":f["comparison"],"question":f["selected_question"],"saved_row_sha256":digest(f["row"])}
        elif sid=="step-03":
            result=resume_metric(f,recovered)
            ok=result is not None and payload=={"fresh_entry_sha256":f["recovery"]["fresh_entry_sha256"],"outside_edges":f["comparison"]["outside_edges"],"shared_edges":f["comparison"]["shared_edges"]}
            if ok:metric=result
        elif sid=="step-04":
            review=recount(f);ok=review is not None and payload=={"peer_recount":review}
            if ok:counts=[review["row_outside"],review["comparison_outside"]]
        else:
            a,b=f["row"],f["comparison"];diff=len(b["shared_edges"])-len(a["shared_edges"])
            expected={"row_sha256":digest(a),"comparison_sha256":digest(b),"extra_shared":diff,"outside_sides_removed":2*diff,
                      "text":f"Each extra shared edge removes two sides from the outside count. {diff} extra shared edge(s) remove {2*diff} outside sides."}
            ok=(diff>0 and len(a["outside_edges"])-len(b["outside_edges"])==2*diff and f["explanation"]==expected and payload=={"explanation":expected})
        if ok:completed.append(sid)
    return {"completed":completed,"blocked":[x for x in STEPS if x not in completed],"resume_measure":metric,"peer_outside_counts":counts,"native_effect":False}


def selected_projection(f,scope,revision,audience,recovered):
    """Exactly two diagrams and the selected question; no notebook/history or grade."""
    if scope!=f["scope"] or revision!=f["revision"] or audience!="fictional-study-partner" or "step-03" not in inspect(f,recovered)["completed"]:return {}
    return {"row_diagram":copy.deepcopy(f["row"]),"comparison_diagram":copy.deepcopy(f["comparison"]),"question":f["selected_question"]}


def feedback_projection(f,scope,revision,recipient,audience,recovered):
    source=FIXTURES["correction"];ref=f["reference"];selection=selected_projection(source,source["scope"],source["revision"],"fictional-study-partner",True)
    if not (recovered and f.get("fictional") is True and scope==source["scope"]==f["source_scope"]==ref.get("scope")
            and revision==source["revision"]==f["current_revision"]==ref.get("revision") and revision!=f["withdrawn_revision"]
            and recipient==f["recipient"] and audience=="fictional-individual" and ref.get("fictional") is True and ref.get("reviewed") is True
            and selection and ref.get("selection_sha256")==digest(selection) and not inspect(source,True)["blocked"]):return {}
    return {"selection_revision":revision,"feedback":f["feedback"]}


def inspect_feedback(f,recovered):
    c=["inspect-selection"]
    if feedback_projection(f,f["source_scope"],f["current_revision"],f["recipient"],"fictional-individual",recovered):
        c.append("prepare-feedback")
        if f.get("acknowledgement"):c.append("acknowledge-feedback")
    return {"completed":c,"blocked":[x for x in ("inspect-selection","prepare-feedback","acknowledge-feedback") if x not in c],"native_effect":False}


def ascii_diagram(d):
    cells={tuple(q) for q in d["cells"]};ww=max(x for x,y in cells)+1;hh=max(y for x,y in cells)+1
    return "\n".join(" ".join("[#]" if (x,y) in cells else "   " for x in range(ww)) for y in range(hh))


class Checks(unittest.TestCase):
    def test_source_mapping(self):
        self.assertEqual([MAPPING[s]["native_decision"] for s in STEPS],["D01","D02","D03","D04","D05"])
        self.assertEqual([MAPPING[s]["pattern"] for s in STEPS],["M22","M31","M17","M33","M56"])
        self.assertEqual([MAPPING[s]["source_guard"] for s in STEPS],[False,False,False,True,True])
        self.assertEqual([MAPPING[s]["needs"] for s in STEPS],[[],["step-01"],["step-02"],["step-03"],["step-04"]])
        self.assertEqual((REPLAY["source_exception"]["native_before"],REPLAY["source_exception"]["pattern"],REPLAY["source_exception"]["source_actor"]),("D03","M45","Adult learner"))
        for s in SCENARIOS.values():
            for st in s["steps"]:
                m=MAPPING[st["id"]];self.assertEqual((st["pattern_ref"],st["needs"],st["role"]),("pattern:"+m["pattern"],m["needs"],ROLES[m["actor"]]))

    def test_original_and_variant_replays(self):
        for f in FIXTURES.values():
            b=inspect(f);self.assertEqual(b["completed"],f["expected_before_recovery"]["retained"]);self.assertEqual(b["blocked"],f["expected_before_recovery"]["blocked"])
            self.assertIsNone(b["resume_measure"]);a=inspect(f,True);e=f["expected_after_recovery"]
            self.assertEqual(a["completed"],e["completed"]);self.assertFalse(a["blocked"]);self.assertFalse(a["native_effect"])
            self.assertEqual(a["resume_measure"]["earlier_page_reopen_events"],e["earlier_page_reopen_events"])
            self.assertEqual(a["resume_measure"]["distinct_earlier_pages"],e["distinct_earlier_pages"]);self.assertEqual(a["peer_outside_counts"],e["outside_counts"])
        self.assertEqual(inspect(FIXTURES["original"],True)["peer_outside_counts"],[10,8])
        self.assertEqual(inspect(FIXTURES["transfer"],True)["peer_outside_counts"],[14,10])

    def test_geometry_and_marked_edges(self):
        for f in FIXTURES.values():
            for edit in ("duplicate-tile","missing-tile","shared-as-outer","duplicate-mark","wrong-internal"):
                n=copy.deepcopy(f);d=n["comparison"]
                if edit=="duplicate-tile":d["cells"][1]=d["cells"][0]
                elif edit=="missing-tile":d["cells"].pop()
                elif edit=="shared-as-outer":d["outside_edges"].append(d["shared_edges"][0])
                elif edit=="duplicate-mark":d["outside_edges"].append(d["outside_edges"][0])
                else:d["shared_edges"].pop()
                self.assertFalse(valid_diagrams(n));self.assertIn("step-03",inspect(n,True)["blocked"])

    def test_restore_exact_links_and_older_version(self):
        for f in FIXTURES.values():
            for field,val in [("scope","other"),("revision","stale"),("actor","study-partner"),("fictional",False),("fresh_entry_sha256","0"*64)]:
                n=copy.deepcopy(f);n["recovery"][field]=val;self.assertEqual(inspect(n,True)["blocked"],list(STEPS[2:]))
            for edit in ("wrong-source","wrong-history","overwrite-old","wrong-question","wrong-row"):
                n=copy.deepcopy(f);e=n["recovery"]["fresh_entry"]
                if edit=="wrong-source":e["source_page"]["sha256"]="0"*64
                elif edit=="wrong-history":e["older_link"]["revision"]="other"
                elif edit=="overwrite-old":e["id"]=n["saved_pages"][0]["id"]
                elif edit=="wrong-question":e["question"]="wrong unfinished question"
                else:e["row"]=n["comparison"]
                n["recovery"]["fresh_entry_sha256"]=digest(e)
                self.assertIn("step-03",inspect(n,True)["blocked"])

    def test_count_reopens_and_unaided_order(self):
        for f in FIXTURES.values():
            for edit in ("prompt-before-resume","aided","wrong-page","cross-scope","stale","no-correct-earlier","duplicate-resume"):
                n=copy.deepcopy(f);events=n["recovery"]["navigation_events"]
                if edit=="prompt-before-resume":events.insert(1,{"event":"prompt","scope":n["scope"],"fictional":True})
                elif edit=="aided":next(q for q in events if q["event"]=="resume-comparison")["unaided"]=False
                elif edit=="wrong-page":events[0]["page_id"]="not-found"
                elif edit=="cross-scope":events[0]["scope"]="other"
                elif edit=="stale":events[0]["revision"]="wrong"
                elif edit=="no-correct-earlier":events[:]=[q for q in events if q["page_id"]!=n["saved_marked_page_id"]]
                else:events.insert(-1,copy.deepcopy(next(q for q in events if q["event"]=="resume-comparison")))
                self.assertIsNone(resume_metric(n,True));self.assertIn("step-03",inspect(n,True)["blocked"])
        self.assertEqual(resume_metric(FIXTURES["transfer"],True)["earlier_page_reopen_events"],4)
        self.assertEqual(resume_metric(FIXTURES["transfer"],True)["distinct_earlier_pages"],2)

    def test_refused_draft_and_untouched_independent_note(self):
        f=copy.deepcopy(FIXTURES["correction"]);history=f["saved_pages_sha256"];note=f["independent_note_sha256"]
        self.assertFalse(inspect(f,True)["blocked"]);self.assertEqual(digest(f["saved_pages"]),history);self.assertEqual(digest(f["independent_completed_note"]),note)
        f["refusal"]["status"]="accepted";self.assertIn("step-03",inspect(f,True)["blocked"]);self.assertEqual(digest(f["independent_completed_note"]),note)
        f=copy.deepcopy(FIXTURES["correction"]);f["independent_completed_note"]["status"]="changed";self.assertIn("step-03",inspect(f,True)["blocked"])
        f=copy.deepcopy(FIXTURES["correction"]);f["saved_pages"][1]["row"]["outside_edges"].pop();self.assertIn("step-01",inspect(f,True)["blocked"])

    def test_peer_independent_count_and_explanation(self):
        for f in FIXTURES.values():
            for field,val in [("row_outside",99),("comparison_outside",99),("extra_shared",0),("actor","adult-learner"),("scope","other"),("revision","stale"),("row_sha256","0"*64)]:
                n=copy.deepcopy(f);n["peer_recount"][field]=val;n["evidence"]["step-04"]["payload"]["peer_recount"]=n["peer_recount"];self.assertIn("step-04",inspect(n,True)["blocked"])
            n=copy.deepcopy(f);n["explanation"]["outside_sides_removed"]=1;n["evidence"]["step-05"]["payload"]["explanation"]=n["explanation"];self.assertIn("step-05",inspect(n,True)["blocked"])

    def test_guards_and_wrong_scope(self):
        for f in FIXTURES.values():
            for sid in ("step-04","step-05"):
                for field,val in [("guard_reviewed",False),("actor","wrong"),("revision","stale"),("scope","other"),("fictional",False),("id","forged")]:
                    n=copy.deepcopy(f);n["evidence"][sid][field]=val;self.assertIn(sid,inspect(n,True)["blocked"])

    def test_only_selected_diagrams_and_question(self):
        for f in FIXTURES.values():
            s=f["scope"];v=f["revision"];proj=selected_projection(f,s,v,"fictional-study-partner",True)
            self.assertEqual(set(proj),set(REPLAY["projection"]["selected_fields"]))
            self.assertEqual(proj["row_diagram"],f["row"]);self.assertEqual(proj["comparison_diagram"],f["comparison"])
            self.assertEqual(proj["question"],f["selected_question"])
            for val in f["private"].values():self.assertNotIn(val,json.dumps(proj))
            for args in [(s,v,"fictional-study-partner",False),("other",v,"fictional-study-partner",True),(s,"stale","fictional-study-partner",True),(s,v,"public",True)]:self.assertEqual(selected_projection(f,*args),{})
        self.assertFalse(REPLAY["projection"]["public_release_authorized"])

    def test_private_feedback_and_selected_digest(self):
        f=copy.deepcopy(REPLAY["feedback_fixture"]);args=(f["source_scope"],f["current_revision"],f["recipient"],"fictional-individual",True)
        self.assertEqual(set(feedback_projection(f,*args)),set(REPLAY["projection"]["individual_feedback_fields"]))
        self.assertEqual(inspect_feedback(f,False)["completed"],f["expected_before"]);self.assertEqual(inspect_feedback(f,False)["blocked"],f["expected_blocked"])
        self.assertEqual(inspect_feedback(f,True)["completed"],f["expected_after"])
        for bad in [("other",*args[1:]),(args[0],"withdrawn",*args[2:]),(*args[:2],"other-learner",*args[3:]),(*args[:3],"fictional-study-partner",True),(*args[:4],False)]:self.assertEqual(feedback_projection(f,*bad),{})
        for k,v in [("selection_sha256","0"*64),("revision","withdrawn"),("scope","other"),("reviewed",False)]:
            n=copy.deepcopy(f);n["reference"][k]=v;self.assertEqual(inspect_feedback(n,True)["blocked"],f["expected_blocked"])

    def test_exact_pins_and_diagram_preview(self):
        root=ROOT.parents[3];b=json.loads((ROOT/"bindings.json").read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
        self.assertEqual(sha(ROOT/"pack.json"),b["pack_sha256"]);self.assertEqual(sha(root/"library/upstream/index.json"),PACK["upstream_sha256"])
        self.assertEqual(sha(root/"library/ecosystem/catalog.json"),b["ecosystem_sha256"])
        for c in json.loads((ROOT/"assembly.json").read_text())["contexts"]:
            self.assertEqual(c["pack_sha256"],b["pack_sha256"]);self.assertEqual(c["bindings_sha256"],sha(ROOT/"bindings.json"))
        preview="\n\n".join("FICTIONAL "+f["scenario"].upper()+"\nROW\n"+ascii_diagram(f["row"])+f"\nOutside {len(f['row']['outside_edges'])}; shared {len(f['row']['shared_edges'])}\nCOMPARISON\n"+ascii_diagram(f["comparison"])+f"\nOutside {len(f['comparison']['outside_edges'])}; shared {len(f['comparison']['shared_edges'])}\nQuestion: "+f["selected_question"] for f in FIXTURES.values())+"\n"
        self.assertEqual((ROOT/"diagram-preview.txt").read_text(),preview)


if __name__=="__main__":
    r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Checks))
    if r.wasSuccessful():print(json.dumps({"assignment":"R014","status":"pass","test_methods":r.testsRun,"scenarios":{k:inspect(v,True) for k,v in FIXTURES.items()},"native_effect":False},indent=2))
    raise SystemExit(not r.wasSuccessful())
