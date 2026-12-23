"""Check the exact pinned upstream file hashes against the owner's SmartDump.
Read-only. Does not extract files, parse claims, or attest rights/current truth.
Usage: python tools/verify_upstream.py /path/to/kOA_SMARTDUMP.zip
"""
import argparse, hashlib, io, json, sys, zipfile
from pathlib import Path

def verify(index_path, archive_path):
    index=json.loads(Path(index_path).read_text(encoding="utf-8"))
    observed={}
    with zipfile.ZipFile(archive_path) as outer:
        for key,ref in index["entries"].items():
            identity=(ref["archive"],ref["locator"])
            if identity not in observed:
                # Read only archive members named by the pinned index; no filesystem extraction.
                observed[identity]=None
        for name in sorted({k[0] for k in observed}):
            data=outer.read("smartdump/"+name)
            with zipfile.ZipFile(io.BytesIO(data)) as inner:
                for archive,locator in sorted(observed):
                    if archive==name:
                        observed[(archive,locator)]=hashlib.sha256(inner.read(locator)).hexdigest()
    mismatch=[key for key,ref in index["entries"].items() if observed[(ref["archive"],ref["locator"])]!=ref["sha256"]]
    return {"reference_entries":len(index["entries"]),"unique_source_files":len(observed),"hash_mismatches":mismatch,"verified":not mismatch,"scope":"archive-member bytes only, no source fact, signature, rights or deployment verification"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("smartdump")
    p.add_argument("--index",default=Path(__file__).resolve().parent.parent/"library/upstream/index.json")
    args=p.parse_args()
    try:
        result=verify(args.index,args.smartdump)
        print(json.dumps(result,indent=2))
        return 0 if result["verified"] else 2
    except (ValueError,OSError,KeyError,zipfile.BadZipFile) as e:
        print(f"Source verification failed: {e}",file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
