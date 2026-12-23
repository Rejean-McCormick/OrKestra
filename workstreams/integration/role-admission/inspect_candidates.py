"""I001 archive/source review. Read-only; never imports archive or native code."""
import ast
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import zipfile

ROOT=Path(__file__).resolve().parents[3]
REVIEWED_CHECKER="9b74d58d650d14c2a337f27fb6af51d74e5f75b85d7b1cf6a9dd72fb3e5d1a43"
FILES={"pack.json","bindings.json","README.md","REVIEW.md","replay.json","composition.json","assembly.json","check_replay.py"}
# Heuristic screening for obvious credentials and contact addresses only, not legal/privacy certification.
PRIVATE_MARKERS=re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|(?:sk|ghp|gho|xoxb)-[A-Za-z0-9_-]{25,}|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',re.I)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(Path(p).read_text())
def check(source_path,archives):
    upstream_path=ROOT/'library/upstream/index.json'; catalog_path=ROOT/'library/ecosystem/catalog.json'
    upstream=read(upstream_path); catalog=read(catalog_path)
    assert sha(upstream_path.read_bytes())=='b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f'
    assert sha(catalog_path.read_bytes())=='e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783'
    assert sha(Path(source_path).read_bytes())==catalog['source_sha256']
    caps={c['capability_id']:c for c in catalog['components']}
    tasks=read(ROOT/'branch-prompts/manifest.json')['branches'][:100]
    original=read(Path(archives)/'manifest.json')
    by_task={x['assignment']:x for x in original}; assert len(by_task)==len(original)==100
    result=[]
    with zipfile.ZipFile(source_path) as outer:
        opened={}
        def owner(cap):
            if cap not in opened:
                c=caps[cap]; data=outer.read('smartdump/'+c['archive'])
                assert sha(data)==c['archive_sha256']
                z=zipfile.ZipFile(io.BytesIO(data))
                for e in c['evidence']: assert sha(z.read(e['locator']))==e['sha256']
                opened[cap]=z
            return opened[cap]
        workflow=owner('koa-workflow.role-rehearsal')
        frames=owner('kontexte.mission-frames')
        # Both the exact pinned index and the actual neutral frame catalogue must corroborate an ID.
        frame_index=frames.read('docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md').decode()
        frame_ids={s['id'] for s in json.loads(frames.read('data/trames/catalogue-neutral-v0.2.json'))['scenarios']}
        for cap in ('konfid.policy-binding','kompose.educational-rehearsal'): owner(cap)
        for t in tasks:
            tid=t['task_id']; row=by_task[tid]; path=t['path'].rstrip('/')
            zpath=Path(archives)/row['archive_name']; archive_data=zpath.read_bytes()
            assert zpath.name==tid+'.zip' and sha(archive_data)==row['archive_sha256']
            with zipfile.ZipFile(io.BytesIO(archive_data)) as z:
                infos=z.infolist(); names={info.filename for info in infos}
                assert len(infos)==len(names)==len(FILES)
                assert names=={path+'/'+f for f in FILES}
                assert sum(i.file_size for i in infos)<=1024*1024
                assert z.testzip() is None
                for info in infos:
                    member=PurePosixPath(info.filename)
                    assert not member.is_absolute() and '..' not in member.parts and '\\' not in info.filename
                    assert stat.S_ISREG(info.external_attr>>16) and not info.flag_bits&1
                    assert not (info.external_attr>>16)&0o111
                    b=z.read(info)
                    fname=member.name
                    assert sha(b)==row['artifact_sha256'][fname]
                    assert b==(ROOT/info.filename).read_bytes()
                    assert not PRIVATE_MARKERS.search(b.decode())
                    if fname=='check_replay.py':
                        assert sha(b)==REVIEWED_CHECKER
                        parsed=ast.parse(b)
                        assert all(isinstance(n,ast.Import) and n.names[0].name=='json' or isinstance(n,ast.ImportFrom) and n.module=='pathlib' for n in ast.walk(parsed) if isinstance(n,(ast.Import,ast.ImportFrom)))
            p=ROOT/path; pack=read(p/'pack.json'); overlay=read(p/'bindings.json'); replay=read(p/'replay.json')
            assert pack['version']=='0.1.0' and sha((p/'pack.json').read_bytes())==row['pack_sha256']==overlay['pack_sha256']
            assert sha((p/'bindings.json').read_bytes())==row['bindings_sha256']
            assert overlay['ecosystem_sha256']==sha(catalog_path.read_bytes())
            assert pack['upstream_sha256']==sha(upstream_path.read_bytes())
            wf=t['roles'][0]; original_bytes=workflow.read('data/roles/'+wf+'.json')
            native=json.loads(original_bytes); assert sha(original_bytes)==row['source_sha256']==upstream['entries']['workflow:'+wf]['sha256']
            mapping={x['native_decision']:x for x in replay['decision_mapping']}
            assert len(mapping)==len(native['steps'])
            model=pack['models'][0]; model_roles={r['id']:r['title'] for r in model['roles']}
            assert set(model_roles.values())=={s['actor'] for s in native['steps']}|{native['role'],native['exception']['actor']}
            scenario={s['id']:s for s in model['scenarios']}
            original_scenario=scenario['original']; steps={s['id']:s for s in original_scenario['steps']}
            for native_step in native['steps']:
                m=mapping[native_step['id']]; s=steps[m['local_step']]
                assert m['pattern']==native_step['pattern'] and s['pattern_ref']=='pattern:'+native_step['pattern']
                assert m['actor']==native_step['actor']==model_roles[s['role']] and m['source_guard']==native_step['guard']
                assert set(s['needs'])==set(m['needs'])=={mapping[n]['local_step'] for n in native_step['needs']}
                assert native_step['action'] in s['action'] and native_step['proof'] in s['proof']
            original_exception=native['exception']; exception=replay['source_exception']
            assert exception['before']==mapping[original_exception['before']]['local_step']
            assert exception['native_before']==original_exception['before'] and exception['pattern']==original_exception['pattern']
            assert model_roles[exception['owner']]==original_exception['actor']
            for k in ('recovery','proof'): assert exception[k]==original_exception[k]==original_scenario['interruption'][k]
            assert replay['privacy_boundary']==native['boundary'] and replay['success_measure']==native['measure']
            assert set(scenario)=={'original','transfer','correction'}
            assert len({s['trigger'] for s in scenario.values()})==3 and all(s['classification']=='fictional_simulation' for s in scenario.values())
            assert replay['projection']['public_release_authorized'] is False
            frame=replay['source_frame']['id']; assert frame in frame_ids and f'`{frame}`' in frame_index
            for b in overlay['bindings']:
                c=caps[b['capability_id']]; owner(b['capability_id'])
                assert c['adopted_contract'] is None and b['evidence_locator'] in {e['locator'] for e in c['evidence']}
            assert {b['model'] for b in overlay['bindings']}=={m['id'] for m in pack['models']}
            assert any(b['need']=='required' and b['mode']=='handoff_proposal' for b in overlay['bindings'])
            result.append({'assignment':tid,'version':pack['version'],'archive_sha256':row['archive_sha256'],'frame_id':frame,'namespace':'pass','source_graph':'pass','original_exception':'pass','candidate_overlay':'pass','screening':'pass_heuristic','local_review':'reviewed_candidate','domain_review':'pending','owner_qualification':'blocked','native_effect':False})
        for z in opened.values(): z.close()
    return result
if __name__=='__main__':
    print(json.dumps(check(sys.argv[1],sys.argv[2]),indent=2))
