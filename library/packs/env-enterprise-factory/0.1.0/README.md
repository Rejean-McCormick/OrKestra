# E030 — Manufacturing enterprise — FakePlant-inspired

Multifunction factory simulation, production, quality, maintenance and management. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: batch-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| production-operations | batch production record | W079, W075, W056 | orgo.operational-work | batch-a/production-operations |
| maintenance-coordination | maintenance request | W077, W076, W078 | orgo.operational-work | batch-a/maintenance-coordination |
| quality-review | quality disposition | W080, W059 | orgo.operational-work | batch-a/quality-review |
| sales-and-administration | shipment scope | W050, W060 | orgo.operational-work | batch-a/sales-and-administration |
| people-and-coverage | coverage acceptance | W055, W058 | orgo.operational-work | batch-a/people-and-coverage |

## Recipes
- Lean starter: production-operations + maintenance-coordination; default production-operations, bounded entry and review.
- Full environment: production-operations + maintenance-coordination + quality-review + sales-and-administration + people-and-coverage; default production-operations; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
One batch fails review and holds only affected shipment; an alternate shift must accept before reassignment.

Entry: candidate revision r2 in batch-a with r1 historical baseline. Input: batch A fails review; replacement coverage candidate B.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **affected shipment status and accepted shift coverage**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: batch A held; batch B independent; shift not reassigned before acceptance. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: personnel and maintenance diagnostics. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| production-operations | W079 — Production machine operator | data/roles/W079.json | D01:M40, D02:M38, D03:M22, D04:M42, D05:M32, D06:M35 | analogy only |
| production-operations | W075 — Warehouse material handler | data/roles/W075.json | D01:M17, D02:M41, D03:M11, D04:M36, D05:M23 | analogy only |
| production-operations | W056 — Human resources adviser | data/roles/W056.json | D01:M01, D02:M07, D03:M14, D04:M10, D05:M55, D06:M54 | analogy only |
| maintenance-coordination | W077 — Automotive mechanic | data/roles/W077.json | D01:M04, D02:M38, D03:M09, D04:M23, D05:M33, D06:M52 | analogy only |
| maintenance-coordination | W076 — Shipping and receiving clerk | data/roles/W076.json | D01:M09, D02:M22, D03:M10, D04:M35, D05:M23, D06:M53 | analogy only |
| maintenance-coordination | W078 — Trade apprentice | data/roles/W078.json | D01:M04, D02:M38, D03:M22, D04:M49, D05:M32, D06:M58 | analogy only |
| quality-review | W080 — Quality inspector | data/roles/W080.json | D01:M41, D02:M35, D03:M42, D04:M32, D05:M35, D06:M23 | analogy only |
| quality-review | W059 — Project manager | data/roles/W059.json | D01:M04, D02:M12, D03:M13, D04:M29, D05:M07, D06:M48 | analogy only |
| sales-and-administration | W050 — Small business owner | data/roles/W050.json | D01:M08, D02:M38, D03:M13, D04:M12, D05:M32, D06:M29 | analogy only |
| sales-and-administration | W060 — Procurement officer | data/roles/W060.json | D01:M16, D02:M38, D03:M35, D04:M06, D05:M33, D06:M25 | analogy only |
| people-and-coverage | W055 — Payroll clerk | data/roles/W055.json | D01:M01, D02:M38, D03:M04, D04:M42, D05:M35, D06:M52 | analogy only |
| people-and-coverage | W058 — Team supervisor | data/roles/W058.json | D01:M17, D02:M05, D03:M13, D04:M11, D05:M54, D06:M27 | analogy only |

World/dossier references: universe:fakeplant, world:fakeplant/fp-electromecanique-informatique, world:fakeplant/fp-direction-management-hr. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R050, R055, R056, R058, R059, R060, R075, R076, R077, R078, R079, R080 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| production-operations | production-operations-patterns | required | reference | koa-workflow.role-rehearsal |
| production-operations | production-operations-frames | optional | reference | kontexte.mission-frames |
| production-operations | production-operations-owner | required | handoff_proposal | orgo.operational-work |
| production-operations | production-operations-optional | optional | handoff_proposal | orgo-worlds.operational-simulation |
| maintenance-coordination | maintenance-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| maintenance-coordination | maintenance-coordination-frames | optional | reference | kontexte.mission-frames |
| maintenance-coordination | maintenance-coordination-owner | optional | handoff_proposal | orgo.operational-work |
| quality-review | quality-review-patterns | required | reference | koa-workflow.role-rehearsal |
| quality-review | quality-review-frames | optional | reference | kontexte.mission-frames |
| quality-review | quality-review-owner | optional | handoff_proposal | orgo.operational-work |
| sales-and-administration | sales-and-administration-patterns | required | reference | koa-workflow.role-rehearsal |
| sales-and-administration | sales-and-administration-frames | optional | reference | kontexte.mission-frames |
| sales-and-administration | sales-and-administration-owner | optional | handoff_proposal | orgo.operational-work |
| people-and-coverage | people-and-coverage-patterns | required | reference | koa-workflow.role-rehearsal |
| people-and-coverage | people-and-coverage-frames | optional | reference | kontexte.mission-frames |
| people-and-coverage | people-and-coverage-owner | optional | handoff_proposal | orgo.operational-work |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| orgo-worlds.operational-simulation | Orgo-Worlds_Code_snapshot.zip / AGENTS.md | 1e42483589a47f7bea7828f4b72dcba71e2fd5789b46def0f0f0eea768ff957d | Fixture only; not real task/IdP authority. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| levelupdiag-orgo.orgo-qualification | LevelUpDiag-Orgo_Code_snapshot.zip / README.md | d259af72a26a5ef5d84691475f7e10a545c42e53fa88de9860a3bc7a9b3befe4 | Independent scoped diagnostic evidence. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-enterprise-factory/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-enterprise-factory/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
