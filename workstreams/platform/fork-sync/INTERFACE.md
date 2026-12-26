# P018 — Recipe fork and pinned-reference update

Local review candidate, draft 0.1.0. Create immutable local fork plan; derive three-way upstream diff; propose conflict review.

## Operation contracts and examples
Frozen request/result envelope; closed schemas in contract.json.
- `create_fork_plan`: fixtures/request-fork.json and fixtures/result-fork.json.
- `diff_upstream`: fixtures/request-diff.json and fixtures/result-diff.json.
- `propose_merge`: fixtures/request-merge.json and fixtures/result-merge.json.

## Ownership and port proposals
P001 versioned design observation, P015 evidence for base/upstream and scoped dependencies, P017 review observation is proposed (current P017 compares claims, not general recipe compatibility). Overlay only design label, models and bounded param-* fields; no permissions.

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
python -B -m unittest discover -s workstreams/platform/fork-sync/tests -v
python tools/check_workstream_contract.py REQUEST RESULT
python -m orkestra validate
python -m unittest discover -s tests -v
```
Validate all 16 paired fixtures. No real assets, credentials or
owner receipt. No native admission, release or deployment.
