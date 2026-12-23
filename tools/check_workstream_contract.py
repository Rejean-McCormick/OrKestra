"""Validate request/result JSON envelope fixtures only; does not execute modules."""
import argparse,json,sys
from pathlib import Path
from jsonschema import Draft202012Validator
ROOT=Path(__file__).resolve().parent.parent
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('request');parser.add_argument('result')
    args=parser.parse_args()
    try:
        request,result=(json.loads(Path(p).read_text(encoding='utf-8')) for p in (args.request,args.result))
        for name,data in [('workstream-request',request),('workstream-result',result)]:
            v=Draft202012Validator(json.loads((ROOT/'schemas'/f'{name}.schema.json').read_text()))
            v.validate(data)
        for field in ('workstream','operation','request_id'):
            if request[field]!=result[field]:
                raise ValueError(f"correlation mismatch: {field}")
    except Exception as e:
        print(f"INVALID: {e}",file=sys.stderr);return 2
    print('VALID: envelope fixtures only; module logic not executed')
    return 0
if __name__=='__main__':raise SystemExit(main())
