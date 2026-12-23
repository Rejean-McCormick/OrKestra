# E036 — Early childhood and primary education

School and daycare models with learning access, guardian coordination, education records and inclusive participation. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: classroom-demo-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| early-learning | activity availability | W017, W002 | ekole.learning-workspace | classroom-demo-a/early-learning |
| primary-classroom | classroom activity | W011, W015 | ekole.learning-workspace | classroom-demo-a/primary-classroom |
| school-coordination | school schedule | W018, W017 | ekole.learning-workspace | classroom-demo-a/school-coordination |
| guardian-communication | guardian communication | W002, W030 | ekole.learning-workspace | classroom-demo-a/guardian-communication |

## Recipes
- Lean starter: early-learning + primary-classroom; default early-learning, bounded entry and review.
- Full environment: early-learning + primary-classroom + school-coordination + guardian-communication; default early-learning; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
Fictional absence affects an activity; only necessary authorized information travels; no real child record.

Entry: candidate revision r2 in classroom-demo-a with r1 historical baseline. Input: one fictional absence changes a workshop group.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **activity timing and capacity only**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: guardian notice private; no automatic real attendance decision. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: fictional child identity and family note. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| early-learning | W017 — Early childhood educator | data/roles/W017.json | D01:M01, D02:M35, D03:M16, D04:M27, D05:M54 | analogy only |
| early-learning | W002 — Parent or guardian | data/roles/W002.json | D01:M01, D02:M16, D03:M14, D04:M49, D05:M37 | analogy only |
| primary-classroom | W011 — Primary school pupil, age 8 | data/roles/W011.json | D01:M31, D02:M17, D03:M06, D04:M42, D05:M32, D06:M56 | analogy only |
| primary-classroom | W015 — Primary school teacher | data/roles/W015.json | D01:M08, D02:M20, D03:M20, D04:M57, D05:M24 | analogy only |
| school-coordination | W018 — School principal | data/roles/W018.json | D01:M03, D02:M10, D03:M17, D04:M30, D05:M26, D06:M47 | analogy only |
| school-coordination | W017 — Early childhood educator | data/roles/W017.json | D01:M01, D02:M35, D03:M16, D04:M27, D05:M54 | analogy only |
| guardian-communication | W002 — Parent or guardian | data/roles/W002.json | D01:M01, D02:M16, D03:M14, D04:M49, D05:M37 | analogy only |
| guardian-communication | W030 — Interpreter | data/roles/W030.json | D01:M40, D02:M38, D03:M01, D04:M24, D05:M33, D06:M37 | analogy only |

World/dossier references: world:koali-scenario-mosaic/ksm-ekole, world:unesco/unesco-education. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R002, R011, R015, R017, R018, R030 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| early-learning | early-learning-patterns | required | reference | koa-workflow.role-rehearsal |
| early-learning | early-learning-frames | optional | reference | kontexte.mission-frames |
| early-learning | early-learning-owner | required | handoff_proposal | ekole.learning-workspace |
| early-learning | early-learning-optional | optional | handoff_proposal | ekole-quebec.quebec-curriculum |
| primary-classroom | primary-classroom-patterns | required | reference | koa-workflow.role-rehearsal |
| primary-classroom | primary-classroom-frames | optional | reference | kontexte.mission-frames |
| primary-classroom | primary-classroom-owner | optional | handoff_proposal | ekole.learning-workspace |
| school-coordination | school-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| school-coordination | school-coordination-frames | optional | reference | kontexte.mission-frames |
| school-coordination | school-coordination-owner | optional | handoff_proposal | ekole.learning-workspace |
| guardian-communication | guardian-communication-patterns | required | reference | koa-workflow.role-rehearsal |
| guardian-communication | guardian-communication-frames | optional | reference | kontexte.mission-frames |
| guardian-communication | guardian-communication-owner | optional | handoff_proposal | ekole.learning-workspace |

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
| kolor.role-illustrations | Kolor_Code_snapshot.zip / README.md | fde33190b633f198d1d4bebb17098293bf2b3439f5d0037f71cb1f6d8023dd4c | Character visuals not permissions. |
| kin-city.spatial-simulation | Kin-City_Code_snapshot.zip / README.md | 2b2e206705fd43936dfa8f83c8e42e6c3500e0317c7a2a43c34d18b2f443190d | Guarded virtual city test; no Place publication. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-schools-early-primary/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-schools-early-primary/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
