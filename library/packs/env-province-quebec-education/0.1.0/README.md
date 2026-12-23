# E017 — Quebec education services and learning policy

Education administration, policy feedback, learning access and community consultation. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: school-pilot-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| education-policy | programme eligibility | W031, W032 | ekole.learning-workspace | school-pilot-a/education-policy |
| school-coordination | school participation | W018, W019 | ekole.learning-workspace | school-pilot-a/school-coordination |
| accessibility | authorized access summary | W002, W015 | ekole.learning-workspace | school-pilot-a/accessibility |
| public-evidence-and-consultation | consultation feedback | W011, W020 | konnaxion.civic-context | school-pilot-a/public-evidence-and-consultation |

## Recipes
- Lean starter: education-policy + school-coordination; default education-policy, bounded entry and review.
- Full environment: education-policy + school-coordination + accessibility + public-evidence-and-consultation; default education-policy; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A staged pilot changes the eligible school scope; parent and school workflows consume only authorized programme information.

Entry: candidate revision r2 in school-pilot-a with r1 historical baseline. Input: initial schools A and B; revision excludes B effective Day C.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **pilot v2 eligible school A only**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: obsolete school-B references withdrawn. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: guardian and student details. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| education-policy | W031 — Cabinet minister | data/roles/W031.json | D01:M03, D02:M38, D03:M09, D04:M24, D05:M35, D06:M48 | analogy only |
| education-policy | W032 — Member of the National Assembly | data/roles/W032.json | D01:M01, D02:M07, D03:M44, D04:M26, D05:M52, D06:M26 | analogy only |
| school-coordination | W018 — School principal | data/roles/W018.json | D01:M03, D02:M10, D03:M17, D04:M30, D05:M26, D06:M47 | analogy only |
| school-coordination | W019 — University professor | data/roles/W019.json | D01:M46, D02:M09, D03:M38, D04:M23, D05:M43, D06:M42, D07:M59 | analogy only |
| accessibility | W002 — Parent or guardian | data/roles/W002.json | D01:M01, D02:M16, D03:M14, D04:M49, D05:M37 | analogy only |
| accessibility | W015 — Primary school teacher | data/roles/W015.json | D01:M08, D02:M20, D03:M20, D04:M57, D05:M24 | analogy only |
| public-evidence-and-consultation | W011 — Primary school pupil, age 8 | data/roles/W011.json | D01:M31, D02:M17, D03:M06, D04:M42, D05:M32, D06:M56 | analogy only |
| public-evidence-and-consultation | W020 — Vocational instructor | data/roles/W020.json | D01:M08, D02:M20, D03:M19, D04:M57, D05:M37, D06:M58 | analogy only |

World/dossier references: legacy:ethikos-elections-quebec-2026-fr, dossier:ai_education, world:unesco/unesco-education. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R002, R011, R015, R018, R019, R020, R031, R032 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| education-policy | education-policy-patterns | required | reference | koa-workflow.role-rehearsal |
| education-policy | education-policy-frames | optional | reference | kontexte.mission-frames |
| education-policy | education-policy-owner | required | handoff_proposal | ekole.learning-workspace |
| education-policy | education-policy-optional | optional | handoff_proposal | ekole-quebec.quebec-curriculum |
| school-coordination | school-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| school-coordination | school-coordination-frames | optional | reference | kontexte.mission-frames |
| school-coordination | school-coordination-owner | optional | handoff_proposal | ekole.learning-workspace |
| accessibility | accessibility-patterns | required | reference | koa-workflow.role-rehearsal |
| accessibility | accessibility-frames | optional | reference | kontexte.mission-frames |
| accessibility | accessibility-owner | optional | handoff_proposal | ekole.learning-workspace |
| public-evidence-and-consultation | public-evidence-and-consultation-patterns | required | reference | koa-workflow.role-rehearsal |
| public-evidence-and-consultation | public-evidence-and-consultation-frames | optional | reference | kontexte.mission-frames |
| public-evidence-and-consultation | public-evidence-and-consultation-owner | optional | handoff_proposal | konnaxion.civic-context |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| ekole.learning-workspace | Ekole_Code_snapshot.zip / docs/ECOSYSTEME.md | ddabc8aa6489615dce22c132b208a82eb78bfa8633d9b78393712429843863c0 | Neutral pedagogical engine; owner local learning state. |
| ekole-quebec.quebec-curriculum | Ekole-Quebec_Code_snapshot.zip / README.md | df284938c52fc5d855d41a37b3499885d91bfbcb002506dc8ee5f49661d9f0d9 | 202-course candidate content; no school approval implied. |
| akor.collaborative-mission | Akor_Code_snapshot.zip / docs/wiki/Integration-Contracts.md | fdb60ce7b7ee5767efcb801aa154b72881b330deea02835dfeb75f27f61656ed | Learning participation, no automatic role/teacher grants. |
| kompose.educational-rehearsal | Kompose_Code_snapshot.zip / README.md | 27ecbc2e07d54df8b211c6d82df57702c0c643af1ab3968a47f09cea2aa2823b | Local educational rehearsal; Orgo owns operational Tandem. |
| inkuisite.assessment | Inkuisite_Code_snapshot.zip / README.md | 98cf4bddf999fbf2640edda5940c4873bb804aa0e8bf35217045cb6336628f55 | Authoring/rubrics/attempts/feedback; no external credential/grade transfer. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-province-quebec-education/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-province-quebec-education/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
