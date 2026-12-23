"""Review staged candidate workstreams; run reviewed tests in separate Python processes.

This script is intentionally local: no owner endpoint discovery, no authorization,
and no native effects. Run from any directory by explicit path.
"""
import argparse
import ast
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import zipfile
from jsonschema import Draft202012Validator

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]

def read(p): return json.loads(p.read_text())
def hd(p): return sha256(p.read_bytes()).hexdigest()
def validate(s,v): Draft202012Validator(s).validate(v)

def review(source_dir,run_tests=True):
    tasks=[x for x in read(ROOT/'branch-prompts/manifest.json')['branches'] if x['lane']=='Platform']
    cats={x['capability_id']:x for x in read(ROOT/'library/ecosystem/catalog.json')['components']}
    req=read(ROOT/'schemas/workstream-request.schema.json')
    res=read(ROOT/'schemas/workstream-result.schema.json')
    rows=[]
    for task in tasks:
        d=ROOT/task['path']; c=read(d/'contract.json'); ident=task['task_id']
        assert c.get('assignment',c.get('task_id'))==ident,ident
        assert c.get('slug',c.get('workstream'))==d.name,ident
        assert c['version']=='0.1.0' and set(c['operations'])==set(task['models']),ident
        files={}
        for f in sorted(d.rglob('*')):
            assert not f.is_symlink(), (ident,'symlink')
            if f.is_dir() or '__pycache__' in f.parts: continue
            rel=f.relative_to(d).as_posix()
            assert rel in ('module.py','contract.json','INTERFACE.md','REVIEW.md','tests/test_module.py') or rel.startswith('fixtures/') and rel.endswith('.json'),(ident,rel)
            assert f.stat().st_size<1_000_000,(ident,rel)
            files[rel]=hd(f)
        assert {'module.py','contract.json','INTERFACE.md','REVIEW.md','tests/test_module.py'} <= files.keys()
        # Assert source/contract evidence byte identity before local execution.
        owners=c.get('owner_references',c.get('owner_dependencies',[]))
        assert set(r['capability_id'] for r in owners)==set(task['ecosystem_capabilities']),ident
        evidence=0
        for r in owners:
            o=cats[r['capability_id']]
            assert r['native_contract_version'] is None and r['native_contract_digest'] is None,ident
            assert r['evidence']==o['evidence'],ident
            with zipfile.ZipFile(source_dir/o['archive']) as z:
                for e in r['evidence']:
                    assert sha256(z.read(e['locator'])).hexdigest()==e['sha256'],ident
                    evidence+=1
        # Static review guardrails (not a general-purpose security sandbox).
        source=(d/'module.py').read_text()
        tree=ast.parse(source)
        imports=[]
        for node in ast.walk(tree):
            if isinstance(node,ast.Import):imports.extend(x.name for x in node.names)
            elif isinstance(node,ast.ImportFrom):imports.append(node.module or '')
        assert all(x.split('.')[0] in {'pathlib','typing','hashlib','json','jsonschema','orkestra','datetime','re'} for x in imports), (ident,imports)
        assert not any(x in source for x in ('subprocess.','os.system(','eval(','exec(','requests.','urllib.','socket.')),ident
        requests={}; pairs=[]
        for f in sorted((d/'fixtures').glob('request-*.json')):
            q=read(f);validate(req,q);requests[(q['operation'],q['request_id'])]=(f,q)
        for f in sorted((d/'fixtures').glob('result-*.json')):
            r=read(f);validate(res,r)
            qf,q=requests[(r['operation'],r['request_id'])]
            assert r['workstream']==q['workstream']==d.name
            if r['status']=='ok':
                operation=c['operations'][q['operation']]
                validate(operation.get('request',operation.get('request_schema')),q['payload'])
                validate(operation.get('result',operation.get('result_schema')),r['data'])
            assert r['native_effect'] is False and r['simulation_only'] is True
            pairs.append({'request':str(qf.relative_to(d)),'result':str(f.relative_to(d)),'status':r['status']})
        assert set(requests)=={(read(d/x['request'])['operation'],read(d/x['request'])['request_id']) for x in pairs},ident
        results=None
        if run_tests:
            env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'}
            command=[sys.executable,'-m','unittest','discover','-s',str(d/'tests'),'-v']
            run=subprocess.run(command,cwd=ROOT,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=120)
            results={'command':['python','-m','unittest','discover','-s',str(d.relative_to(ROOT)/'tests'),'-v'],'exit_code':run.returncode,'output':run.stdout}
        rows.append({'task_id':ident,'version':c['version'],'namespace':task['path'],'dependencies':task['dependencies'],'status':'reviewed-local-candidate' if results and results['exit_code']==0 else 'candidate-not-qualified','source_evidence_count':evidence,'files':files,'fixture_pairs':pairs,'tests':results,'native_qualified':False,'operational_deployed':False,'owner_refs':[r['capability_id'] for r in owners]})
        print(ident,len(pairs),'pairs, tests',None if results is None else results['exit_code'],flush=True)
    return {'format':'orkestra.platform-review/1.0','source_pins':{'upstream_sha256':hd(ROOT/'library/upstream/index.json'),'ecosystem_sha256':hd(ROOT/'library/ecosystem/catalog.json')},'workstreams':rows,'native_qualified':False,'gate_complete':False}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--source-dir',type=Path,required=True);ap.add_argument('--output',type=Path,default=HERE/'reviewed-module-manifest.json')
    args=ap.parse_args();data=review(args.source_dir);args.output.write_text(json.dumps(data,indent=2)+'\n')
    if any(r['tests']['exit_code'] for r in data['workstreams']):return 1
    return 0
if __name__=='__main__':sys.exit(main())
