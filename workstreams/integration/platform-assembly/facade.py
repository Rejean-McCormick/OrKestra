"""Explicit reviewed local fixture dispatch; caller must supply approved file digests.
No module discovery, no native connector and no promise of port interoperability.
"""
import hashlib, importlib.util, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
def dispatch(task_id,request,ports,approved):
    if not isinstance(approved,dict) or task_id not in approved or not task_id.startswith('P'):
        raise ValueError('Workstream is not approved for fixture dispatch')
    manifest=json.loads((ROOT/'branch-prompts/manifest.json').read_text())
    candidates=[x for x in manifest['branches'] if x['task_id']==task_id]
    if len(candidates)!=1:raise ValueError('Unknown workstream')
    candidate=candidates[0]
    folder=ROOT/candidate['path']
    paths={name:folder/name for name in ('module.py','contract.json')}
    for name,p in paths.items():
        if p.is_symlink() or p.parent.is_symlink() or hashlib.sha256(p.read_bytes()).hexdigest()!=approved[task_id].get(name):
            raise ValueError('Unreviewed or modified module/contract')
    spec=importlib.util.spec_from_file_location('reviewed_'+task_id,paths['module.py'])
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    result=mod.run(request,ports)
    if result.get('native_effect') is not False or result.get('simulation_only') is not True:
        raise ValueError('Non-LOCAL result is forbidden')
    return result
