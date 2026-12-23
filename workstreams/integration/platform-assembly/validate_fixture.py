"""Test explicit facade against an existing baseline assembly; scope pins required."""
from pathlib import Path
import hashlib, json, sys, unittest, copy
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from facade import dispatch
class FacadeTest(unittest.TestCase):
    def setUp(self):
        folder=ROOT/'workstreams/platform/composer'
        self.approved={'P004':{n:hashlib.sha256((folder/n).read_bytes()).hexdigest() for n in ('module.py','contract.json')}}
        self.req=json.loads((folder/'fixtures/request-compose.json').read_text())
    def test_assembly(self):
        result=dispatch('P004',self.req,{},self.approved)
        self.assertEqual(result['status'],'ok')
        self.assertFalse(result['data']['plan']['native_effect'])
        self.assertFalse(result['data']['plan']['cross_scope_data_access'])
        wrong=copy.deepcopy(self.req)
        wrong['payload']['assembly']['ecosystem_sha256']='0'*64
        self.assertEqual(dispatch('P004',wrong,{},self.approved)['status'],'rejected')
    def test_hash_and_missing_review(self):
        with self.assertRaises(ValueError):dispatch('P004',self.req,{}, {})
        self.approved['P004']['module.py']='0'*64
        with self.assertRaises(ValueError):dispatch('P004',self.req,{},self.approved)
if __name__=='__main__':unittest.main()
