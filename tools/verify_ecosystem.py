"""Read-only verification of expanded capture and exact owner source evidence."""
import argparse, hashlib, io, json, sys, zipfile
from pathlib import Path

def hash_bytes(data):
    return hashlib.sha256(data).hexdigest()

def verify(catalog_path,archive_path):
    catalog=json.loads(Path(catalog_path).read_text(encoding="utf-8"))
    with open(archive_path,"rb") as f:
        actual=hashlib.file_digest(f,"sha256").hexdigest()
    problems=[]
    if actual != catalog["source_sha256"]: problems.append("outer capture digest mismatch")
    count=0
    with zipfile.ZipFile(archive_path) as z:
        for c in catalog["components"]:
            raw=z.read("smartdump/"+c["archive"])
            if hash_bytes(raw)!=c["archive_sha256"]: problems.append(c["id"]+": snapshot digest mismatch")
            with zipfile.ZipFile(io.BytesIO(raw)) as inner:
                for e in c["evidence"]:
                    count+=1
                    if hash_bytes(inner.read(e["locator"]))!=e["sha256"]:
                        problems.append(c["id"]+": "+e["locator"]+": file digest mismatch")
    return {"components":len(catalog["components"]),"evidence_files":count,"verified":not problems,"mismatches":problems,"scope":"source archive and selected file-byte hashes only; no owner adoption, factual accuracy, permissions or qualification"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("smartdump")
    p.add_argument("--catalog",default=Path(__file__).resolve().parent.parent/"library/ecosystem/catalog.json")
    args=p.parse_args()
    try:
        out=verify(args.catalog,args.smartdump)
        print(json.dumps(out,indent=2))
        return 0 if out["verified"] else 2
    except (OSError,ValueError,KeyError,zipfile.BadZipFile) as exc:
        print("Verification failed: "+str(exc),file=sys.stderr)
        return 2
if __name__=="__main__":raise SystemExit(main())
