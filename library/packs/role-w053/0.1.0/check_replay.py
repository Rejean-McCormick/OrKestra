"""Fixed fictional W053 proof checker. No workflow execution, ledger or payment operations."""
import copy
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
MAPPING = REPLAY["decision_mapping"]
STEPS = [m["local_step"] for m in MAPPING]
CONTENT_FIELDS = {"supplier_id","invoice_number","order_line","quantity_cartons",
                  "item_description","stated_total_fixture_units"}


def digest(value):
    """Fingerprint the supplied local fixture representation, not a native signed document."""
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":"),
                                    ensure_ascii=False).encode()).hexdigest()


def envelope(record, scenario, actor, version):
    return (record.get("fictional") is True and record.get("scope") == scenario["scope"]
            and record.get("case_id") == scenario["initial"]["case_id"]
            and record.get("actor") == actor and record.get("version") == version)


def valid_file_pair(state):
    files = state["files"]
    if len(files) != 2 or len({f["file_id"] for f in files}) != 2:
        return False
    identity = state["supplier_identity"]
    if (identity["scope"] != state["scope"] or identity["reviewed_fixture"] is not True
            or not identity["supplier_id"] or not identity["labels"]
            or len(set(identity["labels"])) != len(identity["labels"])):
        return False
    for f in files:
        doc = f["document"]
        if (f["scope"] != state["scope"] or not f["file_id"]
                or f["fixture_digest"] != digest(doc)
                or set(doc) != {"supplier_display","revision_mark","representation","content"}
                or doc["supplier_display"] not in identity["labels"]
                or set(doc["content"]) != CONTENT_FIELDS
                or doc["content"]["supplier_id"] != identity["supplier_id"]
                or type(doc["content"]["quantity_cartons"]) is not int
                or doc["content"]["quantity_cartons"] <= 0
                or type(doc["content"]["stated_total_fixture_units"]) is not int
                or not all(doc["content"][k] for k in ("invoice_number","order_line","item_description"))):
            return False
    a,b = [f["document"]["content"] for f in files]
    return all(a[k] == b[k] for k in ("supplier_id","invoice_number","order_line"))


def target_key(state, receipt_id):
    doc = state["files"][0]["document"]["content"]
    return state["scope"],doc["supplier_id"],doc["invoice_number"],receipt_id


def queue_key(row):
    return row["scope"],row["supplier_id"],row["invoice_number"],row["receipt_id"]


def active_count(rows, key):
    """Pending items for exact scope/supplier/invoice/receiving ref, not all rows."""
    return sum(row["state"] == "pending" and queue_key(row) == key for row in rows)


def verify_initial_queue(state, receipt_id):
    rows = state["queue"]
    target = target_key(state,receipt_id)
    if len({r["item_id"] for r in rows}) != len(rows):
        return False
    pair = [r for r in rows if queue_key(r) == target]
    return (len(pair) == 2 and {r["file_id"] for r in pair} == {f["file_id"] for f in state["files"]}
            and all(r["state"] == "pending" and r["linked_to"] is None for r in pair))


def untouched(state,p):
    return (p["payment_records_after"] == state["private"]["payment_records"]
            and p["accounting_entries_after"] == state["private"]["accounting_entries"]
            and p["native_effect"] is False)


def review_reader(state):
    return {"fictional":True,"scope":state["scope"],"case_id":state["case_id"],
            "reader":state["independent_review_lead_id"],"role":"review-lead","reviewed":True,"revoked":False}


def recovery_proof(scenario,state,receipt_id,recovered):
    """Check issuer clarification and branch disposition before independent duplicate review."""
    intr = scenario["interruption"]
    if not recovered or intr["before"] != "step-05":
        return None
    rec = intr["recovery_evidence"]
    if not envelope(rec,scenario,"Bookkeeper","2"):
        return None
    p = rec["payload"]
    explanation = p["issuer_explanation"]
    a,b = state["files"]
    ids = [a["file_id"],b["file_id"]]
    hashes = [a["fixture_digest"],b["fixture_digest"]]
    ca,cb = a["document"]["content"],b["document"]["content"]
    changes = sorted(k for k in CONTENT_FIELDS if ca[k] != cb[k])
    if (intr["marked_file_id"] != b["file_id"] or b["document"]["revision_mark"] == a["document"]["revision_mark"]
            or explanation["revision_mark"] != b["document"]["revision_mark"]
            or explanation["issuer_id"] != ca["supplier_id"] or explanation["issuer_ref"] != state["issuer_ref"]
            or explanation["scope"] != state["scope"] or explanation["invoice_number"] != ca["invoice_number"]
            or explanation["file_ids"] != ids or explanation["file_digests"] != hashes
            or explanation["reviewed_fixture"] is not True or not explanation["written_explanation"]
            or explanation["content_changed"] is not bool(changes) or explanation["changed_fields"] != changes
            or explanation["confirmed_supplier_labels"] != state["supplier_identity"]["labels"]
            or p["retained_file_ids"] != ids or not untouched(state,p)):
        return None
    kind = intr["kind"]
    if changes:
        if kind != "changed-content" or p["disposition"] != "separate-fresh-review":
            return None
        requests = p["fresh_reviews"]
        if len(requests) != 2 or len({q["request_id"] for q in requests}) != 2:
            return None
        if {q["file_id"] for q in requests} != set(ids):
            return None
        for q in requests:
            f = next(f for f in state["files"] if f["file_id"] == q["file_id"])
            if (q["scope"] != state["scope"] or q["fixture_digest"] != f["fixture_digest"]
                    or q["receipt_id"] != receipt_id or q["state"] != "pending-fresh-review" or not q["request_id"]):
                return None
        return {"kind":"separate","proof":p}
    if (kind not in ("unchanged-revision","alias-representation")
            or p["disposition"] != "eligible-for-independent-duplicate-review" or p["fresh_reviews"] != []):
        return None
    if kind == "alias-representation":
        if (a["document"]["supplier_display"] == b["document"]["supplier_display"]
                or a["document"]["representation"] == b["document"]["representation"]):
            return None
    elif a["document"]["supplier_display"] != b["document"]["supplier_display"]:
        return None
    return {"kind":"equivalent","proof":p}


def check_fixture(scenario,recovered=False):
    """Validate proofs only; no queue write or model-controlled approval.

    D02 and D03 are independent after D01. D05 and D06 remain blocked if a
    material revision was confirmed and separate fresh reviews were proposed.
    """
    state = scenario["initial"]
    records = scenario["evidence"]
    complete = set()
    receipt_id = None
    recovery = None
    final_queue = None
    status = "held-evidence"
    fresh_count = 0
    for mapping in MAPPING:
        step = mapping["local_step"]
        if not set(mapping["needs"]) <= complete:
            continue
        try:
            r = records[step]
            if not envelope(r,scenario,mapping["actor"],"1"):
                continue
            p = r["payload"]
            files = state["files"]
            ids = [f["file_id"] for f in files]
            hashes = [f["fixture_digest"] for f in files]
            body = files[0]["document"]["content"]
            valid = False
            if step == "step-01":
                valid = (state["fictional"] is True and state["scope"] == scenario["scope"]
                         and state["native_effect"] is False and state["payment_effect"] is False
                         and state["accounting_effect"] is False and valid_file_pair(state)
                         and p == {"file_ids":ids,"file_digests":hashes,"supplier_id":body["supplier_id"],
                                   "invoice_number":body["invoice_number"],"order_line":body["order_line"],
                                   "supplier_identity":state["supplier_identity"]})
            elif step == "step-02":
                matching = [x for x in state["receiving_log"] if x["scope"] == state["scope"]
                            and x["supplier_id"] == body["supplier_id"] and x["order_line"] == body["order_line"]]
                valid = (len(matching) == 1 and p["guard_reviewed"] is True
                         and p["second_delivery_found"] is False and p["receipt"] == matching[0]
                         and matching[0]["signed_fixture"] is True and bool(matching[0]["receipt_id"])
                         and type(matching[0]["quantity_cartons"]) is int
                         and matching[0]["quantity_cartons"] == body["quantity_cartons"]
                         and p["matching_receipt_ids"] == [matching[0]["receipt_id"]])
                if valid:
                    receipt_id = matching[0]["receipt_id"]
            elif step == "step-03":
                subs = p["submissions"]
                valid = (subs == state["submissions"] and len(subs) == 2
                         and {q["channel"] for q in subs} == {"email","supplier-portal"}
                         and len({q["source_ref"] for q in subs}) == 2 and all(q["source_ref"] for q in subs)
                         and {q["file_id"] for q in subs} == set(ids)
                         and all(q["supplier_id"] == body["supplier_id"] and
                                 q["fixture_digest"] == files[ids.index(q["file_id"])]["fixture_digest"]
                                 for q in subs))
            elif step == "step-04":
                valid = (p == {"guard_reviewed":True,"receipt_id":receipt_id,"supplier_id":body["supplier_id"],
                              "order_line":body["order_line"],"quantity_cartons":body["quantity_cartons"],
                              "invoice_number":body["invoice_number"],"file_ids":ids,"file_digests":hashes}
                         and p["guard_reviewed"] is True
                         and all(f["document"]["content"]["quantity_cartons"] == body["quantity_cartons"] for f in files)
                         and verify_initial_queue(state,receipt_id))
                if valid:
                    status = "held-revision"
            elif step == "step-05":
                recovery = recovery_proof(scenario,state,receipt_id,recovered)
                if not recovery:
                    continue
                if recovery["kind"] == "separate":
                    # A safe resolved interruption is not a successful duplicate decision.
                    status = "fresh-review-required"
                    fresh_count = len(recovery["proof"]["fresh_reviews"])
                    continue
                reviewer = state["independent_review_lead_id"]
                valid = (p["guard_reviewed"] is True and p["decision"] == "duplicate-finding"
                         and reviewer != state["bookkeeper_id"] and p["reviewer"] == reviewer
                         and p["reviewer_fixture"] == review_reader(state)
                         and p["matched_receipt_id"] == receipt_id and p["reviewed_file_ids"] == ids
                         and p["reviewed_file_digests"] == hashes
                         and p["issuer_explanation_digest"] == digest(recovery["proof"]["issuer_explanation"])
                         and {p["retain_file_id"],p["linked_file_id"]} == set(ids))
                if valid:
                    status = "reviewed-awaiting-link"
            elif step == "step-06":
                lead = records["step-05"]["payload"]
                key = target_key(state,receipt_id)
                expected = copy.deepcopy(state["queue"])
                pair = {row["file_id"]:row for row in expected if queue_key(row) == key}
                retained = pair[lead["retain_file_id"]]
                linked = pair[lead["linked_file_id"]]
                linked["state"],linked["linked_to"] = "linked-copy",retained["item_id"]
                valid = (p["guard_reviewed"] is True and p["queue_after"] == expected
                         and p["files_after"] == files and untouched(state,p)
                         and p["reader_fixture"] == review_reader(state)
                         and active_count(expected,key)==1)
                if valid:
                    final_queue=expected
                    status="one-pending-linked-copy"
            if valid:
                complete.add(step)
        except (KeyError,TypeError,ValueError,AttributeError,IndexError,StopIteration):
            continue
    result={"completed":sorted(complete),"blocked":sorted(set(STEPS)-complete),"status":status,
            "fresh_review_count":fresh_count,"active_review_count":None,"native_effect":False,
            "payment_effect":False,"accounting_effect":False,"public_release_authorized":False}
    if "step-04" in complete:
        result["active_review_count"] = active_count(final_queue if final_queue is not None else state["queue"],
                                                      target_key(state,receipt_id))
    # Only local summary, never source files, totals, receipts, payment/ledger details or private IDs.
    return result


class ReplayTests(unittest.TestCase):
    def test_source_mapping(self):
        self.assertEqual([m["native_decision"] for m in MAPPING],["D01","D02","D03","D04","D05","D06"])
        self.assertEqual([m["pattern"] for m in MAPPING],["M04","M17","M38","M23","M33","M41"])
        self.assertEqual([m["source_guard"] for m in MAPPING],[False,True,False,True,True,True])
        self.assertEqual(REPLAY["source_exception"]["pattern"],"M28")
        roles={r["id"]:r["title"] for r in PACK["models"][0]["roles"]}
        self.assertIn("issuer",roles)
        for scenario in PACK["models"][0]["scenarios"]:
            for step,m in zip(scenario["steps"],MAPPING,strict=True):
                self.assertEqual((step["id"],step["pattern_ref"],roles[step["role"]],step["needs"]),
                                 (m["local_step"],"pattern:"+m["pattern"],m["actor"],m["needs"]))
            self.assertEqual(scenario["interruption"]["before"],"step-05")

    def test_held_and_recovered(self):
        for f in REPLAY["scenarios"]:
            with self.subTest(scenario=f["scenario"]):
                saved=copy.deepcopy(f)
                for expected,actual in [(f["expected_before_recovery"],check_fixture(f)),
                                        (f["expected_after_recovery"],check_fixture(f,True))]:
                    for k,v in expected.items():self.assertEqual(actual[k],v)
                    for k in ("native_effect","payment_effect","accounting_effect","public_release_authorized"):
                        self.assertFalse(actual[k])
                self.assertEqual(f,saved)

    def test_independent_receiving_and_submission(self):
        for f in REPLAY["scenarios"]:
            bad=copy.deepcopy(f);bad["evidence"]["step-02"]["payload"]["guard_reviewed"]=False
            self.assertEqual(check_fixture(bad,True)["completed"],["step-01","step-03"])
            bad=copy.deepcopy(f);bad["evidence"]["step-03"]["payload"]["submissions"].pop()
            self.assertEqual(check_fixture(bad,True)["completed"],["step-01","step-02"])

    def test_scope_and_envelope(self):
        cases=REPLAY["scenarios"]
        for index,f in enumerate(cases):
            for step in (STEPS if index<2 else STEPS[:4]):
                for field,value in [("scope",cases[(index+1)%3]["scope"]),("case_id","wrong"),
                                    ("actor","wrong"),("version","stale"),("fictional",False)]:
                    with self.subTest(scenario=f["scenario"],step=step,field=field):
                        bad=copy.deepcopy(f);bad["evidence"][step][field]=value
                        self.assertIn(step,check_fixture(bad,True)["blocked"])
            bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"]=copy.deepcopy(cases[(index+1)%3]["interruption"]["recovery_evidence"])
            self.assertEqual(check_fixture(bad,True)["status"],"held-revision")

    def test_common_proof_rejection(self):
        mutations=[
            ("step-01",lambda f:f["initial"]["files"][0]["document"]["content"].update(invoice_number="wrong")),
            ("step-01",lambda f:f["initial"]["files"][0]["document"].update(supplier_display="unverified")),
            ("step-01",lambda f:f["initial"]["supplier_identity"].update(reviewed_fixture=False)),
            ("step-02",lambda f:f["evidence"]["step-02"]["payload"].update(guard_reviewed=False)),
            ("step-02",lambda f:f["initial"]["receiving_log"].append(dict(f["initial"]["receiving_log"][0],receipt_id="second-receipt"))),
            ("step-02",lambda f:f["evidence"]["step-02"]["payload"].update(second_delivery_found=True)),
            ("step-03",lambda f:f["evidence"]["step-03"]["payload"]["submissions"][0].update(channel="supplier-portal")),
            ("step-03",lambda f:f["evidence"]["step-03"]["payload"]["submissions"][0].update(fixture_digest="wrong")),
            ("step-04",lambda f:f["evidence"]["step-04"]["payload"].update(guard_reviewed=False)),
            ("step-04",lambda f:f["evidence"]["step-04"]["payload"].update(receipt_id="wrong")),
            ("step-04",lambda f:f["initial"]["queue"].pop(0)),
            ("step-05",lambda f:f["interruption"]["recovery_evidence"]["payload"]["issuer_explanation"].update(issuer_ref="wrong")),
            ("step-05",lambda f:f["interruption"]["recovery_evidence"]["payload"]["issuer_explanation"].update(reviewed_fixture=False)),
            ("step-05",lambda f:f["interruption"]["recovery_evidence"]["payload"]["issuer_explanation"]["file_digests"].pop()),
            ("step-05",lambda f:f["interruption"]["recovery_evidence"]["payload"]["payment_records_after"].clear()),
        ]
        for f in REPLAY["scenarios"]:
            for i,(step,mutate) in enumerate(mutations):
                with self.subTest(scenario=f["scenario"],mutation=i):
                    bad=copy.deepcopy(f);mutate(bad);result=check_fixture(bad,True)
                    self.assertIn(step,result["blocked"])
                    self.assertNotEqual(result["status"],"one-pending-linked-copy")
                    self.assertNotEqual(result["status"],"fresh-review-required")

    def test_independent_review_and_preservation(self):
        mutations=[
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"].update(guard_reviewed=False)),
            ("step-05",lambda f:f["initial"].update(independent_review_lead_id=f["initial"]["bookkeeper_id"])),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"]["reviewer_fixture"].update(revoked=True)),
            ("step-05",lambda f:f["evidence"]["step-05"]["payload"].update(issuer_explanation_digest="wrong")),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"].update(guard_reviewed=False)),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["queue_after"].pop(0)),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["queue_after"][-1].update(state="linked-copy")),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["queue_after"][0].update(linked_to="wrong")),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["files_after"].pop()),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["payment_records_after"].clear()),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["accounting_entries_after"].clear()),
            ("step-06",lambda f:f["evidence"]["step-06"]["payload"]["reader_fixture"].update(scope="wrong")),
        ]
        for f in REPLAY["scenarios"][:2]:
            for i,(step,mutate) in enumerate(mutations):
                with self.subTest(scenario=f["scenario"],mutation=i):
                    bad=copy.deepcopy(f);mutate(bad);result=check_fixture(bad,True)
                    self.assertIn(step,result["blocked"])
                    self.assertEqual(result["active_review_count"],2)

    def test_changed_revision_never_suppressed(self):
        correct=REPLAY["scenarios"][2]
        p=correct["interruption"]["recovery_evidence"]["payload"]
        self.assertEqual(check_fixture(correct,True)["fresh_review_count"],2)
        for mutation in [
            lambda p:p["issuer_explanation"].update(content_changed=False),
            lambda p:p["issuer_explanation"].update(changed_fields=[]),
            lambda p:p.update(disposition="eligible-for-independent-duplicate-review"),
            lambda p:p["fresh_reviews"].pop(),
            lambda p:p["fresh_reviews"][1].update(request_id=p["fresh_reviews"][0]["request_id"]),
            lambda p:p["fresh_reviews"][0].update(fixture_digest="wrong"),
            lambda p:p["fresh_reviews"][0].update(scope="unrelated"),
        ]:
            bad=copy.deepcopy(correct);mutation(bad["interruption"]["recovery_evidence"]["payload"])
            result=check_fixture(bad,True)
            self.assertEqual(result["status"],"held-revision")
            self.assertEqual(result["active_review_count"],2)
        bad=copy.deepcopy(correct)
        bad["evidence"]["step-05"]["payload"]=copy.deepcopy(REPLAY["scenarios"][0]["evidence"]["step-05"]["payload"])
        self.assertEqual(check_fixture(bad,True)["status"],"fresh-review-required")
        self.assertEqual(check_fixture(bad,True)["active_review_count"],2)

    def test_minimal_summary_and_scope_count(self):
        for f in REPLAY["scenarios"]:
            result=check_fixture(f,True)
            self.assertEqual(set(result),{"completed","blocked","status","fresh_review_count","active_review_count",
                                          "native_effect","payment_effect","accounting_effect","public_release_authorized"})
            self.assertNotIn(f["initial"]["supplier_identity"]["supplier_id"],json.dumps(result))
            for item in f["initial"]["private"].values():
                self.assertNotIn(json.dumps(item),json.dumps(result))
            rid=f["evidence"]["step-02"]["payload"]["receipt"]["receipt_id"]
            self.assertEqual(active_count(f["initial"]["queue"],target_key(f["initial"],rid)),2)
            self.assertEqual(len(f["initial"]["queue"]),3)


if __name__ == "__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if result.wasSuccessful():
        print(json.dumps({"assignment":"R053","scenarios":len(REPLAY["scenarios"]),"test_methods":result.testsRun,
                          "status":"pass","native_effect":False,"payment_effect":False,"accounting_effect":False,
                          "measurements":[{"scenario":f["scenario"],"before":check_fixture(f)["active_review_count"],
                                           "after":check_fixture(f,True)["active_review_count"],"disposition":check_fixture(f,True)["status"]}
                                          for f in REPLAY["scenarios"]]}))
    raise SystemExit(not result.wasSuccessful())
