# Architecture decisions (proposed for owner review)

| ID | Decision | Status |
|---|---|---|
| ADR-001 | Separate design layer and owner-native execution | Proposed, implemented as offline draft |
| ADR-002 | Immutable namespaced pack revisions and exact pins | Proposed, implemented locally |
| ADR-003 | No super-tenant; explicit authorized references | Proposed, fixture only |
| ADR-004 | Reconcile candidates, never declare truth | Proposed, fixture only |
| ADR-005 | Local simulation before native adoption and translation | Proposed |
| ADR-006 | Isolate branch contributions and merge by review | Proposed, branch launchpad |
 
## ADR-001: design and operational isolation
Context: Universe/World and Kristal have separate owners. Decision: OrKestra plans, never duplicates them. Alternative: shared integrated service or model mutation; rejected for authority and drift risk. Consequence: native compiler is a separate qualification gate.

## ADR-002: pinned, append-only packs
Context: concurrent contributors and mutable upstream snapshots. Decision: pack ID/version/digest and pinned upstream index; local references, no implicit latest. Alternative: generated runtime worlds as source of truth. Consequence: version reconciliation explicit; rebase review required when source index changes.

## ADR-003: personal view without shared schema
Context: many affiliations and subscriptions. Decision: owner-authorized projection from exact source releases, no metadata of denied content. Alternative: one global personal tenant database with copies. Consequence: read adapters and revocation qualification needed; native intra-Universe links unchanged.

## ADR-004: comparison without epistemic monopoly
Context: institutions and corpora may diverge. Decision: exact contextual candidate comparison with evidence; no automatic overwrite or vote-based facts. Alternative: single ranking and merge. Consequence: native Kristall mapping/review required.
 
## ADR-005: qualified evolution
Context: source formats, languages and native contract locks vary. Decision: English design baseline; explicit translation/source review; no migration of native contracts and no promotion from fixture. Consequence: separate adoption gates and optional localization schema revision.
 
## ADR-006: parallel production
Context: separate AI branches produce library packs. Decision: one branch namespace, immutable baseline, standardized deliverable archive, central review. Alternative: everyone edits shared schema/index. Consequence: authors can proceed independently; maintainer resolves overlaps after validation.

## ADR-007: ecosystem composition rather than universal orchestration
Context: expanded 55-repo capture reveals existing owner functions. Decision: OrKestra composes recipes, capability bindings and independent scopes; C0, Worlds, Orgo, Konductor, Konfid, native Kristal/diK and host/navigation retain authority. Consequence: owner handoffs explicitly unresolved, no duplicate runtime.

## ADR-008: additive source catalogue and binding sidecar
Decision: preserve earlier 401 index and 1.0 pack schema; add a separate pinned catalogue and bindings.json, exact pack/overlay pins and per-scope reference planning. Consequence: old packs remain previewable but new campaign assembly/admission requires overlay; existing branch IDs retained.
