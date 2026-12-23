# E006 — Municipal direction and council

Municipal coordination, council deliberation, priorities, budget interfaces and follow-up. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: district-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| council-workflow | council proposal | W033, W034 | orgo.operational-work | district-a/council-workflow |
| general-coordination | department schedule | W035, W059 | orgo.operational-work | district-a/general-coordination |
| dossier-oversight | budget-linked dossier | W054, W035 | konnaxion.civic-context | district-a/dossier-oversight |
| decision-communication | decision communication | W036, W034 | konnaxion.civic-context | district-a/decision-communication |

## Recipes
- Lean starter: council-workflow + general-coordination; default council-workflow, bounded entry and review.
- Full environment: council-workflow + general-coordination + dossier-oversight + decision-communication; default council-workflow; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
Conflicting departmental dates circulate; a council decision is not equivalent to implementation; track approved scope and subsequent observations.

Entry: candidate revision r2 in district-a with r1 historical baseline. Input: department A says Day 4 and department B says Day 6; candidate decision D2 sets reviewed scope.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **decision D2 label; implementation status pending**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: implementation unsupported until observed evidence. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: restricted budget working notes. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| council-workflow | W033 — Mayor | data/roles/W033.json | D01:M40, D02:M38, D03:M09, D04:M18, D05:M48, D06:M17, D07:M59 | analogy only |
| council-workflow | W034 — Municipal councillor | data/roles/W034.json | D01:M01, D02:M22, D03:M17, D04:M06, D05:M24, D06:M48 | analogy only |
| general-coordination | W035 — Municipal project coordinator | data/roles/W035.json | D01:M40, D02:M38, D03:M17, D04:M23, D05:M48, D06:M36 | analogy only |
| general-coordination | W059 — Project manager | data/roles/W059.json | D01:M04, D02:M12, D03:M13, D04:M29, D05:M07, D06:M48 | analogy only |
| dossier-oversight | W054 — Accountant | data/roles/W054.json | D01:M16, D02:M38, D03:M17, D04:M23, D05:M56, D06:M33 | analogy only |
| dossier-oversight | W035 — Municipal project coordinator | data/roles/W035.json | D01:M40, D02:M38, D03:M17, D04:M23, D05:M48, D06:M36 | analogy only |
| decision-communication | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| decision-communication | W034 — Municipal councillor | data/roles/W034.json | D01:M01, D02:M22, D03:M17, D04:M06, D05:M24, D06:M48 | analogy only |

World/dossier references: world:levis/levis-direction-generale, world:levis/levis-finances, world:levis/levis-affaires-juridiques-greffe. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R033, R034, R035, R036, R054, R059 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| council-workflow | council-workflow-patterns | required | reference | koa-workflow.role-rehearsal |
| council-workflow | council-workflow-frames | optional | reference | kontexte.mission-frames |
| council-workflow | council-workflow-owner | required | handoff_proposal | orgo.operational-work |
| council-workflow | council-workflow-optional | optional | handoff_proposal | konnaxion.civic-context |
| general-coordination | general-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| general-coordination | general-coordination-frames | optional | reference | kontexte.mission-frames |
| general-coordination | general-coordination-owner | optional | handoff_proposal | orgo.operational-work |
| dossier-oversight | dossier-oversight-patterns | required | reference | koa-workflow.role-rehearsal |
| dossier-oversight | dossier-oversight-frames | optional | reference | kontexte.mission-frames |
| dossier-oversight | dossier-oversight-owner | optional | handoff_proposal | konnaxion.civic-context |
| decision-communication | decision-communication-patterns | required | reference | koa-workflow.role-rehearsal |
| decision-communication | decision-communication-frames | optional | reference | kontexte.mission-frames |
| decision-communication | decision-communication-owner | optional | handoff_proposal | konnaxion.civic-context |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| konnaxion-worlds.world-pack | Konnaxion-Worlds_Code_snapshot.zip / README_UNIVERSES_NESTED_V3.md | ae97f50281234ea948e09a82aa70a7eec76b084acadc90b309d7d1a8bea2a945 | Owner accepts and assigns WorldRelease; preview never activates. |
| konnaxion-universe-worlds-manager.world-review | Konnaxion-Universe-Worlds-Manager_Code_snapshot.zip / README_NESTED_MANAGER_V3.md | caff4e05dfa67b0d242c6fb535d4f8f15743e2a97a97bb3699534dee9056909a | Owner local preview/load; no automatic loader. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-municipal-general/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-municipal-general/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
