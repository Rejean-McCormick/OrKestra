# E008 — Municipal public works and mobility

Public works, engineering, inspections, traffic coordination and public communication. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: maple-section-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| engineering-and-plan-review | section-A plan | W063, W035, W001 | konnaxion.civic-context | maple-section-a/engineering-and-plan-review |
| field-coordination | field completion receipt | W061, W062, W006 | orgo.operational-work | maple-section-a/field-coordination |
| inspection | matching inspection | W064, W063, W073 | konnaxion.civic-context | maple-section-a/inspection |
| mobility-notice | mobility notice | W008, W074 | kor.mobile-projection | maple-section-a/mobility-notice |

## Recipes
- Lean starter: engineering-and-plan-review + field-coordination; default engineering-and-plan-review, bounded entry and review.
- Full environment: engineering-and-plan-review + field-coordination + inspection + mobility-notice; default engineering-and-plan-review; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A street section reopens only after matching field evidence; other sections remain held; correct an outdated route notice.

Entry: candidate revision r2 in maple-section-a with r1 historical baseline. Input: plan v2 and field evidence agree for A; notice v1 stale.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **corrected section A route notice; other sections held**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: section B remains held without evidence. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: inspection working note and worker identifiers. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| engineering-and-plan-review | W063 — Civil engineer | data/roles/W063.json | D01:M04, D02:M38, D03:M09, D04:M03, D05:M33, D06:M16 | analogy only |
| engineering-and-plan-review | W035 — Municipal project coordinator | data/roles/W035.json | D01:M40, D02:M38, D03:M17, D04:M23, D05:M48, D06:M36 | analogy only |
| engineering-and-plan-review | W001 — Resident | data/roles/W001.json | D01:M40, D02:M17, D03:M22, D04:M42, D05:M48, D06:M54 | analogy only |
| field-coordination | W061 — Road construction worker | data/roles/W061.json | D01:M40, D02:M39, D03:M38, D04:M37, D05:M35, D06:M31 | analogy only |
| field-coordination | W062 — Construction foreperson | data/roles/W062.json | D01:M22, D02:M11, D03:M32, D04:M29, D05:M27, D06:M47 | analogy only |
| field-coordination | W006 — Driver | data/roles/W006.json | D01:M01, D02:M17, D03:M38, D04:M42, D05:M32, D06:M26 | analogy only |
| inspection | W064 — Site inspector | data/roles/W064.json | D01:M40, D02:M42, D03:M38, D04:M32, D05:M22, D06:M26 | analogy only |
| inspection | W063 — Civil engineer | data/roles/W063.json | D01:M04, D02:M38, D03:M09, D04:M03, D05:M33, D06:M16 | analogy only |
| inspection | W073 — Bus driver | data/roles/W073.json | D01:M01, D02:M38, D03:M10, D04:M29, D05:M37, D06:M26 | analogy only |
| mobility-notice | W008 — Public transit rider | data/roles/W008.json | D01:M40, D02:M10, D03:M17, D04:M26, D05:M23 | analogy only |
| mobility-notice | W074 — Transport dispatcher | data/roles/W074.json | D01:M04, D02:M10, D03:M07, D04:M43, D05:M24, D06:M37, D07:M59 | analogy only |

World/dossier references: world:levis/levis-genie, world:levis/levis-entretien-infrastructures, world:levis/levis-mobilite, world:koali-scenario-mosaic/ksm-roadworks. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R001, R006, R008, R035, R061, R062, R063, R064, R073, R074 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| engineering-and-plan-review | engineering-and-plan-review-patterns | required | reference | koa-workflow.role-rehearsal |
| engineering-and-plan-review | engineering-and-plan-review-frames | optional | reference | kontexte.mission-frames |
| engineering-and-plan-review | engineering-and-plan-review-owner | required | handoff_proposal | konnaxion.civic-context |
| engineering-and-plan-review | engineering-and-plan-review-optional | optional | handoff_proposal | orgo.operational-work |
| field-coordination | field-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| field-coordination | field-coordination-frames | optional | reference | kontexte.mission-frames |
| field-coordination | field-coordination-owner | optional | handoff_proposal | orgo.operational-work |
| inspection | inspection-patterns | required | reference | koa-workflow.role-rehearsal |
| inspection | inspection-frames | optional | reference | kontexte.mission-frames |
| inspection | inspection-owner | optional | handoff_proposal | konnaxion.civic-context |
| mobility-notice | mobility-notice-patterns | required | reference | koa-workflow.role-rehearsal |
| mobility-notice | mobility-notice-frames | optional | reference | kontexte.mission-frames |
| mobility-notice | mobility-notice-owner | optional | handoff_proposal | kor.mobile-projection |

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
| kor.mobile-projection | Kor_Code_snapshot.zip / README.md | e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f | Owner-filtered projection; no cross-tenant inbox. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-municipal-public-works/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-municipal-public-works/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
