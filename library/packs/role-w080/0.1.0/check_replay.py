"""Read-only, standard-library validation of synthetic W080 evidence.

This checks a fixed fixture, not physical products, photographs, signatures,
permissions, owner contracts or an execution engine.
"""
from pathlib import Path
from collections import Counter
from datetime import datetime
import copy
import hashlib
import json

PACK = Path(__file__).resolve().parent

def digest(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True, separators=(',', ':'),
                                     ensure_ascii=False).encode()).hexdigest()

def timestamp(s):
    return datetime.fromisoformat(s)

def check(case, revision=None):
    f = case
    tags, bad = f['tags'], f['defect_tag']
    early = [t for t in tags if t != bad]
    a,b,c,d,e,g = (f['steps'][f'step-{n:02d}'] for n in range(1,7))
    sample, passes, finish = (f[k] for k in ('accepted_sample','passing_records','finish_reference'))
    hist = f['request_history'][:revision]
    completed, reasons = [], {}
    def scoped(r):
        return all(r.get(k) == f[k] for k in ('scope','order_id','plan'))
    def img_ok(r, require_current=True):
        path = (PACK / r['path']).resolve()
        return (path.is_relative_to(PACK/'illustrations') and path.suffix == '.png'
                and path.is_file() and r['classification']=='fictional_diagram'
                and hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
                and r['scope']==f['scope'] and r['order_id']==f['order_id']
                and r['tag']==bad and (not require_current or r['plan']==f['plan']))
    def step(n, needs, predicate, reason):
        key=f'step-{n:02d}'
        if not all(f'step-{i:02d}' in completed for i in needs):
            reasons[key]='prerequisite missing'
        elif predicate:
            completed.append(key)
        else:
            reasons[key]=reason
    original=a['original_image']
    step(1,[],len(tags)==len(set(tags)) and bad in tags and bad!='01' and '01' in tags
         and scoped(a) and a['actor']=='quality-inspector' and a['tag']==bad
         and a['held_tags']==a['packing_excluded']==[bad] and img_ok(original)
         and timestamp(a['recorded_at'])==timestamp(original['recorded_at']),
         'incorrect hold or original evidence')
    elapsed=(timestamp(b['signed_at'])-timestamp(a['recorded_at'])).total_seconds()/60
    step(2,[1],scoped(sample) and sample['tag']=='01' and sample['kind']=='sample-only'
         and sample['actor']=='library-coordinator' and sample['result']=='accepted'
         and sample['final_acceptance'] is False
         and Counter(r['tag'] for r in passes)==Counter(t for t in early if t!='01')
         and all(scoped(r) and r['actor']=='quality-inspector' and r['result']=='pass' for r in passes)
         and scoped(b) and b['actor']=='quality-inspector' and b['tags']==early
         and b['sample_sha256']==digest(sample) and b['pass_records_sha256']==digest(passes)
         and b['hold_sha256']==digest(a) and b['fictional_signature'] is True
         and b['packing_only'] is True and elapsed>=0,'invalid earlier packing release')
    repair=c['repair']
    first=hist[0] if hist else None
    def request_ok(r):
        return (scoped(r) and r['actor']=='shop-lead' and r['tag']==bad
                and r['original_image_sha256']==original['sha256']
                and r['repair_sha256']==digest(repair) and img_ok(r['second_image'],False))
    step(3,[1],scoped(c) and c['actor']=='shop-lead' and c['tag']==bad
         and scoped(repair) and repair['actor']=='shop-lead' and repair['tag']==bad
         and repair['status']=='documented-complete' and repair['no_repair_instructions'] is True
         and first is not None and c['initial_request_sha256']==digest(first)
         and request_ok(first),'missing or mismatched initial repair request')
    current=hist[-1] if hist else None
    chain_ok=bool(hist) and all(
        request_ok(r) and r['revision']==i+1 and
        r['supersedes_sha256']==(digest(hist[i-1]) if i else None)
        and (i==0 or timestamp(r['second_image']['recorded_at'])>
             timestamp(hist[i-1]['second_image']['recorded_at']))
        for i,r in enumerate(hist))
    second=current['second_image'] if current else original
    same_spot=(img_ok(second) and second['sha256']!=original['sha256']
               and all(second[k]==original[k] for k in ('tag','corner','angle','scope','order_id','plan')))
    reinspection=(scoped(d) and d['actor']=='quality-inspector' and d['tag']==bad
                  and current is not None and d['request_sha256']==digest(current)
                  and d['original_image_sha256']==original['sha256']
                  and d['replacement_image_sha256']==second['sha256']
                  and scoped(finish) and finish['fictional'] is True
                  and d['finish_ref_sha256']==digest(finish) and d['in_person'] is True
                  and d['finish_finding']=='fictional in-person match'
                  and timestamp(d['recorded_at'])>=timestamp(second['recorded_at']))
    step(4,[3],len(hist)>=2 and chain_ok and same_spot and reinspection,
         'retained history invalid' if not chain_ok else
         'opposite corner or stale/wrong comparison' if not same_spot else
         'current in-person finish finding unavailable or mismatched')
    step(5,[4],scoped(e) and e['actor']=='quality-inspector' and e['tags']==[bad]
         and e['initial_inspection_sha256']==digest(a) and e['reinspection_sha256']==digest(d)
         and e['fictional_signature'] is True and e['packing_only'] is True
         and timestamp(e['signed_at'])>=timestamp(d['recorded_at']),
         'separate dated approval invalid')
    step(6,[2,5],scoped(g) and g['actor']=='shipping-clerk'
         and b['release_id']!=e['release_id']
         and g['release_sha256']==[digest(b),digest(e)] and Counter(b['tags']+e['tags'])==Counter(tags)
         and g['tags']==tags and g['delivery_mode']=='one_complete_delivery'
         and g['final_acceptance']=='pending-library' and g['shipment_executed'] is False
         and timestamp(g['recorded_at'])>=max(timestamp(b['signed_at']),timestamp(e['signed_at'])),
         'duplicate/missing tags, shipment or acceptance boundary violation')
    policy=f['projection_policy']
    projections=[]
    if (scoped(policy) and policy['audience']=='shipping-clerk' and
        policy['rights']=='fixture-only-tag-release' and policy['granted_in_fixture'] is True):
        for n,r in [(2,b),(5,e)]:
            if f'step-{n:02d}' in completed and digest(r) in policy['release_sha256']:
                projections.append({'order_id':f['order_id'],'release_id':r['release_id'],
                                    'tags':r['tags'],'status':'fictional-packing-only'})
    return {'case':f['id'],'completed':completed,'blocked':reasons,
            'earlier_packing_tags':b['tags'] if 'step-02' in completed else [],
            'separate_packing_tags':e['tags'] if 'step-05' in completed else [],
            'packing_wait_minutes':elapsed if 'step-02' in completed else None,
            'same_spot_candidate':same_spot,'retained_request_revisions':len(hist),
            'tag_release_projection':projections,'public_projection':[],
            'final_acceptance':'pending-library','shipment_executed':False,
            'native_effect':False}

def run():
    replay=json.loads((PACK/'replay.json').read_text())
    results=[]; negatives=[]
    for f in replay['cases']:
        expect=f['expected']
        before=check(f,1); after=check(f)
        assert before['completed']==expect['before_recovery'] and list(before['blocked'])==expect['blocked']
        assert before['earlier_packing_tags']==expect['early_tags'] and not before['separate_packing_tags']
        assert len(before['tag_release_projection'])==1
        assert not before['same_spot_candidate']
        assert after['completed']==expect['after_recovery'] and after['same_spot_candidate']
        assert after['earlier_packing_tags']==expect['early_tags'] and after['separate_packing_tags']==expect['separate_tags']
        assert before['packing_wait_minutes']==after['packing_wait_minutes']==expect['packing_wait_minutes']
        assert len(after['tag_release_projection'])==2 and not after['public_projection']
        record={'before':before,'after':after}
        if f['id']=='correction':
            stale=check(f,2); assert stale['completed']==expect['before_recovery']
            assert not stale['same_spot_candidate'] and stale['retained_request_revisions']==2
            record['stale_plan']=stale
        results.append(record)
    f=replay['cases'][0]
    def negative(name, mutate, done, projection_count=None):
        altered=copy.deepcopy(f);mutate(altered);r=check(altered)
        assert r['completed']==[f'step-{n:02d}' for n in done],(name,r)
        if projection_count is not None:assert len(r['tag_release_projection'])==projection_count,(name,r)
        negatives.append({'case':name,'completed':r['completed'],'blocked':r['blocked'],
                          'projected_release_count':len(r['tag_release_projection'])})
    def field(step,key,value):
        return lambda x:x['steps'][f'step-{step:02d}'].__setitem__(key,value)
    negative('hold includes another tag',field(1,'held_tags',['17','18']),[])
    negative('original image bytes mismatch',lambda x:x['steps']['step-01']['original_image'].__setitem__('sha256','0'*64),[])
    negative('duplicate passing tag',lambda x:x['passing_records'].append(x['passing_records'][0]),[1,3,4,5],1)
    negative('sample cannot confer final acceptance',lambda x:x['accepted_sample'].__setitem__('final_acceptance',True),[1,3,4,5],1)
    negative('initial repair request wrong scope',lambda x:x['steps']['step-03']['repair'].__setitem__('scope','fiction-b'),[1,2],1)
    negative('history erased',lambda x:x['request_history'].pop(0),[1,2],1)
    negative('request history link corrupt',lambda x:x['request_history'][-1].__setitem__('supersedes_sha256','0'*64),[1,2,3],1)
    negative('replacement image wrong tag',lambda x:x['request_history'][-1]['second_image'].__setitem__('tag','18'),[1,2,3],1)
    negative('replacement image wrong scope',lambda x:x['request_history'][-1]['second_image'].__setitem__('scope','fiction-b'),[1,2,3],1)
    negative('replacement image wrong plan',lambda x:x['request_history'][-1]['second_image'].__setitem__('plan','A'),[1,2,3],1)
    negative('replacement image bytes mismatch',lambda x:x['request_history'][-1]['second_image'].__setitem__('sha256','f'*64),[1,2,3],1)
    negative('no in-person finding',field(4,'in_person',False),[1,2,3],1)
    negative('finish sample changed',lambda x:x['finish_reference'].__setitem__('label','unapproved sample'),[1,2,3],1)
    negative('separate release signed against old plan',field(5,'plan','A'),[1,2,3,4],1)
    negative('separate release expands to cleared tag',field(5,'tags',['17','18']),[1,2,3,4],1)
    negative('separate release predates finding',field(5,'signed_at','2026-12-01T09:01:00'),[1,2,3,4],1)
    negative('shipping duplicate tag',field(6,'tags',f['tags']+['17']),[1,2,3,4,5],2)
    negative('shipping omission',field(6,'tags',f['tags'][:-1]),[1,2,3,4,5],2)
    negative('partial delivery',field(6,'delivery_mode','partial'),[1,2,3,4,5],2)
    negative('fabricated final acceptance',field(6,'final_acceptance','accepted'),[1,2,3,4,5],2)
    negative('scope isolation',lambda x:x['projection_policy'].__setitem__('scope','fiction-b'),list(range(1,7)),0)
    negative('rights denial',lambda x:x['projection_policy'].__setitem__('granted_in_fixture',False),list(range(1,7)),0)
    negative('stale early release receipt',lambda x:x['projection_policy']['release_sha256'].__setitem__(0,'0'*64),list(range(1,7)),1)
    return {'classification':'fictional_simulation','scenarios':results,'negative_checks':negatives,
            'negative_count':len(negatives),'native_effect':False,
            'limitation':'Metadata and bytes checked; no real image interpretation, finish inspection, release, signatures or permission validation.'}

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
