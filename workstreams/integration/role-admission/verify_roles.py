"""Compare each candidate's decision/exception map to exact source bytes.

Pass original expanded SmartDump path; no owner code is loaded or executed.
"""
import hashlib, io, json, sys, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
def sha(b):return hashlib.sha256(b).hexdigest()
def check(path):
    manifest=json.loads((ROOT/'branch-prompts/manifest.json').read_text())
    cat=json.loads((ROOT/'library/ecosystem/catalog.json').read_text())
    with zipfile.ZipFile(path) as outer:
        archive=outer.read('smartdump/kOA-Workflow_Code_snapshot.zip')
    expected=next(c['archive_sha256'] for c in cat['components'] if c['repository']=='kOA-Workflow')
    if sha(archive)!=expected:raise ValueError('Workflow archive hash mismatch')
    results=[]
    with zipfile.ZipFile(io.BytesIO(archive)) as source:
        for b in manifest['branches'][:100]:
            f=ROOT/b['path'];w=b['roles'][0]; raw=source.read('data/roles/'+w+'.json');native=json.loads(raw)
            replay=json.loads((f/'replay.json').read_text());pack=json.loads((f/'pack.json').read_text())
            mapping=replay['decision_mapping'];mid={x['native_decision']:x['local_step'] for x in mapping}
            assert replay['workflow_sha256']==sha(raw)
            assert len(mapping)==len(native['steps']) and set(mid)=={d['id'] for d in native['steps']}
            assert len(set(mid.values()))==len(mid)
            byid={d['native_decision']:d for d in mapping}
            for n in native['steps']:
                d=byid[n['id']]
                assert d['pattern']==n['pattern'] and d['actor']==n['actor'] and d['source_guard']==n['guard']
                assert set(d['needs'])=={mid[x] for x in n['needs']}
            ex=native['exception'];r=replay['source_exception']
            assert (r['native_before'],r['pattern'],r['recovery'],r['proof'])==(ex['before'],ex['pattern'],ex['recovery'],ex['proof'])
            assert replay['success_measure']==native['measure'] and replay['privacy_boundary']==native['boundary']
            assert len(pack['recipes'])>=2 and len(pack['models'][0]['scenarios'])>=3
            assert replay['projection']['public_release_authorized'] is False
            results.append({'task_id':b['task_id'],'source_sha256':sha(raw),'pack_sha256':sha((f/'pack.json').read_bytes()),'bindings_sha256':sha((f/'bindings.json').read_bytes()),'decisions':len(mapping),'scenarios':len(pack['models'][0]['scenarios']),'status':'source-mapped-candidate','native_qualification':'unresolved'})
    return results
if __name__=='__main__':
    results=check(Path(sys.argv[1]));print(json.dumps(results,indent=2))
