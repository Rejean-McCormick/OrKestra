"""P022 positive, negative and adversarial unit tests on fictional data only."""
from pathlib import Path
import sys,json,unittest
from copy import deepcopy
from unittest.mock import patch
from jsonschema import Draft202012Validator
HERE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/"tests"))
import module as m
from fixture_ports import Fixture,DATA,request,fp

def corrupt(f,name,fn):
    orig=f.ports[name]
    def wrap(q):
        r=orig(q);fn(q,r);return r
    f.ports[name]=wrap

class ObservationTests(unittest.TestCase):
    def setUp(self):self.f=Fixture()
    def run_q(self,q=None,f=None,status="ok",code=None):
        q=q or request();f=f or self.f
        before=deepcopy(q);out=m.run(q,f.ports)
        self.assertEqual(q,before)
        self.assertTrue(Draft202012Validator(m.RESULT).is_valid(out),out)
        self.assertEqual(out["status"],status,out)
        self.assertIs(out["simulation_only"],True);self.assertIs(out["native_effect"],False)
        self.assertEqual(out["request_id"],q["request_id"])
        if status=="ok":
            for k,v in {"live_health":None,"native_qualification":"unresolved","authorization_granted":False,"publication_allowed":False,"visibility":"private-fixture"}.items():self.assertEqual(out["data"][k],v)
        else:self.assertEqual(out["data"],{});self.assertTrue(out["issues"])
        if code:self.assertEqual(out["issues"][0]["code"],code)
        return out["data"]
    def test_qualified_evidence_no_live_health(self):
        d=self.run_q();self.assertEqual(d["evidence_status"],"qualified-evidence")
        self.assertEqual(d["diagnostics"][0]["evidence_status"],"qualified-evidence")
        self.assertIsNone(d["live_health"])
    def test_failed_and_blocked_are_distinct(self):
        for i,status in [(1,"failed"),(2,"blocked"),(3,"not-tested")]:
            self.assertEqual(self.run_q(request(indices=(i,)))["evidence_status"],status)
    def test_mixed_aggregate_deterministic(self):
        q=request(indices=(3,0,2,1))
        d=self.run_q(q);self.assertEqual(d["evidence_status"],"failed")
        q["payload"]["targets"].reverse();self.assertEqual(d,self.run_q(q))
    def test_append_chain_and_idempotence(self):
        q=request("append_audit")
        a=self.run_q(q);self.assertEqual(a["revision"],1);self.assertFalse(a["idempotent"])
        b=self.run_q(q);self.assertEqual(a["entry"],b["entry"]);self.assertTrue(b["idempotent"])
        c=self.run_q(request("append_audit",event_id="fictional-event-2"))
        self.assertEqual(c["revision"],2);self.assertEqual(c["entry"]["previous_sha256"],a["entry"]["sha256"])
        d=self.run_q(request("report_validation"));self.assertEqual(d["events"],[a["entry"],c["entry"]]);self.assertFalse(d["logs_are_qualification"])
    def test_event_conflict(self):
        q=request("append_audit");self.run_q(q)
        q["payload"]["event"]["outcome"]="blocked"
        self.run_q(q,status="rejected",code="event-id-conflict")
        self.assertEqual(self.run_q(request("report_validation"))["revision"],1)
    def test_log_not_qualification(self):
        self.run_q(request("append_audit"))
        r=self.run_q(request("report_validation",indices=(3,)))
        self.assertEqual(r["evidence_status"],"not-tested")
        self.assertEqual(len(r["events"]),1);self.assertFalse(r["logs_are_qualification"])
    def test_same_event_id_separate_scope(self):
        a=self.run_q(request("append_audit"));b=self.run_q(request("append_audit",scope="fictional-beta"))
        self.assertEqual(a["revision"],1);self.assertEqual(b["revision"],1)
        self.assertNotEqual(a["entry"]["sha256"],b["entry"]["sha256"])
        ar=self.run_q(request("report_validation"));br=self.run_q(request("report_validation",scope="fictional-beta"))
        self.assertEqual(ar["events"],[a["entry"]]);self.assertEqual(br["events"],[b["entry"]])
    def test_policy_denied_before_reads(self):
        self.f.denied.add("fictional-alpha")
        self.run_q(request("report_validation"),status="blocked",code="policy-unresolved")
        self.assertEqual([x[0] for x in self.f.calls],["fixture-authority"])
    def test_revocation_after_diagnostic(self):
        def revoke(q,r):
            if q["phase"]=="after":r["revoked"]=True
        corrupt(self.f,"fixture-authority",revoke)
        self.run_q(status="blocked",code="policy-unresolved")
    def test_revoked_append_no_write(self):
        corrupt(self.f,"fixture-authority",lambda q,r:r.update(revoked=True) if q["phase"]=="after" else None)
        self.run_q(request("append_audit"),status="blocked",code="policy-unresolved")
        self.assertFalse(any(n=="fixture-store" and q["operation"]=="compare_append" for n,q in self.f.calls))
    def test_epoch_changed_before_disclosure(self):
        corrupt(self.f,"fixture-authority",lambda q,r:r.update(epoch=2) if q["phase"]=="after" else None)
        self.run_q(status="blocked",code="policy-changed")
    def test_clock_regression(self):
        corrupt(self.f,"fixture-authority",lambda q,r:r.update(now=9999) if q["phase"]=="after" else None)
        self.run_q(status="blocked",code="policy-changed")
    def test_expiry_at_boundary(self):
        self.f.config["scopes"]["fictional-alpha"]["now"]=11000
        self.run_q(status="blocked",code="evidence-expired-or-future")
    def test_expiry_during_lookup(self):
        corrupt(self.f,"fixture-authority",lambda q,r:r.update(now=11000) if q["phase"]=="after" else None)
        self.run_q(status="blocked",code="evidence-expired-or-future")
    def test_future_receipt(self):
        self.f.config["scopes"]["fictional-alpha"]["now"]=8999
        self.run_q(status="blocked",code="evidence-expired-or-future")
    def test_wrong_receipt_hash(self):
        q=request();q["payload"]["targets"][0]["receipt"]["sha256"]="0"*64
        self.run_q(q,status="blocked",code="evidence-pin-mismatch")
    def test_wrong_receipt_scope(self):
        corrupt(self.f,"diagnostic-fixture",lambda q,r:r["receipt"].update(scope="fictional-beta"))
        self.run_q(status="blocked",code="evidence-context-mismatch")
    def test_wrong_plan_version(self):
        corrupt(self.f,"diagnostic-fixture",lambda q,r:r["receipt"]["plan"].update(version="9.0.0"))
        self.run_q(status="blocked",code="evidence-context-mismatch")
    def test_wrong_target_version(self):
        corrupt(self.f,"diagnostic-fixture",lambda q,r:r["receipt"]["target"].update(version="9.0.0"))
        self.run_q(status="blocked",code="evidence-context-mismatch")
    def test_wrong_target_digest(self):
        corrupt(self.f,"diagnostic-fixture",lambda q,r:r["receipt"]["target"].update(sha256="0"*64))
        self.run_q(status="blocked",code="evidence-context-mismatch")
    def test_wrong_diagnostic_owner(self):
        corrupt(self.f,"diagnostic-fixture",lambda q,r:r["receipt"].update(owner="kordiag.kor-qualification"))
        self.run_q(status="blocked",code="evidence-context-mismatch")
    def test_wrong_receipt_policy(self):
        corrupt(self.f,"diagnostic-fixture",lambda q,r:r["receipt"].update(epoch=9))
        self.run_q(status="blocked",code="evidence-context-mismatch")
    def test_wrong_source_version(self):
        corrupt(self.f,"diagnostic-fixture",lambda q,r:r["receipt"].update(source_version="2025-01-01"))
        self.run_q(status="blocked",code="fixture-response-invalid")
    def test_self_qualification_rejected(self):
        corrupt(self.f,"diagnostic-fixture",lambda q,r:r["receipt"].update(independent=False))
        self.run_q(status="blocked",code="fixture-response-invalid")
    def test_graph_audit_platform_not_diagnostic(self):
        for owner in ("koa-audit.private-audit","koa-graph.architecture-view","koa-linux-koali.platform-admission"):
            q=request();q["payload"]["targets"][0]["owner"]=owner
            self.run_q(q,status="blocked",code="unsupported-diagnostic-owner")
        self.assertFalse(any(n=="diagnostic-fixture" for n,q in self.f.calls))
    def test_missing_expected_receipt(self):
        corrupt(self.f,"diagnostic-fixture",lambda q,r:(r.pop("receipt"),r.update(state="not-tested")))
        self.run_q(status="blocked",code="diagnostic-unresolved")
    def test_unexpected_receipt(self):
        q=request();q["payload"]["targets"][0]["receipt"]=None
        self.run_q(q,status="blocked",code="diagnostic-unresolved")
    def test_denied_diagnostic(self):
        corrupt(self.f,"diagnostic-fixture",lambda q,r:r.update(allowed=False))
        self.run_q(status="blocked",code="diagnostic-unresolved")
    def test_duplicate_target(self):
        q=request(indices=(0,0));self.run_q(q,status="rejected",code="duplicate-diagnostic-target")
    def test_missing_ports(self):
        for n in self.f.ports:
            f=Fixture();del f.ports[n];q=request("report_validation")
            self.run_q(q,f,status="blocked")
    def test_dependency_wrong_correlation(self):
        corrupt(self.f,"P015",lambda q,r:r.update(request_id="wrong"))
        self.run_q(status="blocked",code="dependency-unresolved")
    def test_policy_redacts_marker(self):
        corrupt(self.f,"P009",lambda q,r:r["data"].update(view={}) if q["operation"]=="authorize_read" else None)
        self.run_q(status="blocked",code="policy-unresolved")
    def test_policy_native_forgery(self):
        corrupt(self.f,"P009",lambda q,r:r["data"].update(native_action_approved=True))
        self.run_q(status="blocked")
    def test_policy_recheck_denies(self):
        first=[True]
        def deny(q,r):
            if not first[0]:r.update(status="blocked",data={},issues=[{"code":"denied","message":"Fictional denied."}])
            first[0]=False
        corrupt(self.f,"P009",deny)
        self.run_q(status="blocked",code="dependency-unresolved")
    def test_cas_conflict_no_native_effect(self):
        original=self.f.ports["fixture-store"]
        def fail(q):
            if q["operation"]=="compare_append":
                return {"echo":q,"fixture_only":True,"status":"conflict"}
            return original(q)
        self.f.ports["fixture-store"]=fail
        self.run_q(request("append_audit"),status="blocked",code="store-conflict")
        self.assertEqual(self.run_q(request("report_validation"))["revision"],0)
    def test_store_real_cas_rejects_stale_revision(self):
        self.run_q(request("append_audit"))
        previous=next(q for name,q in self.f.calls if name=="fixture-store" and q["operation"]=="compare_append")
        result=self.f.store(previous)
        self.assertEqual(result["status"],"conflict")
        self.assertEqual(self.run_q(request("report_validation"))["revision"],1)
    def test_report_scope_pins(self):
        q=request("report_validation",scope="fictional-beta")
        d=self.run_q(q)
        self.assertEqual({k:d[k] for k in ("scope","subject","plan")},{k:q["payload"][k] for k in ("scope","subject","plan")})
    def test_chain_tampering(self):
        self.run_q(request("append_audit"))
        corrupt(self.f,"fixture-store",lambda q,r:r["snapshot"]["entries"][0]["event"].update(outcome="failed") if q["operation"]=="read" else None)
        self.run_q(request("report_validation"),status="blocked",code="store-integrity-mismatch")
    def test_cross_scope_store_forgery(self):
        self.run_q(request("append_audit",scope="fictional-beta"))
        original=self.f.ports["fixture-store"]
        def forged(q):
            echoed=original(q)
            alt=deepcopy(q);c=DATA["scopes"]["fictional-beta"];alt.update(scope="fictional-beta",subject=c["subject"],plan=c["plan"])
            echoed["snapshot"]=original(alt)["snapshot"];return echoed
        self.f.ports["fixture-store"]=forged
        self.run_q(request("report_validation"),status="blocked",code="store-integrity-mismatch")
    def test_scope_spoofed_subject(self):
        q=request();q["payload"]["subject"]="fictional-reader-beta"
        self.run_q(q,status="blocked",code="policy-unresolved")
    def test_request_cannot_include_private_metadata(self):
        q=request("append_audit");q["payload"]["event"]["private_label"]="Fictional hidden record"
        self.run_q(q,status="rejected",code="invalid-payload")
        self.assertEqual(self.f.calls,[])
    def test_request_cannot_assert_approval(self):
        q=request();q["payload"]["allowed"]=True
        self.run_q(q,status="rejected",code="invalid-payload")
    def test_wrong_pins(self):
        original=m.raw
        def broken(path,pin):
            if path.name=="contract.json":raise m.Stop("source-pin-mismatch")
            return original(path,pin)
        with patch.object(m,"raw",broken):self.run_q(status="blocked",code="source-pin-mismatch")
    def test_receipt_integrity_port_forged(self):
        corrupt(self.f,"P015",lambda q,r:r["data"].update(digest="0"*64) if q["operation"]=="verify_digest" else None)
        self.run_q(status="blocked",code="evidence-unresolved")
    def test_result_no_private_exception(self):
        def fail(q):raise RuntimeError("Fictional hidden metadata")
        self.f.ports["P015"]=fail
        out=m.run(request(),self.f.ports)
        self.assertEqual(out["status"],"blocked");self.assertNotIn("hidden metadata",json.dumps(out))
    def test_repeated_read_no_data_write(self):
        r=self.run_q();self.assertEqual(r,self.run_q())
        self.assertFalse(any(n=="fixture-store" for n,q in self.f.calls))
    def test_malformed_and_oversize(self):
        q=request();q["payload"]["targets"]=[];self.run_q(q,status="rejected")
        q=request();q["payload"]["extra"]="x"*70000;self.run_q(q,status="rejected")
    def test_simulation_false_rejected(self):
        q=request();q["simulation_only"]=False;self.run_q(q,status="rejected")
    def test_revalidate_revocation_no_metadata(self):
        self.run_q(request("append_audit"));self.f.revoked.add("fictional-alpha")
        self.run_q(request("report_validation"),status="blocked",code="policy-unresolved")
    def test_fixture_pairs(self):
        for p in sorted((HERE/"fixtures").glob("request-*.json")):
            name=p.name.removeprefix("request-")
            with self.subTest(name=name):
                f=Fixture()
                if name.startswith("report"):m.run(request("append_audit"),f.ports)
                if name.startswith("denied"):f.denied.add("fictional-alpha")
                if name.startswith("expired"):f.config["scopes"]["fictional-alpha"]["now"]=11000
                if name.startswith("missing"):del f.ports["diagnostic-fixture"]
                if name.startswith("repeat"):m.run(request("append_audit"),f.ports)
                q=json.loads(p.read_text(encoding="utf-8"));actual=m.run(q,f.ports)
                expected=json.loads(p.with_name("result-"+name).read_text(encoding="utf-8"))
                self.assertEqual(actual,expected)

if __name__=="__main__":unittest.main()
