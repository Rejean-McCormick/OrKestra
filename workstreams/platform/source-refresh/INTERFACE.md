# P014 — Source refresh planning and evidence handoff

Local review candidate, draft 0.1.0. Register a review source intent, compare exact revisions and propose owner review.

## Operation contracts and examples
Frozen request/result envelope; closed schemas in contract.json.
- `diff_snapshot`: fixtures/request-diff.json and fixtures/result-diff.json.
- `propose_update`: fixtures/request-propose.json and fixtures/result-propose.json.
- `register_source`: fixtures/request-register.json and fixtures/result-register.json.

## Ownership and port proposals
P015 provenance, P013 dossier-reference eligibility, P010 lineage reference; separate fixture custody and rights record and trusted fixture date window. The observations are a proposed facade: no Skope acquisition or DaaT connection.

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
python -B -m unittest discover -s workstreams/platform/source-refresh/tests -v
python tools/check_workstream_contract.py REQUEST RESULT
python -m orkestra validate
python -m unittest discover -s tests -v
```
Validate all 15 paired fixtures. No real assets, credentials or
owner receipt. No native admission, release or deployment.
