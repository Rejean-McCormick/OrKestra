"""Fixed fictional W010 rehearsal; no worker assignment, actual custody or credentials."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / "replay.json").read_text())
STEPS = [f"step-{i:02}" for i in range(1, 6)]
ACTORS = ["community-volunteer", "shift-coordinator", "community-volunteer", "relief-volunteer", "community-volunteer"]
NEEDS = [[], ["step-01"], ["step-01"], ["step-02", "step-03"], ["step-04"]]
GUARDS = [False, True, False, True, True]


def scoped(e, f, ref, actor, version=1, guard=True):
    return (e.get("scope"), e.get("shift_ref"), e.get("ref"), e.get("actor"), e.get("version"), e.get("fictional")) == (
        f["scope"], f["shift_ref"], f["shift_ref"]+":"+ref, actor, version, True
    ) and (not guard or e.get("guard_reviewed") is True)


def minute(x):
    return type(x) is int and 0 <= x < 1440


def schedule_ok(f):
    s = f["schedule"]
    return (s["service_day"] == "FICTIONAL-DAY-1"
            and all(minute(s[k]) for k in ("worked_start_min", "planned_handoff_min", "planned_end_min"))
            and s["planned_handoff_min"] - s["worked_start_min"] == s["planned_end_min"] - s["planned_handoff_min"] == 60
            and f["table"] != f["desk"])


def current_tray_ok(tray, f):
    rows = tray["rows"]
    ids = [r["claim_number"] for r in rows]
    return (tray["table"] == f["table"] and len(ids) == len(set(ids)) == 3
            and all(isinstance(n, str) and n.startswith(f["table"]+"-") for n in ids)
            and sorted(r["item_state"] for r in rows) == ["open", "ready", "ready"]
            and all(set(r) == {"claim_number", "item_kind", "item_state", "resume_hint"} and r["resume_hint"] and r["item_kind"] for r in rows))


def recovery(f, supplied_board=None):
    """Verify custody and cover evidence; return actual calculated measures and minimized board."""
    x, ev, s = f["interruption"], f["evidence"], f["schedule"]
    case, table, desk = f["shift_ref"], f["table"], f["desk"]
    end, finish = s["planned_handoff_min"], s["planned_end_min"]
    initial, tray = ev["step-02"]["payload"], ev["step-03"]["payload"]
    ids = [r["claim_number"] for r in tray["rows"]]
    c_ev, acc_ev, d1_ev, oc_ev, st_ev, tr_ev, ra_ev, rel_ev, d2_ev = (
        x[k] for k in ("cover", "cover_acceptance", "outgoing_to_desk", "outgoing_confirmation", "claim_stubs", "reconciled_tray", "revised_assignment", "relief_acceptance", "desk_to_relief"))
    c, acc, d1, oc, st, tr, ra, rel, d2 = (e["payload"] for e in (c_ev,acc_ev,d1_ev,oc_ev,st_ev,tr_ev,ra_ev,rel_ev,d2_ev))
    take, cover, relief = ra["start_min"], c["cover_ref"], ra["relief_ref"]
    revised = tr["revision"]
    if not (x["before"] == "step-04" and x["pattern"] == "M29" and x["owner"] == "shift-coordinator"
            and scoped(c_ev,f,"desk-cover","shift-coordinator",2)
            and scoped(acc_ev,f,"cover-acceptance","desk-steward",2)
            and scoped(d1_ev,f,"outgoing-to-desk","desk-steward",2)
            and scoped(oc_ev,f,"outgoing-confirmation","community-volunteer",2)
            and scoped(st_ev,f,"claim-stubs","shift-coordinator",1)
            and scoped(tr_ev,f,"reconciled-tray","shift-coordinator",revised)
            and scoped(ra_ev,f,"revised-assignment","shift-coordinator",2)
            and scoped(rel_ev,f,"relief-acceptance","relief-volunteer",2)
            and scoped(d2_ev,f,"desk-to-relief","desk-steward",2)
            and minute(take) and end < take < finish and cover and relief and cover != relief
            and c == {"desk":desk,"cover_ref":cover,"start_min":end,"end_min":take,"accepted":True,
                      "new_repairs_paused":True,"fixture_access":"allow_this_fixture_only"}
            and acc == {"cover_ref":cover,"desk":desk,"start_min":end,"end_min":take,"accepted":True}
            and ra == {"table":table,"relief_ref":relief,"start_min":take,"end_min":finish,"state":"accepted",
                       "supersedes_ref":case+":step-02","supersedes_status":x["initial_assignment_status"]}
            and rel == {"relief_ref":relief,"table":table,"start_min":take,"accepted":True}):
        return None
    if x["initial_assignment_status"] == "withdrawn":
        if relief == initial["relief_ref"]:
            return None
    elif x["initial_assignment_status"] == "delayed":
        if relief != initial["relief_ref"]:
            return None
    else:
        return None
    if not (d1 == {"from_ref":case+":outgoing","to_ref":cover,"location":desk,"time_min":end,
                   "matched_claim_numbers":ids,"tray_revision":1,"accepted":True,"new_repairs_paused":True}
            and oc == {"handoff_ref":case+":outgoing-to-desk","time_min":end,"cover_ref":cover,"matched_claim_numbers":ids,"confirmed":True}
            and st == {"rows":[{k:r[k] for k in ("claim_number","item_kind","item_state")} for r in tray["rows"]],"private_ledger_only":True}
            and current_tray_ok(tr,f) and tr["rows"] == tray["rows"]
            and tr["reconciles_claim_stubs"] == st_ev["ref"] == tray["private_claim_ledger_ref"]
            and len(x["desk_observed_claim_numbers"]) == 3):
        return None
    stale = x["desk_observed_claim_numbers"] != ids
    if not (tr["replaced_stale_copy"] is stale and revised == (2 if stale else 1)
            and d2 == {"from_ref":cover,"to_ref":relief,"location":desk,"time_min":take,
                       "matched_claim_numbers":ids,"tray_revision":revised,"accepted":True,"new_repairs_paused":True}):
        return None
    # Coverage intervals represent the entire second hour in this fixed exercise.
    expected = [{"start_min":end,"end_min":take,"location":desk,"actor_ref":cover,
                 "table_staffed":False,"tray_attended":True,"new_repairs_paused":True},
                {"start_min":take,"end_min":finish,"location":table,"actor_ref":relief,
                 "table_staffed":True,"tray_attended":True,"new_repairs_paused":False}]
    timeline = x["coverage_timeline"]
    if timeline != expected:
        return None
    # Count each item once even if two patron questions are necessary.
    questions = x["patron_queries"]
    if len({q["ref"] for q in questions}) != len(questions):
        return None
    for i,q in enumerate(questions,1):
        if not (q == {"ref":case+":query-"+str(i),"claim_number":q["claim_number"],"actor_ref":relief,
                      "at_min":take,"kind":"patron-claim-number-clarification","fictional":True,
                      "scope":f["scope"],"shift_ref":case} and q["claim_number"] in ids):
            return None
    measure={"unattended_table_minutes":sum(t["end_min"]-t["start_min"] for t in timeline if not t["table_staffed"]),
             "items_identified_by_asking_patron":len({q["claim_number"] for q in questions}),
             "unattended_tray_minutes":sum(t["end_min"]-t["start_min"] for t in timeline if not t["tray_attended"]),
             "credited_service_minutes":end-s["worked_start_min"]}
    board={"classification":"fictional_simulation","table":table,"status":"paused-new-repairs-until-revised-takeover",
           "planned_handoff_min":end,"revised_takeover_min":take,"collection_location":desk,
           "items":[{k:r[k] for k in ("claim_number","item_state","resume_hint")} for r in tray["rows"]]}
    name = f'board-{f["scenario"]}.json'
    raw = supplied_board if supplied_board is not None else (ROOT/name).read_bytes()
    if x["board_file"] != name or sha256(raw).hexdigest() != x["board_sha256"] or json.loads(raw) != board:
        return None
    return measure, board


def inspect(f, recovered=False, supplied_board=None):
    done, measure = [], None
    ev, s = f["evidence"], f["schedule"]
    result = None
    for i,step in enumerate(STEPS):
        e=ev.get(step,{})
        if not set(NEEDS[i]) <= set(done) or not scoped(e,f,step,ACTORS[i],guard=GUARDS[i]):
            continue
        try:
            p=e["payload"]
            if i==0:
                ok=(schedule_ok(f) and p["table"]==f["table"] and p["coverage_start_min"]==s["planned_handoff_min"] and p["coverage_end_min"]==s["planned_end_min"])
            elif i==1:
                acc=f["initial_acceptance"]
                ok=(p["table"]==f["table"] and p["state"]=="accepted" and p["relief_ref"]
                    and p["start_min"]==s["planned_handoff_min"] and p["end_min"]==s["planned_end_min"]
                    and scoped(acc,f,"initial-acceptance","relief-volunteer")
                    and p["acceptance_ref"]==acc["ref"] and acc["payload"]==dict(relief_ref=p["relief_ref"],table=f["table"],start_min=p["start_min"],end_min=p["end_min"],accepted=True))
            elif i==2:
                ok=(p["revision"]==1 and p["private_claim_ledger_ref"]==f["shift_ref"]+":claim-stubs" and current_tray_ok(p,f))
            elif i==3:
                result=recovery(f,supplied_board) if recovered else None
                if result is None:
                    continue
                ra=f["interruption"]["revised_assignment"]["payload"];d2=f["interruption"]["desk_to_relief"]
                tr=f["interruption"]["reconciled_tray"]["payload"]
                ok=(p=={"table":f["table"],"relief_ref":ra["relief_ref"],"matched_claim_numbers":[r["claim_number"] for r in tr["rows"]],
                        "takeover_min":ra["start_min"],"tray_revision":tr["revision"],"desk_receipt_ref":d2["ref"],
                        "accepted_table":True,"fixture_access":"allow_this_fixture_only"})
            else:
                computed=result[0]
                ok=(p=={"outgoing_ref":f["shift_ref"]+":outgoing","worked_start_min":s["worked_start_min"],"worked_end_min":s["planned_handoff_min"],
                         "custody_handoff_min":s["planned_handoff_min"],"revised_takeover_min":ev["step-04"]["payload"]["takeover_min"],
                         "credited_minutes":computed["credited_service_minutes"],"record_kind":"fictional-service-record","outgoing_confirmed":True,"measure":computed}
                    and all(type(v) is int for v in p["measure"].values()))
                if ok:measure=computed
            if ok:done.append(step)
        except (KeyError,TypeError,ValueError,OSError):
            continue
    return {"completed":done,"blocked":[s for s in STEPS if s not in done],"measure":measure,"native_effect":False}


def board_projection(f, scope, shift, audience, marker, recovered):
    if (scope,shift,audience,marker)!=(f["scope"],f["shift_ref"],"scoped-volunteer-board","allow_this_fixture_only"):
        return {}
    return recovery(f)[1] if "step-04" in inspect(f,recovered)["completed"] else {}


def credit_projection(f, scope, shift, audience, marker, recovered):
    if (scope,shift,audience,marker)!=(f["scope"],f["shift_ref"],"outgoing-volunteer","allow_this_fixture_only"):
        return {}
    result=inspect(f,recovered)
    if "step-05" not in result["completed"]:return {}
    return {"credited_service_minutes":result["measure"]["credited_service_minutes"],"record_kind":"fictional-service-record"}


class TestReplay(unittest.TestCase):
    def fixtures(self):return deepcopy(DATA["scenarios"])

    def test_source_mapping(self):
        for i,d in enumerate(DATA["decision_mapping"]):
            self.assertEqual((d["native_decision"],d["local_step"],d["pattern"],d["needs"],d["source_guard"]),
                             (f"D{i+1:02}",STEPS[i],["M01","M11","M22","M27","M23"][i],NEEDS[i],GUARDS[i]))
        self.assertEqual(DATA["source_exception"]["pattern"],"M29")
        self.assertEqual(DATA["source_exception"]["before"],"step-04")

    def test_original_and_variants(self):
        for f in self.fixtures():
            before,after=inspect(f),inspect(f,True)
            self.assertEqual(before["completed"],f["expected_before_recovery"]["completed"])
            self.assertEqual(before["blocked"],["step-04","step-05"]);self.assertIsNone(before["measure"])
            self.assertEqual(after,f["expected_after_recovery"])

    def test_independent_work(self):
        for absent,kept in (("step-02","step-03"),("step-03","step-02")):
            f=self.fixtures()[0];del f["evidence"][absent]
            self.assertIn(kept,inspect(f,True)["completed"])
            self.assertTrue({"step-04","step-05"}<=set(inspect(f,True)["blocked"]))

    def test_cover_and_pause(self):
        for field,value in (("accepted",False),("new_repairs_paused",False),("cover_ref",""),("end_min",731),("fixture_access","deny")):
            f=self.fixtures()[0];f["interruption"]["cover"]["payload"][field]=value
            self.assertIn("step-04",inspect(f,True)["blocked"])
        for evidence in ("cover_acceptance","outgoing_confirmation","relief_acceptance"):
            f=self.fixtures()[0];f["interruption"][evidence]["guard_reviewed"]=False
            self.assertIn("step-04",inspect(f,True)["blocked"])

    def test_custody_and_revised_assignment(self):
        for e,field,value in (("outgoing_to_desk","matched_claim_numbers",[]),("desk_to_relief","time_min",733),
                              ("desk_to_relief","tray_revision",99),("revised_assignment","state","withdrawn")):
            f=self.fixtures()[0];f["interruption"][e]["payload"][field]=value
            self.assertIn("step-04",inspect(f,True)["blocked"])
        f=self.fixtures()[2];f["interruption"]["revised_assignment"]["payload"]["relief_ref"]=f["evidence"]["step-02"]["payload"]["relief_ref"]
        self.assertIn("step-04",inspect(f,True)["blocked"])

    def test_stale_and_duplicate_claims(self):
        f=self.fixtures()[2];f["interruption"]["reconciled_tray"]["payload"]["replaced_stale_copy"]=False
        self.assertIn("step-04",inspect(f,True)["blocked"])
        f=self.fixtures()[0];f["evidence"]["step-03"]["payload"]["rows"][2]["claim_number"]="B9-102"
        self.assertIn("step-03",inspect(f,True)["blocked"])
        f=self.fixtures()[2];f["interruption"]["claim_stubs"]["payload"]["rows"].pop()
        self.assertIn("step-04",inspect(f,True)["blocked"])

    def test_measure_and_credit(self):
        for f,want in zip(self.fixtures(),[(12,0),(5,1),(20,0)]):
            m=inspect(f,True)["measure"]
            self.assertEqual((m["unattended_table_minutes"],m["items_identified_by_asking_patron"]),want)
            self.assertEqual(m["unattended_tray_minutes"],0);self.assertEqual(m["credited_service_minutes"],60)
        f=self.fixtures()[1];self.assertEqual(len(f["interruption"]["patron_queries"]),2)
        f=self.fixtures()[0];f["evidence"]["step-05"]["payload"]["credited_minutes"]=72
        self.assertIn("step-05",inspect(f,True)["blocked"])
        f=self.fixtures()[0];f["interruption"]["coverage_timeline"][0]["table_staffed"]=True
        self.assertIn("step-04",inspect(f,True)["blocked"])

    def test_board_bytes(self):
        f=self.fixtures()[0];raw=(ROOT/"board-original.json").read_bytes()
        self.assertIn("step-04",inspect(f,True,raw+b" ")["blocked"])
        forged=json.loads(raw);forged["private_reason_for_leaving"]="FICTIONAL-PRIVATE";b=json.dumps(forged).encode()
        f["interruption"]["board_sha256"]=sha256(b).hexdigest()
        self.assertIn("step-04",inspect(f,True,b)["blocked"])

    def test_scope_and_guards(self):
        for step in ("step-02","step-04","step-05"):
            f=self.fixtures()[0];f["evidence"][step]["guard_reviewed"]=False
            self.assertIn(step,inspect(f,True)["blocked"])
        for step in STEPS:
            f,other,_=self.fixtures();f["evidence"][step]=other["evidence"][step]
            self.assertIn(step,inspect(f,True)["blocked"])
        f,other,_=self.fixtures();f["interruption"]["desk_to_relief"]=other["interruption"]["desk_to_relief"]
        self.assertIn("step-04",inspect(f,True)["blocked"])

    def test_projection(self):
        for f in self.fixtures():
            args=[f,f["scope"],f["shift_ref"],"scoped-volunteer-board","allow_this_fixture_only",True]
            board=board_projection(*args);self.assertTrue(board);self.assertEqual(len(board["items"]),3)
            for forbidden in ("FICTIONAL-PRIVATE","credited","cover_ref","patron_contacts","shift_ref"):
                self.assertNotIn(forbidden,json.dumps(board))
            credit=args.copy();credit[3]="outgoing-volunteer"
            self.assertEqual(credit_projection(*credit)["credited_service_minutes"],60)
            for i,bad in ((1,"foreign"),(2,"foreign"),(3,"public"),(4,"deny"),(5,False)):
                b=args.copy();b[i]=bad;self.assertEqual(board_projection(*b),{})
                c=credit.copy();c[i]=bad;self.assertEqual(credit_projection(*c),{})


if __name__=="__main__":
    unittest.main(verbosity=2)
