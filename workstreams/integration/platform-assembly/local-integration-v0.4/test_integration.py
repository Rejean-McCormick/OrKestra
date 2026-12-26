import json,unittest
from pathlib import Path
from copy import deepcopy as cp
import integration as i
class TestSuccessorReview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.actual=i.exercise();cls.scenarios=cls.actual['scenarios']
    def test_expected_evidence(self):
        self.assertEqual(self.actual,i.read(i.HERE/'expected-evidence.json'))
    def test_no_fake_edges(self):
        self.assertEqual((self.actual['original_declared_pairs'],self.actual['original_successful_pairs'],self.actual['original_blocked_pairs']), (65,62,3))
        self.assertEqual(self.actual['proposed_local_graph_pairs'],62)
        self.assertEqual(self.actual['new_real_pairs'],0)
        self.assertFalse(self.actual['successors_admitted'])
    def test_exact_successor_shapes(self):
        for task,removed in [('P007','P021'),('P011','P021'),('P018','P017')]:
            c=i.read(i.HERE/'successors'/i.SLUGS[task]/'contract.json')
            old=i.read(i.ROOT/'workstreams/platform'/i.SLUGS[task]/'contract.json')
            self.assertIn(removed,old['ports']);self.assertNotIn(removed,c['ports'])
            self.assertEqual(c['operations'],old['operations'])
            self.assertIn(removed,c['deferred_native_dependency'])
    def test_independent_receipts(self):
        d=self.scenarios['lifecycle']['result']
        self.assertEqual(d['documentary_parties_checked'],4)
        self.assertTrue(d['expired_receipt_blocks'] and d['missing_document_blocks'] and d['no_kernel_dispatch'])
        self.assertFalse(d['native_acceptance'])
    def test_local_watch_only(self):
        d=self.scenarios['watch']['result']
        self.assertEqual(d['local_suggestions'],1);self.assertTrue(d['no_kernel_dispatch'] and d['revocation_blocks'])
        self.assertEqual(d['native_delivery'],'unsupported-no-watch-profile')
    def test_design_review_bound_to_exact_candidate(self):
        d=self.scenarios['fork']['result']
        for k in ('stale_overlay_blocks','revoked_review_blocks','missing_review_blocks','scope_revocation_blocks','claim_classifier_not_called'):self.assertTrue(d[k])
        self.assertGreater(d['conflicts'],0);self.assertFalse(d['applied'])
    def test_original_modules_still_refuse_incompatible_contracts(self):
        d=i.v3.blocked_contracts(i.v3.Session())
        self.assertEqual(d['P007-P021'],'receipt-unresolved')
        self.assertEqual(d['P011-P021'],'unsupported-no-watch-profile')
        self.assertEqual(d['P018-P017'],'unsupported-result-shape')
if __name__=='__main__':unittest.main(verbosity=2)
