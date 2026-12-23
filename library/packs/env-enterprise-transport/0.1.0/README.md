# E033 — Transport, warehouse and logistics

Dispatch, order fulfillment, shipment, loading, receipt and exception handling. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: shipment-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| dispatch | dispatch transfer | W073, W074 | orgo.operational-work | shipment-a/dispatch |
| warehouse-operations | warehouse count | W075, W076 | orgo.operational-work | shipment-a/warehouse-operations |
| shipping-receiving | shipping slip | W071, W072 | orgo.operational-work | shipment-a/shipping-receiving |
| delivery-acceptance | delivery acceptance | W080, W076 | orgo.operational-work | shipment-a/delivery-acceptance |

## Recipes
- Lean starter: dispatch + warehouse-operations; default dispatch, bounded entry and review.
- Full environment: dispatch + warehouse-operations + shipping-receiving + delivery-acceptance; default dispatch; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A shipment has a missing item and delayed transfer; verify partial acceptance with exact quantities and scope.

Entry: candidate revision r2 in shipment-a with r1 historical baseline. Input: 10 requested; 8 received; 2 outstanding after delayed transfer.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **partial acceptance 8 of 10 and 2 pending**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: do not mark 10 accepted. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: private consignee contact. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| dispatch | W073 — Bus driver | data/roles/W073.json | D01:M01, D02:M38, D03:M10, D04:M29, D05:M37, D06:M26 | analogy only |
| dispatch | W074 — Transport dispatcher | data/roles/W074.json | D01:M04, D02:M10, D03:M07, D04:M43, D05:M24, D06:M37, D07:M59 | analogy only |
| warehouse-operations | W075 — Warehouse material handler | data/roles/W075.json | D01:M17, D02:M41, D03:M11, D04:M36, D05:M23 | analogy only |
| warehouse-operations | W076 — Shipping and receiving clerk | data/roles/W076.json | D01:M09, D02:M22, D03:M10, D04:M35, D05:M23, D06:M53 | analogy only |
| shipping-receiving | W071 — Truck driver | data/roles/W071.json | D01:M40, D02:M38, D03:M23, D04:M43, D05:M37, D06:M53 | analogy only |
| shipping-receiving | W072 — Delivery courier | data/roles/W072.json | D01:M17, D02:M39, D03:M01, D04:M10, D05:M31, D06:M53 | analogy only |
| delivery-acceptance | W080 — Quality inspector | data/roles/W080.json | D01:M41, D02:M35, D03:M42, D04:M32, D05:M35, D06:M23 | analogy only |
| delivery-acceptance | W076 — Shipping and receiving clerk | data/roles/W076.json | D01:M09, D02:M22, D03:M10, D04:M35, D05:M23, D06:M53 | analogy only |

World/dossier references: world:levis/levis-mobilite, example:furniture-plan, world:fakeplant/fp-electromecanique-informatique. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R071, R072, R073, R074, R075, R076, R080 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| dispatch | dispatch-patterns | required | reference | koa-workflow.role-rehearsal |
| dispatch | dispatch-frames | optional | reference | kontexte.mission-frames |
| dispatch | dispatch-owner | required | handoff_proposal | orgo.operational-work |
| dispatch | dispatch-optional | optional | handoff_proposal | orgo-worlds.operational-simulation |
| warehouse-operations | warehouse-operations-patterns | required | reference | koa-workflow.role-rehearsal |
| warehouse-operations | warehouse-operations-frames | optional | reference | kontexte.mission-frames |
| warehouse-operations | warehouse-operations-owner | optional | handoff_proposal | orgo.operational-work |
| shipping-receiving | shipping-receiving-patterns | required | reference | koa-workflow.role-rehearsal |
| shipping-receiving | shipping-receiving-frames | optional | reference | kontexte.mission-frames |
| shipping-receiving | shipping-receiving-owner | optional | handoff_proposal | orgo.operational-work |
| delivery-acceptance | delivery-acceptance-patterns | required | reference | koa-workflow.role-rehearsal |
| delivery-acceptance | delivery-acceptance-frames | optional | reference | kontexte.mission-frames |
| delivery-acceptance | delivery-acceptance-owner | optional | handoff_proposal | orgo.operational-work |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| orgo-worlds.operational-simulation | Orgo-Worlds_Code_snapshot.zip / AGENTS.md | 1e42483589a47f7bea7828f4b72dcba71e2fd5789b46def0f0f0eea768ff957d | Fixture only; not real task/IdP authority. |
| kor.mobile-projection | Kor_Code_snapshot.zip / README.md | e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f | Owner-filtered projection; no cross-tenant inbox. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-enterprise-transport/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-enterprise-transport/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
