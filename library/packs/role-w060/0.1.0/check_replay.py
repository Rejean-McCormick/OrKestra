"""R060 fixture-specific comparison evidence checker; no procurement or custody runtime."""
import copy
from datetime import datetime
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).parent
STEPS = [f"step-0{i}" for i in range(1,7)]
PATTERNS = ["M16","M38","M35","M06","M33","M25"]
ROLES = ["procurement-officer","procurement-officer","panel-chair","procurement-officer","panel-reviewer","procurement-officer"]
GUARDS = [False,True,True,False,True,True]
FIELDS = {"items_per_carton","items_per_pack","packs_per_carton"}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",",":"),
                                     ensure_ascii=False).encode()).hexdigest()


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def timestamp(t):
    value = datetime.fromisoformat(t)
    require(value.tzinfo is not None,"Unqualified timestamp")
    return value


def validate_mapping(pack,replay):
    roles = {r["id"]:r["title"] for r in pack["models"][0]["roles"]}
    mapping = replay["decision_mapping"]
    require(len(mapping)==6,"Incomplete graph")
    for i,m in enumerate(mapping):
        require((m["native_decision"],m["local_step"],m["pattern"],m["actor"],m["source_guard"],m["needs"]) ==
                (f"D0{i+1}",STEPS[i],PATTERNS[i],roles[ROLES[i]],GUARDS[i],[] if i==0 else [STEPS[i-1]]),
                "Source graph mismatch")
    require(replay["source_exception"]["pattern"]=="M32" and replay["source_exception"]["native_before"]=="D05",
            "M32 source interruption mismatch")
    for scenario in pack["models"][0]["scenarios"]:
        require(len(scenario["steps"])==6,"Missing steps")
        for i,s in enumerate(scenario["steps"]):
            require((s["id"],s["role"],s["pattern_ref"],s["needs"]) ==
                    (STEPS[i],ROLES[i],"pattern:"+PATTERNS[i],mapping[i]["needs"]),"Local graph mismatch")


def validate_doc(doc,scope,case,supplier,panel,item,note=False):
    keys={"fictional","scope","case","supplier","supplier_scope","readers","document_id","version","line_id","item","fields"}
    keys |= {"original_submission_sha256","arrived_at"} if note else {"submitted_at"}
    require(set(doc)==keys and doc["fictional"] is True and doc["scope"]==scope and doc["case"]==case and
            doc["supplier"]==supplier and doc["supplier_scope"]==supplier+"-restricted" and
            doc["readers"]==[supplier]+panel and doc["line_id"]==supplier+":line-1" and doc["item"]==item,
            "Submission crosses supplier/item or panel boundary")
    require(type(doc["version"]) is int and doc["version"]>=1 and
            doc["document_id"]==supplier+(":late-note-v" if note else ":submission-v")+str(doc["version"]),
            "Source version mismatch")
    fields=doc["fields"]
    require(bool(fields) and set(fields)<=FIELDS and all(type(v) is int and v>0 for v in fields.values()),
            "Unknown, nonpositive or noninteger unit factor")
    require(not ("items_per_carton" in fields and len(fields)>1),"Ambiguous direct and nested units")
    timestamp(doc["arrived_at" if note else "submitted_at"])


def ref(doc,field):
    return {"document_id":doc["document_id"],"line_id":doc["line_id"],"field":field,
            "value":doc["fields"][field],"source_sha256":digest(doc)}


def rebuild(doc,note,direction,affected,item):
    """Reconstruct exact row from original fields and chair-permitted supplements.

    No imputation, price analysis, ranking, or authority inferred from hashes.
    """
    refs=[];missing=[]
    if "items_per_carton" in doc["fields"]:
        refs=[ref(doc,"items_per_carton")]
        qty=refs[0]["value"]
    else:
        for field in ("items_per_pack","packs_per_carton"):
            if field in doc["fields"]:
                refs.append(ref(doc,field))
            elif affected and field in direction["allowed_fields"]:
                refs.append(ref(note,field))
            else:
                missing.append(field)
        qty=None if missing else refs[0]["value"]*refs[1]["value"]
    return {"supplier":doc["supplier"],"line_id":doc["line_id"],"unit":item+"/carton","quantity":qty,
            "status":"unresolved" if missing else "traced","refs":refs,"missing_fields":missing,
            "treatment":("late-note-excluded" if direction["decision"]=="refuse" else "late-note-limited")
            if affected else "original-only"}


def simulate(f,*,recovered):
    scope,case,item=f["scope"],f["case"],f["item"]
    actors=f["actors"]
    off,chair,reviewer=(actors[k] for k in ("procurement-officer","panel-chair","panel-reviewer"))
    panel=f["panel_members"];suppliers=f["supplier_ids"]
    require(panel==[off,chair,reviewer] and f["panel"]==scope+":panel" and len(suppliers)==3 and
            len(set(panel+suppliers))==6 and all(x.startswith(scope+":") for x in panel+suppliers),
            "Panel/supplier scope mismatch")
    require(f["initial"]=={"completed":[],"panel_receipt":None,"native_effect":False},"Unexpected initial effect")
    e=f["evidence"]
    require(set(e)==set(STEPS),"Missing evidence")
    for sid,role in zip(STEPS,ROLES):
        v=e[sid]
        require(v["fictional"] is True and v["scope"]==scope and v["case"]==case and v["actor"]==actors[role],
                "Wrong evidence actor/scope/case")
    baseline,link,direction,draft,check,delivery=[e[s]["body"] for s in STEPS]
    docs=f["submissions"]
    require(len(docs)==3,"Missing or duplicate original submission")
    for doc,supplier in zip(docs,suppliers):
        validate_doc(doc,scope,case,supplier,panel,item)
        require(doc["version"]==1,"Original version changed")
    sheet=baseline["baseline_sheet"]
    require(set(sheet)=={"sheet_id","version","sent_at","item","rows"} and sheet["sheet_id"]==case+"-sheet" and
            sheet["version"]==1 and sheet["item"]==item and sheet["rows"]==
            [{"supplier":d["supplier"],"line_id":d["line_id"],"submission_sha256":digest(d),"reported_fields":d["fields"]}
             for d in docs] and all(timestamp(d["submitted_at"])<=timestamp(sheet["sent_at"]) for d in docs),
            "Original comparison not preserved")
    require(baseline=={"baseline_sheet":sheet,"submission_sha256s":[digest(d) for d in docs],
                      "baseline_sha256":digest(sheet)},"Baseline pin mismatch")
    note=f["late_note"]
    validate_doc(note,scope,case,suppliers[0],panel,item,note=True)
    require(note["original_submission_sha256"]==digest(docs[0]) and note["line_id"]==docs[0]["line_id"] and
            timestamp(note["arrived_at"])>timestamp(sheet["sent_at"]) and
            link=={"note_sha256":digest(note),"original_line":docs[0]["line_id"],"arrived_at":note["arrived_at"]},
            "Late note not linked to exact original source/time")
    mode=f["mode"]
    require(mode in ("admit","limited","refuse"),"Unknown fixture case")
    allowed=direction["allowed_fields"]
    require(set(direction)=={"note_sha256","supplier","line_id","decision","allowed_fields","excluded_fields",
                              "terms","decided_at","reason"} and direction["note_sha256"]==digest(note) and
            direction["supplier"]==suppliers[0] and direction["line_id"]==docs[0]["line_id"] and
            timestamp(direction["decided_at"])>=timestamp(note["arrived_at"]) and
            direction["terms"]=="No change to original submission, no award; only exact listed fields may supplement the original line." and
            allowed==([] if mode=="refuse" else ["packs_per_carton"]) and
            set(allowed)<=set(note["fields"]) and not set(allowed)&set(docs[0]["fields"]) and
            direction["excluded_fields"]==sorted(set(note["fields"])-set(allowed)) and
            direction["decision"]==("refuse" if mode=="refuse" else "admit-limited"),
            "Missing or overbroad chair direction")
    if mode=="limited":
        require("items_per_pack" in direction["excluded_fields"] and note["fields"]["items_per_pack"]!=docs[0]["fields"]["items_per_pack"],
                "Missing unpermitted change to existing unit factor")
    x=f["interruption"]
    require(x["scope"]==scope and x["case"]==case and x["fictional"] is True and x["owner"]==off and
            x["before"]=="step-05" and x["affected_line"]==docs[0]["line_id"] and x["not_sent"] is True and
            x["held_sheet_sha256"]==digest(draft) and x["direction_sha256"]==digest(direction),
            "Held row or interruption boundary invalid")
    if mode=="refuse":
        prior=x["superseded_note"]
        validate_doc(prior,scope,case,suppliers[0],panel,item,note=True)
        require(prior["version"]==1 and note["version"]==2 and
                prior["original_submission_sha256"]==digest(docs[0]) and
                timestamp(sheet["sent_at"])<timestamp(prior["arrived_at"])<timestamp(note["arrived_at"]) and
                x["withdrawal"]=={"fictional":True,"scope":scope,"case":case,"supplier":suppliers[0],
                                 "old_sha256":digest(prior),"replacement_sha256":digest(note),"status":"superseded"},
                "Superseded note not preserved or withdrawal unverified")
    else:
        require(note["version"]==1,"Unexpected note revision")
    # Independent reconstruction of permitted rows, including unknowns. Wrong units held, never accepted.
    rows=[rebuild(d,note,direction,i==0,item) for i,d in enumerate(docs)]
    held=copy.deepcopy(rows)
    held[0]={"supplier":suppliers[0],"line_id":docs[0]["line_id"],"unit":item+"/carton",
             "quantity":docs[0]["fields"]["items_per_pack"],"status":"held-unit-mismatch",
             "refs":[ref(docs[0],"items_per_pack")],"missing_fields":["packs_per_carton"],
             "treatment":"not-reviewed-not-sent"}
    require(draft=={"sheet_id":sheet["sheet_id"],"version":2,"original_sha256":digest(sheet),
                    "rows":held,"status":"held-not-sent"},"Held draft not preserved or independent rows altered")
    require(x["retained_line_ids"]==[d["line_id"] for d in docs[1:]],"Unaffected rows not retained")
    if not recovered:
        return {"completed":STEPS[:4],"blocked":STEPS[4:],"measure_untraceable_rows":None,"native_effect":False}
    final={"sheet_id":sheet["sheet_id"],"version":3,"original_sha256":digest(sheet),
           "rows":rows,"status":"review-candidate"}
    require(x["revised_sheet"]==final and x["revised_sheet_sha256"]==digest(final) and
            final["rows"][1:]==draft["rows"][1:],"Wrong factors, source refs, unresolved cells or unaffected rows")
    results=[{"line_id":v["line_id"],"quantity":v["quantity"],"status":v["status"],
              "refs_sha256":digest(v["refs"]),"missing_fields":v["missing_fields"]} for v in rows]
    unknown=sum(v["status"]=="unresolved" for v in rows)
    require(check=={"sheet_sha256":digest(final),"baseline_sha256":digest(sheet),
                    "direction_sha256":digest(direction),"results":results,"reviewed_at":check["reviewed_at"],
                    "disposition":"checked-with-explicit-unknowns" if unknown else "checked"} and
            timestamp(check["reviewed_at"])>=timestamp(direction["decided_at"]),"Independent row review invalid")
    packet={"case":case,"original_sheet_sha256":digest(sheet),"checked_sheet_sha256":digest(final),
            "chair_direction_sha256":digest(direction),"review_sha256":digest(check),
            "submission_sha256s":[digest(d) for d in docs],"note_sha256":digest(note),
            "audience":panel,"purpose":"panel-review-only"}
    receipt=delivery["panel_receipt"]
    require(delivery=={"packet":packet,"panel_receipt":receipt} and
            receipt=={"packet_sha256":digest(packet),"acknowledged_by":reviewer,"received_at":receipt["received_at"],
                      "status":"received-for-review","fictional":True,"scope":scope,"case":case} and
            timestamp(receipt["received_at"])>=timestamp(check["reviewed_at"]),
            "Panel receipt/recipient mismatch or attempted award/publication")
    return {"completed":STEPS,"row_count":len(rows),"quantities":[v["quantity"] for v in rows],
            "measure_untraceable_rows":unknown,"award":False,"native_effect":False}


PACK=json.loads((ROOT/"pack.json").read_text())
REPLAY=json.loads((ROOT/"replay.json").read_text())
FIXTURES={f["scenario"]:f for f in REPLAY["scenarios"]}


class ReplayTests(unittest.TestCase):
    def test_source_map(self):
        validate_mapping(PACK,REPLAY)
        self.assertEqual(REPLAY["success_measure"],"Number of comparison rows the panel cannot trace to an accepted source.")

    def test_all_rehearsals(self):
        for f in FIXTURES.values():
            with self.subTest(scenario=f["scenario"]):
                before=simulate(f,recovered=False)
                self.assertEqual({k:before[k] for k in f["expected_before"]},f["expected_before"])
                self.assertEqual(simulate(f,recovered=True),f["expected_after"])

    def reject(self,scenario,change):
        f=copy.deepcopy(FIXTURES[scenario])
        change(f)
        with self.assertRaises(ValueError):
            simulate(f,recovered=True)

    def test_immutable_separate_sources(self):
        self.reject("original",lambda f:f["submissions"][0]["fields"].update(items_per_pack=13))
        self.reject("original",lambda f:f["submissions"][0]["readers"].append(f["supplier_ids"][1]))
        self.reject("original",lambda f:f["late_note"].update(line_id=f["submissions"][1]["line_id"]))
        self.reject("original",lambda f:f["late_note"].update(arrived_at="2026-01-01T00:00:00Z"))
        self.reject("original",lambda f:f["evidence"]["step-01"]["body"]["baseline_sheet"].update(version=3))

    def test_chair_and_refusal(self):
        self.reject("original",lambda f:f["evidence"]["step-03"].update(actor=f["actors"]["procurement-officer"]))
        self.reject("transfer",lambda f:f["evidence"]["step-03"]["body"]["allowed_fields"].append("items_per_pack"))
        self.reject("correction",lambda f:f["evidence"]["step-03"]["body"].update(decision="admit-limited"))
        self.reject("correction",lambda f:f["interruption"]["withdrawal"].update(status="current"))
        self.reject("correction",lambda f:f["evidence"]["step-02"]["body"].update(note_sha256=digest(f["interruption"]["superseded_note"])))

    def test_calculation_unknown_and_retention(self):
        self.assertEqual(simulate(FIXTURES["original"],recovered=True)["quantities"],[60,48,40])
        self.assertEqual(simulate(FIXTURES["transfer"],recovered=True)["quantities"],[48,None,36])
        self.assertEqual(simulate(FIXTURES["correction"],recovered=True)["quantities"],[None,50,40])
        self.reject("original",lambda f:f["interruption"]["revised_sheet"]["rows"][0].update(quantity=12))
        self.reject("original",lambda f:f["interruption"]["revised_sheet"]["rows"][0]["refs"].pop())
        self.reject("transfer",lambda f:f["interruption"]["revised_sheet"]["rows"][1].update(quantity=0,status="traced"))
        self.reject("correction",lambda f:f["interruption"]["revised_sheet"]["rows"][0].update(quantity=60,status="traced"))
        self.reject("original",lambda f:f["interruption"]["revised_sheet"]["rows"][2].update(quantity=41))
        self.reject("original",lambda f:f["interruption"].update(not_sent=False))

    def test_receipt_and_scope(self):
        self.reject("original",lambda f:f["evidence"].update({"step-05":FIXTURES["transfer"]["evidence"]["step-05"]}))
        self.reject("original",lambda f:f["evidence"]["step-05"]["body"]["results"][0].update(quantity=99))
        self.reject("original",lambda f:f["evidence"]["step-06"]["body"]["packet"]["audience"].append(f["supplier_ids"][0]))
        self.reject("original",lambda f:f["evidence"]["step-06"]["body"]["panel_receipt"].update(status="award"))
        self.reject("original",lambda f:f["evidence"]["step-06"]["body"]["packet"].update(original_sheet_sha256="0"*64))


if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps({"assignment":"R060","test_methods":result.testsRun,"native_effect":False,
        "scenarios":[{"scenario":f["scenario"],"before":simulate(f,recovered=False),
                      "after":simulate(f,recovered=True)} for f in FIXTURES.values()]}))
