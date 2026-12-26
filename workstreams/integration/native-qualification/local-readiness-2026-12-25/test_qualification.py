import unittest,json
import qualification as q
class Readiness(unittest.TestCase):
    def test_exact_review(self):
        self.assertEqual(q.exercise(),json.loads((q.HERE/'readiness.json').read_text(encoding='utf-8')))
    def test_blocked_owner_authority(self):
        d=q.exercise();self.assertEqual(len(d['owners']),9);self.assertFalse(d['native_effect'])
        self.assertEqual(d['native_operations_attempted'],0)
        for x in d['owners']:
            for k in ('native_contract','owner_contract_version','owner_contract_digest','permission_receipt','independent_qualification_receipt'):self.assertIsNone(x[k])
            self.assertIn(x['status'],('blocked','disabled-external-only'))
    def test_no_release(self):
        self.assertEqual(q.exercise()['release_admission'],'blocked')
if __name__=='__main__':unittest.main(verbosity=2)
