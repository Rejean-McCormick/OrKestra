"""Inspect fixed fictional W043 evidence; not a POS, price authority or workflow runtime."""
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


def scoped(record, tenant, scope, case):
    return (record.get("fictional") is True and record.get("organization_scope")==tenant
            and record.get("scope")==scope and record.get("case_id")==case)


def matching_label(label, original, floor_scope):
    """Compare synthetic image observation with item and offer applicability, not legal entitlement."""
    return (scoped(label,original["organization_scope"],floor_scope,original["case_id"])
            and label.get("status")=="submitted" and bool(label.get("image_id"))
            and label.get("image_type")=="synthetic observation record; no captured photo"
            and all(label.get(k)==original["item"][k] for k in ("barcode","product","edition","pages"))
            and label.get("currency")==original["currency"] and type(label.get("shelf_amount_minor")) is int
            and label["shelf_amount_minor"]>=0
            and t(original["question_at"])<=t(label["observed_at"])
            and t(label["offer_start"])<=t(original["question_at"])<=t(label["offer_end"])
            and t(label["offer_start"])<=t(label["observed_at"])<=t(label["offer_end"]))


def shelf_projection(label,original,*,tenant,scope,revision,reviewed=False):
    """Allowlist diagnostic over the declared current fixture label; no actual grant/publication."""
    if (not reviewed or tenant!=original["organization_scope"]
        or label.get("revision")!=revision or not matching_label(label,original,scope)):
        return {}
    return {key:label[key] for key in REPLAY["projection"]["allowed_candidate_fields"]}


def inspect(f, recovered=False, withheld=(), use_stale_test=False):
    """Validate fixed evidence graph, keeping independent receipt/file branches separate."""
    e=f["evidence"];tenant=f["organization_scope"];case=f["case_id"];sc=f["scopes"]
    original,label,decision,receipt,file,test=[e[s]["value"] for s in MAP]
    inter=f["interruption"];designation=f["designation"];old=inter["attempted_image"];refusal=inter["refusal"]
    current=inter["replacement_image"] if recovered else old
    done=[]
    def verified(sid,scope):
        row=e[sid];m=MAP[sid]
        return (sid not in withheld and set(m["needs"])<=set(done) and row.get("fictional") is True
                and row.get("case_id")==case and row.get("organization_scope")==tenant and row.get("scope")==scope
                and row.get("version")==1 and row.get("actor")==m["actor"]
                and (not m["source_guard"] or row.get("guard_reviewed") is True))
    if (verified("step-01",sc["checkout"]) and scoped(original,tenant,sc["checkout"],case)
        and original["status"]=="paused" and original["item"]["quantity"]==1 and bool(original["line_id"])
        and type(original["amount_minor"]) is int and original["amount_minor"]>=0
        and original["payment_details"].startswith("SYNTHETIC-PRIVATE-")
        and original["unrelated_line"]["line_id"]!=original["line_id"]):
        done.append("step-01")
    # The attempted D02 proof is rejected; retain D01 and historical withdrawn evidence.
    if (verified("step-02",sc["floor"]) and recovered and label==current
        and matching_label(current,original,sc["floor"])
        and current["revision"]==old["revision"]+1 and current["replaces_revision"]==old["revision"]
        and scoped(old,tenant,sc["floor"],case) and old["status"]=="withdrawn"
        and not matching_label(old,original,sc["floor"])
        and current["image_id"]!=old["image_id"] and t(current["observed_at"])>t(old["observed_at"])):
        done.append("step-02")
    reviewer_valid=(designation.get("fictional") is True and designation["organization_scope"]==tenant
        and designation["scope"]==sc["review"] and designation["role"]=="shift-lead"
        and designation["allowed_operation"]=="price-query-review"
        and designation["reviewer_id"]==decision["reviewer_id"]
        and designation["policy_revision"]==decision["designation_revision"]
        and t(designation["valid_from"])<=t(decision["recorded_at"])<=t(designation["valid_until"]))
    if (verified("step-03",sc["review"]) and reviewer_valid and scoped(decision,tenant,sc["review"],case)
        and scoped(refusal,tenant,sc["review"],case) and refusal["reviewer_id"]==designation["reviewer_id"]
        and refusal["status"]=="refused" and refusal["label_revision"]==old["revision"]
        and t(old["observed_at"])<=t(refusal["recorded_at"])<t(label["observed_at"])
        and decision["status"]=="approved" and bool(decision["decision_id"])
        and decision["label_revision"]==label["revision"] and decision["label_image_id"]==label["image_id"]
        and all(decision[k]==original["item"][k] for k in ("barcode","edition"))
        and decision["original_amount_minor"]==original["amount_minor"]
        and decision["shelf_amount_minor"]==label["shelf_amount_minor"]
        and type(decision["approved_amount_minor"]) is int and decision["approved_amount_minor"]>=0
        and decision["approved_amount_minor"] in (decision["original_amount_minor"],decision["shelf_amount_minor"])
        and decision["currency"]==original["currency"]
        and t(label["observed_at"])<=t(decision["recorded_at"])<=t(label["offer_end"])):
        done.append("step-03")
    if (verified("step-04",sc["checkout"]) and scoped(receipt,tenant,sc["checkout"],case)
        and len(f["correction_receipts"])==1 and f["correction_receipts"][0]==receipt
        and bool(receipt["correction_id"]) and receipt["decision_id"]==decision["decision_id"]
        and receipt["line_id"]==original["line_id"] and receipt["quantity"]==1
        and all(receipt[k]==original["item"][k] for k in ("barcode","edition"))
        and receipt["previous_amount_minor"]==original["amount_minor"]
        and receipt["amount_minor"]==decision["approved_amount_minor"] and receipt["currency"]==decision["currency"]
        and receipt["unrelated_line"]==original["unrelated_line"] and receipt["shown_to_customer"] is True
        and t(receipt["recorded_at"])>=t(decision["recorded_at"])):
        done.append("step-04")
    if (verified("step-05",sc["price_file"]) and scoped(file,tenant,sc["price_file"],case)
        and len(f["price_file_changes"])==1 and f["price_file_changes"][0]==file
        and bool(file["change_id"]) and file["decision_id"]==decision["decision_id"]
        and file["reviewer_id"]==decision["reviewer_id"] and file["status"]=="recorded"
        and all(file[k]==original["item"][k] for k in ("barcode","edition"))
        and file["prior_revision"]==1 and file["revision"]==file["prior_revision"]+1
        and file["prior_amount_minor"]==original["amount_minor"]
        and file["amount_minor"]==decision["approved_amount_minor"] and file["currency"]==decision["currency"]
        and t(file["recorded_at"])>=t(decision["recorded_at"])):
        done.append("step-05")
    actual=f["stale_test"] if use_stale_test else test
    if ("step-04" in done and "step-05" in done and verified("step-06",sc["checkout"])
        and scoped(actual,tenant,sc["checkout"],case) and actual["status"]=="matching"
        and actual["mode"]=="non-sale-test" and actual["quantity"]==1 and bool(actual["test_id"])
        and actual["decision_id"]==decision["decision_id"] and actual["receipt_correction_id"]==receipt["correction_id"]
        and all(actual[k]==original["item"][k] for k in ("barcode","edition"))
        and actual["file_revision"]==file["revision"] and actual["amount_minor"]==receipt["amount_minor"]==file["amount_minor"]
        and actual["currency"]==receipt["currency"]==file["currency"]
        and t(actual["recorded_at"])>max(t(receipt["recorded_at"]),t(file["recorded_at"]))):
        done.append("step-06")
    closed="step-06" in done
    return {"completed":done,"blocked":[s for s in MAP if s not in done],"closed":closed,
            "correction_count":int("step-04" in done),"file_change_count":int("step-05" in done),
            "minutes":int((t(actual["recorded_at"])-t(original["question_at"])).total_seconds()//60) if closed else None,
            "native_effect":False}


class ReplayTests(unittest.TestCase):
    def test_source_graph(self):
        self.assertEqual([m["native_decision"] for m in MAP.values()],["D01","D02","D03","D04","D05","D06"])
        self.assertEqual(REPLAY["source_exception"]["pattern"],"M04")
        self.assertEqual(REPLAY["source_exception"]["native_before"],"D03")
        for scenario in PACK["models"][0]["scenarios"]:
            self.assertEqual(scenario["interruption"]["before"],"step-03")
            for step in scenario["steps"]:
                m=MAP[step["id"]];self.assertEqual(step["pattern_ref"],"pattern:"+m["pattern"])
                self.assertEqual(step["needs"],m["needs"]);self.assertEqual(step["role"],m["actor"].lower().replace(" ","-"))

    def test_three_rehearsals(self):
        for f in FIXTURES:
            with self.subTest(case=f["scenario"]):
                before=inspect(f);after=inspect(f,True)
                self.assertEqual(before["completed"],f["expected_before"]["retained"])
                self.assertEqual(before["blocked"],f["expected_before"]["pending"])
                self.assertFalse(before["closed"]);self.assertEqual(before["correction_count"],0)
                for k,v in f["expected_after"].items():self.assertEqual(after[k],v,k)
                self.assertFalse(after["native_effect"])

    def test_wrong_edition_or_invalid_offer(self):
        for f in FIXTURES:
            for k,v in [("barcode","wrong"),("edition","wrong"),("pages",999),("status","withdrawn"),("offer_end","2030-01-01T00:00:00Z"),("offer_start","2032-01-01T00:00:00Z"),("revision",1),("image_id",""),("scope","other-floor"),("currency","other")]:
                b=deepcopy(f);b["interruption"]["replacement_image"][k]=v;b["evidence"]["step-02"]["value"]=b["interruption"]["replacement_image"]
                self.assertEqual(inspect(b,True)["completed"],["step-01"])
            self.assertFalse(matching_label(f["interruption"]["attempted_image"],f["evidence"]["step-01"]["value"],f["scopes"]["floor"]))

    def test_designation_and_refusal(self):
        for f in FIXTURES:
            for k,v in [("reviewer_id","unapproved"),("organization_scope","other-store"),("scope","other-review"),("allowed_operation","other-action"),("policy_revision",2),("valid_until","2030-01-01T00:00:00Z")]:
                b=deepcopy(f);b["designation"][k]=v;self.assertIn("step-03",inspect(b,True)["blocked"])
            for k,v in [("status","refused"),("label_revision",1),("barcode","wrong"),("approved_amount_minor",999999),("reviewer_id","cashier")]:
                b=deepcopy(f);b["evidence"]["step-03"]["value"][k]=v
                self.assertIn("step-03",inspect(b,True)["blocked"])
            b=deepcopy(f);b["interruption"]["refusal"]["status"]="approved";self.assertIn("step-03",inspect(b,True)["blocked"])

    def test_scope_actor_guard(self):
        for f in FIXTURES:
            for sid,m in MAP.items():
                for k,v in [("scope","other-scope"),("case_id","other-case"),("organization_scope","other-store"),("version",2),("actor","other-actor"),("fictional",False)]+([("guard_reviewed",False)] if m["source_guard"] else []):
                    b=deepcopy(f);b["evidence"][sid][k]=v
                    self.assertIn(sid,inspect(b,True)["blocked"])

    def test_once_and_independent_branches(self):
        for f in FIXTURES:
            b=deepcopy(f);b["correction_receipts"].append(deepcopy(b["correction_receipts"][0]))
            result=inspect(b,True);self.assertIn("step-04",result["blocked"]);self.assertIn("step-05",result["completed"]);self.assertFalse(result["closed"])
            b=deepcopy(f);b["price_file_changes"].append(deepcopy(b["price_file_changes"][0]))
            result=inspect(b,True);self.assertIn("step-05",result["blocked"]);self.assertIn("step-04",result["completed"]);self.assertFalse(result["closed"])
            for blocked,independent in [("step-04","step-05"),("step-05","step-04")]:
                partial=inspect(f,True,withheld=(blocked,))
                self.assertIn(independent,partial["completed"]);self.assertIn("step-06",partial["blocked"]);self.assertFalse(partial["closed"])
            for k,v in [("quantity",2),("line_id","other-line"),("amount_minor",9999),("barcode","wrong"),("decision_id","wrong")]:
                b=deepcopy(f);b["evidence"]["step-04"]["value"][k]=v;b["correction_receipts"]=[b["evidence"]["step-04"]["value"]]
                self.assertIn("step-04",inspect(b,True)["blocked"])
            b=deepcopy(f);b["evidence"]["step-04"]["value"]["unrelated_line"]["amount_minor"]=1;b["correction_receipts"]=[b["evidence"]["step-04"]["value"]]
            self.assertIn("step-04",inspect(b,True)["blocked"])
            for k,v in [("revision",1),("amount_minor",9999),("barcode","wrong"),("decision_id","wrong"),("reviewer_id","wrong")]:
                b=deepcopy(f);b["evidence"]["step-05"]["value"][k]=v;b["price_file_changes"]=[b["evidence"]["step-05"]["value"]]
                self.assertIn("step-05",inspect(b,True)["blocked"])

    def test_test_scan_is_fresh_and_matching(self):
        for f in FIXTURES:
            for k,v in [("file_revision",1),("receipt_correction_id","wrong"),("amount_minor",99999),("barcode","wrong"),("edition","wrong"),("mode","sale"),("recorded_at","2030-01-01T00:00:00Z")]:
                b=deepcopy(f);b["evidence"]["step-06"]["value"][k]=v
                a=inspect(b,True);self.assertEqual(a["blocked"],["step-06"]);self.assertFalse(a["closed"])
        f=FIXTURES[2];partial=inspect(f,True,withheld=("step-05",),use_stale_test=True)
        self.assertIn("step-04",partial["completed"]);self.assertFalse(partial["closed"])
        self.assertFalse(inspect(f,True,use_stale_test=True)["closed"])

    def test_private_shelf_projection_and_submodel(self):
        for f in FIXTURES:
            label=f["interruption"]["replacement_image"];original=f["evidence"]["step-01"]["value"];args=dict(tenant=f["organization_scope"],scope=f["scopes"]["floor"],revision=2,reviewed=True)
            result=shelf_projection(label,original,**args)
            self.assertEqual(set(result),set(REPLAY["projection"]["allowed_candidate_fields"]))
            self.assertFalse(set(result)&set(REPLAY["projection"]["private_fields"]))
            for k,v in [("tenant","other-store"),("scope","other-floor"),("revision",1),("reviewed",False)]:
                self.assertEqual(shelf_projection(label,original,**{**args,k:v}),{})
            self.assertEqual(shelf_projection(f["interruption"]["attempted_image"],original,**{**args,"revision":1}),{})
            injected={**label,"payment_details":"SYNTHETIC-PRIVATE","line_id":"PRIVATE-LINE"}
            self.assertNotIn("PRIVATE",json.dumps(shelf_projection(injected,original,**args)))
        self.assertFalse(REPLAY["projection"]["public_release_authorized"])
        self.assertEqual(PACK["models"][1]["scenarios"][0]["id"],REPLAY["price_model_fixture"]["scenario"])
        f=FIXTURES[2];mapping={"step-02":"check-label","step-03":"review-price","step-05":"file-evidence"}
        self.assertEqual([mapping[x] for x in inspect(f)["completed"] if x in mapping],REPLAY["price_model_fixture"]["expected_before"])
        self.assertEqual([mapping[x] for x in inspect(f,True)["completed"] if x in mapping],REPLAY["price_model_fixture"]["expected_after"])


if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if not result.wasSuccessful():raise SystemExit(1)
    print(json.dumps({"assignment":"R043","fixture_checks":result.testsRun,"scenarios":3,"price_model_fixture":1,
                      "status":"pass","native_effect":False,"minutes":{f["scenario"]:inspect(f,True)["minutes"] for f in FIXTURES}}))
