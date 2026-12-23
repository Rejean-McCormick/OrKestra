# E034 — Farm, food processing and craft

Agricultural planning, harvest, processing, quality and buyer-facing delivery. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: harvest-lot-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| farm-planning | harvest allocation | W091, W071 | orgo.operational-work | harvest-lot-a/farm-planning |
| processing | processing lot reference | W092, W047 | orgo.operational-work | harvest-lot-a/processing |
| quality-and-inventory | inventory review | W075, W080 | mediatheque.evidence-custody | harvest-lot-a/quality-and-inventory |
| distribution-and-sales | buyer receipt | W041, W093 | orgo.operational-work | harvest-lot-a/distribution-and-sales |

## Recipes
- Lean starter: farm-planning + processing; default farm-planning, bounded entry and review.
- Full environment: farm-planning + processing + quality-and-inventory + distribution-and-sales; default farm-planning; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A harvest shipment changes amount and allocation; track preconditions and proof without inventing unsafe food instructions.

Entry: candidate revision r2 in harvest-lot-a with r1 historical baseline. Input: 12 units planned; 9 confirmed, buyer A gets 5 and B gets 4.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **confirmed allocation totals and pending quantity**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: 3 remaining unresolved; no unsafe processing guidance. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: private supplier and buyer notes. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| farm-planning | W091 — Farmer | data/roles/W091.json | D01:M12, D02:M47, D03:M21, D04:M23, D05:M53, D06:M59 | analogy only |
| farm-planning | W071 — Truck driver | data/roles/W071.json | D01:M40, D02:M38, D03:M23, D04:M43, D05:M37, D06:M53 | analogy only |
| processing | W092 — Food processing worker | data/roles/W092.json | D01:M40, D02:M39, D03:M17, D04:M38, D05:M09, D06:M26, D07:M25 | analogy only |
| processing | W047 — Cook | data/roles/W047.json | D01:M16, D02:M15, D03:M13, D04:M20, D05:M55, D06:M48 | analogy only |
| quality-and-inventory | W075 — Warehouse material handler | data/roles/W075.json | D01:M17, D02:M41, D03:M11, D04:M36, D05:M23 | analogy only |
| quality-and-inventory | W080 — Quality inspector | data/roles/W080.json | D01:M41, D02:M35, D03:M42, D04:M32, D05:M35, D06:M23 | analogy only |
| distribution-and-sales | W041 — Shopkeeper | data/roles/W041.json | D01:M04, D02:M13, D03:M17, D04:M06, D05:M10, D06:M32 | analogy only |
| distribution-and-sales | W093 — Cabinetmaker | data/roles/W093.json | D01:M22, D02:M38, D03:M17, D04:M27, D05:M19, D06:M11 | analogy only |

World/dossier references: world:koali-scenario-mosaic/ksm-recipes, recipe:delivery. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R041, R047, R071, R075, R080, R091, R092, R093 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| farm-planning | farm-planning-patterns | required | reference | koa-workflow.role-rehearsal |
| farm-planning | farm-planning-frames | optional | reference | kontexte.mission-frames |
| farm-planning | farm-planning-owner | required | handoff_proposal | orgo.operational-work |
| farm-planning | farm-planning-optional | optional | handoff_proposal | orgo-worlds.operational-simulation |
| processing | processing-patterns | required | reference | koa-workflow.role-rehearsal |
| processing | processing-frames | optional | reference | kontexte.mission-frames |
| processing | processing-owner | optional | handoff_proposal | orgo.operational-work |
| quality-and-inventory | quality-and-inventory-patterns | required | reference | koa-workflow.role-rehearsal |
| quality-and-inventory | quality-and-inventory-frames | optional | reference | kontexte.mission-frames |
| quality-and-inventory | quality-and-inventory-owner | optional | handoff_proposal | mediatheque.evidence-custody |
| distribution-and-sales | distribution-and-sales-patterns | required | reference | koa-workflow.role-rehearsal |
| distribution-and-sales | distribution-and-sales-frames | optional | reference | kontexte.mission-frames |
| distribution-and-sales | distribution-and-sales-owner | optional | handoff_proposal | orgo.operational-work |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| orgo-worlds.operational-simulation | Orgo-Worlds_Code_snapshot.zip / AGENTS.md | 1e42483589a47f7bea7828f4b72dcba71e2fd5789b46def0f0f0eea768ff957d | Fixture only; not real task/IdP authority. |
| skope.source-discovery | Skope_Code_snapshot.zip / README.md | 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d | Source acquisition candidates only; no unsanctioned scans. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| katalyse.research-return | Katalyse_Code_snapshot.zip / README.md | 7b700aadb5272e4606faafdadd00976236c9c6e479cf6add775d7a5d5be6175a | Authorized context and reviewed candidate return; Keen Konnect authority retained. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-enterprise-agriculture/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-enterprise-agriculture/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
