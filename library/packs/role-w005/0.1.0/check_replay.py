"""W005 fixture comparison checker. Not a procurement system or permission service."""
import copy
import hashlib
import json
import unittest
from datetime import date
from pathlib import Path

ROOT=Path(__file__).parent
PACK=json.loads((ROOT/'pack.json').read_text())
REPLAY=json.loads((ROOT/'replay.json').read_text())
SCENARIOS={s['id']:s for s in PACK['models'][0]['scenarios']}
MAPPING={s['local_step']:s for s in REPLAY['decision_mapping']}


def digest(v):
    """Local deterministic JSON hash, not a native canonical-signature format."""
    return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()


def iso_date(s):
    try:
        return date.fromisoformat(s)
    except (TypeError,ValueError):
        return None


def inspect(f,recovered=False):
    """Verify authored exercise evidence and compute the homeowner-private grid."""
    scenario=SCENARIOS[f['scenario']]
    ev=f['evidence']; recovery=f['interruption']['recovery_evidence']
    scope,case=f['scope'],f['case_ref']
    current,prior=f['current_drawing'],f['prior_drawing']
    ref=lambda n:f'{case}:{n}'
    done=set(); grid=None; computed=None

    def envelope(e,n,actor,version,guard):
        return (e.get('fictional') is True and e.get('scope')==scope and e.get('case_ref')==case
                and e.get('ref')==ref(n) and e.get('actor')==actor and e.get('version')==version
                and (not guard or e.get('guard_reviewed') is True) and isinstance(e.get('payload'),dict))

    def drawing_ok(d):
        lines=d.get('lines',[])
        if not lines or d.get('revision') not in {'v1','v2'} or not iso_date(d.get('date')):
            return False
        filename=f"drawing-{scenario['id']}-{d['revision']}.txt"
        if d.get('file')!=filename or d.get('drawing_ref')!=ref('drawing-'+d['revision']):
            return False
        if len({q['line_id'] for q in lines})!=len(lines) or any(q['detail_kind'] not in {'finish','responsibility','none'} for q in lines):
            return False
        expected=(f"FICTIONAL CONCEPT SKETCH — {f['title']}\nDrawing revision: {d['revision']}\nDrawing date: {d['date']}\nConcept only, no dimensions or construction directions.\n"
                  +''.join(f"{q['line_id']} | [{q['description']}] | clarify: {q['detail_kind']}\n" for q in lines)).encode()
        path=ROOT/filename
        return path.is_file() and path.read_bytes()==expected and hashlib.sha256(expected).hexdigest()==d.get('sha256')

    def reply_ok(p,d,firm,version,state):
        if not (drawing_ok(d) and iso_date(p.get('reply_date')) and iso_date(p['reply_date'])>=iso_date(d['date'])
                and p.get('drawing_ref')==d['drawing_ref'] and p.get('drawing_date')==d['date'] and p.get('drawing_sha256')==d['sha256']
                and p.get('firm')==firm and p.get('reply_revision')==version and p.get('state')==state and isinstance(p.get('rows'),list)):
            return False
        ids=[q['line_id'] for q in d['lines']]
        rows=p['rows']
        if len(rows)!=len(ids) or {x.get('line_id') for x in rows}!=set(ids):
            return False
        for q in rows:
            kind=next(x['detail_kind'] for x in d['lines'] if x['line_id']==q['line_id'])
            status,detail=q.get('status'),q.get('detail')
            if set(q)!={'line_id','status','detail'} or status not in {'included','excluded','unclear'} or not isinstance(detail,str) or not detail.strip():
                return False
            if kind=='none' and detail!='not-applicable':
                return False
            if kind!='none' and status=='included' and detail=='not-applicable':
                return False
            if kind=='responsibility' and detail=='not-applicable':
                return False
            if status=='unclear' and detail!='unspecified' and kind!='none':
                return False
        return True

    def comparison(a,b):
        ar={q['line_id']:q for q in a['rows']};br={q['line_id']:q for q in b['rows']}
        rows=[]
        for q in current['lines']:
            x,y=ar[q['line_id']],br[q['line_id']]
            unclear=any(z['status']=='unclear' or (q['detail_kind']!='none' and z['detail']=='unspecified') for z in (x,y))
            difference=((x['status']!=y['status'] and 'unclear' not in (x['status'],y['status']))
                        or (x['detail']!=y['detail'] and 'unspecified' not in (x['detail'],y['detail']) and 'not-applicable' not in (x['detail'],y['detail'])))
            rows.append(dict(line_id=q['line_id'],description=q['description'],first_status=x['status'],first_detail=x['detail'],second_status=y['status'],second_detail=y['detail'],clarification_needed=unclear,explicit_difference=difference))
        return dict(drawing_sha256=current['sha256'],first_reply_ref=ref('recovery'),second_reply_ref=ref('step-03'),first_reply_sha256=digest(a),second_reply_sha256=digest(b),rows=rows)

    for t in scenario['steps']:
        name=t['id'];e=ev.get(name,{})
        if not set(t['needs'])<=done or not envelope(e,name,t['role'],1,MAPPING[name]['source_guard']):
            continue
        p=e['payload'];ok=False
        if name=='step-01':
            ok=p.get('drawing')==current and current.get('revision')=='v2' and drawing_ok(current)
        elif name=='step-02':
            state='superseded-drawing' if f['interruption_kind']=='stale-drawing' else 'withdrawn'
            ok=reply_ok(p,prior,'first-contractor',1,state) and p.get('supersedes') is None
            if state=='superseded-drawing':
                ok=ok and prior['sha256']!=current['sha256']
            else:
                ok=ok and prior==current
        elif name=='step-03':
            ok=reply_ok(p,current,'second-contractor',1,'current') and p.get('supersedes') is None
        elif name=='step-04':
            old=ev['step-02']['payload'];second=ev['step-03']['payload']
            if (recovered and envelope(recovery,'recovery','first-contractor',2,True)
                    and f['interruption'].get('line_review_repeated') is True
                    and reply_ok(recovery['payload'],current,'first-contractor',2,'current')
                    and recovery['payload'].get('supersedes')==ref('step-02')
                    and iso_date(recovery['payload']['reply_date'])>iso_date(old['reply_date'])):
                computed=comparison(recovery['payload'],second)
                ok=p==computed
        elif name=='step-05':
            ok=(computed is not None and p.get('grid_ref')==ref('step-04') and p.get('grid_sha256')==digest(computed)
                and p.get('reviewed_every_line') is True and 'purchase_decision' in p and p['purchase_decision'] is None)
            if ok:grid=computed
        if ok:done.add(name)
    return {'completed':sorted(done),'blocked':sorted(set(MAPPING)-done),
            'homeowner_private_grid':grid,
            'clarification_count':sum(row['clarification_needed'] for row in grid['rows']) if grid else None,
            'public_projection':None,'purchase_decision':None,'native_release_authorized':False,'native_effect':False}


def fixture_view(f,*,audience,scope,case,fixture_access,recovered=False):
    """Project only case-specific examples; real access must be enforced by owner."""
    if scope!=f['scope'] or case!=f['case_ref'] or fixture_access!='allow_this_fixture_only':
        return None
    checked=inspect(f,recovered)
    if audience=='homeowner':
        return checked['homeowner_private_grid']
    if audience=='first-contractor' and 'step-02' in checked['completed']:
        own=f['interruption']['recovery_evidence']['payload'] if 'step-04' in checked['completed'] else f['evidence']['step-02']['payload']
    elif audience=='second-contractor' and 'step-03' in checked['completed']:
        own=f['evidence']['step-03']['payload']
    else:
        return None
    return {'common_drawing':copy.deepcopy(f['current_drawing']),'own_reply':copy.deepcopy(own)}


class ReplayTests(unittest.TestCase):
    def test_source_mapping(self):
        self.assertEqual(set(SCENARIOS),{f['scenario'] for f in REPLAY['scenarios']})
        for s in SCENARIOS.values():
            self.assertEqual([t['id'] for t in s['steps']],list(MAPPING))
            roles={r['id']:r['title'] for r in PACK['models'][0]['roles']}
            for t in s['steps']:
                m=MAPPING[t['id']]
                self.assertEqual((t['pattern_ref'],roles[t['role']],t['needs']),('pattern:'+m['pattern'],m['actor'],m['needs']))
            self.assertEqual(s['interruption']['before'],'step-04')
            self.assertEqual(s['interruption']['owner'],'first-contractor')

    def test_recovery_and_clarifications(self):
        for f in REPLAY['scenarios']:
            before,after=inspect(f),inspect(f,True)
            for k,v in f['expected_before_recovery'].items():self.assertEqual(before[k],v)
            for k,v in f['expected_after_recovery'].items():self.assertEqual(after[k],v)
            self.assertIsNone(before['clarification_count'])
            self.assertEqual(after['clarification_count'],f['expected_clarification_count'])
            self.assertTrue(any(x['explicit_difference'] for x in after['homeowner_private_grid']['rows']))
            self.assertFalse(after['native_release_authorized'])
            self.assertIsNone(after['purchase_decision'])

    def test_independent_replies_retained(self):
        for f in REPLAY['scenarios']:
            for n,retained in [('step-02','step-03'),('step-03','step-02')]:
                bad=copy.deepcopy(f);del bad['evidence'][n]
                self.assertEqual(inspect(bad,True)['completed'],['step-01',retained])

    def test_scope_actor_version_guard(self):
        for f in REPLAY['scenarios']:
            for n,m in MAPPING.items():
                for key,val in [('scope','wrong'),('case_ref','wrong'),('actor','wrong'),('version',0),('ref','wrong'),('fictional',False)]:
                    bad=copy.deepcopy(f);bad['evidence'][n][key]=val
                    self.assertIn(n,inspect(bad,True)['blocked'])
                if m['source_guard']:
                    bad=copy.deepcopy(f);bad['evidence'][n]['guard_reviewed']=False
                    self.assertIn(n,inspect(bad,True)['blocked'])

    def test_reject_stale_or_withdrawn_recovery(self):
        for f in REPLAY['scenarios']:
            for key,val in [('drawing_sha256','0'*64),('drawing_ref','old'),('drawing_date','2020-01-01'),('state','withdrawn'),('supersedes','wrong'),('reply_revision',1),('reply_date','2020-01-01')]:
                bad=copy.deepcopy(f);bad['interruption']['recovery_evidence']['payload'][key]=val
                self.assertEqual(inspect(bad,True)['blocked'],['step-04','step-05'])
            for key,val in [('scope','wrong'),('actor','second-contractor'),('version',1),('guard_reviewed',False)]:
                bad=copy.deepcopy(f);bad['interruption']['recovery_evidence'][key]=val
                self.assertEqual(inspect(bad,True)['blocked'],['step-04','step-05'])

    def test_missing_duplicate_or_mislabeled_line(self):
        for f in REPLAY['scenarios']:
            for which in ('missing','duplicate','wrong-id','bad-status'):
                bad=copy.deepcopy(f);rows=bad['evidence']['step-03']['payload']['rows']
                if which=='missing':rows.pop()
                elif which=='duplicate':rows[-1]=copy.deepcopy(rows[0])
                elif which=='wrong-id':rows[-1]['line_id']='X'
                else:rows[0]['status']='selected'
                self.assertEqual(inspect(bad,True)['completed'],['step-01','step-02'])

    def test_grid_and_review_source_integrity(self):
        for f in REPLAY['scenarios']:
            bad=copy.deepcopy(f);bad['evidence']['step-04']['payload']['rows'][0]['first_status']='excluded'
            self.assertIn('step-04',inspect(bad,True)['blocked'])
            bad=copy.deepcopy(f);bad['evidence']['step-05']['payload']['grid_sha256']='0'*64
            self.assertIn('step-05',inspect(bad,True)['blocked'])
            bad=copy.deepcopy(f);bad['evidence']['step-05']['payload']['purchase_decision']='selected'
            self.assertIn('step-05',inspect(bad,True)['blocked'])
            bad=copy.deepcopy(f);bad['current_drawing']['sha256']='0'*64
            self.assertEqual(inspect(bad,True)['completed'],[])

    def test_private_firm_projections_and_denial(self):
        for f in REPLAY['scenarios']:
            args={'scope':f['scope'],'case':f['case_ref'],'fixture_access':'allow_this_fixture_only','recovered':True}
            first=fixture_view(f,audience='first-contractor',**args);second=fixture_view(f,audience='second-contractor',**args)
            self.assertIn('FICTIONAL-PRIVATE-TERMS-first-contractor',json.dumps(first))
            self.assertNotIn('FICTIONAL-PRIVATE-TERMS-second-contractor',json.dumps(first))
            self.assertIn('FICTIONAL-PRIVATE-TERMS-second-contractor',json.dumps(second))
            self.assertNotIn('FICTIONAL-PRIVATE-TERMS-first-contractor',json.dumps(second))
            self.assertNotIn('FICTIONAL-PRIVATE-TERMS',json.dumps(fixture_view(f,audience='homeowner',**args)))
            self.assertIsNone(fixture_view(f,audience='public',**args))
            self.assertIsNone(fixture_view(f,audience='first-contractor',**{**args,'scope':'wrong'}))
            self.assertIsNone(fixture_view(f,audience='first-contractor',**{**args,'fixture_access':'denied'}))

    def test_context_reuse_and_metric_not_difference(self):
        a,b,c=REPLAY['scenarios']
        bad=copy.deepcopy(a);bad['interruption']['recovery_evidence']=copy.deepcopy(b['interruption']['recovery_evidence'])
        self.assertEqual(inspect(bad,True)['blocked'],['step-04','step-05'])
        grid=inspect(c,True)['homeowner_private_grid']
        self.assertTrue(any(q['explicit_difference'] for q in grid['rows']))
        self.assertEqual(inspect(c,True)['clarification_count'],0)


if __name__=='__main__':
    unittest.main(verbosity=2)
