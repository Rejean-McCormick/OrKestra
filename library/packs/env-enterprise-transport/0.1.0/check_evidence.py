"""Read-only exact source, local mapping and assembly verification."""
import copy
import hashlib
import io
import json
import sys
from pathlib import Path
import zipfile
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
sys.path.insert(0,str(ROOT))
from orkestra.core import ValidationError
from orkestra.ecosystem import assembly
def sha(b):return hashlib.sha256(b).hexdigest()
def audit(path):
    upstream=ROOT/'library/upstream/index.json';catalog=ROOT/'library/ecosystem/catalog.json'
    assert sha(upstream.read_bytes())=='b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f'
    assert sha(catalog.read_bytes())=='e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783'
    refs=json.loads(upstream.read_text())['entries'];owners=json.loads(catalog.read_text())['components']
    pack=json.loads((HERE/'pack.json').read_text());mapping=json.loads((HERE/'source-mapping.json').read_text())
    model={m['id']:m for m in pack['models']}
    source_evidence=[];graphs={};owner_evidence=[];mapped=[]
    supplemental={
       'kontexte':['AGENTS.md'],'orgo':['AGENTS.md','docs/Technical-Reference/API_IMPLEMENTED.md','docs/Technical-Reference/CONTRACTS.md'],
       'kor':['AGENTS.md'],'keyflow':['AGENTS.md','docs/IMPLEMENTATION_STATUS.md'],
       'mediatheque':['AGENTS.md','docs/ai/INDEX.md','docs/ai/AI_CONTEXT.md'],
       'konnaxion-worlds':['AGENTS.md','docs/ai/INDEX.md','docs/ai/AI_CONTEXT.md']}
    selected={'koa-workflow','kontexte','orgo','orgo-worlds','kor','keyflow','mediatheque','konnaxion-worlds'}
    with zipfile.ZipFile(path) as dump:
        by_archive={}
        for ref in pack['source_refs']:
            e=refs[ref];by_archive.setdefault(e['archive'],[]).append((ref,e))
        for name,entries in by_archive.items():
            with zipfile.ZipFile(io.BytesIO(dump.read('smartdump/'+name))) as archive:
                for ref,e in entries:
                    raw=archive.read(e['locator']);assert sha(raw)==e['sha256'],ref
                    source_evidence.append({'ref':ref,'archive':name,'locator':e['locator'],'sha256':e['sha256'],'version':e['version']})
                    if ref.startswith('workflow:'):graphs[ref]=json.loads(raw)
        local_steps={(m['id'],s['id'],step['id']) for m in pack['models'] for s in m['scenarios'] for step in s['steps']}
        assert local_steps=={(m['model'],m['scenario'],m['step']) for m in mapping['local_mappings']}
        assert len(local_steps)==len(mapping['local_mappings'])
        for m in mapping['local_mappings']:
            md=model[m['model']];scenario=next(s for s in md['scenarios'] if s['id']==m['scenario'])
            step=next(s for s in scenario['steps'] if s['id']==m['step'])
            role=next(r for r in md['roles'] if r['id']==m['role'])
            ref='workflow:'+m['workflow'];assert ref in role['workflow_refs'] and step['role']==role['id']
            native=next(s for s in graphs[ref]['steps'] if s['id']==m['decision'])
            assert step['pattern_ref']=='pattern:'+m['pattern']== 'pattern:'+native['pattern']
            mapped.append({**m,'source_actor':native['actor'],'source_guard':native['guard'],'source_needs':native['needs'],'source_role_title':graphs[ref]['role']})
        for md in pack['models']:
            for r in md['roles']:
                assert all(ref in graphs for ref in r['workflow_refs'])
        for owner in owners:
            if owner['id'] not in selected:continue
            raw=dump.read('smartdump/'+owner['archive'])
            assert sha(raw)==owner['archive_sha256'] and owner['adopted_contract'] is None
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                for e in owner['evidence']:assert sha(z.read(e['locator']))==e['sha256']
                if owner['id']=='kontexte':
                    index=z.read('docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md').decode()
                    assert all('`'+i+'`' in index for i in mapping['frames'].values())
                extra=[{'locator':l,'sha256':sha(z.read(l))} for l in supplemental.get(owner['id'],[])]
            owner_evidence.append({'id':owner['id'],'capability_id':owner['capability_id'],'archive_sha256':owner['archive_sha256'],
                                   'evidence':owner['evidence'],'supplemental_archive_pinned_members':extra,
                                   'adopted_contract':None,'boundary':owner['boundary']})
    assert len(owner_evidence)==8
    request=json.loads((HERE/'assembly-request.json').read_text());plan=assembly(request,ROOT)
    assert not plan['native_effect'] and not plan['native_importable'] and not plan['cross_scope_data_access']
    assert [c['scope'] for c in plan['contexts']]==['case-alpha','case-beta']
    expected=[({'dispatch-owner','warehouse-operations-owner','shipping-receiving-owner','delivery-acceptance-owner'},{'dispatch-mobile','shipping-custody'}),
              ({'dispatch-owner','warehouse-operations-owner'},{'dispatch-mobile'})]
    for c,(req,opt) in zip(plan['contexts'],expected):
        assert c['handoff_state']=='blocked' and set(c['required_unresolved'])==req and set(c['optional_unresolved'])==opt
        assert not c['owner_approval']
        assert all(not b['permission_granted'] and not b['native_effect'] and b['native_contract'] is None for b in c['bindings'])
    failures=[]
    for field in ['pack_sha256','bindings_sha256','scope']:
        bad=copy.deepcopy(request)
        if field=='scope':bad['contexts'][1]['scope']=bad['contexts'][0]['scope']
        else:bad['contexts'][0][field]='0'*64
        try:assembly(bad,ROOT)
        except ValidationError as e:failures.append({'field':field,'rejected':True,'error':str(e)})
        else:raise AssertionError('Invalid assembly accepted: '+field)
    return {'source_evidence':source_evidence,'verified_step_mappings':mapped,'frames':mapping['frames'],
            'owner_evidence':owner_evidence,'assembly_fingerprint':plan['sha256'],
            'context_results':[{'scope':c['scope'],'required_unresolved':c['required_unresolved'],'optional_unresolved':c['optional_unresolved']} for c in plan['contexts']],
            'negative_assembly_cases':failures,'native_effect':False,'permission_granted':False,
            'limitation':'Source archive bytes and local design only; no native adoption, rights, permission, facts, operations or qualification.'}
if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('Usage: check_evidence.py SMARTDUMP.zip')
    print(json.dumps(audit(Path(sys.argv[1])),indent=2))
