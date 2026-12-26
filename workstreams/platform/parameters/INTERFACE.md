# P005 — Parameter bindings and KeyFlow forms

**Draft 0.1.0, isolated review candidate.** OrKestra resolves and validates local recipe parameter overlays. KeyFlow owns canonical forms, their field definitions, reusable blocks, lexicon, submissions, validation decisions and publishing. P005 never compiles or renders a native form, submits answers, publishes, creates a route, executes a mission, stores owner data or grants permissions.

## Local interface

`module.run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict` uses the frozen workstream request/result envelopes. The closed per-operation and fixture-port request/response JSON Schemas are in `contract.json`. The operation's result schema applies to successful local data; blocked, rejected and error envelopes always carry empty data and a generic issue code/message. The input and result keep request_id and operation. Every path sets simulation_only=true and native_effect=false. Even a complete overlay carries native_handoff=blocked-owner-contract-unresolved.

Inputs are independent fictional scope, subject, recipe_id and form_id references, exact mapping version and schema_digest, locale and exact translation_version/translation_digest, and values keyed by stable field ID. A scope or subject string is an identifier for a fixture policy check, not a credential. The mapping and translation revisions are local contract references, not necessarily the native application version or pack revision. No current/latest aliases.

### Example payload and operation outputs

For full exact pins and replayable I/O, use the paired JSON files under fixtures/. The fixed reference snapshot is in fixture-port-data.json (fictional=true), and test_module.py explicitly builds test doubles from it. These are not owner receipts or live adapters.

| Operation | Request fixture | Output and meaning |
|---|---|---|
| resolve_parameters | request-resolve_parameters.json | result-resolve_parameters.json: station_count=2, display_title="Fictional workshop", include_notes=false and layout_mode="layout.table". Local exact-locale labels are separate from values. optional_note omitted. |
| check_required | request-check_required.json | result-check_required.json: complete=false, missing=["station_count"], owner_input_required=false. Diagnostic only; no overlay values or labels returned; ok means the check ran, not that the overlay was accepted. |
| validate_overlay | request-validate_overlay.json | result-validate_overlay.json: complete=true, station_count=0, include_notes=false, optional_note="Fictional note", other declared defaults. No label projection returned. This validates local compatibility, not an owner submission. |

The resolve and validate operations reject missing normal required fields; check_required reports their IDs only within authorized scope. A required owner-only field blocks resolve/validate; check_required returns only a generic owner_input_required flag (no sensitive ID, default, value or label). An optional owner-only field is skipped. A supplied owner-only or unknown field produces the same generic rejection. No explicit null, empty text, translated label, hidden field or coerced primitive is accepted. Zero and false are present values.

### Algorithm and invariants

1. Apply finite plain-JSON resource checks (262,144 canonical UTF-8 bytes, 8,192 nodes, depth 16, up to 200 members per object/array). Validate the frozen envelope and closed per-operation payload. Reject unknown operations/extra authority or submission flags before ports. This is a dict API; the future JSON decoder must independently reject duplicate object keys before parsing.
2. Resolve fixture-authority for the exact scope, subject, recipe, form, operation, request and mapping pin. Stop before metadata lookup on denied/revoked/unavailable policy. Its returned permitted field IDs and exact mapping revision/digest must match the subsequently returned mapping.
3. Ask P001 for the immutable mapping. Check closed descriptor shape, exact echoed context, mapping fingerprint, unique field IDs and label keys, correct identity, version, digest and policy allowlist. A denied field blocks the entire overlay rather than revealing a partial field count or metadata. Wrong requested version or digest rejects; invalid returned mapping data or policy pin blocks. No port receives recipe input values.
4. Use the normal field descriptors only. IDs obey KeyFlow's stable snake_case identifier convention, and field label keys have the independent form field.<field_id>.label. Supported recipe primitives are text (nonblank, bounded 1–256 characters), integer (bounded -1,000,000 to 1,000,000), boolean and select (unique stable option keys, at most 50). Per-field bounded length/range, required and type-checked defaults apply; explicit null or malformed input does not select a default. Unsupported fields or constraints fail closed. Sensitive/owner-only default is forbidden.
5. Resolve P024 exact-locale label projection against the same mapping digest and exact translation revision/digest. Only normal field IDs and their label keys are sent; no overlay values, owner-only fields, rules or grants. Validate full identity correspondence and projection bytes. Unknown locale, absent projection, denial, stale pin, mismatched ID or unsupported response blocks. This candidate deliberately does not implement fallback; owner-reviewed fallback could be negotiated separately. Locale never changes a field ID, option key, scoped policy, default or value.
6. Resolve explicitly provided values before defaults, report normal required omissions and owner-only requirement, and emit operation-specific deterministic results. No write/state store: identical request and frozen fixture data produce the identical response, not a submission or new receipt.

The mapping digest hashes the complete object `{recipe_id, form_id, version, fields}`; the translation digest hashes `{locale, version, schema_digest, labels}`. For both, canonicalization is local UTF-8 JSON with sorted keys, compact separators, ensure_ascii=false, allow_nan=false; array order is retained. This is not raw native file-byte verification, JCS, an owner signature, or an authorization receipt. The owner snapshot digests in contract.json remain raw SHA-256 file hashes.

## Proposed fixture ports and blocked native conditions

| Port | Proposal and integration gap |
|---|---|
| fixture-authority | Trusted injected fictional policy oracle, scoped to the exact context, operation and immutable mapping. Deny or revoke before any metadata. No grant derived from a role, language, catalogue or payload. I003 must reconcile with reviewed authorization boundary; native policy belongs to Konfid/app owner, not P005. |
| P001 | Proposed read-only mapping projection from the candidate registry. Existing P001 resolve_revision returns pinned candidate registry metadata, not this normalized parameter mapping. I003 needs an approved mapping producer bound to the exact recipe pack/version/bytes and owner form revision/bytes. Not an import, mutation or assumed existing operation. |
| P024 | Proposed exact-locale projection of normal field labels against the pinned mapping. P024's review candidate depends on P009/P015 and does not supply this port directly. I003 must wire a reviewed adapter and authorization; no P009 implementation invented. |

All injected response shapes are closed and require fixture_only=true, simulation_only=true, native_effect=false, exact query correlation, allowed=true and revoked=false for a successful response. On denial/revocation the reply may not include the mapping, labels or field list. Exceptions, bogus native receipts, pin mismatch and unsupported responses fail closed. The test harness is trusted to supply only local pure test doubles; arbitrary callables could have effects outside P005, so admission/sandboxing remains a maintainer responsibility. The module has no network client or automatic discovery/import of sibling code.

## Owner design references

Exact catalogue capability IDs, all five catalogue file pins, supplemental source hashes and candidate native artefact observations appear in contract.json. The expanded 55-repository SmartDump was inspected. No owner source is included or redistributed.

- KeyFlow / keyflow.parameter-forms: README and docs/IMPLEMENTATION_STATUS.md describe local 0.1.0 Web preview and experimental compile/translate/validate in web/engine.mjs; docs/02-domain/04-field-dictionary.md distinguishes field_id, label_key, validated values and sensitivity. The local registry uses sensitivity=normal while the historical dictionary distinguishes categories including non_sensitive. P005 accepts only the explicit normalized normal or owner_only classification. I003 must review exact owner classification mapping; only positively authorized normal values enter a recipe. No hidden, computed, condition, upload, signature, consent, email/phone, institutional case capture, multi-selection or other unimplemented type/rule is silently flattened.
- Kontexte / kontexte.mission-frames: docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md and docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md distinguish neutral design frames, fictional mission instances and role-specific eligibility. Native mission.v1 is observed but does not define a P005 binding contract. The module references a recipe and form only; owner-reviewed frame link, exact version/digest and permissions would be a separate integration step.
- Koali-Spaces / koali-spaces.host-surfaces: docs/02-architecture/01-authority-boundaries.md and contracts/koa/route-contribution.schema.json distinguish module business state, host-admitted routes and capability policy. The observed 1.0.0 reference contract set is not an admitted P005 route. No route contribution, shell, UI rendering, Space activation or grant is emitted.

The catalogue records design references and null adopted_contract values; local effect-free preview is not an operational connection. Under docs/16-capability-binding-contract.md, any proposed handoff must remain unresolved until the exact native contract/mode, source pin, owner scoping, permissions, evidence and qualification are separately reviewed. Shared planner behaviour remains unchanged (blocked required handoffs, reference-only plans otherwise). There are no approved P005 native contract versions or digests in the capture.

## Reproduction

Run from the OrKestra repository root with Python 3.11+ and the baseline pinned jsonschema==4.26.0 dependency:

    python -m unittest discover -s workstreams/platform/parameters/tests -v
    python -m unittest discover -s tests -v
    python -m orkestra validate
    node --test tests/launchpad.test.js

Validate each paired request/result with the frozen envelope checker, e.g.:

    python tools/check_workstream_contract.py workstreams/platform/parameters/fixtures/request-resolve_parameters.json workstreams/platform/parameters/fixtures/result-resolve_parameters.json

fixture-cases.json enumerates the 27 replay pairs. The checker verifies only the envelope/correlation; unit tests execute the module and compare exact results.

## I003 compatibility decision

The frozen envelope, catalogue, upstream index, pack definitions and reference core are unchanged. The checkpoint's P005 payloads and loose dependency responses are deliberately incompatible with the new closed local proposal. I003 must explicitly review/version the stronger request/response and map the actual P001/P024 reviewed candidates via fixtures before any operational claim. Native qualification, permission freshness and actual owner adapters remain separately blocked. No code should auto-submit a valid overlay to KeyFlow or activate anything from a template choice.
