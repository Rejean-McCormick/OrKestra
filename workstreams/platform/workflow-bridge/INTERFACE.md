# P019 — Workflow and mission-frame rehearsal adapter

Version 0.1.0; review candidate, not an adopted profile.

## Entry point and operations

Call `run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict`.
Use the frozen `orkestra.workstream-request/1.0` and
`orkestra.workstream-result/1.0` envelopes. All operations are synchronous,
stateless, data-only and simulation-only. `contract.json` defines the closed
operation payloads, result shapes and proposed injected port contracts.
Examples are complete, executable fixture pairs in `fixtures/`; all subjects,
authority, trace evidence and review responses are fictional.

| Operation | Input example | Expected result example |
|---|---|---|
| `resolve_workflow` | `request-resolve_workflow.json`: fictional scope/subject, exact W001 1.2.1 member pin, selected local role-w001 revision/recipe/model/scenario, optional exact neutral frame | `result-resolve_workflow.json`: source decision IDs, AND prerequisites, guards, interruption, referenced M IDs and fixture-only frame association; native graph blocked |
| `compile_rehearsal` | `request-compile_rehearsal.json`: same reference selection, complete decision-to-step mapping and explicitly requested ABI reference | `result-compile_rehearsal.json`: deterministic rehearsal and plan hash with independently checked evidence/actor/mapping pins and fixture ABI review |
| `replay_fixture` | `request-replay_fixture.json`: same selection/mapping, expected plan hash, fictional completed events in dependency-compatible order, explicit interruption | `result-replay_fixture.json`: paused fictional trace, completed D01/D03/D02, remaining D04/D05/D06, no eligible advancement while paused |

Additional pairs demonstrate completed replay, a different workflow W015,
insufficient mapping coverage, unavailable dependency, stale source version,
invalid local policy, scope denial, denied guard, denied trace, unresolved
frame, unknown ABI, malformed input, mismatched dependency proof and duplicate
mapping. Non-success results omit subject/selection/graph data.

## Dependencies and proposed ports

All ports are functions injected by a local test harness, not imported sibling
modules or network adapters. The predecessor contract bytes are pinned in
`contract.json` and checked locally before every dependency call. Exact
correlation includes the parent request ID and dependency input digest.

- **P001 / resolve_revision**: exact scope, pack ID, version, pack and overlay
  byte hashes; only matching candidate-only revision/provenance and deterministic
  local review receipt are accepted. An owner admission, live deployment or
  native qualification is never inferred.
- **P015 / resolve_ref**: exact catalogue capability and source-member locator,
  capture version and expected digest; requires the matching catalogue-only
  response. This predecessor does not resolve individual upstream W/M archive
  members through that operation. An independently verified, pinned structural
  source projection supplies those references.
- **P003 / check_compatibility**: pinned UTF-8 pack and overlay bytes, one exact
  recipe node and empty edges; matching scoped compatibility, no conflicts
  and no native qualification or permission. Handoff remains blocked natively.
- **fixture-authority**: independent test policy validates exact scope,
  subject, operation, request ID, input digest and phase before any lookup and
  after computation. Revocation, denial or mismatched evidence fails closed.
- **frame-review**: only if requested; validates exact neutral catalogue ID,
  version and digest, selected model reference and independent scoped fixture
  association. A source frame is not an executable mission.
- **konductor-fixture**: only if ABI review requested; accepts an exact observed
  structural ABI version and schema digest in a fictional reference check.
  Never submits a MissionRequest, calls dry-run, or accepts a native receipt.
- **replay-evidence**: independent fictional review of the exact scope/subject,
  plan and trace digest; a caller's assertion or hash alone cannot advance
  replay. The full per-port request/response schemas are in the contract.

## Invariants and owner boundaries

Source member file-byte/version pins and frozen catalogue/index digests stay
unchanged. The local graph lock contains structural IDs, guard values, references,
prerequisite arrays and hashes of source-native text, not a competing Workflow
Codex or replicated mission catalogue. The selection must resolve from safe
pack/overlay paths with exact bytes and pass existing core validation. The
decision mapping must be bijective over the selected scenario steps; pattern,
prerequisite structure and exact role-label hash must agree. Local and source
proof/recovery hashes are kept separately. No actor label grants permissions.

Compile preserves native guard flags, AND joins, pattern IDs and exact
interruption targets; replay requires the same plan digest and independently
reviewed fictional evidence. It rejects duplicate events, premature dependent
steps and denied or missing guarded evidence. Independent branches may be
documented in either prerequisite-compatible order. An interruption pauses
before its target, not after; the output cannot schedule work. All output is
documentary, and native qualification is always blocked. No call changes an
owner's records, sends a task, activates a mission, creates authority, grants
access, dispatches with Orgo or creates a cross-Universe edge.

Workflow Codex and Kontexte retain their source/meaning authority. Kompose
owns its preview contract; Konductor owns native mission ABI and execution
decisions; Orgo owns dispatch; Akor owns its guidance. Catalogue references
are design evidence only. The observed schemas and versions listed in
`contract.json` do not imply adoption, access, current applicability, or a
supported connection. DaaT and IK are not activated.

## Integration and test commands

From the staged repository root (Python 3.11+, existing baseline dependencies):

```sh
python -m unittest discover -s workstreams/platform/workflow-bridge/tests -v
python -m unittest discover -s tests -v
python -m orkestra validate
python tools/check_workstream_contract.py workstreams/platform/workflow-bridge/fixtures/request-resolve_workflow.json workstreams/platform/workflow-bridge/fixtures/result-resolve_workflow.json
```

Run the last command for each corresponding request/result pair; no extra
test import path is required. The module is a local candidate, not a new
shared runtime. I003 must review the tightened payloads, predecessor pins,
proposed fixture-policy ABI and exact owner contracts before staged integration.
Missing or unsupported versions, policies, review evidence or real owner
qualification stay unresolved/blocked. Do not install a new owner adapter or
replace frozen sources based on a local test pass.
