"""Acceptance for the second additive local simulation, never native qualification."""
import json
from pathlib import Path
import unittest
from copy import deepcopy
import integration as i

class AllLocal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.actual=i.exercise()
        cls.scenarios=cls.actual['scenarios']
    def test_deterministic_review_evidence(self):
        expected=json.loads((Path(__file__).parent/'expected-evidence.json').read_text(encoding='utf-8'))
        self.assertEqual(self.actual,expected)
        self.assertEqual(len(self.actual['routed_modules']),24)
        self.assertEqual(len(self.actual['new_modules']),13)
        self.assertEqual(self.actual['release_admission'],'blocked')
        self.assertIs(self.actual['native_effect'],False)
    def test_discovery_and_locale(self):
        result=self.scenarios['discovery']['result']
        self.assertEqual(result['count'],3)
        self.assertTrue(result['revoked_hidden'])
        self.assertIn('citizen-communications',result['exact_id'])
    def test_lifecycle_uses_actual_compiler_without_activation(self):
        self.assertEqual(self.scenarios['lifecycle']['result']['native_handoff_state'],'blocked')
        self.assertTrue(any(x['consumer']=='P007' and x['provider']=='P006' for x in self.actual['phase2_successful_edges']))
    def test_dossier_refresh_and_view_revocation(self):
        r=self.scenarios['dossier_view_refresh']['result']
        self.assertEqual((r['dossier_events'],r['revoked_dossier_events']),(2,1))
        self.assertEqual((r['view_groups'],r['revoked_view_groups']),(1,0))
        self.assertEqual(r['refresh'],'revision-changed')
    def test_semantic_mapping_does_not_supply_truth(self):
        r=self.scenarios['semantic']['result']
        self.assertEqual(r['ambiguous_and_denied'],'NOT_ASSESSED')
        self.assertEqual(r['relation'],'direct-conflict')
        self.assertFalse(r['truth_asserted'])
    def test_fork_conflict_not_applied(self):
        r=self.scenarios['fork']['result'];self.assertGreater(r['conflicts'],0);self.assertFalse(r['applied'])
    def test_orgo_kernel_no_dispatch_or_retry_without_receipt(self):
        r=self.scenarios['delivery']['result']
        self.assertEqual(r['receipt_state'],'unknown');self.assertFalse(r['sent']);self.assertFalse(r['retry_allowed'])
        for edge in [('P020','P021'),('P021','P009'),('P020','P019')]:
            self.assertIn(edge,{(x['consumer'],x['provider']) for x in self.actual['phase2_successful_edges']})
    def test_audit_never_qualifies_native(self):
        r=self.scenarios['observability']['result'];self.assertTrue(r['idempotent']);self.assertFalse(r['live_health']);self.assertFalse(r['logs_are_qualification'])
    def test_export_roundtrip_and_revocation(self):
        r=self.scenarios['offline']['result'];self.assertTrue(r['revocation_blocks_revalidation']);self.assertEqual(r['invalidated_count'],2)
    def test_unknown_route_rejected_before_candidate_execution(self):
        s=i.Session();q=i.req('P023','build_export_plan')
        with self.assertRaises(AssertionError):s.call('P023',q,'P008')
        self.assertEqual(s.trace,[])
    def test_unreviewed_scope_and_stale_pin_fail_closed(self):
        s=i.Session();q=i.E('P001','resolve_revision',{'scope':'fictional-unreviewed',**s.pin},'v02-deny')
        self.assertNotEqual(s.call('P001',q)['status'],'ok')
        s.admit(i.v1.SCOPE)
        q['payload'].update(scope=i.v1.SCOPE,pack_sha256='0'*64)
        self.assertNotEqual(s.call('P001',q)['status'],'ok')
    def test_wrong_byte_pin_refused(self):
        p=next(iter(i.INPUTS));old=i.INPUTS[p]
        try:
            i.INPUTS[p]='0'*64
            with self.assertRaises(AssertionError):i.raw(p)
        finally:i.INPUTS[p]=old

if __name__=='__main__':unittest.main(verbosity=2)
