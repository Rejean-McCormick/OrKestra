# P004 — Deterministic assembly planner and conflict solver

Draft 0.1.0, replacement **review candidate**; offline, fictional, no native owner adoption. OrKestra owns local recipe selection, scoped design plans, deterministic conflict diagnostics and diff evidence. It does not own WorldRelease, actual task assignment, identity, permissions, canonical missions, workflow replay state, owner forms or runtime effects.

## Entry point and operation contract

Python 3.11+ and the existing jsonschema dependency. The only entry point is `run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict`. Use the frozen workstream envelopes; see contract.json for closed operation payload and successful result schemas. No global store, import-time service access, sibling code import, arbitrary path, shell, network or native call. Missing or invalid prerequisites return a controlled blocked/rejected result with empty data and sanitized issues. An ok result means local computation completed, never approval or execution. All fixtures, scopes, subjects and parameter values are fictional. The existing source pins are design references.

### Shared input

`assembly` is a P004-local proposed extension, `orkestra.composer-request/0.1`, mode=simulation, pinned ecosystem digest and a bounded array of independent contexts.

Each context contains:

- `scope`, `subject`: independent fictional scope and subject. The injected authority must acknowledge the exact context payload digest. A scope label is not authority.
- `selections`: one or more typed nodes with local `id` and exact `pin` (pack_id, version, pack_sha256, bindings_sha256, recipe_id). Same recipe identity cannot be selected twice in one scope; a pack cannot have competing revisions within one scope. Reuse across independent scopes is permitted.
- `edges`: directed dependent -> prerequisite, same-scope typed P003 links (requires_recipe, references_recipe, requires_model; the last includes an exact selected model and binding contract). No native WorldRelation is created. All types are acyclic in this conservative design extension.
- `default_selection`: explicit, selected alias. The frozen preview resolves the exact recipe's default World, not an inferred label.
- `forms`: exactly one pinned P005 form request per selection alias. Contains form_id, version, schema_digest, locale, translation_version, translation_digest and explicitly supplied values. Recipe identity, scope and subject come from the enclosing context. All three composition fields (organization, territory, language) must resolve under the injected P005 fixture; no owner-only fields, extra answers, form labels or credentials enter the plan. Optional input fields may be supplied explicitly or resolved as P005 defaults. All selected recipes must agree on the three resulting scope parameters. No last-writer-wins, translation-derived grant or implicit precedence. Conflict diagnostics name only the authorized scope, field and aliases, never their values.

The module bounds requests, artefact bytes, scopes, selections, graph size and preview bytes. Scope/alias double-hyphen ambiguity and generated World-key collisions are rejected. Pack and sidecar are read only via exact installed pack identity after P001 metadata acknowledgement, then validated with the frozen core. No unselected recipe is expanded. Within an authorized scope the same exact revision is read once; no cache or data reuse across scopes or calls.

### compose

Complete request and result: `fixtures/request-compose.json` / `fixtures/result-compose.json`.

The fictional alpha scope selects a civic and personal design, with an explicit recipe dependency; beta selects the same personal design independently. All role IDs are reused as references: World candidate keys, parameters, projections and permissions remain scope-specific. Kahn topological layers order recipe, selected World and capability dependencies; a typed requires_model edge must exactly match the target selected model and binding. Optional and required unresolved bindings are separate. Required unresolved bindings or required recipe dependency blockers set handoff_state=blocked. An optional unresolved capability by itself leaves reference_plan_only. References alone do not inherit a native blocker, grant or data. The frozen `orkestra.core.preview` expands multi-selection design Worlds; the frozen `check_pack` and `check_bindings` validate pins, model references and local graph, and the binding state algorithm is tested for parity with `orkestra.ecosystem.assembly`. No native importable output.

The result contains a scope-local recipe order, selected model IDs, World and binding dependency order, catalogue evidence pointers, unresolved lists, cross-recipe review links, pinned form metadata, local model preview and scope handoff states. The result's SHA-256 is a deterministic local sorted-key UTF-8 JSON fingerprint, not JCS, a signature, truth determination or receipt.

### explain_conflict

`fixtures/request-explain_conflict.json` and result: graph and overlays resolve, conflict=false, code=no-local-conflict. Required native blockers are independent of local compatibility.

`fixtures/request-explain-overlay.json` and result: the independently authorized civic and personal overlays disagree, yielding conflict=true, code=overlay-conflict, with field and aliases, no values. `fixtures/request-wrong-edge-version.json` demonstrates target-pin-mismatch. Structural duplicate/cyclic graphs and malformed inputs reject with fixed issue codes. Missing/denied dependencies block without diagnostic data. No hidden owner metadata or partial result is returned.

### diff_preview

`fixtures/request-diff_preview.json` / `fixtures/result-diff_preview.json`. Both snapshots and all scopes are reauthorized before any source read; no comparing previously denied hidden items, or joining differing subjects under the same scope. Return sorted added/removed scopes and changed rows (before/after fingerprints, added/removed/changed aliases, parameter/pin, default, edge and handoff changes). Diff observes candidate plans rather than applying changes; applied=false. Reordering equivalent input yields the same preview and diff fingerprint. It is not a semantic, source-fact or native migration diff.

## Dependency and integration contract

Current source: `znapshot_OrKestra_12241548.zip` from the installed campaign; the exact contract and module byte digests are recorded in contract.json. Do not use the original launch repository. The predecessor operations and their request/result schemas are copied, not reimplemented or imported. All calls are to explicitly configured test doubles; a local test is not a real adapter. The port response is bound to the deterministic correlation ID derived from parent ID, port and exact payload. Strict frozen envelope, declared result schema, status=ok, empty issues, simulation_only=true and native_effect=false required. Installed predecessor contract bytes are rechecked for the called operations.

| Port | Operation and checks |
|---|---|
| fixture-authority | Closed request shape: scope, subject, outer operation, request_id, diff side, exact scope payload SHA-256, version, simulation_only. Exact acknowledgement, fixture_only=true, allowed=true and revoked=false required, before any artifact reads. This is a test trust boundary, not authentication. |
| P001 registry | resolve_revision. Exact scope and pack+version+two digests. Match candidate-only row, frozen pins and local review receipt fingerprint; never accept admitted/deployed/qualified authority. Raw bytes are exact installed local artifact bytes, not a registry search or storage command. |
| P003 model-graph | check_compatibility, once per scope. Exact authorized UTF-8 artifacts, typed nodes/edges. Verify scope, local-only flags, compatible, exact conflict rows and blocked nodes against independently computed local projection. |
| P005 parameters | validate_overlay, per selection. Scope, subject, exact form/recipe/version/schema and translation pins plus explicit values. Require complete=true, owner_input_required=false, native_handoff=blocked-owner-contract-unresolved, exact schema/version, three baseline fields and unchanged explicit values. No native form submission or rendering. |

**I003 gaps:** P001's P015 provenance and registry/fixture-authority ports remain unresolved for integrated use. P003 requires P001 and P015 plus its authority port; P005's projected mapping from P001 is still a proposal, and P024 translation depends on unresolved P009. P004 uses normalized, explicit fixture form projections, not the owner's real data. The P005 request does not carry full pack/binding identity; a real I003 mapping must bind the exact recipe pin, form and translation pins to a single authoritative review scope, and return authenticated scope and freshness. Fixture correlation does not establish that. Proposed P004 multi-recipe payload and result are incompatible with the earlier P004 single-context wrapper; intentionally reject legacy unpinned shapes. Central integration must version/reconcile this proposal and review closed schemas and actual ports. No sibling module execution, shared schema changes or silent adapter assumptions.

## Native owners

See contract.json for every exact capability ID, catalogue member and archive byte digest, additional observed owner contract evidence, null/unresolved P004 adoption, review and scope conditions. Konnaxion Worlds owns native pack and Release acceptance; nested v3 documentation is not activation. Kontexte owns existing role and mission frames; the native mission/role /1 schemas do not adopt P004, historical proposals are not native schemas. Orgo Worlds fixtures and the non-exposed P6/P12 bridge do not grant Orgo operational or IdP authority. Workflow's local rehearsal contracts preserve native task, decision and pattern IDs; no Studio replacement. All exact source pins verified from the expanded capture. The code only reads catalogue design references; no real owner port, endpoint, native permission, actual record, or owner effect is created. No native contract version/digest for an adopted P004 integration is established.

## Reproduction

Run from repository root (Windows: set PYTHONUTF8=1; optionally PYTHONDONTWRITEBYTECODE=1).

```sh
python -m unittest discover -s workstreams/platform/composer/tests -v
python tools/check_workstream_contract.py workstreams/platform/composer/fixtures/request-compose.json workstreams/platform/composer/fixtures/result-compose.json
python -m unittest discover -s tests -v
python -m orkestra validate
node --test tests/launchpad.test.js
```

Check each of the other ten request/result pairs with the same envelope checker. The fixture suite supplies explicit allowlisted policies, form mappings and registry/graph responses using tests/fixture_ports.py and fixtures/fixture-catalog.json. `fixtures/optional-bindings.json` is a **fictional test-only conflicting overlay** for the starter-personal design; it MUST NOT be installed into library/packs. Its changed required/optional policy binding tests the optional-unavailable acceptance in a disposable test store. The installed library and both source indexes are never modified by that test. Test ports are not admitted or live adapters.
