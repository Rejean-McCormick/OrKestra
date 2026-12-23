"""Rehearse two-scope P009-to-P012 cross-module policy mapping."""
import copy
import json
from pathlib import Path
import sys
import unittest
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT))
from scoped_view import project
from orkestra.core import schema

class ScopedViewTest(unittest.TestCase):
    def setUp(self):
        m=json.loads((HERE/'reviewed-module-manifest.json').read_text())
        self.approved={r['task_id']:{n:r['files'][n] for n in ('module.py','contract.json')} for r in m['workstreams'] if r['task_id'] in ('P009','P012')}
        self.request=json.loads((ROOT/'workstreams/platform/personal-view/fixtures/request-build_view.json').read_text())
        q=self.request['payload']
        q['scopes']=['one','school']
        q['destinations'].append({'id':'m1','scope':'school','label':'Course','owner_ref':'school-owner','return_point':'private-draft'})
        self.inventory={(r['scope'],r['id']):{'route':copy.deepcopy(r),'version':'0.1.0'} for r in q['destinations']}
        self.grants={('one','m1'):True,('school','m1'):True}
        self.expired=False
        self.bad_version=False
        self.redacted=False
        self.calls=[]
    def receipt(self,q):
        self.calls.append(copy.deepcopy(q))
        allowed=self.grants.get((q['scope'],q['resource']),False)
        return {'fixture_only':True,**q,'allowed':allowed,'revoked':not allowed,'expires':100 if self.expired else 200,'version':'9.9.9' if self.bad_version else q['version'],'allowed_fields':['id','scope','label'] if self.redacted else ['id','scope','label','owner_ref','return_point']}
    def run_fixture(self,request=None,subject='reader'):
        r=project(self.request if request is None else request,approved=self.approved,inventory=self.inventory,receipt_port=self.receipt,now=100,subject=subject)
        schema('workstream-result',r);self.assertFalse(r['native_effect']);self.assertTrue(r['simulation_only'])
        return r
    def test_distinct_scope_and_owner_route(self):
        r=self.run_fixture()
        self.assertEqual(r['status'],'ok')
        self.assertEqual([x['scope'] for x in r['data']['groups']],['one','school'])
        self.assertEqual([x['destinations'][0]['return_point'] for x in r['data']['groups']],['home','private-draft'])
        self.assertFalse(r['data']['route_executed'])
        self.assertEqual({(q['scope'],q['resource'],q['version'],q['operation']) for q in self.calls},{('one','m1','0.1.0','authorize_read'),('school','m1','0.1.0','authorize_read')})
    def test_revoke_rechecked_before_render(self):
        self.assertEqual(len(self.run_fixture()['data']['groups']),2)
        self.grants['school','m1']=False
        r=self.run_fixture()
        self.assertEqual([x['scope'] for x in r['data']['groups']],['one'])
        self.assertNotIn('private-draft',json.dumps(r))
    def test_expired_wrong_version_and_redacted_route(self):
        for flag in ('expired','bad_version','redacted'):
            with self.subTest(flag=flag):
                setattr(self,flag,True)
                self.assertEqual(self.run_fixture()['data']['groups'],[])
                setattr(self,flag,False)
    def test_forged_metadata_and_duplicate_id(self):
        q=copy.deepcopy(self.request);q['payload']['destinations'][0]['return_point']='forged-draft'
        r=self.run_fixture(q)
        self.assertNotIn('forged-draft',json.dumps(r));self.assertEqual([g['scope'] for g in r['data']['groups']],['school'])
        q=copy.deepcopy(self.request);q['payload']['destinations'].append({**q['payload']['destinations'][0],'label':'forged-label'})
        r=self.run_fixture(q)
        self.assertNotIn('forged-label',json.dumps(r));self.assertEqual([g['scope'] for g in r['data']['groups']],['school'])
    def test_subject_not_request_authority(self):
        r=self.run_fixture(subject='other')
        self.assertEqual(r['data']['groups'],[])
        self.assertEqual(self.calls,[])
    def test_filter_context(self):
        q=copy.deepcopy(self.request);q['operation']='filter_context';q['payload']['target_scope']='one'
        r=self.run_fixture(q)
        self.assertEqual([g['scope'] for g in r['data']['groups']],['one'])
        self.assertNotIn('private-draft',json.dumps(r))
if __name__=='__main__': unittest.main()
