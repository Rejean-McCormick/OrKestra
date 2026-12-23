# Capability bindings and scope-preserving assembly — 1.0 draft

Companion contracts are local OrKestra drafts, not canonical owner contracts. The retained pack and source index formats remain unchanged for earlier role/workflow references. The sidecar permits independent role/environment contribution without editing the frozen pack schema or C0.

## Source index and owner catalogue

`library/upstream/index.json` is the 401-entry pin for original world, workflow and pattern data. `library/ecosystem/catalog.json` has 55 owner records, one deliberately conservative capability grouping per owner, actual snapshot archive digest and exact selected member file bytes SHA-256. IDs like `keyflow.parameter-forms` are OrKestra design labels, not network APIs. Each owner has specific scope/boundary, candidate use, availability=snapshot_reference_only and adopted_contract=null. This does not claim a native adapter or even an operational application. The owner may have multiple capabilities beyond this metadata grouping; split through explicit versioned review, not branch-local edits.

## Sidecar

Every R and E submission adds `bindings.json` next to pack.json. Exact schema: [capability-bindings](../schemas/capability-bindings.schema.json). The schema and local semantic validator require:

| Field | Meaning |
|---|---|
| format, status | orkestra.capability-bindings/1.0; candidate_design_only |
| pack_id, version, pack_sha256 | exact pack revision and raw file hash |
| ecosystem_sha256 | exact frozen catalogue raw hash |
| bindings[].id | unique local binding ID |
| model | exact local pack model ID |
| capability_id | exact catalogue ID |
| need | required or optional for that recipe model |
| mode | reference (design metadata) or handoff_proposal (would require owner admission) |
| purpose | useful task-specific English rationale |
| evidence_locator | exact file locator present under that catalogue owner; digest looked up in index |
| depends_on | local binding IDs; acyclic, no cross-scope edges |

Every local model must have at least one binding; a recipe selecting a model must also select all prerequisite binding models, otherwise fail. Use a narrow, relevant set instead of mechanically selecting all 55. A branch may record unsupported additional capabilities/owner contract proposals in REVIEW, not mutate the frozen index. A binding never authorizes display of a private upstream file or even a live owner result. Source pointers are for authorized developers only; do not expose the internal source catalogue as an end-user entitlement or navigation registry.

Example entry (from starter-civic):

```json
{"id":"world-proposal","model":"public-works","capability_id":"konnaxion-worlds.world-pack","need":"required","mode":"handoff_proposal","purpose":"Owner-native World candidate requires admitted profile.","evidence_locator":"README_UNIVERSES_NESTED_V3.md","depends_on":[]}
```

This is a candidate design handoff, not a native Konnaxion manifest. See the three packs for complete sidecars and exact pins. Old packs without overlays can still pass the retained pack-only validator; assembly rejects them, and the new campaign admission gate requires sidecars.

## Assembly request

[Schema](../schemas/assembly-request.schema.json). The request declares simulation mode, exact ecosystem digest and an array of independent contexts with scope key, pack_id + version, pack_bytes hash, binding_bytes hash, recipe ID and organization/territory/language parameters. For multiple recipe selections in one native candidate Universe use the earlier preview schema as a **design-only** composition; do not pretend separate context scopes merge. Multi-pack scope overlays are a proposed P004 review extension. Use distinct scope IDs for unrelated organizations or personal contexts.

Run `python -m orkestra assembly examples/assembly-municipal-personal.json` or `python -m orkestra assembly examples/assembly-education.json`. The planner checks pins, local models and graph acyclicity, creates a native-importable=false model preview per scope, selects bindings only for models in that recipe, checks dependency closure and emits deterministic evidence and statuses:

- design_reference_only: exact source pointer resolved; no live contract, permission or readiness inferred.
- owner_contract_unresolved: handoff proposal cannot proceed because the design catalogue has no adopted contracts.
- dependency_unresolved: depends on unresolved binding.
- required_unresolved and optional_unresolved: explicit lists per scope.
- handoff_state=blocked if required unresolved; otherwise reference_plan_only, **never ready_for_activation**.

There is no connector, authentication, privilege, native effect or source fact validation. All live_available values null; permission_granted=false; no native receipt fabricated. A candidate reference may name private products but no real private object labels, counts or data are obtained. The top-level fingerprint is a deterministic local JSON SHA-256, not Kristal JCS canonicalization, a signature or an owner receipt.

## Future owner-qualified handoff contract

Do not add speculative native profiles to the catalogue. An I003/I004/I005 review must produce a separate approved pin/contract ledger specifying: owner/native capability and operation, interface/schema version/digest, bilateral adoption scope, supported execution mode, resolver, exact grant/identity binding, expected receipt and verification, evidence/qualification status, no-effect/simulation versus real effect, expiry, idempotency/correlation, rollback/unknown-effect policy. Owner runtime handles actual permissions and effects. Unresolved/denied are structured results; no retry on unknown external effects. Native source and release data remains with owners.

The platform envelope in doc 14 is only for isolated local workstream modules. A passing local envelope, source hash, module test or recipe preview cannot substitute for bilateral approval.
