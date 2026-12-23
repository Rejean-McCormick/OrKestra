"""I002 local gate: reviewed design recipes, immutable reuse references, scope fixtures.

No owner service, native workflow, deployment or authorization is exercised.
Run at repository root: python workstreams/integration/environment-assembly/review_gate.py
For independent archive staging use --root <reviewed extraction root>; it must contain this
repository, the source indexes, I001 review evidence and reviewed candidate packs.
"""
import argparse, copy, json, sys, hashlib
from pathlib import Path
DEFAULT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(DEFAULT))
from orkestra.core import read,digest,load_catalog,preview,personal_view,ValidationError
from orkestra.ecosystem import load_bindings,assembly
def dump(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def expect_fail(fn):
    try:fn()
    except ValidationError:return True
    raise AssertionError('Expected validation rejection')
def review(root,out):
    manifest=read(root/'branch-prompts/manifest.json')
    p,up=load_catalog(root); cat,caps,pin,overlays=load_bindings(root,p)
    coverage_path=root/'workstreams/integration/role-admission/source-coverage.json'
    refs=read(coverage_path)
    if isinstance(refs,dict):
        refs=refs.get('results',refs.get('coverage',[]))
    if not isinstance(refs,list) or len(refs)!=100:
        raise ValueError('I001 coverage not ready')
    bytask={r['task_id']:r for r in refs}
    admission_path=coverage_path.with_name('admission-manifest.json')
    admission=read(admission_path)
    assert admission['status']=='reviewed_candidate_gate_local_only' and len(admission['records'])==100
    reviewed={r['assignment']:r for r in admission['records']}
    for rid,item in bytask.items():
        assert reviewed[rid]['pack_sha256']==item['pack_sha256'] and reviewed[rid]['bindings_sha256']==item['bindings_sha256']
    # Guard reusing role pack bytes against the I001 source-coverage manifest. No implicit runtime dependency.
    candidates=[];role_refs=[]; contexts=[]
    archive_log=out/'archive-inspection.json'
    archive_rows={x['task_id']:x for x in read(archive_log)} if archive_log.exists() else {}
    for branch in manifest['branches'][100:140]:
        d=root/branch['path'];v=read(d/'validation.json');key=(branch['id'],'0.1.0')
        entry=p[key];pack=entry['pack'];overlay=overlays[key]
        assert v['pack_sha256']==entry['sha256'] and v['bindings_sha256']==overlay['sha256']
        assert pack['upstream_sha256']==manifest['baseline_upstream_sha256']
        assert len(pack['models'])==len(branch['models']) and len(pack['recipes'])>=2
        assert set(r['id'] for r in pack['recipes'])=={'lean-starter','full-environment'}
        assert all(len(m['roles'])>=2 and m['scenarios'] for m in pack['models'])
        assert {r for m in pack['models'] for role in m['roles'] for r in role['workflow_refs']} >= {'workflow:'+r for r in branch['roles']}
        for model in pack['models']:
            for role in model['roles']:
                for wf in role['workflow_refs']:
                    wid=wf.split(':')[-1];rid='R'+wid[1:];rk=('role-'+wid.lower(),'0.1.0')
                    rpack=p[rk]; rb=bytask[rid]; assert rpack['sha256']==rb['pack_sha256']
                    assert overlays[rk]['sha256']==rb['bindings_sha256']
                    matched=[m['id'] for m in rpack['pack']['models'] if any(wf in x['workflow_refs'] for x in m['roles'])]
                    assert matched
                    role_refs.append(dict(environment=branch['task_id'],pack_id=branch['id'],pack_sha256=entry['sha256'],model=model['id'],role=role['id'],
                        workflow_ref=wf,role_assignment=rid,role_pack=rk[0],role_version=rk[1],role_pack_sha256=rpack['sha256'],role_bindings_sha256=overlays[rk]['sha256'],
                        candidate_model_ids=matched,status='pin-resolved-candidate-reuse-not-adopted',runtime_dependency=False))
        preview_result=preview(read(d/'composition-request.json'),p)
        assert preview_result['preview_sha256']==v['preview_sha256'] and not preview_result['native_importable']
        for c in read(d/'assembly-request.json')['contexts']:
            ctx=copy.deepcopy(c);ctx['scope']=branch['task_id'].lower()+'-'+('full' if c['recipe']=='full-environment' else 'lean');contexts.append(ctx)
        candidates.append(dict(task_id=branch['task_id'],namespace=branch['path'],version='0.1.0',pack_sha256=entry['sha256'],bindings_sha256=overlay['sha256'],
            frozen_source_sha256=pack['upstream_sha256'],ecosystem_sha256=pin,local_state='reviewed-shape-pins-composition',domain_rehearsal='specified-not-native-executed',
            owner_qualification='blocked',role_gate_reference=digest(coverage_path),models=len(pack['models']),recipes=len(pack['recipes']),
            dossier_count=sum(len(m['dossiers']) for m in pack['models']),binding_count=len(overlay['rows']),validation=digest(d/'validation.json')))
        if branch['task_id'] in archive_rows:
            archived=archive_rows[branch['task_id']]
            for member in archived['files']:
                assert digest(root/member['path'])==member['sha256']
            candidates[-1]['archive_sha256']=archived['archive_sha256']
            candidates[-1]['member_sha256']={r['path']:r['sha256'] for r in archived['files']}
    def req(c):return dict(format='orkestra.assembly-request/1.0',mode='simulation',ecosystem_sha256=pin,contexts=c)
    batches=[]
    for start in range(0,len(contexts),40):
        batch=req(contexts[start:start+40]);result=assembly(batch,root)
        assert not result['native_effect'] and not result['native_importable'] and not result['cross_scope_data_access']
        assert result==assembly(req(list(reversed(batch['contexts']))),root)
        for ctx in result['contexts']:
            assert ctx['handoff_state']=='blocked' and ctx['required_unresolved'] and ctx['optional_unresolved']
            assert not ctx['native_importable'] and not ctx['owner_approval']
            assert all(not b['permission_granted'] and not b['native_effect'] and b['native_contract'] is None for b in ctx['bindings'])
            n=next(c['models'] for c in candidates if c['pack_sha256']==ctx['pack']['sha256'])
            assert len(ctx['model_preview']['worlds'])==(n if ctx['pack']['recipe']=='full-environment' else 2)
            for w in ctx['model_preview']['worlds']: assert w['candidate_world_key'].startswith(ctx['scope']+'--')
        batches.append(dict(context_count=len(batch['contexts']),sha256=result['sha256'],all_required_and_optional_blocked=True,deterministic_reverse_order=True))
    selected=[]
    for i,scope in [('e013-full','municipal'),('e001-full','personal'),('e036-full','education'),('e030-full','enterprise')]:
        c=copy.deepcopy(next(c for c in contexts if c['scope']==i));c['scope']=scope;selected.append(c)
    vertical=req(selected);plan=assembly(vertical,root)
    assert {c['scope'] for c in plan['contexts']}=={'municipal','personal','education','enterprise'}
    all_keys=set()
    for c in plan['contexts']:
        keys={w['candidate_world_key'] for w in c['model_preview']['worlds']};assert not all_keys&keys;all_keys|=keys
        assert all(e['from'] in keys and e['to'] in keys for e in c['model_preview']['relations'])
    assert not plan['cross_scope_data_access']
    bad=copy.deepcopy(vertical);bad['contexts'][1]['scope']='municipal';expect_fail(lambda:assembly(bad,root))
    bad=copy.deepcopy(vertical);bad['contexts'][0]['bindings_sha256']='0'*64;expect_fail(lambda:assembly(bad,root))
    bad=copy.deepcopy(vertical);bad['contexts'][0]['pack_sha256']='0'*64;expect_fail(lambda:assembly(bad,root))
    bad=copy.deepcopy(vertical);bad['contexts'][0]['grants']=['administrator'];expect_fail(lambda:assembly(bad,root))
    bad=copy.deepcopy(vertical);bad['mode']='native';expect_fail(lambda:assembly(bad,root))
    # Cross-scope access/denial behavior is tested only via the separate frozen design fixture projector.
    policy=read(out/'vertical-view-fixture.json')
    view=personal_view(policy);ids={(x['origin']['universe'],x['origin']['publication'],x['origin']['version']) for x in view['items']}
    assert ids=={('municipal-fixture','notice',2),('education-fixture','schedule',1)}
    rendered=json.dumps(view);assert all(s not in rendered for s in ['DENIED-CANARY','PRIVATE-COURSE','WITHDRAWN-CANARY','STALE-CANARY'])
    assert set(view)=={'format','simulation_only','items'}
    assert all(set(i)=={'origin','title','summary','topic'} for i in view['items'])
    assert view==personal_view(dict(policy,publications=list(reversed(policy['publications'])),grants=list(reversed(policy['grants']))))
    # Revocation must remove exact origin; previous authorization for older version cannot expose successor.
    withdrawn=copy.deepcopy(policy);next(x for x in withdrawn['publications'] if x['title']=='Fictional municipal notice v2')['revoked']=True
    assert len(personal_view(withdrawn)['items'])==1
    municipal=copy.deepcopy(policy);municipal['subject']='fixture-municipal'
    assert not personal_view(municipal)['items']
    dump(out/'staged-artifact-manifest.json',dict(gate='I002',prerequisites=['I001']+[b['task_id'] for b in manifest['branches'][100:140]],role_coverage_sha256=digest(coverage_path),role_admission_manifest_sha256=digest(admission_path),
        source_index_sha256=manifest['baseline_upstream_sha256'],ecosystem_sha256=pin,environment_candidates=candidates,
        reviewed_native_contracts=0,qualification='local-design-only',native_effect=False))
    dump(out/'candidate-role-reuse-index.json',dict(gate='I002',references=role_refs,mode='explicit-immutable-reference-only',runtime_dependency=False,
        note='Overlaps resolved by preserving separate model and scope identities; shared W/role-pack refs denote candidate reuse, not equivalence or an actual dependency. Kontexte frame equivalence and exact owner-native mapping remain deferred.'))
    dump(out/'vertical-assembly-request.json',vertical);dump(out/'vertical-assembly-result.json',plan)
    dump(out/'vertical-view-result.json',view)
    dump(out/'gate-test-results.json',dict(gate='I002',status='local-design-checks-passed-native-blocked',candidate_count=len(candidates),model_count=sum(c['models'] for c in candidates),
        dossier_count=sum(c['dossier_count'] for c in candidates),reuse_reference_count=len(role_refs),composition_preview_checks=40,lean_full_assembly_contexts=len(contexts),
        batch_results=batches,vertical_contexts=len(plan['contexts']),vertical_plan_sha256=plan['sha256'],
        tests={'scope_and_world_keys':'pass','pack_digest_pin':'pass','binding_digest_pin':'pass','duplicate_scope':'pass','implicit_grant_rejected':'pass','native_mode_rejected':'pass','withdrawn_publications_hidden':'pass','version_mismatch_hidden':'pass','denial_precedence_no_hidden_metadata':'pass','cross_scope_private_data_hidden':'pass','reordered_fixture_deterministic':'pass'},
        limitations=['No real owner read or permission; fixture projector only.','Scenario decision/acceptance workflows are specified, not executed by owner runtime.','Role reuse by explicit identity reference, not semantic equivalence or deployed dependency.']))
    return len(role_refs)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,default=DEFAULT);ap.add_argument('--out',type=Path,default=Path(__file__).parent);a=ap.parse_args()
    n=review(a.root.resolve(),a.out.resolve());print(f'PASS: 40 environment candidates, 80 lean/full contexts, four-context vertical and role reuse refs: {n}. Owner qualification blocked.')
