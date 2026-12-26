# P003 — Typed recipe dependency and compatibility graph

**Draft 0.1.0, replacement review candidate, not an admitted revision.** This workstream owns the local scoped recipe dependency graph, not C0's architecture map, kOA-Graph's public projection, Konstellation's private native graph, Kristal's semantic state, a runtime, or a permission registry.

## Entry point and state

`module.run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict` uses the frozen workstream request/result envelopes. The operation payload and successful result data schemas are closed in contract.json. There is no mutable registry, graph store or ambient identity. Results always set simulation_only=true and native_effect=false, and all non-ok results have empty data with a sanitized issue. Readability and local compatibility do not establish native qualification.

The request explicitly names a single scope. The fixture authority must acknowledge the exact scope, request ID, operation, local contract version and SHA-256 of the canonical local payload, with allowed=true, revoked=false and fixture_only=true. A scope label, model, role, edge, candidate status or caller assertion is never a grant. No artifact parse, source lookup or dependency port call occurs before the policy acknowledgement. No external paths, label lookup, connector, credentials or sibling import exists. Only exact artifacts and selections of this scope are returned; any missing/denied dependency blocks the entire request, never a partial graph or hidden counts.

## Common payload

See `fixtures/request-resolve_graph.json` for the full fictional three-recipe example.

- scope: one independent candidate library scope.
- artifacts: exact pack and binding overlay UTF-8 JSON strings and pack_id, canonical numeric version, pack_sha256 and bindings_sha256. Every listed revision must be used by a selected node or the replacement in impact_preview. No duplicate revision, same-version competing bytes or unused artifact. This is untrusted candidate content, not an executable path.
- nodes: {id, pin}; a pin contains pack_id, version, pack_sha256, bindings_sha256, recipe_id. The local node ID is a request alias only. Duplicate aliases and duplicate exact recipe identities reject. Identical labels, model names or provider IDs in separate recipes do not imply identity or compatibility.
- edges: {source, target, kind, target_pin}, directed dependent -> prerequisite. Allowed kinds are requires_recipe, references_recipe and requires_model. requires_model additionally requires a model object with model_id, binding_id, capability_id, mode (reference/handoff_proposal) and need (required/optional); all must match a binding of a model actually selected by the pinned target recipe. Other types, unknown/self edges, duplicate typed edges, and cycles reject. All recipe links, including references, are acyclic in this conservative local proposal. Native World topology is not represented by these links.

For every artifact the module checks the byte digests, P001's exact scoped metadata acknowledgement, P015's verify_digest result for both blobs, and the frozen pack and overlay schemas/semantic validators. Duplicate JSON keys and nonfinite constants are rejected. Both actual frozen index raw hashes are checked on every invocation. The model set derives from the pinned recipe's worlds, never from request-provided labels. Required binding closure is validated using the baseline planner's dependency orientation; every selected binding must have its exact catalogue evidence locator and digest resolved through P015. Local binding statuses use the exact baseline vocabulary: design_reference_only, owner_contract_unresolved, dependency_unresolved. Both required and optional unresolved bindings are listed without native success. Required recipe/model links conservatively propagate blocked target handoff state to the dependent recipe; reference-only recipe edges do not convey rights or inherit that state. This is a design graph; a required handoff blocks native planning even if local graph resolution succeeds.

### resolve_graph

`request-resolve_graph.json` / `result-resolve_graph.json`

Return the recipe order (prerequisites before dependents), every exact recipe pin, selected model IDs, world keys/model IDs and local typed relations, deterministic world and binding dependency orders, exact binding capability and evidence locator/digest, unresolved lists (including required recipe/model dependencies), handoff state and typed cross-recipe edges. Output contains no descriptions, role labels, owner private object contents, grant, native contract, receipt or endpoint. Required unresolved native handoffs stay blocked; other local projections are reference_plan_only. A graph with incompatible target pins/model requirements blocks and points to check_compatibility. The local fingerprint is SHA-256 of sorted-key compact UTF-8 JSON of the result data without graph_sha256; not a signature, JCS identity, receipt or semantic commitment. Reordering nodes, artifacts or edges does not alter the graph or its fingerprint.

The fictional graph order is personal, civic, education. civic requires the explicit personal recipe's selected personal-followup model and its nav binding; education requires civic. Every row is an independently qualified candidate reference only. No model collaboration, native merge or external link is performed.

### check_compatibility

`request-check_compatibility.json` / `result-check_compatibility.json`; negative variants `wrong-version` and `model-mismatch`.

For structurally valid, scope-authorized and fully resolved candidate graphs, report compatible=true or false and typed conflicts target-pin-mismatch or model-contract-mismatch for the exact requested source/target aliases. A false result is a successful local diagnostic, not an execution. A missing/denied actual candidate or evidence is blocked with no data; a wrong edge expectation for a resolved candidate is a conflict. Unsupported types, scope contamination and cycles reject. A separate handoff_blocked_nodes list indicates that compatibility does not imply native readiness. A reference pointer cannot be upgraded to a live binding by matching labels, model IDs or digests.

### impact_preview

`request-impact_preview.json` / `result-impact_preview.json`

Add change: {node, replacement}; the replacement pin must resolve an explicitly supplied, independently verified, different version of the same pack and recipe. Same-version changes or different recipe identities reject. The original graph must be compatible. A successor is not claimed to be approved, and a downgrade is not forbidden as a review proposal. No silent retargeting.

Use reversed recipe adjacency to compute the changed alias, direct dependents, transitive review closure and affected aliases, including reference-only dependencies conservatively for pin review. For each direct dependent report pin_update_required=true and whether its exact model requirement still matches the replacement's selected binding. Compare selected model IDs and projected binding rows; changed_bindings captures additions, removals or changes to the projected evidence/dependency/status/mode/need fields, not a complete semantic diff of all pack bytes. Any changed pack or overlay pin requires explicit review whether or not these projections changed. Return replacement_handoff_state for the replacement's binding graph, requires_review=true and applied=false. The rest of the graph is not rewritten or activated.

The fictional 0.2.0 replacement changes nav from reference to unresolved handoff_proposal. civic's pinned model contract no longer matches, education needs transitive review, and affected includes personal, civic, education. No new version is installed by P003.

## Injected integration ports — not owner adapters

The local payload schemas of the P001/P015 candidate contracts supplied in the snapshot are copied into contract.json for I003 comparison; they do not replace the frozen envelope or adopt either candidate. Their exact contract file SHA-256 values are recorded there.

| Port | Input and expected response |
|---|---|
| fixture-authority | Closed local policy shape in contract.json. Echo exact request fields, fixture_only=true, allowed=true, revoked=false. Only trusted test/integration callers inject it; no request-supplied port or policy. |
| P001 | Standard registry resolve_revision request with scope and exact pack_id/version/pack_sha256/bindings_sha256. Return correlated ok result and exact candidate-only metadata with both frozen pins and local review receipt. P003 checks the expected deterministic receipt fingerprint, but issues no receipt or admission. Missing, denied, wrong scope, wrong version, forged owner_admitted/deployed or unexpected metadata blocks. No registry writes or raw store access. |
| P015 | Standard provenance verify_digest request with scope, exact UTF-8 content/encoding and expected_digest; expect exact digest/integrity_only=true. resolve_ref uses scope, exact catalogue capability/locator/capture-date/digest, expected_digest and verification=catalogue_reference; expect exact reference and pinned-catalogue-member-reference-only. This is documentary reference resolution, not an archive transfer or owner-native contract. No P015 storage command. |

Each dependency request has a deterministic correlation ID derived from the outer request ID, port, operation and payload. All successful responses must match the frozen result envelope, exact correlation, simulation flags, declared data and no issues. Unexpected extra fields, denial, errors and exceptions do not leak port details. Test doubles are in tests/test_module.py; they are explicit allowlisted fictional data, not live adapters, and no sibling code is executed.

## Owner references and qualification

The four proposed owner capability IDs are exact frozen-catalogue design labels:

- **kOA-Digital-Ecosystem / koa-digital-ecosystem.owner-contract-map**: C0 contract discovery/authority map, not an active runtime registry. Its A11/A12 documentation requires source identity, version and separate owner review; a directional flow is not evidence of a dependency.
- **kOA-Graph / koa-graph.architecture-view**: public, read-only architecture/documentation projection; no publication, certification or runtime graph mutation.
- **Konstellation / konstellation.native-knowledge-view**: private reader of exact native artifacts and Manager-resolved state; unsupported artifacts are not semantic graphs. No reader access, ML6 identity inference or private graph copy by P003.
- **Kristal-Framework / kristal-framework.semantic-contract**: exact adopted profiles and authority/provenance separation; v11 compatibility lock is draft documentary evidence. Integrity is not truth or authority. No native truth, semantics, or version adoption by P003.

All seven selected evidence member pins and four exact source archive pins are in contract.json and were verified against the supplied SmartDump. The actual native contract version/digest for a P003 owner integration is null/unresolved: existing owner documentation and historical/current candidate contracts are not bilateral adoption. Each owner requires separate supported operation/version/digest, explicit authorized scope and review, test and independent qualification. A future I003/I004/I005 adapter must preserve these constraints; no native effect is possible here.

## I003 review notes

The existing snapshot includes an initial P003 draft of the same 0.1.0 designation with simple caller-defined node version/digest edges and no active P001/P015 enforcement. This is a competing replacement candidate, not an in-place admitted migration. Operation names and frozen envelope remain; the payload/result shape changes deliberately to cover exact recipes, bound artifacts, model requirements, scope and real port prerequisites. Old requests reject rather than silently invent or accept missing identities. I003 should compare the two immutable candidates, explicitly version the accepted interface as needed, review fixture-authority configuration and reconcile multi-recipe composition with P004. Do not change shared manifests or bypass the reviewed-module digest guard.

The graph consolidates only local design candidates. It does not create cross-scope graph joins, infer grants, store native semantic state, implement actual authenticated policy, assess real owner availability, or produce native qualification. The actual trusted adapter/authorization and reviewed I003 cross-port wiring remain missing.

## Reproduction

From repository root, Python 3.11+ with the existing jsonschema dependency installed:

```sh
python -m unittest discover -s workstreams/platform/model-graph/tests -v
python tools/check_workstream_contract.py workstreams/platform/model-graph/fixtures/request-resolve_graph.json workstreams/platform/model-graph/fixtures/result-resolve_graph.json
python -m unittest discover -s tests -v
python -m orkestra validate
node --test tests/launchpad.test.js
```

Validate all other paired request/result fixtures with the same envelope checker. A successful envelope check is not evidence of operation behavior; the separate tests replay all pairs using explicit fixtures. On Windows Python 3.11, set PYTHONUTF8=1 for the baseline's encoding-sensitive prompt test. No additional runtime dependency is required.
