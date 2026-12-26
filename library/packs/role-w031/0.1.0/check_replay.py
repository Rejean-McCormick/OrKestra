"""Finite, offline fictional notice evidence assertions; no publisher or authority engine."""
import json, hashlib
from datetime import datetime,date
from pathlib import Path
from copy import deepcopy
ROOT=Path(__file__).parent
FIELDS={'programme','regions','weekday','start_date','hours','wording'}
STEPS=[f'step-{i:02d}' for i in range(1,7)]
NEEDS=[[],[0],[0],[1,2],[3],[4]]
ACTORS=['cabinet-minister','programme-analyst','web-editor','programme-analyst','cabinet-minister','web-editor']
PATTERNS=['M03','M38','M09','M24','M35','M48']
GUARDS=[False,True,False,False,True,True]
BROAD={'Saturday service everywhere.','Saturday service at all locations.'}
SAFE_NONNOTICE={'Fictional programme directory.','Fictional opening information for weekday services.'}

def pin(o):return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def text_pin(t):return hashlib.sha256(t.encode()).hexdigest()
def at(o):return datetime.fromisoformat(o['at'])
def record(o,scope,actor):
    return o.get('fictional') is True and o.get('scope')==scope and o.get('actor')==actor and o.get('actual_effect') is False and at(o).tzinfo is not None
def text_for(o):
    return f"{o['programme']}: Saturday service only in {' and '.join(o['regions'])}. Starts {o['start_date']}. Hours {o['hours']}."
def public_payload(o):
    return (isinstance(o,dict) and set(o)==FIELDS and isinstance(o['regions'],list) and 1<=len(o['regions'])<=2 and len(set(o['regions']))==len(o['regions']) and all(isinstance(x,str) and x for x in o['regions']) and o['weekday']=='Saturday' and date.fromisoformat(o['start_date']).weekday()==5 and o['wording']==text_for(o))
def project(req,scope,body):
    if req.get('intended_scope')!=scope or req.get('actual_publish') is not False or set(req.get('requested_fields',[]))!=FIELDS or len(req['requested_fields'])!=len(FIELDS) or not public_payload(body):return None
    return {k:body[k] for k in sorted(FIELDS)}
def source_valid(s,scope,locations):
    if not isinstance(s.get('regions'),list) or len(s['regions'])!=2:return False
    passage=f"FICTIONAL decision: {s['programme']}. Saturday service only in {s['regions'][0]} and {s['regions'][1]}; from {s['start_date']}, {s['hours']}."
    return (s['fictional'] is True and s['scope']==scope and s['synthetic_approved'] is True and s['actual_approval'] is False and len(s['regions'])==2 and len(set(s['regions']))==2 and set(s['regions'])<set(locations) and len(set(locations))>=3 and s['weekday']=='Saturday' and date.fromisoformat(s['start_date']).weekday()==5 and date.fromisoformat(s['dated_on'])<date.fromisoformat(s['start_date']) and s['source_passage']==passage and s['source_sha256']==text_pin(passage))
def payload_matches(body,src,regions):
    return public_payload(body) and body['regions']==regions and all(body[k]==src[k] for k in ['programme','weekday','start_date','hours'])
def preview_valid(p,src,entry,regions):
    return p['page_id']==entry['page_id'] and p['route']==entry['route'] and bool(p['version']) and p['decision_sha256']==pin(src) and payload_matches(p['payload'],src,regions) and p['payload_sha256']==pin(p['payload']) and p['text_sha256']==text_pin(p['payload']['wording'])
def manifest(ps):return [{k:p[k] for k in ('page_id','route','version','payload_sha256','text_sha256','decision_sha256')} for p in ps]
def exact_readback(row,p):
    return row=={'page_id':p['page_id'],'route':p['route'],'public_text':p['payload']['wording'],'payload':p['payload'],'version':p['version'],'available':True}
def count_broad(pages,expected_routes,source):
    """Only defined for full fictional directory with known literal templates.
    Unreviewed natural language (including novel paraphrases) is unknown, never zero.
    Count unique pages, not number of occurrences or scheduled jobs.
    """
    if sorted(x['route'] for x in pages)!=sorted(expected_routes) or len(set(expected_routes))!=len(expected_routes) or len({x['page_id'] for x in pages})!=len(pages):return None
    count=0
    for row in pages:
        if not row.get('available') or set(row)!={'page_id','route','public_text','payload','version','available'}:return None
        if row['public_text'] in BROAD:
            count+=1
        elif row['public_text'] in SAFE_NONNOTICE and row['payload'] is None:pass
        elif public_payload(row['payload']) and row['public_text']==row['payload']['wording'] and set(row['payload']['regions'])<=set(source['regions']) and all(row['payload'][k]==source[k] for k in ('programme','weekday','start_date','hours')):pass
        else:return None
    return count

def evaluate(f,recovered=False):
    scope=f['scope']; initial=f['initial']; hist=initial['source_history']
    src=max(hist,key=lambda s:s['dated_on']); old=hist[0]
    ev=f['evidence']; brief,check,inventory,draft,approval,release=[ev[s] for s in STEPS]
    if recovered:check=f['source_check_after']
    req=f['projection_request_after'] if recovered else f['projection_request']
    recovery=f['recovery_after'] if recovered else f['recovery_before']
    entries=inventory['entries']; routes=inventory['directory_routes']; previews=draft['previews']
    vals=[False]*6
    vals[0]=(all(source_valid(x,scope,f['territory_locations']) for x in hist) and len({x['version'] for x in hist})==len(hist) and len({x['decision_ref'] for x in hist})==1 and len({x['dated_on'] for x in hist})==len(hist) and initial['selected_source_sha256']==pin(src) and record(brief,scope,ACTORS[0]) and brief['decision_ref']==src['decision_ref'] and brief['source_sha256']==pin(src) and brief['scope_regions']==src['regions'] and all(brief[k]==src[k] for k in ['weekday','start_date','hours']) and at(brief).date()>=date.fromisoformat(src['dated_on']))
    vals[1]=(record(check,scope,ACTORS[1]) and check['source']==src and check['decision_sha256']==pin(src) and check['guard_reviewed'] is True and at(check)>=at(brief))
    vals[2]=(record(inventory,scope,ACTORS[2]) and inventory['initial_sha256']==pin(initial['pages']) and len(entries)==len(routes)==len(initial['pages'])==5 and len(set(routes))==5 and [e['route'] for e in entries]==routes==[pg['route'] for pg in initial['pages']] and [e['page_id'] for e in entries]==['programme','region-a','region-b','home','unrelated']==[pg['page_id'] for pg in initial['pages']] and [e['kind'] for e in entries]==['notice','notice','notice','homepage','unrelated'] and [e['regions'] for e in entries]==[src['regions'],[src['regions'][0]],[src['regions'][1]],[],[]] and all(e['assigned_editor']=='web-editor' for e in entries) and inventory['scheduled_jobs']==[initial['job']] and at(inventory)>=at(brief))
    vals[3]=(record(draft,scope,ACTORS[3]) and draft['decision_sha256']==pin(src) and draft['inventory_sha256']==pin(inventory) and draft['source_check_sha256']==pin(check) and len(previews)==3 and all(preview_valid(p,src,e,e['regions']) for p,e in zip(previews,entries[:3])) and at(draft)>=max(at(check),at(inventory)))
    vals[4]=(record(approval,scope,ACTORS[4]) and approval['decision_sha256']==pin(src) and approval['draft_sha256']==pin(draft) and approval['manifest']==manifest(previews) and approval['scope_regions']==src['regions'] and approval['approved_start_date']==src['start_date'] and approval['guard_reviewed'] is True and approval['synthetic_approval'] is True and approval['actual_approval'] is False and approval['actual_publication_authorized'] is False and at(approval)>=at(draft))
    job=initial['job']; rep=recovery['replacement']; review=recovery['replacement_review']
    repeat_ok=(record(recovery,scope,ACTORS[2]) and recovery['original_job_sha256']==pin(job) and recovery['removed_job_ids']==[job['job_id']] and recovery['jobs_after']==[{**job,'active':False}] and recovery['reviewed_repeat_search'] is True and at(recovery)>=at(approval))
    if len(release['pages'])!=5:home_ok=False
    elif recovery['homepage_action']=='withdraw':
        home_ok=rep is None and review is None and release['pages'][3]=={**initial['pages'][3],'public_text':'Fictional programme directory.','version':'withdrawn'}
    elif recovery['homepage_action']=='replace-reviewed':
        home_ok=(isinstance(rep,dict) and isinstance(review,dict) and preview_valid(rep,src,entries[3],src['regions']) and record(review,scope,ACTORS[4]) and review['decision_sha256']==pin(src) and review['manifest']==manifest([rep]) and review['guard_reviewed'] is True and review['synthetic_approval'] is True and review['actual_approval'] is False and at(approval)<=at(review)<=at(recovery) and exact_readback(release['pages'][3],rep))
    else:home_ok=False
    metric=count_broad(release['pages'],routes,src)
    if len(previews)!=3 or len(release['pages'])!=5:readback_ok=False
    else:readback_ok=all(exact_readback(x,y) for x,y in zip(release['pages'][:3],previews)) and release['pages'][4]==initial['pages'][4]
    # Release only when all exact candidate checks and independent review pass.
    vals[5]=(record(release,scope,ACTORS[2]) and record(req,scope,ACTORS[2]) and req['approval_sha256']==pin(approval) and all(project(req,scope,p['payload'])==p['payload'] for p in previews) and release['approval_sha256']==pin(approval) and release['decision_sha256']==pin(src) and release['request_sha256']==pin(req) and release['recovery_sha256']==pin(recovery) and repeat_ok and home_ok and readback_ok and release['directory_opened_routes']==routes and release['guard_reviewed'] is True and release['synthetic_release'] is True and release['actual_publish'] is False and at(approval)<=at(req)<=at(release) and at(recovery)<=at(release) and metric==0)
    completed=set()
    for j,step in enumerate(STEPS):
        if vals[j] and all(STEPS[k] in completed for k in NEEDS[j]):completed.add(step)
    return {'completed':sorted(completed),'blocked':sorted(set(STEPS)-completed),'remaining_broad_pages':metric if STEPS[5] in completed else None,'native_effect':False}

def main():
    p=json.loads((ROOT/'pack.json').read_text());r=json.loads((ROOT/'replay.json').read_text())
    assert r['workflow_ref']=='workflow:W031' and r['success_measure']=='Count public pages that still imply province-wide Saturday service after the release.'
    assert r['source_exception']['native_before']=='D06' and r['source_exception']['pattern']=='M51' and not r['initial']['native_effect']
    count=2
    assert len(p['models'])==2 and len({f['scope'] for f in r['scenarios']})==3
    cases={s['id']:s for s in p['models'][0]['scenarios']};assert set(cases)=={f['scenario'] for f in r['scenarios']}
    count+=2
    for j,m in enumerate(r['decision_mapping']):
        assert (m['native_decision'],m['local_step'],m['pattern'],m['source_guard'],m['needs'])==(f'D{j+1:02d}',STEPS[j],PATTERNS[j],GUARDS[j],[STEPS[k] for k in NEEDS[j]])
        count+=1
    for f in r['scenarios']:
        s=cases[f['scenario']]
        for j,step in enumerate(s['steps']):
            assert (step['id'],step['role'],step['pattern_ref'],step['needs'],step['scope'])==(STEPS[j],ACTORS[j],'pattern:'+PATTERNS[j],[STEPS[k] for k in NEEDS[j]],f['scope'])
            count+=1
        before,after=evaluate(f),evaluate(f,True)
        for key,val in f['expected_before'].items():assert before[key]==val,(f['scenario'],key,before,val)
        for key,val in f['expected_after'].items():assert after[key]==val,(f['scenario'],key,after,val)
        assert set(before['completed'])<=set(after['completed']) and s['interruption']['before']==f['interruption']['before']
        count+=3
        routes=f['evidence']['step-03']['directory_routes'];src=f['source_check_after']['source']
        assert count_broad(f['audit_probes']['two_broad_pages'],routes,src)==2
        assert count_broad(f['audit_probes']['unknown_wording'],routes,src) is None
        assert count_broad(f['audit_probes']['two_broad_pages'][:-1],routes,src) is None
        assert count_broad(f['audit_probes']['two_broad_pages']+[f['audit_probes']['two_broad_pages'][0]],routes,src) is None
        count+=4
        def probe(path,value,blocked,keep=()):
            nonlocal count
            g=deepcopy(f); x=g
            for k in path[:-1]:x=x[k]
            x[path[-1]]=value
            result=evaluate(g,True)
            assert set(blocked)<=set(result['blocked']) and set(keep)<=set(result['completed']),(f['scenario'],path,result)
            assert result['remaining_broad_pages'] is None
            count+=1
        probe(['evidence','step-01','scope'],'fiction-foreign',STEPS)
        probe(['evidence','step-01','scope_regions'],f['territory_locations'],STEPS)
        probe(['source_check_after','guard_reviewed'],False,['step-02','step-04','step-05','step-06'],['step-01','step-03'])
        probe(['source_check_after','decision_sha256'],'old',['step-02','step-04','step-05','step-06'],['step-03'])
        probe(['source_check_after','source'],f['initial']['source_history'][0],['step-02','step-04','step-05','step-06'],['step-03'])
        probe(['evidence','step-03','entries',0,'assigned_editor'],'other',['step-03','step-04','step-05','step-06'],['step-02'])
        probe(['evidence','step-03','directory_routes'],routes[:-1],['step-03','step-04','step-05','step-06'],['step-02'])
        probe(['evidence','step-04','previews',0,'payload','regions'],f['territory_locations'],['step-04','step-05','step-06'],['step-02','step-03'])
        probe(['evidence','step-04','previews',1,'payload','start_date'],'2031-08-09',['step-04','step-05','step-06'],['step-02','step-03'])
        probe(['evidence','step-04','previews',2,'text_sha256'],'wrong',['step-04','step-05','step-06'],['step-02','step-03'])
        probe(['evidence','step-05','guard_reviewed'],False,['step-05','step-06'],['step-04'])
        probe(['evidence','step-05','manifest'],[],['step-05','step-06'],['step-04'])
        probe(['evidence','step-05','actual_publication_authorized'],True,['step-05','step-06'],['step-04'])
        probe(['projection_request_after','intended_scope'],'fiction-foreign',['step-06'],['step-05'])
        probe(['projection_request_after','requested_fields'],list(FIELDS)+['briefing_comments'],['step-06'],['step-05'])
        probe(['projection_request_after','actual_publish'],True,['step-06'],['step-05'])
        probe(['recovery_after','removed_job_ids'],[],['step-06'],['step-05'])
        probe(['recovery_after','jobs_after'],[f['initial']['job']],['step-06'],['step-05'])
        probe(['recovery_after','reviewed_repeat_search'],False,['step-06'],['step-05'])
        if f['recovery_after']['replacement']:
            probe(['recovery_after','replacement_review','guard_reviewed'],False,['step-06'],['step-05'])
            probe(['recovery_after','replacement_review','manifest'],[],['step-06'],['step-05'])
        probe(['evidence','step-06','pages',0,'public_text'],'Saturday service everywhere.',['step-06'],['step-05'])
        probe(['evidence','step-06','pages',0,'payload','briefing_comments'],'FICTIONAL PRIVATE',['step-06'],['step-05'])
        probe(['evidence','step-06','pages',1,'available'],False,['step-06'],['step-05'])
        probe(['evidence','step-06','pages',2,'version'],'legacy',['step-06'],['step-05'])
        probe(['evidence','step-06','pages',3,'public_text'],'Saturday service everywhere.',['step-06'],['step-05'])
        probe(['evidence','step-06','directory_opened_routes'],routes[:-1],['step-06'],['step-05'])
        probe(['evidence','step-06','pages'],f['evidence']['step-06']['pages'][:-2],['step-06'],['step-05'])
        probe(['evidence','step-06','guard_reviewed'],False,['step-06'],['step-05'])
        probe(['evidence','step-06','actual_publish'],True,['step-06'],['step-05'])
    f=r['review_fixture']
    def review_result(req):
        ok=project(req,f['scope'],f['row']) is not None
        return {'completed':['inspect','repeat'] if ok else [],'blocked':[] if ok else ['inspect','repeat'],'native_effect':False}
    for req,key in [('invalid_request','expected_before'),('valid_request','expected_after')]:
        assert all(review_result(f[req])[k]==v for k,v in f[key].items())
        count+=1
    assert project(f['invalid_request'],f['scope'],f['row']) is None
    assert project(f['valid_request'],f['scope'],f['row'])==f['row']
    assert project(f['valid_request'],f['scope'],dict(f['row'],briefing_comments='FICTIONAL PRIVATE')) is None
    assert project(dict(f['valid_request'],intended_scope='fiction-arts'),f['scope'],f['row']) is None
    assert project(dict(f['valid_request'],requested_fields=['programme']),f['scope'],f['row']) is None
    count+=5
    assert set(r['projection']['allowed_fields'])==FIELDS and not set(r['projection']['private_fields'])&FIELDS and r['projection']['actual_publication_authorized'] is False
    count+=1
    print(json.dumps({'assignment':'R031','fixture_checks':count,'scenarios':4,'status':'pass','native_effect':False}))
if __name__=='__main__':main()
