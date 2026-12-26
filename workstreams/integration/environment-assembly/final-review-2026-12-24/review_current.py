"""Read-only current-snapshot environment planner review; I001 remains blocked."""
import copy,json,hashlib,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT))
from orkestra.core import load_catalog,read,personal_view,ValidationError
from orkestra.ecosystem import load_bindings,assembly
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(root=ROOT):
    manifests=read(root/'branch-prompts/manifest.json')['branches']
    roles_file=root/'workstreams/integration/role-admission/review-2026-12-24/I001-reviewed-role-manifest.json'
    reviewed=read(roles_file);assert reviewed['status']=='blocked_admission_pending'
    packs,_=load_catalog(root);catalog,caps,pin,bindings=load_bindings(root,packs)
    rolepins={}
    for r in reviewed['roles']:
        key=(r['pack_id'],r['version'])
        assert packs[key]['sha256']==r['pack_sha256'] and bindings[key]['sha256']==r['bindings_sha256'],r['assignment']
        rolepins[r['assignment']]=r
    assert len(rolepins)==100
    records=[];contexts=[];reuse=[];unresolved=[]
    for b in manifests:
        if not b['task_id'].startswith('E'):continue
        p=read(root/b['path']/'pack.json');key=(p['pack_id'],p['version'])
        entry=packs[key];overlay=bindings[key]
        records.append({'assignment':b['task_id'],'pack_id':p['pack_id'],'version':p['version'],'pack_sha256':entry['sha256'],'bindings_sha256':overlay['sha256'],'models':len(p['models']),'recipes':[r['id'] for r in p['recipes']],'status':'local-review-candidate','native_qualification':'blocked'})
        for m in p['models']:
            for role in m['roles']:
                for wf in role['workflow_refs']:
                    token=wf.split(':')[-1]
                    rid='R'+token[1:] if token.startswith('W') else None
                    rr=rolepins.get(rid)
                    if rr is None:unresolved.append({'environment':b['task_id'],'workflow_ref':wf});continue
                    rp=packs[(rr['pack_id'],rr['version'])]['pack']
                    if not any(wf in r['workflow_refs'] for mod in rp['models'] for r in mod['roles']):
                        unresolved.append({'environment':b['task_id'],'workflow_ref':wf});continue
                    reuse.append({'environment':b['task_id'],'model':m['id'],'role':role['id'],'workflow_ref':wf,'role_assignment':rid,'role_pack_sha256':rr['pack_sha256'],'role_bindings_sha256':rr['bindings_sha256'],'status':'design-reference-only'})
        existing=read(root/b['path']/'assembly-request.json')['contexts']
        for i,r in enumerate(p['recipes']):
            match=next((c for c in existing if c['recipe']==r['id']),existing[0])
            c={'scope':b['task_id'].lower()+'-recipe-'+str(i+1),'pack_id':p['pack_id'],'version':p['version'],'pack_sha256':entry['sha256'],'bindings_sha256':overlay['sha256'],'recipe':r['id'],'parameters':{k:v for k,v in match['parameters'].items() if k in r['parameters']}}
            contexts.append(c)
    assert len(records)==40
    def req(c):return {'format':'orkestra.assembly-request/1.0','mode':'simulation','ecosystem_sha256':pin,'contexts':c}
    batches=[];states={};world_count=0
    for i in range(0,len(contexts),20):
        batch=contexts[i:i+20];a=assembly(req(batch),root);b=assembly(req(list(reversed(batch))),root);assert a==b
        assert a['simulation_only'] and not a['native_effect'] and not a['native_importable'] and not a['cross_scope_data_access']
        allkeys=set()
        for c in a['contexts']:
            keys={w['candidate_world_key'] for w in c['model_preview']['worlds']}
            assert all(k.startswith(c['scope']+'--') for k in keys) and not (keys&allkeys)
            allkeys|=keys;world_count+=len(keys)
            assert all(r['from'] in keys and r['to'] in keys for r in c['model_preview']['relations'])
            assert not c['owner_approval'] and not c['native_importable']
            assert all(not b['native_effect'] and not b['permission_granted'] and b['native_contract'] is None for b in c['bindings'])
            if c['required_unresolved']:assert c['handoff_state']=='blocked'
            states[c['handoff_state']]=states.get(c['handoff_state'],0)+1
        batches.append({'count':len(batch),'sha256':a['sha256'],'reverse_order_equal':True})
    vertical=[next(c for c in contexts if c['scope'].startswith(i+'-') and c['recipe']=='full-environment') for i in ('e013','e001','e036','e030')]
    v=assembly(req(vertical),root);assert not v['cross_scope_data_access'] and not v['native_effect']
    adversarial={}
    for name,edit in [('duplicate-scope',lambda x:x['contexts'][1].update(scope=x['contexts'][0]['scope'])),('wrong-pin',lambda x:x['contexts'][0].update(bindings_sha256='0'*64)),('native-mode',lambda x:x.update(mode='native')),('implicit-grant',lambda x:x['contexts'][0].update(grants=['administrator']))]:
        q=copy.deepcopy(req(vertical));edit(q)
        try:assembly(q,root)
        except ValidationError:adversarial[name]='rejected'
        else:raise AssertionError(name)
    fixture=read(root/'workstreams/integration/environment-assembly/vertical-view-fixture.json');view=personal_view(fixture)
    text=json.dumps(view);assert all(s not in text for s in ('DENIED-CANARY','PRIVATE-COURSE','WITHDRAWN-CANARY','STALE-CANARY'))
    return {'assignment':'I002','status':'reviewed-staging-admission-blocked','I001_status':reviewed['status'],'I001_manifest_sha256':sha(roles_file),'role_pins_matched':100,
            'environment_count':len(records),'recipe_contexts':len(contexts),'candidate_world_count':world_count,'handoff_states':states,'pack_records':records,'reuse_refs':reuse,'unresolved_reuse_refs':unresolved,
            'batches':batches,'vertical_assembly_sha256':v['sha256'],'adversarial':adversarial,'private_canaries_absent':True,'native_effect':False}
if __name__=='__main__': print(json.dumps(run(),indent=2,sort_keys=True))
