# E023 — Canada infrastructure, mobility and environment

National infrastructure coordination, environmental reports, transport systems and local scope. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: territory-demo-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| infrastructure-programmes | national announcement | W031, W059 | konnaxion.civic-context | territory-demo-a/infrastructure-programmes |
| transport-coordination | provincial transport rule | W073, W074 | orgo.operational-work | territory-demo-a/transport-coordination |
| environmental-evidence | environment observation | W063, W096 | mediatheque.evidence-custody | territory-demo-a/environmental-evidence |
| territorial-public-notices | local notice | W035, W081 | konnaxion.civic-context | territory-demo-a/territorial-public-notices |

## Recipes
- Lean starter: infrastructure-programmes + transport-coordination; default infrastructure-programmes, bounded entry and review.
- Full environment: infrastructure-programmes + transport-coordination + environmental-evidence + territorial-public-notices; default infrastructure-programmes; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A national announcement, provincial rule and local observation concern the same topic but different scopes; preserve those distinctions.

Entry: candidate revision r2 in territory-demo-a with r1 historical baseline. Input: national announcement n1, fictional provincial rule p2, local observation l3 concern different scopes.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **three scope-labelled records**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: no conflation or claim of actual authority. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: operational source notes. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| infrastructure-programmes | W031 — Cabinet minister | data/roles/W031.json | D01:M03, D02:M38, D03:M09, D04:M24, D05:M35, D06:M48 | analogy only |
| infrastructure-programmes | W059 — Project manager | data/roles/W059.json | D01:M04, D02:M12, D03:M13, D04:M29, D05:M07, D06:M48 | analogy only |
| transport-coordination | W073 — Bus driver | data/roles/W073.json | D01:M01, D02:M38, D03:M10, D04:M29, D05:M37, D06:M26 | analogy only |
| transport-coordination | W074 — Transport dispatcher | data/roles/W074.json | D01:M04, D02:M10, D03:M07, D04:M43, D05:M24, D06:M37, D07:M59 | analogy only |
| environmental-evidence | W063 — Civil engineer | data/roles/W063.json | D01:M04, D02:M38, D03:M09, D04:M03, D05:M33, D06:M16 | analogy only |
| environmental-evidence | W096 — Data analyst | data/roles/W096.json | D01:M03, D02:M38, D03:M22, D04:M23, D05:M21, D06:M36 | analogy only |
| territorial-public-notices | W035 — Municipal project coordinator | data/roles/W035.json | D01:M40, D02:M38, D03:M17, D04:M23, D05:M48, D06:M36 | analogy only |
| territorial-public-notices | W081 — Journalist | data/roles/W081.json | D01:M04, D02:M22, D03:M17, D04:M23, D05:M33, D06:M48 | analogy only |

World/dossier references: dossier:plastic_waste, dossier:clean_energy_climate, world:levis/levis-mobilite. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R031, R035, R059, R063, R073, R074, R096 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| infrastructure-programmes | infrastructure-programmes-patterns | required | reference | koa-workflow.role-rehearsal |
| infrastructure-programmes | infrastructure-programmes-frames | optional | reference | kontexte.mission-frames |
| infrastructure-programmes | infrastructure-programmes-owner | required | handoff_proposal | konnaxion.civic-context |
| infrastructure-programmes | infrastructure-programmes-optional | optional | handoff_proposal | orgo.operational-work |
| transport-coordination | transport-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| transport-coordination | transport-coordination-frames | optional | reference | kontexte.mission-frames |
| transport-coordination | transport-coordination-owner | optional | handoff_proposal | orgo.operational-work |
| environmental-evidence | environmental-evidence-patterns | required | reference | koa-workflow.role-rehearsal |
| environmental-evidence | environmental-evidence-frames | optional | reference | kontexte.mission-frames |
| environmental-evidence | environmental-evidence-owner | optional | handoff_proposal | mediatheque.evidence-custody |
| territorial-public-notices | territorial-public-notices-patterns | required | reference | koa-workflow.role-rehearsal |
| territorial-public-notices | territorial-public-notices-frames | optional | reference | kontexte.mission-frames |
| territorial-public-notices | territorial-public-notices-owner | optional | handoff_proposal | konnaxion.civic-context |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| skope.source-discovery | Skope_Code_snapshot.zip / README.md | 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d | Source acquisition candidates only; no unsanctioned scans. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| katalyse.research-return | Katalyse_Code_snapshot.zip / README.md | 7b700aadb5272e4606faafdadd00976236c9c6e479cf6add775d7a5d5be6175a | Authorized context and reviewed candidate return; Keen Konnect authority retained. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-country-canada-mobility/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-country-canada-mobility/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
