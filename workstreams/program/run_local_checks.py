"""Reproduce local checks with no network or native owner calls.

Run from repository root. Tests are individually launched; no unreviewed
archive is auto-extracted or loaded.
"""
import json, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def run(cmd):
    a=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
    return {'command':cmd,'returncode':a.returncode,'stdout':a.stdout,'stderr':a.stderr}
def main():
    p=sys.executable
    tests=[
        [p,'-m','orkestra','validate'],
        [p,'-m','unittest','discover','-s','tests','-v'],
        ['node','--test','tests/launchpad.test.js'],
    ]
    for task in json.loads((ROOT/'branch-prompts/manifest.json').read_text())['branches']:
        if task['task_id'].startswith('R'):
            tests.append([p,task['path']+'check_replay.py'])
        elif task['task_id'].startswith('P'):
            tests.append([p,'-m','unittest','discover','-s',task['path']+'tests','-v'])
    if (ROOT/'workstreams/integration/platform-assembly/validate_fixture.py').is_file():
        tests.append([p,'workstreams/integration/platform-assembly/validate_fixture.py'])
    if (ROOT/'workstreams/integration/platform-assembly/test_scoped_view.py').is_file():
        tests.append([p,'workstreams/integration/platform-assembly/test_scoped_view.py'])
    if (ROOT/"workstreams/integration/platform-assembly/test_multi_recipe.py").is_file():
        tests.append([p,"workstreams/integration/platform-assembly/test_multi_recipe.py"])
    if (ROOT/"workstreams/integration/personal-knowledge-ui/test_local_projection.py").is_file():
        tests.append([p,"workstreams/integration/personal-knowledge-ui/test_local_projection.py"])
    records=[]
    for c in tests:
        try:r=run(c)
        except FileNotFoundError:r={'command':c,'returncode':127,'stdout':'','stderr':'Tool unavailable'}
        records.append(r)
    print(json.dumps(records,indent=2))
    return int(any(r['returncode'] for r in records))
if __name__=='__main__':sys.exit(main())
