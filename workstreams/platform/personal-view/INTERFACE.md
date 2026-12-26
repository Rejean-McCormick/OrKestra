# P012 — PerspectiveSpec and owner-surface routing

Local review candidate, draft 0.1.0. Group exact scoped route references; filter context; explain authorized visibility.

## Operation contracts and examples
Frozen request/result envelope; closed schemas in contract.json.
- `build_view`: fixtures/request-build.json and fixtures/result-build.json.
- `explain_why_visible`: fixtures/request-explain.json and fixtures/result-explain.json.
- `filter_context`: fixtures/request-filter.json and fixtures/result-filter.json.

## Ownership and port proposals
P008 supplies scoped actor observation, P009 exact reference policy, P011/P010/P019/P020 candidate reference observations, fixture-route supplies scoped key/return point and optional draft ref. Draft reference appears only in the active origin scope and requires an independent policy check. No routing, app shell or private content.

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
python -B -m unittest discover -s workstreams/platform/personal-view/tests -v
python tools/check_workstream_contract.py REQUEST RESULT
python -m orkestra validate
python -m unittest discover -s tests -v
```
Validate all 14 paired fixtures. No real assets, credentials or
owner receipt. No native admission, release or deployment.
