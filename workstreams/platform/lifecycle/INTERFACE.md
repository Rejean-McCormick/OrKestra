# P007 — Recipe lifecycle and owner receipt tracking

Draft version 0.1.0; isolated local review candidate, not an owner adapter.
Entry point: `run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict`.
The frozen workstream envelope is unchanged. All inputs and fixtures are fictional.
The module owns review intent fingerprints, candidate comparison and a
read-only reducer over exact intent/receipt references. It does not own a
WorldRelease, capsule, platform Release Set, operational run, native decision,
security authorization, actual receipt, privileged command or rollback action.

## Operations and I/O

Complete executable request/result pairs live under `fixtures/`. The input
payload schemas and successful result payload schemas are closed in
`contract.json`; a blocked/rejected result has empty data and a safe issue.

| Operation | Example request / result | Local behavior |
| --- | --- | --- |
| prepare_build_intent | request-prepare_build_intent.json / result-prepare_build_intent.json | Verify scoped candidate and exact dependencies; derive immutable intent hash and required reviewer list. No prior or non-build effect accepted. |
| explain_upgrade | request-explain_upgrade.json / result-explain_upgrade.json | Compare base/adapted/proposed design projections; classify incoming-only, local-only, converged and conflicting changes. Return paths, not values. Require explicit review even with no conflict. |
| verify_receipt | request-verify_receipt.json / result-verify_receipt.json | Check previously recorded fictional intent, independently observed receipts and current fixture time. Return completed fictional review only if all parties' independent observations match. |
| verify_receipt (separate effects) | request-separate-activation.json and request-separate-rollback.json, request-separate-upgrade.json plus paired results | Inspect separate, previously configured fictional intents; activation and rollback flags always false. |

All operation payloads have classification=fictional, explicit fictional
scope/subject/role/recipe identifiers and source_version=2026-12-23.
A candidate reference is the exact local recipe revision version and artifact
digest, not a native Release identifier. The P006 resolver fixture registry
binds recipe and revision to the stored compile_candidate data. A build intent
pins intent_id, effect=build, target and prior=null. For example, the successful
result (excerpt from the full fixture) contains:

```json
{
  "review_state": "candidate-intent-prepared",
  "checked_review_parties": [],
  "native_acceptance": false,
  "native_qualification": "unresolved",
  "native_handoff_state": "blocked",
  "activation_performed": false,
  "rollback_performed": false
}
```

An upgrade explanation takes base/adapted/proposed exact refs. It requires a
strictly newer proposed version than the base and never permits differing
digests under the same revision. It compares target, World projection,
source references and Universe design fields. Maps are recursively compared
using JSON Pointer-style paths; arrays are atomic except the sorted source
reference list, and worlds are keyed by exact World key. It performs no
automatic merge, migration, version update or rollback.

Receipt verification takes the complete intent binding, its exact
intent_sha256 and a closed receipt_refs list (id, issuer capability, digest).
It does not accept a receipt body, claimed permission or caller time. Verified
review returns review_state=fictional-review-receipts-checked, exact checked
reviewer capability IDs, and the same blocked-native fields shown above.
The explicit fixture registry has separate build, activation, upgrade and rollback
intents. An upgrade receipt observation is also supported when a separately
recorded intent pins a newer target and older prior. Rollback instead pins an
older target and newer prior, with different digests; it cannot be derived from
a build, upgrade comparison, backup reference or historical diagnostic result.
No implicit rollback/retry or recovery is implemented.

## Review reducer and invariants

1. Bound plain JSON depth, size, item count and scalar lengths. Validate frozen
   envelope, slug, operation and closed payload. Verify raw frozen index bytes
   and all four installed predecessor contract/module pins on each operation.
2. Require scope/subject/role/recipe-bound identity and policy fixture
   confirmation. Exact binding includes operation, correlation ID, source
   capture date and canonical payload digest; policy and identity are rechecked
   before returning any metadata. Denials yield no data or owner error detail.
3. Resolve each explicitly selected candidate via P006 fixture projection.
   Validate actual installed P006 compile_candidate success data schema, local
   canonical candidate digest, same scope, preflight/candidate digest and
   blocked native state. Reject duplicate World keys. P006 native preflight
   is not qualification. The embedded schema is the installed local contract
   shape, not a native parser.
4. For build, derive the stable local intent fingerprint and record no owner
   acceptance, native readiness, activation or rollback. This is a pure
   function and repeated identical requests have identical outputs. For
   verification, independent fixture history must already contain the exact
   complete intent and fingerprint. Neither prepare nor verify writes history.
5. Each effect requires separate review observations from Capsule Manager,
   Worlds, Linux platform and independent KonnaxionDiag. These are conservative
   local proposed review gates, not a universal native workflow or proof that
   all those owners actually require the same approval sequence. Exact effect,
   actor, role, recipe, scope, prior/target revision and intent hash bind every
   receipt. A separate issuer fixture observation must match the P021
   documentary observation. Receipt ID, issuer, digest, decision, revocation
   and time window must all agree; duplicate/missing/out-of-scope references
   block. A bounded injected independent fixture clock supplies time. The
   diagnostic observation has a conservative maximum 900-second window;
   this does not implement the native Gate, nonce or continuation protocol.
   Time and policy are rechecked on every replay; there is no cached grant.
6. The reducer is stateless: candidate prepared or fictional review receipts
   checked, not built/ready/active. Good fixture observations have
   native_verified=false and native_authenticated=false. No output is a
   signature, real acceptance receipt or owner command. The hash is sorted-key
   canonical local JSON SHA-256, not RFC 8785 or a native signature.
   A trusted integration fixture injector is the test trust boundary: two
   colluding fixture ports cannot be treated as cryptographic authentication.
   Native authentication and actual owner evidence are explicitly unresolved.

## Dependency ports and I003 gaps

The source snapshot is the installed 156-candidate campaign snapshot.
Exact contract and module bytes of P006/P008/P009/P021 are pinned in
contract.json. All callable ports are explicitly injected; no sibling imports,
runtime calls or dynamic resolution. Every proposed facade call has
classification=fictional, exact binding and operation-specific context;
response returns the exact binding/context, classification=fictional,
fixture_only=true and closed data defined in the contract. These facades
must not be wired directly to the installed workstream modules.

- P006: installed compile_candidate produces local candidate data, no artifact
  registry lookup or lifecycle revision binding. The proposed resolver returns
  the exact installed result data schema for a stored candidate; I003 must
  review the reference registry and authorization scope.
- P008: installed resolve_context only covers civic Konnaxion, Orgo and
  Koali Spaces. It does not cover the four lifecycle owners. Proposed
  scope-bound fictional identity resolver never grants authority.
- P009: installed authorize_action_intent only covers its exact owner enum,
  not this lifecycle decision set. Proposed lifecycle-review policy is a
  separate fixture facade; do not substitute another owner's identity.
- P021: installed verify_receipt concerns specific documentary IK profile
  observations and cannot authenticate lifecycle receipts. Proposed
  documentary receipt observation has exact fixture bindings and
  native_verified=false. No historical IK profile lock makes this route adopted.
- intent-fixture, clock-fixture and owner-fixture are explicitly local,
  independently configured read-only registries/clock in test code. A response
  must not be supplied by user payload or generated by an owner's real API.

## Owner boundaries and source evidence

All five catalogue capabilities and exact evidence file hashes are retained;
supplementary owner source/schema pins and actual observed native versions
are in contract.json. No exact adopted P007 native contract is available.
Worlds nested v3 / engine 0.3.7 keeps seed selection, build and assignment of
WorldRelease separate. Capsule Manager's V6.11 development flow and
SAFE_INSTANCE_UPDATE_LIFECYCLE describe preparation versus deployment and
recovery_required rather than automatic restore. Its backup/restore/rollback
documentation distinguishes actual owner-controlled effects. KonnaxionDiag
V6.11.6 continuation records an expired Gate as blocking even with intact
evidence, with signed independent revalidation, no TTL renewal, no cross-run
evidence mixing and no blind repeat. P007 does not implement the native
continuation or label development as Standard-qualified. Observed diagnostic
release authorization/release set schemas are v1. Linux platform Decision
Receipt schema specifies 2.0.0; its signed Release Set has independent channel
versions and explicit compatibility/admission. No lock or local test activates
a release. Konductor ABI 2.0 is a structural reference; its owner alone runs
agents and reconciles unknown effects. Agent execution is not a P007 effect.

The frozen baseline assembly planner remains the review target: its fixture
plan retains simulation_only=true, native_effect=false, no cross-scope data
access and blocked/unresolved owner handoff. P007 neither changes the planner
nor asserts a real World topology or grants. No native PEP, host action,
publication, restore, transport, actual acceptance or deployment.

I003 must review payload compatibility with the former 0.1.0 draft, proposed
facades, immutable intent history, fixture trust, revocation and version pin
updates. I004 must independently resolve exact owner-authorized contracts,
scope, policies, signed native approval and diagnosis, source/release version,
receipt authentication, validity, recovery and rollback boundaries. No local
review state constitutes native approval.

## Reproduce

From repository root, Python 3.11+ with the existing jsonschema dependency:

```sh
python -m unittest discover -s workstreams/platform/lifecycle/tests -v
python tools/check_workstream_contract.py workstreams/platform/lifecycle/fixtures/request-prepare_build_intent.json workstreams/platform/lifecycle/fixtures/result-prepare_build_intent.json
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python -m orkestra assembly examples/assembly-municipal-personal.json
python tools/verify_upstream.py PATH_TO_EXPANDED_SMARTDUMP.zip
python tools/verify_ecosystem.py PATH_TO_EXPANDED_SMARTDUMP.zip
```

Validate all thirteen fixture pairs, not just the example. On Windows set
PYTHONUTF8=1. Set PYTHONDONTWRITEBYTECODE=1 to prevent external bytecode writes.
