# E031 — Retail, restaurant and hospitality

Guest/client reception, food and retail services, stock operations, booking and service recovery. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: reservation-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| customer-reception | reservation | W045, W048, W043 | orgo.operational-work | reservation-a/customer-reception |
| order-and-inventory | stock replacement | W041, W044 | orgo.operational-work | reservation-a/order-and-inventory |
| hospitality-scheduling | service roster | W046, W047 | orgo.operational-work | reservation-a/hospitality-scheduling |
| service-recovery | customer confirmation | W042, W049 | orgo.operational-work | reservation-a/service-recovery |

## Recipes
- Lean starter: customer-reception + order-and-inventory; default customer-reception, bounded entry and review.
- Full environment: customer-reception + order-and-inventory + hospitality-scheduling + service-recovery; default customer-reception; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A reservation and menu/stock item change; verify the replacement and customer confirmation; keep private details bounded.

Entry: candidate revision r2 in reservation-a with r1 historical baseline. Input: room time changes; item A replaced with B after stock check and acceptance.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **confirmed reservation update and replacement status**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: no replacement before customer confirmation. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: guest contact and preference details. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| customer-reception | W045 — Customer service representative | data/roles/W045.json | D01:M04, D02:M11, D03:M38, D04:M23, D05:M25, D06:M52 | analogy only |
| customer-reception | W048 — Hotel front desk clerk | data/roles/W048.json | D01:M01, D02:M06, D03:M17, D04:M07, D05:M49 | analogy only |
| customer-reception | W043 — Cashier | data/roles/W043.json | D01:M40, D02:M38, D03:M35, D04:M42, D05:M22, D06:M54 | analogy only |
| order-and-inventory | W041 — Shopkeeper | data/roles/W041.json | D01:M04, D02:M13, D03:M17, D04:M06, D05:M10, D06:M32 | analogy only |
| order-and-inventory | W044 — Shelf stocker | data/roles/W044.json | D01:M17, D02:M38, D03:M13, D04:M23, D05:M42, D06:M32 | analogy only |
| hospitality-scheduling | W046 — Restaurant server | data/roles/W046.json | D01:M01, D02:M10, D03:M17, D04:M29, D05:M26, D06:M53 | analogy only |
| hospitality-scheduling | W047 — Cook | data/roles/W047.json | D01:M16, D02:M15, D03:M13, D04:M20, D05:M55, D06:M48 | analogy only |
| service-recovery | W042 — Retail salesperson | data/roles/W042.json | D01:M01, D02:M17, D03:M10, D04:M47, D05:M53 | analogy only |
| service-recovery | W049 — Cleaner | data/roles/W049.json | D01:M40, D02:M35, D03:M15, D04:M19, D05:M36, D06:M59 | analogy only |

World/dossier references: world:fakeplant/fp-vente-pr-marketing, world:koali-scenario-mosaic/ksm-recipes. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R041, R042, R043, R044, R045, R046, R047, R048, R049 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| customer-reception | customer-reception-patterns | required | reference | koa-workflow.role-rehearsal |
| customer-reception | customer-reception-frames | optional | reference | kontexte.mission-frames |
| customer-reception | customer-reception-owner | required | handoff_proposal | orgo.operational-work |
| customer-reception | customer-reception-optional | optional | handoff_proposal | keyflow.parameter-forms |
| order-and-inventory | order-and-inventory-patterns | required | reference | koa-workflow.role-rehearsal |
| order-and-inventory | order-and-inventory-frames | optional | reference | kontexte.mission-frames |
| order-and-inventory | order-and-inventory-owner | optional | handoff_proposal | orgo.operational-work |
| hospitality-scheduling | hospitality-scheduling-patterns | required | reference | koa-workflow.role-rehearsal |
| hospitality-scheduling | hospitality-scheduling-frames | optional | reference | kontexte.mission-frames |
| hospitality-scheduling | hospitality-scheduling-owner | optional | handoff_proposal | orgo.operational-work |
| service-recovery | service-recovery-patterns | required | reference | koa-workflow.role-rehearsal |
| service-recovery | service-recovery-frames | optional | reference | kontexte.mission-frames |
| service-recovery | service-recovery-owner | optional | handoff_proposal | orgo.operational-work |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| kor.mobile-projection | Kor_Code_snapshot.zip / README.md | e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f | Owner-filtered projection; no cross-tenant inbox. |
| kompose.educational-rehearsal | Kompose_Code_snapshot.zip / README.md | 27ecbc2e07d54df8b211c6d82df57702c0c643af1ab3968a47f09cea2aa2823b | Local educational rehearsal; Orgo owns operational Tandem. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-enterprise-hospitality/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-enterprise-hospitality/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
