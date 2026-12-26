# P006 review — Owner-native candidate packaging

Status: **local validated review candidate; native preflight blocked**.
No owner contract adoption, production qualification, admission, deployment,
import, loading, activation, publication, actual permissions, credentials or
native effect occurred.

## Source and predecessor verification

- Staged snapshot: znapshot_OrKestra_12241729(3).zip, SHA-256
  `1be49b7edb0783697dd4b525195f0dc18f6ceb9842133e421ed810f355086c0b`.
- Expanded 2026-12-23 SmartDump SHA-256
  `d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526`.
- Both frozen indices verified at the requested pins. Source verifiers confirmed
  401 upstream references, 196 unique source files, 55 ecosystem components
  and 62 ecosystem evidence files; zero mismatches.
- Reviewed the five owner references and instructions in their captured
  archives; verified all five catalogue evidence entries plus six supplementary
  parser/document/profile pins in contract.json. Evidence establishes bytes,
  not facts, permission, live availability or redistribution rights.
- Observed nested-v3 layout, engine 0.3.7, kx-universe-pack/v1 and
  kx-world-pack/v1. Read the manifest examples, pack parser, scenario-header
  checks and Universe contract. Native owner parser and database-dependent
  validation were **not executed**. No standalone adopted P006 pack schema
  or authorized conversion interface was located in the supplied evidence.
  The tested schema is a closed local field projection derived from known
  fields, intentionally not an importable native manifest.
- P004 composer contract d14e66dffef3645c5ccfebbbfeff511c7214cba62c0bdec73078c034438b4e7b,
  P015 provenance contract 252315b936c7d3d7cc89344188b026bbdf24c45109c09434ed36295402ebf01a,
  P019 workflow-bridge contract e7e23af2a5817bbd4ed1194a245f0a08d5ac740395a0ee10f41a503d18c03b34.
  Corresponding installed module hashes in contract.json. These are review
  candidates, not admitted interfaces; no sibling code import or execution.

## Design choices and limitations

A stateless in-memory JSON artifact is preferable to serializing incomplete
native YAML into an import-discoverable layout. One independent scope per
request; repeat for other scopes. No cross-Universe edges or shared data.
The projection records source pack versions, never assigns owner-native seed
versions. The selected fictional rehearsal is recorded as digest evidence;
other scenario references remain unconverted. All topology is deliberately
unconverted. Missing or unsupported format pins, blocked dependencies, malformed
port responses, stale evidence, foreign scope or revoked fixture authorization
stop output safely. A locally valid compile result is not a passed native
preflight. Native preflight always blocks and returns a safe structured report.

I003 compatibility gaps: new closed P006 payload and result format 0.2, policy
check proposal, deterministic dependency correlation, and blocked status with a
structured preflight payload. P004 port is used at its installed payload
contract, with a locally constructed fixture based on reference assembly, not
an actual cross-workstream run. P015 and P019 are local fixture envelopes only.
I004 must obtain owner-adopted exact contract/schema digests and scenario field
mapping, native version assignment and collision review, independent owner
qualification and permission/receipt semantics. No unsupported capsule/IK/Orgo
conversion or actual owner effect can be inferred.

## Actual validation

Executed on the extracted staged snapshot with Python 3.11+ and existing
jsonschema dependency, PYTHONUTF8=1 and PYTHONDONTWRITEBYTECODE=1.

| Check | Result |
| --- | --- |
| P006 unit tests (including all fixture replays) | 34/34 PASS |
| Frozen request/result envelope fixture pairs | 11/11 PASS |
| Shared Python tests | 42/42 PASS |
| Node launchpad tests | 5/5 PASS |
| python -m orkestra validate | PASS, 143 packs and 143 overlays |
| Upstream / ecosystem verifiers | 401/401 and 55/55 PASS |
| Snapshot files outside reserved namespace | 3051/3051 preserved byte-for-byte |

Acceptance evidence: compile is deterministic; no fixture promoted, no native
candidate import attempted; mismatched exact version and source digest block;
unknown request/response fields reject/block; denied or revoked scope returns
empty data; every missing port blocks; native preflight yields
owner-native-contract-unresolved. Tests also exercise correlation, malformed
envelopes, wrong predecessor pin, foreign rehearsal/source, duplicate
rehearsals, response tampering and forged native-effect/receipt fields.

Module SHA-256:
`4f7c88957990ab0911ac480f00176ad4ef7166847a490cd99eab0712c4319818`.

Reproduction commands and exact example pairs in INTERFACE.md. The local
fixture-only acceptance evidence is not owner verification.
