# E019 — Quebec territory, housing and environment

Housing and planning, climate/energy topics, regulatory scope and local implementation. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: programme-region-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| territorial-planning | territory proposal | W031, W032 | konnaxion.civic-context | programme-region-a/territorial-planning |
| housing-coordination | housing request scope | W004, W005 | konnaxion.civic-context | programme-region-a/housing-coordination |
| energy-environment-evidence | energy/environment evidence | W091, W096 | mediatheque.evidence-custody | programme-region-a/energy-environment-evidence |
| consultation | consultation plan | W035, W063 | konnaxion.civic-context | programme-region-a/consultation |

## Recipes
- Lean starter: territorial-planning + housing-coordination; default territorial-planning, bounded entry and review.
- Full environment: territorial-planning + housing-coordination + energy-environment-evidence + consultation; default territorial-planning; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A new fictional programme concerns one region and date; distinguish provincial decision from municipal project execution.

Entry: candidate revision r2 in programme-region-a with r1 historical baseline. Input: fictional programme effective Day B in region A.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **region A programme scope and implementation unknown**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: municipal project still not executed. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: private housing request. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| territorial-planning | W031 — Cabinet minister | data/roles/W031.json | D01:M03, D02:M38, D03:M09, D04:M24, D05:M35, D06:M48 | analogy only |
| territorial-planning | W032 — Member of the National Assembly | data/roles/W032.json | D01:M01, D02:M07, D03:M44, D04:M26, D05:M52, D06:M26 | analogy only |
| housing-coordination | W004 — Tenant | data/roles/W004.json | D01:M01, D02:M10, D03:M26, D04:M22, D05:M36 | analogy only |
| housing-coordination | W005 — Homeowner | data/roles/W005.json | D01:M03, D02:M52, D03:M52, D04:M23, D05:M06 | analogy only |
| energy-environment-evidence | W091 — Farmer | data/roles/W091.json | D01:M12, D02:M47, D03:M21, D04:M23, D05:M53, D06:M59 | analogy only |
| energy-environment-evidence | W096 — Data analyst | data/roles/W096.json | D01:M03, D02:M38, D03:M22, D04:M23, D05:M21, D06:M36 | analogy only |
| consultation | W035 — Municipal project coordinator | data/roles/W035.json | D01:M40, D02:M38, D03:M17, D04:M23, D05:M48, D06:M36 | analogy only |
| consultation | W063 — Civil engineer | data/roles/W063.json | D01:M04, D02:M38, D03:M09, D04:M03, D05:M33, D06:M16 | analogy only |

World/dossier references: legacy:canada-quebec-public-debates-2026, dossier:clean_energy_climate, dossier:regulatory_delays. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R004, R005, R031, R032, R035, R063, R091, R096 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| territorial-planning | territorial-planning-patterns | required | reference | koa-workflow.role-rehearsal |
| territorial-planning | territorial-planning-frames | optional | reference | kontexte.mission-frames |
| territorial-planning | territorial-planning-owner | required | handoff_proposal | konnaxion.civic-context |
| territorial-planning | territorial-planning-optional | optional | handoff_proposal | skope.source-discovery |
| housing-coordination | housing-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| housing-coordination | housing-coordination-frames | optional | reference | kontexte.mission-frames |
| housing-coordination | housing-coordination-owner | optional | handoff_proposal | konnaxion.civic-context |
| energy-environment-evidence | energy-environment-evidence-patterns | required | reference | koa-workflow.role-rehearsal |
| energy-environment-evidence | energy-environment-evidence-frames | optional | reference | kontexte.mission-frames |
| energy-environment-evidence | energy-environment-evidence-owner | optional | handoff_proposal | mediatheque.evidence-custody |
| consultation | consultation-patterns | required | reference | koa-workflow.role-rehearsal |
| consultation | consultation-frames | optional | reference | kontexte.mission-frames |
| consultation | consultation-owner | optional | handoff_proposal | konnaxion.civic-context |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| skope.source-discovery | Skope_Code_snapshot.zip / README.md | 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d | Source acquisition candidates only; no unsanctioned scans. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| katalyse.research-return | Katalyse_Code_snapshot.zip / README.md | 7b700aadb5272e4606faafdadd00976236c9c6e479cf6add775d7a5d5be6175a | Authorized context and reviewed candidate return; Keen Konnect authority retained. |
| kristal-manager.federation-registry | Kristal-Manager_Code_snapshot.zip / docs/FEDERATION_CURRENT_R9.md | f3363ff691271fbaf2bfb96756359fe976af46cc439ad2e0ac2753ef04371636 | Private pinned federation; no canon copy; comparison is candidate. |
| kristal-manager.federation-registry | Kristal-Manager_Code_snapshot.zip / docs/SEMANTIC_RECONCILIATION_V515.md | c4f9fefb12fce6636f3f010f263f76558d2705f0553ac4dd54082e27ff3117f0 | Private pinned federation; no canon copy; comparison is candidate. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-province-quebec-territory/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-province-quebec-territory/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
