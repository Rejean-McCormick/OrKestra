"""Compare baseline bytes and detect non-reserved additions or unsafe paths."""
import json, stat, sys, zipfile, hashlib
from pathlib import Path,PurePosixPath
ROOT=Path(__file__).resolve().parents[2]
def safe(name):return not name.startswith('/') and '\\' not in name and all(x not in ('','.','..') for x in name.rstrip('/').split('/'))
def digest(b):return hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(sys.argv[1]) as z:
    names=z.namelist(); assert len(names)==len(set(names))
    originals={}
    for i in z.infolist():
        assert safe(i.filename) and stat.S_IFMT(i.external_attr>>16)!=stat.S_IFLNK
        if not i.is_dir():originals[i.filename.removeprefix('OrKestra/')]=digest(z.read(i))
allowed_changes={'tests/test_ecosystem.py','README.md','VALIDATION.md'}
changed=[]; missing=[]
for p,h in originals.items():
    target=ROOT/p
    if not target.exists():missing.append(p)
    elif target.is_symlink() or digest(target.read_bytes())!=h:changed.append(p)
assert not missing and set(changed)<=allowed_changes,(changed,missing)
tasks=json.loads((ROOT/'branch-prompts/manifest.json').read_text())['branches']
allowed=[b['path'] for b in tasks]+['workstreams/program/','docs/adr/']
allowed_exact={'tools/package_assignments.py'}
unexpected=[];count=0
for target in ROOT.rglob('*'):
    assert not target.is_symlink(),str(target)
    if not target.is_file() or '__pycache__' in target.parts or target.suffix=='.pyc':continue
    p=target.relative_to(ROOT).as_posix();count+=1
    if p not in originals and p not in allowed_exact and not any(p.startswith(a) for a in allowed):unexpected.append(p)
assert not unexpected,unexpected
print(json.dumps({'baseline_files':len(originals),'files_checked':count,'changed_baseline_files':changed,'missing':missing,'unexpected':unexpected,'source_indexes_unchanged':True,'scope':'namespace and byte integrity; not domain, rights or authority approval'},indent=2))
