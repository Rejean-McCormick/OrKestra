import copy
import json
from pathlib import Path
import sys
import unittest
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT))
from multi_recipe import plan
from orkestra.core import ValidationError

class MultiRecipe(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        baseline=json.loads((ROOT/'examples/assembly-municipal-personal.json').read_text())
        sels=[{'alias':c['scope'],**{k:c[k] for k in ('pack_id','version','pack_sha256','bindings_sha256','recipe')}} for c in baseline['contexts']]
        cls.request={'format':'orkestra.multi-recipe-request/0.1','mode':'simulation','ecosystem_sha256':baseline['ecosystem_sha256'],'contexts':[{'scope':'fictional-work','parameters':baseline['contexts'][0]['parameters'],'selections':sels,'default_selection':sels[0]['alias']},{'scope':'fictional-separate','parameters':baseline['contexts'][1]['parameters'],'selections':[sels[1]],'default_selection':sels[1]['alias']}]}
        cls.result=plan(cls.request)
    def test_two_recipes_one_scope(self):
        c=next(r for r in self.result['contexts'] if r['scope']=='fictional-work')
        self.assertEqual(len(c['model_preview']['selections']),2)
        self.assertEqual(len({r['candidate_world_key'] for r in c['model_preview']['worlds']}),len(c['model_preview']['worlds']))
        self.assertTrue(c['model_preview']['default_world'].startswith('fictional-work--'+self.request['contexts'][0]['default_selection']+'--'))
        self.assertEqual(c['handoff_state'],'blocked')
        self.assertTrue(c['required_unresolved'])
    def test_boundary_and_determinism(self):
        self.assertFalse(self.result['cross_scope_data_access'])
        self.assertFalse(self.result['cross_selection_data_access'])
        self.assertFalse(self.result['native_effect'])
        self.assertEqual(self.result,plan(self.request))
        for c in self.result['contexts']:
            for x in c['model_preview']['worlds']:
                self.assertTrue(x['candidate_world_key'].startswith(c['scope']+'--'))
    def test_duplicate_scope_alias_and_revision_rejected(self):
        q=copy.deepcopy(self.request);q['contexts'].append(q['contexts'][0])
        with self.assertRaises(ValidationError):plan(q)
        q=copy.deepcopy(self.request);q['contexts'][0]['selections'].append(q['contexts'][0]['selections'][0])
        with self.assertRaises(ValidationError):plan(q)
        q=copy.deepcopy(self.request);s=copy.deepcopy(q['contexts'][0]['selections'][0]);s['alias']='conflicting';s['version']='9.9.9';q['contexts'][0]['selections'].append(s)
        with self.assertRaises(ValidationError):plan(q)
    def test_binding_drift(self):
        q=copy.deepcopy(self.request);q['contexts'][0]['selections'][0]['bindings_sha256']='0'*64
        with self.assertRaises(ValidationError):plan(q)
if __name__=='__main__':unittest.main()
