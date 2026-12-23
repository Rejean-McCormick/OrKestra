# E037 — Secondary, university and vocational learning

Learning cohorts, research collaboration, assignments, vocational instruction and evidence of learning. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: research-team-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| secondary-learning | team assignment | W012, W016, W014 | ekole.learning-workspace | research-team-a/secondary-learning |
| university-teaching | university cohort contribution | W013, W019 | ekole.learning-workspace | research-team-a/university-teaching |
| research-supervision | research submission provenance | W088, W019 | lattik.knowledge-navigation | research-team-a/research-supervision |
| vocational-training | vocational evidence | W020, W078 | ekole.learning-workspace | research-team-a/vocational-training |

## Recipes
- Lean starter: secondary-learning + university-teaching; default secondary-learning, bounded entry and review.
- Full environment: secondary-learning + university-teaching + research-supervision + vocational-training; default secondary-learning; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
One team member is absent and a research submission changes; maintain individual contribution and review provenance.

Entry: candidate revision r2 in research-team-a with r1 historical baseline. Input: member C absent; submission v2 revisions attributed.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **submission version and contribution scope approved for sharing**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: C contribution remains separate; v1 preserved. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: individual assessment records. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| secondary-learning | W012 — Secondary school student | data/roles/W012.json | D01:M40, D02:M38, D03:M17, D04:M23, D05:M18, D06:M54 | analogy only |
| secondary-learning | W016 — Secondary school teacher | data/roles/W016.json | D01:M08, D02:M22, D03:M38, D04:M06, D05:M57, D06:M54 | analogy only |
| secondary-learning | W014 — Adult learner | data/roles/W014.json | D01:M22, D02:M31, D03:M17, D04:M33, D05:M56 | analogy only |
| university-teaching | W013 — University student | data/roles/W013.json | D01:M03, D02:M38, D03:M20, D04:M30, D05:M33, D06:M48 | analogy only |
| university-teaching | W019 — University professor | data/roles/W019.json | D01:M46, D02:M09, D03:M38, D04:M23, D05:M43, D06:M42, D07:M59 | analogy only |
| research-supervision | W088 — Researcher | data/roles/W088.json | D01:M16, D02:M22, D03:M17, D04:M09, D05:M57, D06:M48 | analogy only |
| research-supervision | W019 — University professor | data/roles/W019.json | D01:M46, D02:M09, D03:M38, D04:M23, D05:M43, D06:M42, D07:M59 | analogy only |
| vocational-training | W020 — Vocational instructor | data/roles/W020.json | D01:M08, D02:M20, D03:M19, D04:M57, D05:M37, D06:M58 | analogy only |
| vocational-training | W078 — Trade apprentice | data/roles/W078.json | D01:M04, D02:M38, D03:M22, D04:M49, D05:M32, D06:M58 | analogy only |

World/dossier references: world:koali-scenario-mosaic/ksm-ekole-secondary, world:koali-scenario-mosaic/ksm-university, world:koali-scenario-mosaic/ksm-math-atlas. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R012, R013, R014, R016, R019, R020, R078, R088 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| secondary-learning | secondary-learning-patterns | required | reference | koa-workflow.role-rehearsal |
| secondary-learning | secondary-learning-frames | optional | reference | kontexte.mission-frames |
| secondary-learning | secondary-learning-owner | required | handoff_proposal | ekole.learning-workspace |
| secondary-learning | secondary-learning-optional | optional | handoff_proposal | ekole-quebec.quebec-curriculum |
| university-teaching | university-teaching-patterns | required | reference | koa-workflow.role-rehearsal |
| university-teaching | university-teaching-frames | optional | reference | kontexte.mission-frames |
| university-teaching | university-teaching-owner | optional | handoff_proposal | ekole.learning-workspace |
| research-supervision | research-supervision-patterns | required | reference | koa-workflow.role-rehearsal |
| research-supervision | research-supervision-frames | optional | reference | kontexte.mission-frames |
| research-supervision | research-supervision-owner | optional | handoff_proposal | lattik.knowledge-navigation |
| vocational-training | vocational-training-patterns | required | reference | koa-workflow.role-rehearsal |
| vocational-training | vocational-training-frames | optional | reference | kontexte.mission-frames |
| vocational-training | vocational-training-owner | optional | handoff_proposal | ekole.learning-workspace |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| ekole.learning-workspace | Ekole_Code_snapshot.zip / docs/ECOSYSTEME.md | ddabc8aa6489615dce22c132b208a82eb78bfa8633d9b78393712429843863c0 | Neutral pedagogical engine; owner local learning state. |
| ekole-quebec.quebec-curriculum | Ekole-Quebec_Code_snapshot.zip / README.md | df284938c52fc5d855d41a37b3499885d91bfbcb002506dc8ee5f49661d9f0d9 | 202-course candidate content; no school approval implied. |
| ekole-pastorale.pastoral-curriculum | Ekole-Pastorale_Code_snapshot.zip / README.md | 13abe648deff67150a856cbb95c80021cf6774465b4cc3aa9011e0c88c14efe3 | Separate Catholic content; no public/ecclesiastical approval. |
| uckk.academic-site | UCKK_Code_snapshot.zip / README.md | 0346c4a1e35ffa2080a6b4e337d581b4dc70a41139b20b01d3247634d65eda9d | Resolved academic site independent from civic universe. |
| uckk-assets.academic-content | UCKK-Assets_Code_snapshot.zip / README.md | d89b579921d9408b487442ae0dec85f51a2ae89f930433aca932f7813de16b0b | Assets/content, not software or operational academic state. |
| akor.collaborative-mission | Akor_Code_snapshot.zip / docs/wiki/Integration-Contracts.md | fdb60ce7b7ee5767efcb801aa154b72881b330deea02835dfeb75f27f61656ed | Learning participation, no automatic role/teacher grants. |
| inkuisite.assessment | Inkuisite_Code_snapshot.zip / README.md | 98cf4bddf999fbf2640edda5940c4873bb804aa0e8bf35217045cb6336628f55 | Authoring/rubrics/attempts/feedback; no external credential/grade transfer. |
| khorus.vocal-learning | Khorus_Code_snapshot.zip / README.md | 53af94b3f85110f77b9326595d81cd23bf481d5702f58a488bb1d85f0bd7b0dd | Optional local vocal studio prototype. |
| lattik.knowledge-navigation | LattiK_Code_snapshot.zip / README.md | ba6a29aa24f75cb1445c20df2f424f288fdd893f10ab1bdaf121797b513a012d | Knowledge tree exploration, not global shell. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-schools-secondary-university/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-schools-secondary-university/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
