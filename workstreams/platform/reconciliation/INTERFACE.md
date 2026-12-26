# P017 — Contextual divergence and owner review case view

Local review candidate, draft 0.1.0. Compare scoped claim references, classify contextual relation and prepare review.

## Operation contracts and examples
Frozen request/result envelope; closed schemas in contract.json.
- `classify_relation`: fixtures/request-classify.json and fixtures/result-classify.json.
- `compare`: fixtures/request-compare.json and fixtures/result-compare.json.
- `prepare_review`: fixtures/request-review.json and fixtures/result-review.json.

## Ownership and port proposals
P015 evidence references, P009 policy, fixture claim observations and P016 alignment observation. Exact context/population/date, supported assertion kinds, measure/unit and revision lineage govern comparison. Both versions/evidence are retained if authorized.

Port callbacks receive a bound fixture query containing scope, subject, request
id, exact operation and payload digest, capture version, typed lookup and
predecessor contract hash. Replies must echo that exact query with
fixture_only=true and a closed data object matching the port schema. Missing,
malformed, wrong-scope or denied replies do not grant authority. The policy
is queried before and after use. Actual source/index and predecessor module
and contract bytes are checked before every run. There are no sibling imports,
runtime owner calls or state writes. The reference algorithm is local,
deterministic and non-effecting; local hashes are not native signatures.
Explicit fixture registries supply synthetic evidence, not request-supplied
authority. Fixture callbacks are a trust boundary, not cryptographic proof.

Installed predecessor operation names and exact hashes are recorded in
contract.json. These narrower observation facades are proposed I003 adapters,
not the actual predecessor payload dialect. No implicit approval or assumed
owner adoption. Actual owner capability IDs and source file pins are recorded
from the frozen catalogue; adopted contract version/digest remain unresolved.
The baseline assembly planner remains unmodified, and required owner handoffs
remain blocked.

## Reproduce
From repository root, Python 3.11+, existing jsonschema; set PYTHONUTF8=1.
```sh
python -B -m unittest discover -s workstreams/platform/reconciliation/tests -v
python tools/check_workstream_contract.py REQUEST RESULT
python -m orkestra validate
python -m unittest discover -s tests -v
```
Validate all 18 paired fixtures. No real assets, credentials or
owner receipt. No native admission, release or deployment.
