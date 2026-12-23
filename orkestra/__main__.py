import argparse,json,sys
from .ecosystem import load_ecosystem, load_bindings, assembly
from .core import load_catalog,build_index,preview,read,personal_view,compare,ValidationError

def main():
    p=argparse.ArgumentParser(prog="orkestra",description="Offline library design and preview; no native runtime effects")
    sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("validate")
    sub.add_parser("ecosystem")
    idx=sub.add_parser("index"); idx.add_argument("--query"); idx.add_argument("--domain"); idx.add_argument("--workflow")
    for command in ("preview","view","compare","assembly"):
        sub.add_parser(command).add_argument("input")
    args=p.parse_args()
    try:
        if args.cmd in ("validate","index","preview"):
            catalog,upstream=load_catalog()
            if args.cmd=="validate":
                eco,caps,pin,bindings=load_bindings(packs=catalog)
                result={"valid":True,"packs":len(catalog),"upstream_refs":len(upstream["entries"]),"ecosystem_components":len(caps),"binding_overlays":len(bindings),"ecosystem_sha256":pin,"qualification":"offline_schema_and_semantic_checks_only"}
            elif args.cmd=="index": result=build_index(catalog,upstream,query=args.query,domain=args.domain,workflow=args.workflow)
            else: result=preview(read(args.input),catalog)
        elif args.cmd=="ecosystem":
            result,_,_=load_ecosystem()
        elif args.cmd=="assembly":result=assembly(read(args.input))
        elif args.cmd=="view":result=personal_view(read(args.input))
        else:result=compare(read(args.input))
        print(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False))
        return 0
    except (ValidationError,OSError,ValueError) as e:
        print(f"OrKestra: {e}",file=sys.stderr); return 2

if __name__=="__main__":
    raise SystemExit(main())
