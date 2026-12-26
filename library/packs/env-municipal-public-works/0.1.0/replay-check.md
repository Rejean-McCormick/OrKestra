# Reproduce the local specimen audit

This is the exact finite local Python fixture checker used for E008; review it before use, copy the fenced Python to a temporary file outside the repository and run from the OrKestra root. Reads candidate JSON only, tests in-memory mutations and prints evidence. No native workflow engine, traffic instruction, grant, publishing or external effect. Expected: four model scenarios, 27 documented steps, four scoped interruptions, 32 refusals. No real opening.

```python
# Local finite specimen audit; no native runtime, grants, external effects or traffic guidance.
import copy, hashlib, json
from pathlib import Path
D=Path('library/packs/env-municipal-public-works/0.1.0')
def read(n):return json.loads((D/n).read_text())
pack,fixture,mapping,seeds,public=map(read,('pack.json','rehearsal.json','source-mapping.json','dossier-seeds.json','public-source-review.json'))
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
def require(x,reason):
    if not x:raise ValueError(reason)
def verified(x,reason):
    require(x['sha256']==digest(x['payload']),reason)
    return x['payload']
def check(f):
    require(f['classification']=='fictional_simulation','classification')
    a,c,e=f['initial'],f['correction'],f['expected']
    p1,p2,pb=f['plans'];p1v=verified(p1,'plan_integrity');p2v=verified(p2,'plan_integrity');pbv=verified(pb,'plan_integrity');h=p2['sha256']
    require(p2v['context']=='case-alpha' and p2v['project']=='AL-17' and p2v['section']=='A' and p2v['revision']=='P2-A' and p2v['predecessor']=='P1-A' and p2v['scope']==['A-DOC','A-CHECK'],'plan_scope')
    require(p1v['revision']=='P1-A' and pbv['section']=='B' and pbv['revision']=='P1-B' and pbv['status']=='held','independent_plan')
    require(a['section_a']=='held' and a['unlabelled_index']['section'] is None and a['shift_pointer']=='P1-A','initial_hold')
    require(c['corrected_index']=={'project':'AL-17','section':'A','revision':'P2-A','sha256':h},'corrected_index')
    require(c['independent_document_review'] is True and c['reviewer']=='review-engineer' and c['preparer']=='w063' and c['reviewer']!=c['preparer'],'independent_review')
    require(c['active_shift_pointer']=='P2-A' and c['pointer_sha256']==h,'stale_shift_pointer')
    require(c['incoming_lead_acceptance'] is True and a['relief_role_status']=='unavailable' and c['replacement_coverage']=={'role':'incoming-lead','section':'A','documentary_only':True,'accepted':True,'next_update_minute':900},'handover_acceptance')
    require(c['ack_minute']-c['offer_minute']==e['handover_minutes']==4,'handover_measure')
    old=[verified(x,'old_evidence_integrity') for x in a['inspection_packet']['evidence']]
    require(a['inspection_packet']['id']=='R4-A1' and any(x['revision']!='P2-A' for x in old) and any(x['section']!='A' for x in old),'initial_contradiction')
    field=c['field_record'];access=c['access_record']
    for x,expected_id,kind in [(field,'A-FIELD2','field_record'),(access,'A-ACCESS2','observed_access_document')]:
        v=verified(x,'evidence_integrity')
        require(v['context']=='case-alpha' and v['project']=='AL-17' and v['section']=='A','evidence_scope')
        require(v['revision']=='P2-A' and v['plan_sha256']==h,'evidence_version')
        require(v['id']==expected_id and v['kind']==kind and v['classification']=='fictional_simulation','evidence_kind')
    ins=c['inspection_record'];iv=verified(ins,'inspection_integrity')
    require(iv['context']=='case-alpha' and iv['project']=='AL-17' and iv['section']=='A' and iv['plan_revision']=='P2-A' and iv['plan_sha256']==h,'inspection_scope')
    require(iv['evidence']==[{'id':field['payload']['id'],'sha256':field['sha256']},{'id':access['payload']['id'],'sha256':access['sha256']}] and iv['predecessor']=='R4-A1' and iv['id']=='R4-A2' and iv['documentary_finding']=='matched' and iv['actual_clearance'] is False,'inspection_evidence_match')
    city=c['separate_city_decision'];cv=verified(city,'decision_integrity')
    require(cv['context']=='case-alpha' and cv['project']=='AL-17' and cv['section']=='A','decision_scope')
    require(cv['plan_revision']=='P2-A' and cv['plan_sha256']==h and cv['inspection_ref']==ins['sha256'] and cv['observed_access_ref']==access['sha256'],'decision_exact_evidence')
    require(cv['id']=='SIM-OPEN-A2' and cv['decision_role']=='city-decision-role' and cv['fictional_designation'] is True and cv['fictional_decision']=='open_in_simulation_only' and cv['actual_authorization'] is False,'separate_fictional_decision')
    # Only after the preceding matching evidence and separate fictional decision can this specimen describe A as open.
    candidate_a=cv['fictional_decision']
    tb1,tb2=c['old_bulletin'],c['replacement_bulletin'];t1=verified(tb1,'bulletin_integrity');t2=verified(tb2,'bulletin_integrity')
    require(t1['valid_until_minute']<c['notice_check_minute'] and t2['valid_from_minute']<=c['notice_check_minute']<=t2['valid_until_minute'],'bulletin_freshness')
    require(t2['id']=='TB2' and t2['supersedes']=='TB1' and t2['context']=='case-alpha' and t2['project']=='AL-17' and t2['section']=='A' and t2['stop']=='T-A2' and t2['locale']=='en' and t2['fictional_operator_designation'] is True,'bulletin_owner_scope')
    n1,n2=c['old_notice'],c['replacement_notice'];n1v=verified(n1,'notice_integrity');n2v=verified(n2,'notice_integrity')
    require(a['active_notice']==a['cached_notice']==n1v['id']=='N1' and n1v['status']=='superseded' and n1v['bulletin_sha256']==tb1['sha256'],'notice_history')
    require(n2v['scope']=='case-alpha' and n2v['project']=='AL-17' and n2v['section']=='A' and n2v['section_b']=='held','notice_scope')
    require(n2v['id']=='N2' and n2v['supersedes']=='N1' and n2v['status']=='candidate_only' and n2v['bulletin_sha256']==tb2['sha256'] and n2v['decision_sha256']==city['sha256'] and n2v['stop']==t2['stop'] and n2v['fictional_status']==candidate_a and n2v['locale']==t2['locale'],'notice_correction')
    require(c['historical_refs']==['P1-A','R4-A1','TB1','N1'],'history_retention')
    require({r['role'] for r in c['fictional_readbacks']}=={'w073','w006','w008','w001'} and len(c['fictional_readbacks'])==4 and all(r['notice']==n2v['id'] and r['stop']==n2v['stop'] and r['section']=='A' and r['locale']==n2v['locale'] for r in c['fictional_readbacks']),'notice_readback')
    require(all(c[k] is False for k in ('actual_city_permission','actual_transit_permission','actual_publication_permission')),'no_actual_permission')
    require(e['section_a']==candidate_a and e['section_b']==a['section_b'] and a['section_b']['status']=='held' and e['section_c']==a['section_c'] and a['section_c']['status']=='complete','section_isolation')
    require(e['other_context']==a['other_context'] and a['other_context']['context']=='case-beta','context_isolation')
    require(e['active_candidate_notice']=='N2' and e['stale_notice']=='N1' and e['stale_bulletin']=='TB1' and e['wrong_section_evidence_count']==e['stale_candidate_notice_count']==0,'expected_correction')
    require(a['actual_road_open'] is False and all(e[k] is False for k in ('actual_road_open','actual_inspection_clearance','actual_transit_change','actual_notice_publication','native_effect','authorization_granted')),'no_actual_effect')
    models=[m['id'] for m in pack['models']]
    require([s['model'] for s in f['stages']]==models and len(f['receipts'])==e['candidate_receipts']==4,'model_coverage')
    allow={'id','context','project','section','revision','plan_sha256','artifact_sha256','from_model','to_model','classification','status','native_effect','authorization_granted','owner_contract_adopted'}
    refs=[p2['sha256'],field['sha256'],ins['sha256'],n2['sha256']]
    seen=set()
    for i,(m,stage,r) in enumerate(zip(pack['models'],f['stages'],f['receipts'])):
        require(set(r)==allow,'receipt_field_allowlist')
        require(r['id'] not in seen and r['id']==stage['receipt'],'receipt_identity');seen.add(r['id'])
        require(r['context']==stage['context']=='case-alpha' and r['project']=='AL-17' and r['section']==stage['section']=='A','receipt_scope')
        require(r['revision']=='P2-A' and r['plan_sha256']==h and r['artifact_sha256']==refs[i],'receipt_version')
        require(r['from_model']==m['id'] and r['to_model']==models[(i+1)%4] and stage['incoming_receipt']==(None if i==0 else f['receipts'][i-1]['id']),'receipt_sequence')
        require(r['classification']=='fictional_simulation' and r['status']=='documentary_acknowledgement_only' and all(r[k] is False for k in ('native_effect','authorization_granted','owner_contract_adopted')),'receipt_no_authority')
        sc=m['scenarios'][0];ex=sc['interruption'];steps={s['id']:s for s in sc['steps']};states=stage['status_during_interruption']
        require(stage['scenario']==sc['id'] and stage['blocked_at']==ex['before'] and stage['correction_owner']==ex['owner'] and stage['correction_evidence']==ex['proof'] and stage['accepting_role']==sc['steps'][-1]['role'],'exception_trace')
        require(set(states)==set(steps) and states[ex['before']]=='held','held_step')
        pending={ex['before']}
        for s in sc['steps']:
            if set(s['needs'])&pending:pending.add(s['id'])
        require(all(states[x]=='blocked' for x in pending-{ex['before']}),'blocked_descendants')
        invalid=set(stage['invalidated_before_recovery']);retained=set(stage['retained_before_recovery'])
        require(retained==set(steps)-pending-invalid and not invalid&pending and all(states[x]=='superseded' for x in invalid) and all(states[x]=='documented' for x in retained),'retained_steps')
        require(set(stage['before_evidence'])==retained|invalid|{ex['before']} and all(stage['before_evidence'][x]==steps[x]['proof'] for x in retained),'retained_evidence')
        done=set()
        for s in stage['steps']:
            require(s['id'] in steps and s['id'] not in done and set(steps[s['id']]['needs'])<=done,'prerequisites')
            t=steps[s['id']];require(s['role']==t['role'] and s['scope']==t['scope'] and s['fictional_evidence']==t['proof'] and s['status']=='documented_in_rehearsal','step_evidence')
            done.add(s['id'])
        require(done==set(steps),'step_coverage')
    return {'models':len(models),'documented_steps':sum(len(x['steps']) for x in f['stages']),'scope_limited_interruptions':len(f['stages']),'candidate_receipts':len(seen),'final':e}

def change(obj,path,value):
    cur=obj
    for key in path[:-1]:cur=cur[key]
    cur[path[-1]]=value
def envelope_change(obj,key,field,value):
    obj['correction'][key]['payload'][field]=value
    obj['correction'][key]['sha256']=digest(obj['correction'][key]['payload'])
positive=check(fixture)
cases=[
('bad-plan-pin',['plans',1,'sha256'],'0'*64,'plan_integrity'),
('wrong-index-section',['correction','corrected_index','section'],'B','corrected_index'),
('no-independent-review',['correction','independent_document_review'],False,'independent_review'),
('stale-shift',['correction','active_shift_pointer'],'P1-A','stale_shift_pointer'),
('handover-refused',['correction','incoming_lead_acceptance'],False,'handover_acceptance'),
('replacement-not-accepted',['correction','replacement_coverage','accepted'],False,'handover_acceptance'),
('tampered-field',['correction','field_record','sha256'],'0'*64,'evidence_integrity'),
('expired-bulletin',['correction','notice_check_minute'],1021,'bulletin_freshness'),
('old-offline-notice',['correction','fictional_readbacks',0,'notice'],'N1','notice_readback'),
('actual-city-permission',['correction','actual_city_permission'],True,'no_actual_permission'),
('actual-publication-permission',['correction','actual_publication_permission'],True,'no_actual_permission'),
('release-b',['expected','section_b','status'],'open','section_isolation'),
('lose-c-completion',['expected','section_c','status'],'pending','section_isolation'),
('cross-context',['expected','other_context','status'],'open','context_isolation'),
('real-opening',['expected','actual_road_open'],True,'no_actual_effect'),
('bad-receipt-scope',['receipts',0,'section'],'B','receipt_scope'),
('stale-receipt-version',['receipts',1,'revision'],'P1-A','receipt_version'),
('fake-native-approval',['receipts',2,'authorization_granted'],True,'receipt_no_authority'),
('skip-hold',['stages',0,'status_during_interruption','match-scope'],'documented','held_step'),
('skip-blocked',['stages',1,'status_during_interruption','coordinate'],'documented','blocked_descendants'),
('tamper-proof',['stages',2,'steps',0,'fictional_evidence'],'unsupported','step_evidence')]
neg=[]
def reject(name,f,expected):
    try:check(f)
    except ValueError as exc:
        require(str(exc)==expected,name+': unexpected rejection '+str(exc));neg.append({'case':name,'result':'rejected','reason':str(exc)})
    else:raise AssertionError(name+' unexpectedly accepted')
for name,path,value,expected in cases:
    f=copy.deepcopy(fixture);change(f,path,value);reject(name,f,expected)
for name,key,field,value,reason in [
('wrong-section-evidence','field_record','section','B','evidence_scope'),
('wrong-context-access','access_record','context','case-beta','evidence_scope'),
('stale-field-version','field_record','revision','P1-A','evidence_version'),
('missing-evidence','inspection_record','evidence',[],'inspection_evidence_match'),
('decision-other-section','separate_city_decision','section','B','decision_scope'),
('decision-without-matching-field','separate_city_decision','observed_access_ref','0'*64,'decision_exact_evidence'),
('no-city-designation','separate_city_decision','fictional_designation',False,'separate_fictional_decision'),
('no-transit-designation','replacement_bulletin','fictional_operator_designation',False,'bulletin_owner_scope'),
('notice-wrong-stop','replacement_notice','stop','T-OLD','notice_correction'),
('notice-b-release','replacement_notice','section_b','open','notice_scope')]:
    f=copy.deepcopy(fixture);envelope_change(f,key,field,value);reject(name,f,reason)
f=copy.deepcopy(fixture);f['receipts'][3]['private_travel_history']='fictional restricted data';reject('private-field',f,'receipt_field_allowlist')
# Verify all source and dossier references are classified separately; no public source used as fictional release input.
rows={(x['model'],x['local_step']):x for x in mapping['steps']}
require(len(rows)==positive['documented_steps'],'mapping_count')
for m in pack['models']:
    for s in m['scenarios'][0]['steps']:
        r=rows[m['id'],s['id']];require(r['local_role']==s['role'] and 'pattern:'+r['pattern']==s['pattern_ref'] and r['mapping']=='analogy_only','mapping_trace')
require({(m['id'],x['id']) for m in pack['models'] for x in m['dossiers'] if x['classification']=='fictional'}=={(x['model'],x['dossier_id']) for x in seeds['records']},'fictional_dossiers')
require({x['id'] for x in pack['source_records']}=={x['id'] for x in public['records']} and len(public['records'])==4 and all(x['rights']=='reference_only' and x['review_status']=='owner_review_required' for x in public['records']),'public_source_candidates')
print(json.dumps({'positive':positive,'negative':neg,'qualification':'local finite specimen checks only; no native workflow, authorization or actual reopening'},indent=2))

```
