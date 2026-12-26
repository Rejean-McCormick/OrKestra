"""I003 v0.3 local acceptance. No native services or permission grants."""
import json
from pathlib import Path
from copy import deepcopy
import unittest
import integration as i

class InterfaceReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.actual=i.exercise()
        cls.s=cls.actual['scenarios']
    def test_exact_deterministic_evidence(self):
        expected=json.loads((Path(__file__).parent/'expected-evidence.json').read_text(encoding='utf-8'))
        self.assertEqual(self.actual,expected)
        self.assertEqual(len(self.actual['routed_modules']),24)
        self.assertEqual(self.actual['release_admission'],'blocked')
        self.assertFalse(self.actual['native_effect'])
    def test_all_21_dispositions_and_no_pseudo_edges(self):
        new={(r['consumer'],r['provider']) for r in self.actual['new_successful_pairs']}
        gaps={(r['consumer'],r['provider']) for r in self.actual['explicitly_blocked_pairs']}
        actual={(r['consumer'],r['provider']) for r in self.actual['successful_real_edges']}
        self.assertEqual((len(new),len(gaps),len(actual)),(18,3,62))
        self.assertFalse(new&gaps);self.assertFalse(actual&gaps)
        matrix=json.loads((Path(__file__).parent/'INTERFACE-DECISIONS.json').read_text(encoding='utf-8'))
        self.assertEqual({(r['consumer'],r['provider']) for r in matrix['interfaces']},new|gaps)
        self.assertEqual({(r['consumer'],r['provider']) for r in matrix['interfaces'] if r['status']=='local-projection-validated'},new)
    def test_form_ids_against_registry_and_labels_against_translation(self):
        d=self.s['form_and_locale']['result'];self.assertEqual(d['fields'],['language','organization','territory']);self.assertEqual(d['exact_labels'],3)
        self.assertTrue(d['policy_missing_blocks'])
    def test_lifecycle_requires_actual_identity_and_policy(self):
        d=self.s['lifecycle']['result'];self.assertTrue(d['revocation_blocks']);self.assertFalse(d['native_acceptance'])
    def test_personal_view_preserves_scope_and_rechecks_permission(self):
        d=self.s['view']['result'];self.assertEqual((d['destinations'],d['without_handoff_port'],d['after_revocation']),(3,2,0));self.assertFalse(d['route_executed'])
    def test_source_and_dossier_link_and_integrity(self):
        d=self.s['source_subject_claims']['result'];self.assertEqual((d['source_digest_checks'],d['dossier_events']),(2,3));self.assertEqual(d['subject_link'],'same-exact-reference')
    def test_actual_semantic_policy_and_dossier_revocation_hide_claims(self):
        d=self.s['source_subject_claims']['result'];self.assertEqual(d['claim_relation'],'direct-conflict');self.assertEqual(d['denied_relation'],'NOT_ASSESSED');self.assertFalse(d['truth_asserted'])
    def test_fork_candidate_registry_never_auto_applies(self):
        d=self.s['fork']['result'];self.assertEqual(d['registered_versions'],2);self.assertGreater(d['conflicts'],0);self.assertEqual(d['merge_review'],'unresolved');self.assertFalse(d['applied'])
    def test_audit_policy_does_not_qualify(self):
        a=self.s['audit']['result'];self.assertTrue(a['idempotent']);self.assertTrue(a['actual_policy_revoked']);self.assertEqual(a['native_qualification'],'unresolved')
    def test_export_rights_independent_of_pointer_and_policy(self):
        r=self.s['offline']['result'];self.assertTrue(r['rights_revoked_blocks']);self.assertTrue(r['pointer_revoked_blocks']);self.assertFalse(r['activation'])
    def test_three_unsupported_contracts_fail_closed(self):
        r=self.s['blocked_contracts']['result'];self.assertEqual(r['P007-P021'],'receipt-unresolved');self.assertEqual(r['P011-P021'],'unsupported-no-watch-profile');self.assertEqual(r['P018-P017'],'unsupported-result-shape')
    def test_unsupported_routes_rejected_before_call(self):
        s=i.Session()
        for p,c,q in [('P021','P007',i.req('P021','verify_receipt')),('P021','P011',i.req('P021','prepare_envelope')),('P017','P018',i.req('P017','compare'))]:
            with self.assertRaises(AssertionError):s.call(p,q,c)
        self.assertEqual(s.trace,[])
    def test_exact_policy_does_not_create_ambient_grant(self):
        s=i.Session();ident=s.explicit_identity('fictional-review-a')
        p=s.policy_payload(ident,'fictional-exact-ref','a'*64)
        self.assertFalse(s.permitted('P024',p,'not-granted'))
        s.grant(p);self.assertTrue(s.permitted('P024',p,'granted-fixture'))
        wrong=deepcopy(p);wrong['resource_digest']='b'*64;self.assertFalse(s.permitted('P024',wrong,'wrong-digest'))
        wrong=deepcopy(p);wrong['scope']='fictional-review-b';self.assertFalse(s.permitted('P024',wrong,'wrong-scope'))
        s.denied.add(ident['scope']);self.assertFalse(s.permitted('P024',p,'revoked'))
    def test_frozen_prior_byte_drift_refused(self):
        path=next(iter(i.PINS));before=i.PINS[path]
        try:
            i.PINS[path]='0'*64
            with self.assertRaises(AssertionError):i.checked(path)
        finally:i.PINS[path]=before
    def test_no_byte_availability_from_forged_digest(self):
        s=i.Session();scope='fictional-integrity';s.integrity_scopes.add(scope)
        r=i.reference(scope,i.OWNER,'fictional-object',i.VER,'0'*64,'source')
        self.assertFalse(s.verify_content('P014',r,'Fictional nonmatching bytes.'))

if __name__=='__main__':unittest.main(verbosity=2)
