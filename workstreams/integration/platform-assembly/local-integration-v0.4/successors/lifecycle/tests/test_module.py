"""Fictional isolated lifecycle review tests. No sibling modules are executed."""
import copy
import json
import sys
import unittest
from unittest.mock import patch
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(HERE))
from module import run, fingerprint, make_intent, CONTRACT, PINS, DEPS

F = HERE/"fixtures"
def read(name):
    return json.loads((F/name).read_text(encoding="utf-8"))

def envelope(op,payload,request_id="fictional-p007-test"):
    return {"format":"orkestra.workstream-request/1.0","workstream":"lifecycle","operation":op,
            "request_id":request_id,"simulation_only":True,"payload":copy.deepcopy(payload)}

class FixturePorts:
    """Explicit fixed registries, not permissive request-echo authorization or receipt generation."""
    def __init__(self):
        self.db=read("fictional-registries.json")
        self.calls=[]
        self.overrides={}
        self.now=self.db["now"]
    def get(self):
        return {n:self.callback(n) for n in ("P006","P008","P009","documentary-receipt-fixture","owner-fixture","intent-fixture","clock-fixture")}
    def callback(self,name):
        def handler(q):
            self.calls.append((name,copy.deepcopy(q)))
            b,c=q["binding"],q["context"]
            allowed=(b["scope"]==self.db["scope"] and b["subject"]==self.db["subject"] and
                     b["role"]==self.db["role"] and b["recipe"]==self.db["recipe"] and b["source_version"]=="2026-12-23")
            data={}
            if name=="P008":data={"resolved":allowed,"revoked":False,"authority_granted":False}
            elif name=="P009":data={"fixture_allow":allowed,"revoked":False,"native_action_approved":False}
            elif allowed and name=="P006":
                data=next((x["data"] for x in self.db["candidates"] if x["ref"]==c["candidate_ref"]),{})
            elif allowed and name=="intent-fixture":
                data=next(({"intent":x,"intent_sha256":fingerprint(x)} for x in self.db["intents"]
                           if x["intent_id"]==c["intent_id"] and fingerprint(x)==c["intent_sha256"]),{})
            elif allowed and name in ("documentary-receipt-fixture","owner-fixture"):
                rows=self.db["observations"] if name=="documentary-receipt-fixture" else self.db["issuer_observations"]
                record=next((x for x in rows if x["id"]==c["receipt_ref"]["id"] and x["issuer"]==c["receipt_ref"]["issuer"]),None)
                if record is not None:
                    data={"receipt":record,("native_verified" if name=="documentary-receipt-fixture" else "native_authenticated"):False}
            elif allowed and name=="clock-fixture":data={"now":self.now}
            response={"classification":"fictional","fixture_only":True,"binding":copy.deepcopy(b),"context":copy.deepcopy(c),"data":copy.deepcopy(data)}
            if name in self.overrides:return self.overrides[name](q,response)
            return response
        return handler

class Tests(unittest.TestCase):
    def setUp(self):
        self.fx=FixturePorts()
        self.ports=self.fx.get()
        self.prepare=read("request-prepare_build_intent.json")
        self.verify=read("request-verify_receipt.json")
        self.upgrade=read("request-explain_upgrade.json")
    def result(self,q,expected="ok",ports=None):
        got=run(q,self.ports if ports is None else ports)
        self.assertEqual(got["status"],expected,got)
        self.assertFalse(got["native_effect"])
        self.assertTrue(got["simulation_only"])
        self.assertEqual(got["request_id"],q["request_id"])
        if expected!="ok": self.assertEqual(got["data"],{})
        return got
    def test_fixture_pairs(self):
        for path in sorted(F.glob("request-*.json")):
            with self.subTest(path=path.name):
                q=read(path.name)
                expected=read(path.name.replace("request-","result-"))
                # Cases use the same registries; expiration is from the separate fixture clock.
                self.assertEqual(run(q,FixturePorts().get()),expected)
    def test_prepare_no_receipts_no_effect(self):
        d=self.result(self.prepare)["data"]
        self.assertEqual(d["review_state"],"candidate-intent-prepared")
        self.assertEqual(d["checked_review_parties"],[])
        self.assertFalse(d["native_acceptance"])
        self.assertFalse(d["activation_performed"])
        self.assertNotIn("documentary-receipt-fixture",[x[0] for x in self.fx.calls])
    def test_verify_all_parties(self):
        d=self.result(self.verify)["data"]
        self.assertEqual(d["review_state"],"fictional-review-receipts-checked")
        self.assertEqual(d["checked_review_parties"],d["required_review_parties"])
        self.assertEqual(d["native_handoff_state"],"blocked")
        self.assertFalse(d["native_acceptance"])
    def test_repeated_deterministic(self):
        a=self.result(self.verify);b=self.result(self.verify)
        self.assertEqual(a,b)
        self.assertEqual(sum(n=="clock-fixture" for n,_ in self.fx.calls),2)
    def test_upgrade_three_way(self):
        d=self.result(self.upgrade)["data"]
        self.assertGreater(d["conflict_count"],0)
        self.assertIn("conflict",{c["kind"] for c in d["changes"]})
        self.assertTrue(d["approval_required"])
        self.assertFalse(d["rollback_performed"])
    def test_malformed_extra_field(self):
        self.prepare["payload"]["grant"]=True
        self.result(self.prepare,"rejected")
        self.assertFalse(self.fx.calls)
    def test_invalid_version(self):
        self.prepare["payload"]["target"]["version"]="latest"
        self.result(self.prepare,"rejected")
    def test_missing_port(self):
        del self.ports["P006"]
        self.result(self.prepare,"blocked")
    def test_no_scope_leak(self):
        self.prepare["payload"]["scope"]="fictional-other"
        x=self.result(self.prepare,"blocked")
        self.assertNotIn("fictional-other",json.dumps(x["data"]))
        self.assertNotIn("P006",[x[0] for x in self.fx.calls])
    def test_wrong_subject(self):
        self.verify["payload"]["subject"]="fictional-stranger"
        self.result(self.verify,"blocked")
    def test_revocation_mid_review(self):
        def revoke(q,r):
            if q["context"]["phase"]=="after":r["data"]["revoked"]=True
            return r
        self.fx.overrides["P009"]=revoke
        self.result(self.verify,"blocked")
    def test_identity_native_authority_never_accepted(self):
        def f(q,r):r["data"]["authority_granted"]=True;return r
        self.fx.overrides["P008"]=f
        self.result(self.prepare,"blocked")
    def test_policy_native_approval_never_accepted(self):
        def f(q,r):r["data"]["native_action_approved"]=True;return r
        self.fx.overrides["P009"]=f
        self.result(self.prepare,"blocked")
    def test_mismatched_port_scope(self):
        def f(q,r):r["binding"]["scope"]="fictional-other";return r
        self.fx.overrides["P006"]=f
        self.result(self.prepare,"blocked")
    def test_wrong_candidate_digest(self):
        self.prepare["payload"]["target"]["digest"]="f"*64
        self.result(self.prepare,"blocked")
    def test_wrong_candidate_version(self):
        self.prepare["payload"]["target"]["version"]="9.9.9"
        self.result(self.prepare,"blocked")
    def test_changed_candidate_bytes(self):
        def f(q,r):r["data"]["candidate"]["universe_fields"]["title"]="Changed";return r
        self.fx.overrides["P006"]=f
        self.result(self.prepare,"blocked")
    def test_unknown_intent(self):
        self.fx.db["intents"]=[]
        self.result(self.verify,"blocked")
    def test_intent_hash_mismatch(self):
        self.verify["payload"]["intent_sha256"]="0"*64
        self.result(self.verify,"blocked")
    def test_partial_receipts(self):
        self.verify["payload"]["receipt_refs"].pop()
        self.result(self.verify,"blocked")
    def test_duplicate_receipts(self):
        self.verify["payload"]["receipt_refs"][1]=copy.deepcopy(self.verify["payload"]["receipt_refs"][0])
        self.result(self.verify,"blocked")
    def test_wrong_receipt_digest(self):
        self.verify["payload"]["receipt_refs"][0]["digest"]="a"*64
        self.result(self.verify,"blocked")
    def test_forged_receipt_id(self):
        self.verify["payload"]["receipt_refs"][0]["id"]="fictional-forged"
        self.result(self.verify,"blocked")
    def test_expired_receipt(self):
        self.fx.now=self.fx.db["observations"][0]["expires_at"]
        self.result(self.verify,"blocked")
    def test_future_receipt(self):
        self.fx.now=self.fx.db["observations"][0]["issued_at"]-1
        self.result(self.verify,"blocked")
    def test_revoked_receipt(self):
        record=self.fx.db["observations"][0]
        record["revoked"]=True
        self.fx.db["issuer_observations"][0]=copy.deepcopy(record)
        self.verify["payload"]["receipt_refs"][0]["digest"]=fingerprint(record)
        self.result(self.verify,"blocked")
    def test_forged_observation_not_issuer_confirmed(self):
        def f(q,r):r["data"]["receipt"]["decision"]="candidate-review-denied";return r
        self.fx.overrides["documentary-receipt-fixture"]=f
        self.result(self.verify,"blocked")
    def test_wrong_scope_even_if_digest_recomputed(self):
        record=self.fx.db["observations"][0]
        record["intent"]["scope"]="fictional-other"
        self.fx.db["issuer_observations"][0]=copy.deepcopy(record)
        self.verify["payload"]["receipt_refs"][0]["digest"]=fingerprint(record)
        self.result(self.verify,"blocked")
    def test_wrong_version_even_if_digest_recomputed(self):
        record=self.fx.db["observations"][0]
        record["intent"]["target"]["version"]="9.9.9"
        self.fx.db["issuer_observations"][0]=copy.deepcopy(record)
        self.verify["payload"]["receipt_refs"][0]["digest"]=fingerprint(record)
        self.result(self.verify,"blocked")
    def test_diagnostic_ttl(self):
        for i,record in enumerate(self.fx.db["observations"]):
            if record["issuer"]=="konnaxiondiag.capsule-qualification":
                record["expires_at"]=record["issued_at"]+901
                self.fx.db["issuer_observations"][i]=copy.deepcopy(record)
                for ref in self.verify["payload"]["receipt_refs"]:
                    if ref["issuer"]==record["issuer"]:ref["digest"]=fingerprint(record)
        self.result(self.verify,"blocked")
    def test_no_activation_from_build(self):
        self.prepare["payload"]["effect"]="activate"
        self.result(self.prepare,"rejected")
        self.verify["payload"]["effect"]="activate"
        self.verify["payload"]["intent_sha256"]=fingerprint(make_intent(self.verify["payload"]))
        self.result(self.verify,"blocked")
    def test_no_rollback_from_build(self):
        self.prepare["payload"]["effect"]="rollback"
        self.result(self.prepare,"rejected")
    def test_separate_activation_observation(self):
        d=self.result(read("request-separate-activation.json"))["data"]
        self.assertEqual(d["effect"],"activate")
        self.assertFalse(d["activation_performed"])
    def test_separate_upgrade_observation(self):
        d=self.result(read("request-separate-upgrade.json"))["data"]
        self.assertEqual(d["effect"],"upgrade")
        self.assertFalse(d["native_acceptance"])
    def test_separate_rollback_observation(self):
        d=self.result(read("request-separate-rollback.json"))["data"]
        self.assertEqual(d["effect"],"rollback")
        self.assertFalse(d["rollback_performed"])
    def test_same_version_drift(self):
        self.upgrade["payload"]["adapted"]["version"]=self.upgrade["payload"]["base"]["version"]
        self.result(self.upgrade,"rejected")
    def test_old_proposed_version(self):
        self.upgrade["payload"]["proposed"]["version"]="0.0.1"
        self.result(self.upgrade,"rejected")
    def test_missing_clock(self):
        del self.ports["clock-fixture"];self.result(self.verify,"blocked")
    def test_invalid_clock(self):
        self.fx.now=True;self.result(self.verify,"blocked")
    def test_live_mode_rejected(self):
        self.prepare["simulation_only"]=False;self.result(self.prepare,"rejected")
    def test_source_version_rejected(self):
        self.prepare["payload"]["source_version"]="2026-12-22";self.result(self.prepare,"rejected")
    def test_wrong_effect_receipt(self):
        record=self.fx.db["observations"][0]
        record["intent"]["effect"]="activate"
        self.fx.db["issuer_observations"][0]=copy.deepcopy(record)
        self.verify["payload"]["receipt_refs"][0]["digest"]=fingerprint(record)
        self.result(self.verify,"blocked")
    def test_owner_missing(self):
        del self.ports["owner-fixture"];self.result(self.verify,"blocked")
    def test_port_exception(self):
        def f(q,r):raise RuntimeError("private detail")
        self.fx.overrides["P009"]=f
        result=self.result(self.prepare,"blocked")
        self.assertNotIn("private detail",json.dumps(result))
    def test_non_fixture_response(self):
        def f(q,r):r["fixture_only"]=False;return r
        self.fx.overrides["P009"]=f;self.result(self.prepare,"blocked")
    def test_frozen_pin_drift(self):
        with patch.dict(PINS, {"library/upstream/index.json":"0"*64}):
            r=self.result(self.prepare,"blocked")
            self.assertEqual(r["issues"][0]["code"],"frozen-source-drift")
        self.assertFalse(self.fx.calls)
    def test_predecessor_pin_drift(self):
        with patch.dict(DEPS["P006"]["pins"], {"workstreams/platform/native-compiler/contract.json":"0"*64}):
            r=self.result(self.prepare,"blocked")
            self.assertEqual(r["issues"][0]["code"],"predecessor-drift")
        self.assertFalse(self.fx.calls)
    def test_denied_receipt_even_with_recomputed_digest(self):
        record=self.fx.db["observations"][0]
        record["decision"]="candidate-review-denied"
        self.fx.db["issuer_observations"][0]=copy.deepcopy(record)
        self.verify["payload"]["receipt_refs"][0]["digest"]=fingerprint(record)
        self.result(self.verify,"blocked")
    def test_untrusted_native_verified_flag(self):
        def f(q,r):r["data"]["native_verified"]=True;return r
        self.fx.overrides["documentary-receipt-fixture"]=f
        self.result(self.verify,"blocked")
    def test_receipt_forged_without_independent_owner(self):
        self.fx.db["issuer_observations"]=[]
        self.result(self.verify,"blocked")
    def test_receipt_float_time_rejected(self):
        record=self.fx.db["observations"][0]
        record["issued_at"]=float(record["issued_at"])
        self.fx.db["issuer_observations"][0]=copy.deepcopy(record)
        self.verify["payload"]["receipt_refs"][0]["digest"]=fingerprint(record)
        self.result(self.verify,"blocked")
    def test_clock_rechecked_on_replay(self):
        self.result(self.verify)
        self.fx.now=self.fx.db["observations"][0]["expires_at"]
        self.result(self.verify,"blocked")

if __name__=="__main__":unittest.main()
