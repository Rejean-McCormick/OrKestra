"""Reproducible per-assignment candidate archives, never automatic admission."""
import argparse, hashlib, json, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('destination',type=Path);args=ap.parse_args()
    target=args.destination.resolve()
    if target==ROOT or ROOT in target.parents:ap.error('destination must be outside repository')
    target.mkdir(parents=True,exist_ok=True)
    rows=[]
    for b in json.loads((ROOT/'branch-prompts/manifest.json').read_text())['branches']:
        source=ROOT/b['path']
        if not source.is_dir():continue
        entries=[]
        for p in sorted(source.rglob('*')):
            if p.is_symlink():raise ValueError('symlink in reserved namespace')
            if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc':
                entries.append(p)
        if not entries:continue
        archive=target/f"{b['task_id']}.zip"
        with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
            for p in entries:
                info=zipfile.ZipInfo(p.relative_to(ROOT).as_posix(),date_time=(2026,12,23,0,0,0))
                info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
                z.writestr(info,p.read_bytes())
        rows.append({'task_id':b['task_id'],'namespace':b['path'],'archive':archive.name,'sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'files':len(entries)})
    (target/'manifest.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(f'Wrote {len(rows)} assignment archives')
if __name__=='__main__':main()
