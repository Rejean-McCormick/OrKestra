# E032 — Engineering, construction and design firms

Project management, design review, bid scope, field coordination and inspections. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: work-package-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| project-coordination | project plan | W059, W060, W066 | orgo.operational-work | work-package-a/project-coordination |
| design-and-engineering-review | design package revision | W063, W070, W067 | orgo.operational-work | work-package-a/design-and-engineering-review |
| site-work-and-handoff | site work handoff | W061, W062, W068 | orgo.operational-work | work-package-a/site-work-and-handoff |
| quality-evidence | inspection evidence | W064, W065 | mediatheque.evidence-custody | work-package-a/quality-evidence |

## Recipes
- Lean starter: project-coordination + design-and-engineering-review; default project-coordination, bounded entry and review.
- Full environment: project-coordination + design-and-engineering-review + site-work-and-handoff + quality-evidence; default project-coordination; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A design revision affects only one work package; no real engineering authorization; preserve independent completed tasks.

Entry: candidate revision r2 in work-package-a with r1 historical baseline. Input: design v2 changes package A only.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **package A candidate revision scope only**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: package B completion retained; A review held. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: private draft bid and site working notes. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| project-coordination | W059 — Project manager | data/roles/W059.json | D01:M04, D02:M12, D03:M13, D04:M29, D05:M07, D06:M48 | analogy only |
| project-coordination | W060 — Procurement officer | data/roles/W060.json | D01:M16, D02:M38, D03:M35, D04:M06, D05:M33, D06:M25 | analogy only |
| project-coordination | W066 — Carpenter | data/roles/W066.json | D01:M40, D02:M38, D03:M09, D04:M16, D05:M15, D06:M26 | analogy only |
| design-and-engineering-review | W063 — Civil engineer | data/roles/W063.json | D01:M04, D02:M38, D03:M09, D04:M03, D05:M33, D06:M16 | analogy only |
| design-and-engineering-review | W070 — Architect | data/roles/W070.json | D01:M40, D02:M38, D03:M23, D04:M42, D05:M35, D06:M48 | analogy only |
| design-and-engineering-review | W067 — Electrician | data/roles/W067.json | D01:M01, D02:M10, D03:M13, D04:M29, D05:M22, D06:M36 | analogy only |
| site-work-and-handoff | W061 — Road construction worker | data/roles/W061.json | D01:M40, D02:M39, D03:M38, D04:M37, D05:M35, D06:M31 | analogy only |
| site-work-and-handoff | W062 — Construction foreperson | data/roles/W062.json | D01:M22, D02:M11, D03:M32, D04:M29, D05:M27, D06:M47 | analogy only |
| site-work-and-handoff | W068 — Plumber | data/roles/W068.json | D01:M40, D02:M38, D03:M18, D04:M07, D05:M10, D06:M37 | analogy only |
| quality-evidence | W064 — Site inspector | data/roles/W064.json | D01:M40, D02:M42, D03:M38, D04:M32, D05:M22, D06:M26 | analogy only |
| quality-evidence | W065 — Construction labourer | data/roles/W065.json | D01:M17, D02:M23, D03:M38, D04:M29, D05:M36, D06:M59 | analogy only |

World/dossier references: world:koali-scenario-mosaic/ksm-roadworks, world:levis/levis-genie, example:street-composition-input. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R059, R060, R061, R062, R063, R064, R065, R066, R067, R068, R070 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| project-coordination | project-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| project-coordination | project-coordination-frames | optional | reference | kontexte.mission-frames |
| project-coordination | project-coordination-owner | required | handoff_proposal | orgo.operational-work |
| project-coordination | project-coordination-optional | optional | handoff_proposal | katalyse.research-return |
| design-and-engineering-review | design-and-engineering-review-patterns | required | reference | koa-workflow.role-rehearsal |
| design-and-engineering-review | design-and-engineering-review-frames | optional | reference | kontexte.mission-frames |
| design-and-engineering-review | design-and-engineering-review-owner | optional | handoff_proposal | orgo.operational-work |
| site-work-and-handoff | site-work-and-handoff-patterns | required | reference | koa-workflow.role-rehearsal |
| site-work-and-handoff | site-work-and-handoff-frames | optional | reference | kontexte.mission-frames |
| site-work-and-handoff | site-work-and-handoff-owner | optional | handoff_proposal | orgo.operational-work |
| quality-evidence | quality-evidence-patterns | required | reference | koa-workflow.role-rehearsal |
| quality-evidence | quality-evidence-frames | optional | reference | kontexte.mission-frames |
| quality-evidence | quality-evidence-owner | optional | handoff_proposal | mediatheque.evidence-custody |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| katalyse.research-return | Katalyse_Code_snapshot.zip / README.md | 7b700aadb5272e4606faafdadd00976236c9c6e479cf6add775d7a5d5be6175a | Authorized context and reviewed candidate return; Keen Konnect authority retained. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| iconik.visual-assets | Iconik_Code_snapshot.zip / README.md | 0b9d03dbd4737c82528328ac034c8e833904b55395c0bb013f0290f4614dfd93 | Approved asset references only; no paid generation. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-enterprise-project-design/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-enterprise-project-design/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
