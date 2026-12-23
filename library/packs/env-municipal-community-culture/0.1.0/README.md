# E011 — Municipal culture, sports and community life

Community facilities, participation, library access, culture and volunteer coordination. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: event-hall-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| library-services | library availability | W087, W010 | konnaxion.civic-context | event-hall-a/library-services |
| community-events | community booking | W085, W084 | orgo.operational-work | event-hall-a/community-events |
| recreation-scheduling | activity schedule | W090, W089 | konnaxion.civic-context | event-hall-a/recreation-scheduling |
| public-feedback | feedback and notice | W086, W087 | konnaxion.civic-context | event-hall-a/public-feedback |

## Recipes
- Lean starter: library-services + community-events; default library-services, bounded entry and review.
- Full environment: library-services + community-events + recreation-scheduling + public-feedback; default library-services; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A fictional community event moves to another venue; compare confirmed capacity and accessibility; correct stale notices.

Entry: candidate revision r2 in event-hall-a with r1 historical baseline. Input: venue A unavailable; venue B proposed with capacity and access verified.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **venue B notice version and verified access summary**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: stale venue notice withdrawn. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: volunteer contact and accessibility request. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| library-services | W087 — Librarian | data/roles/W087.json | D01:M08, D02:M10, D03:M26, D04:M30, D05:M32, D06:M48 | analogy only |
| library-services | W010 — Community volunteer | data/roles/W010.json | D01:M01, D02:M11, D03:M22, D04:M27, D05:M23 | analogy only |
| community-events | W085 — Event coordinator | data/roles/W085.json | D01:M06, D02:M10, D03:M13, D04:M29, D05:M47, D06:M19, D07:M54 | analogy only |
| community-events | W084 — Artist | data/roles/W084.json | D01:M46, D02:M38, D03:M03, D04:M20, D05:M07, D06:M48 | analogy only |
| recreation-scheduling | W090 — Sports coach | data/roles/W090.json | D01:M39, D02:M10, D03:M13, D04:M43, D05:M07, D06:M17, D07:M23 | analogy only |
| recreation-scheduling | W089 — Community activity leader | data/roles/W089.json | D01:M05, D02:M17, D03:M15, D04:M21, D05:M45, D06:M32, D07:M48 | analogy only |
| public-feedback | W086 — Spectator | data/roles/W086.json | D01:M03, D02:M17, D03:M28, D04:M20, D05:M32, D06:M49 | analogy only |
| public-feedback | W087 — Librarian | data/roles/W087.json | D01:M08, D02:M10, D03:M26, D04:M30, D05:M32, D06:M48 | analogy only |

World/dossier references: world:levis/levis-vie-communautaire, world:levis/levis-communications-citoyens. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R010, R084, R085, R086, R087, R089, R090 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| library-services | library-services-patterns | required | reference | koa-workflow.role-rehearsal |
| library-services | library-services-frames | optional | reference | kontexte.mission-frames |
| library-services | library-services-owner | required | handoff_proposal | konnaxion.civic-context |
| library-services | library-services-optional | optional | handoff_proposal | orgo.operational-work |
| community-events | community-events-patterns | required | reference | koa-workflow.role-rehearsal |
| community-events | community-events-frames | optional | reference | kontexte.mission-frames |
| community-events | community-events-owner | optional | handoff_proposal | orgo.operational-work |
| recreation-scheduling | recreation-scheduling-patterns | required | reference | koa-workflow.role-rehearsal |
| recreation-scheduling | recreation-scheduling-frames | optional | reference | kontexte.mission-frames |
| recreation-scheduling | recreation-scheduling-owner | optional | handoff_proposal | konnaxion.civic-context |
| public-feedback | public-feedback-patterns | required | reference | koa-workflow.role-rehearsal |
| public-feedback | public-feedback-frames | optional | reference | kontexte.mission-frames |
| public-feedback | public-feedback-owner | optional | handoff_proposal | konnaxion.civic-context |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| iconik.visual-assets | Iconik_Code_snapshot.zip / README.md | 0b9d03dbd4737c82528328ac034c8e833904b55395c0bb013f0290f4614dfd93 | Approved asset references only; no paid generation. |
| khorus.vocal-learning | Khorus_Code_snapshot.zip / README.md | 53af94b3f85110f77b9326595d81cd23bf481d5702f58a488bb1d85f0bd7b0dd | Optional local vocal studio prototype. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-municipal-community-culture/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-municipal-community-culture/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
