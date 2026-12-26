# P021 — Adopted IK profile selection and external interop preflight

Local draft 0.1.0; review candidate, not admitted. Entry point:
`run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict`.
This is a design-time proposal and observation checker. It is not an IK participant,
adapter, bus, dispatcher, outbox, effect ledger, grant authority or retry service.

## Operations

All examples and ports are fictional. The frozen request/result envelopes are
unchanged. Each successful result is local only and has `simulation_only=true`,
`native_effect=false`. The exact closed schemas, including predecessor payload
schemas and each fixture port's correlation bindings, are in contract.json.

| Operation | Full input example | Full result example | Behavior |
| --- | --- | --- | --- |
| prepare_envelope | fixtures/request-prepare_envelope.json | fixtures/result-prepare_envelope.json | Select exact descriptor and payload-schema pins, validate data, independently preflight source, identity and policy, derive a stable local proposal/key and preserve the direct owner route. |
| verify_receipt | fixtures/request-verify_receipt.json | fixtures/result-verify_receipt.json | Observe a previously recorded proposal's fixture receipt by reference and digest, validate owner schema plus exact scope/direction/correlation/content binding. |
| retry_intent | fixtures/request-retry_intent.json | fixtures/result-retry_intent.json | Recheck the same gates and receipt; report the observed fixture state for owner reconciliation. Never replay, even if the observed receipt is retryable. |

Example request payload for `prepare_envelope`: use the full profile pin and
fictional intent in the linked request fixture. Fields are `scope`, `profile`
(id, version, descriptor digest, payload schema digest, sender, receiver, external),
`intent` (id, scope, version, subject, role, data_digest, correlation_id),
`source_version`, `identity_version`, and the local proposed `data`.
The actual payload is validated against the corresponding exact owner payload
schema. The result is an explicitly **non-dispatchable local object**, not an
IK envelope. For example, its route is:

```json
{"sender":"konnaxion","receiver":"orgo","mode":"direct-owner-exchange-reference","relay":null,"external_connector_active":false}
```

The result carries stable proposal digest, local idempotency key, local interaction
identifier and correlation ID. It does not carry authority claims, artifact bytes,
an IK `specversion`, real addresses, authorization receipts or the input data.
It explicitly records unresolved native handoff and any required artifact keys.

For `verify_receipt` and `retry_intent`, the input adds
`receipt_ref: {"id":"fictional-receipt-001","digest":"<exact local fixture fingerprint>"}`.
See the concrete digests and complete request/result JSON in fixtures. The
receipt comes from the injected observation port, never from a caller's state
claim. Example verified observation result:

```json
{"state":"accepted","effect_state":"unknown","native_verified":false,"native_handoff_state":"blocked","qualification":"unresolved","reconcile_with_owner":true}
```

Example retry evaluation of a failed receipt with unknown effect:

```json
{"state":"failed","effect_state":"unknown","native_verified":false,"native_handoff_state":"blocked","qualification":"unresolved","reconcile_with_owner":true,"retry_allowed":false,"dispatch_performed":false}
```

## Source-grounded selection

The supplied IK snapshot describes the reference implementation as
`2.0.0-dev.2` (v2 draft), wire schema `ik/1.1`. The raw file lock at
`contracts/locks/konnaxion-orgo-adopted-v1.lock.json` documents three historical
bilateral profiles. All six descriptor/payload hashes in the lock were
independently compared with actual archive member bytes. The active profile index
was inspected. Only the three exact tandem profiles are supported by this local
candidate, subject to synthetic scope policy and bilateral fixture confirmation:

- `governance.decision.execute/1.0.0`: Konnaxion -> Orgo; requires owner mandate
  and immutable DecisionRecord in the real protocol. P021 never constructs either.
- `accountability.impact.publish/1.0.0`: Orgo -> Konnaxion.
- `operational.reconsideration.recommended/1.0.0`: Orgo -> Konnaxion;
  non-authoritative event, final receipt forbidden.

The supplied Katalyse draft intake profile is a negative control: a schema-valid
payload is not sufficient, and the profile is blocked because it is not in the
observed active tandem lock. Other IK profiles, historical Kristal versions, Orgo
local profiles, unsupported endpoints and unreviewed native modes are unavailable.
Version and digest mismatches block, not silently downgrade or fall back.
DaaT is external only. Its dated owner declaration (2026-12-12) states zero
active connections; no connector path or internal relay exists in P021.
The extra Konnaxion catalogue source was selected because it is the direct
bilateral counterpart to Orgo. It is not a new owner dependency for unrelated
traffic. All catalogue and supplementary source pins are recorded in contract.json.
The historical tandem lock is not an OrKestra owner-adopted connection, admission
or a runtime qualification. Konnaxion's own integration baseline explicitly
keeps cross-product qualification pending.

Small exact owner payload and receipt schema files under
`fixtures/source-schemas/` are byte-pinned review/test targets supplied by the
user's snapshot, not a new schema authority or licensed public redistribution.
Their original paths and SHA-256 values are recorded in the contract. The owner
still owns those schemas. No owner code is imported or executed. Rights for any
broader redistribution remain subject to source-owner review.

## Algorithm and security invariants

1. Bound plain JSON depth, size, width, integer range and finite numbers. Enforce
   exact frozen envelope and closed operation payload. Fictional scope/intent IDs
   are required. Caller fields cannot express a grant, credentials, native mode,
   arbitrary resolver or endpoint. A fixture data object never reaches a policy
   or transport as business data; only its digest participates in the proposal.
2. Verify frozen indexes and exact predecessor contract and module bytes at the
   current installed snapshot. Check the exact profile and its schema bytes,
   direction, mode, and source/identity versions; reject governance execution_scope unless absent/null or exactly the local fictional scope; validate with local JSON Schema
   and format checking. Reject scope mixing; deny the external path.
3. Derive a local semantic proposal hash over exact scope, profile, intent
   (including content digest, actor reference and correlation), source and
   identity version. Derive local idempotency key over scope, full profile,
   intent ID and subject. A repeated request returns the same key and proposal;
   changed content under the same key produces a different proposal and a
   conflict when history pins the earlier value. No durable reservation is made.
   Canonical local JSON sorted-key SHA-256 is **not** RFC 8785 JCS, IK semantic
   fingerprinting, an integrity signature or an owner idempotency key.
4. Resolve P015 source references (IK, Konfid, sender and receiver) by exact
   catalogue member pin. Resolve P008 identity independently for each owner.
   Check P009 action-intent fixture independently for both endpoints, scoped to
   the exact proposal digest and operation. All dependency responses are
   validated against the actual installed contract schemas and correlated by
   workstream, operation and derived request ID. Positive P009 fixture policy
   must explicitly retain native approval=false, qualification unresolved.
5. Require a separate bilateral fixture confirmation bound to the exact proposal
   and request. Require the injected history observation for that key. Neither
   creates an adoption, a mandate or an owner journal. Missing/malformed/denied
   results block; a repeated request rechecks all prerequisites. No permission
   cache exists.
6. For receipt observations, require previously pinned proposal history, exact
   referenced receipt digest, owner receipt schema, receiver-to-sender direction,
   organization/scope, interaction ID, correlation ID, and a closed synthetic
   data object binding the proposal digest, key and effect state. The receipt
   data digest is a local observation fingerprint, not an IK wire signature.
   Reject a final outcome on the reconsideration event, inconsistent effect
   states, or a receipt reference that differs from the observation. No
   fabricated acceptance or native verification. No receipt is emitted by P021.
7. Every retry evaluation returns retry_allowed=false and reconciliation
   required, including accepted, failed/unknown, recorded and explicitly
   not-executed test observations. A missing receipt blocks without disclosing
   even an inferred state. No connector, native action, owner state update,
   secret, cross-Universe relation, publication or effect replay occurs.

## Port proposal and I003 compatibility

The callbacks are trusted integration-injected **fictional** test doubles.
They are not discovered from request content and never connect. No sibling
module is imported. Exact installed contract and module pins are recorded in
contract.json; each predecessor uses its real workstream request/result
envelope and operation payload schemas:

- P015 `provenance/resolve_ref`: exact capture date, scoped catalogue member
  reference and expected file digest, verification=catalogue_reference;
  requires echoed exact reference and pinned-catalogue-member-reference-only.
  Extra owner schema/profile byte pins come from review-time SmartDump
  inspection, not a new P015 arbitrary-file API.
- P008 `identity/resolve_context`: exact owner, scope, subject, role,
  mapping version, capture date; owner-local mapping proposal only.
- P009 `access-policy/authorize_action_intent`: exact scope, owner, subject,
  resource version/digest, role, identity version and capture date; the resource
  is the locally proposed fictional intent and the action is the canonical
  local operation slug. Empty projection, no native permission. The installed
  P009 supports Orgo and Konnaxion as direct targets, not IK itself as a
  product authorization authority.
- fixture-bilateral: binding -> explicit fictional scope confirmation by both
  owner sides, with native_adopted=false. No owner adoption claimed.
- fixture-intent-history: binding -> exact known proposal digest or null.
  Caller-local read-only test state, no claimed persistence or reservation.
- fixture-receipt: binding + receipt reference -> fixture receipt observation,
  same binding/ref and explicit local effect state. Does not generate an IK
  acceptance/final receipt and is not an owner status query.

The test transcript fixtures are exact query/response pairs, not installed
predecessor execution evidence. I003 must reconcile the stronger P021 payloads
and predecessor port dispatch, confirm allowed operation/resource semantics with
both policy owners, define a reviewed fixture history/receipt observation
interface, and review pin updates and schema-copy rights. P008/P009 themselves
have unresolved underlying owner ports. P015 source-byte evidence is not an
authorization. No positive result can be promoted into an adopted native
contract. I004 must separately prove actual bilateral profile approval, source
and receiver qualification, scope/tenant/World/Release, authority/mandates,
native envelope/artifact integrity, RFC 8785 semantic fingerprint TCK,
authentication/signatures, durable idempotency and reconciled receipts,
recovery and permissions. Never add DaaT to a direct internal exchange.

The implementation follows docs 16's design-reference/blocked-native separation,
not a new capability-index or assembly schema. The baseline assembly planner
remains unchanged and was exercised on the municipal/personal example.

## Reproduce

From repository root (Python 3.11+, existing jsonschema dependency):

```sh
python -m unittest discover -s workstreams/platform/kernel-delivery/tests -v
python tools/check_workstream_contract.py workstreams/platform/kernel-delivery/fixtures/request-prepare_envelope.json workstreams/platform/kernel-delivery/fixtures/result-prepare_envelope.json
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python -m orkestra assembly examples/assembly-municipal-personal.json
python tools/verify_upstream.py PATH_TO_EXPANDED_SMARTDUMP.zip
python tools/verify_ecosystem.py PATH_TO_EXPANDED_SMARTDUMP.zip
```

Validate each of the 21 fixture pairs, not only the example. On Windows use
`PYTHONUTF8=1` for prompt-reading tests. Use `PYTHONDONTWRITEBYTECODE=1`
to avoid writing bytecode outside the reserved namespace.
