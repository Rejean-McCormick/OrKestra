# E003 — Friends and interest communities

Small voluntary circles, shared projects, interest collections and event commitments. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: outing-circle. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| circle-coordination | voluntary circle invitations | W010, W085 | akor.collaborative-mission | outing-circle/circle-coordination |
| interest-collections | reading and art interests | W014, W084 | konnaxion.civic-context | outing-circle/interest-collections |
| small-events | outing booking | W085, W090 | akor.collaborative-mission | outing-circle/small-events |
| contribution-follow-up | contribution receipt | W086, W010 | koa-wormhole.context-navigation | outing-circle/contribution-follow-up |

## Recipes
- Lean starter: circle-coordination + interest-collections; default circle-coordination, bounded entry and review.
- Full environment: circle-coordination + interest-collections + small-events + contribution-follow-up; default circle-coordination; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
Multiple people plan a fictional outing; one opts out and another proposes a different date; no membership inference from following public interests.

Entry: candidate revision r2 in outing-circle with r1 historical baseline. Input: two outing dates proposed; member C opts out.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **confirmed date and opted-in roles only; no membership from follows**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: date is not confirmed until remaining participants accept. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: personal reasons for opting out. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| circle-coordination | W010 — Community volunteer | data/roles/W010.json | D01:M01, D02:M11, D03:M22, D04:M27, D05:M23 | analogy only |
| circle-coordination | W085 — Event coordinator | data/roles/W085.json | D01:M06, D02:M10, D03:M13, D04:M29, D05:M47, D06:M19, D07:M54 | analogy only |
| interest-collections | W014 — Adult learner | data/roles/W014.json | D01:M22, D02:M31, D03:M17, D04:M33, D05:M56 | analogy only |
| interest-collections | W084 — Artist | data/roles/W084.json | D01:M46, D02:M38, D03:M03, D04:M20, D05:M07, D06:M48 | analogy only |
| small-events | W085 — Event coordinator | data/roles/W085.json | D01:M06, D02:M10, D03:M13, D04:M29, D05:M47, D06:M19, D07:M54 | analogy only |
| small-events | W090 — Sports coach | data/roles/W090.json | D01:M39, D02:M10, D03:M13, D04:M43, D05:M07, D06:M17, D07:M23 | analogy only |
| contribution-follow-up | W086 — Spectator | data/roles/W086.json | D01:M03, D02:M17, D03:M28, D04:M20, D05:M32, D06:M49 | analogy only |
| contribution-follow-up | W010 — Community volunteer | data/roles/W010.json | D01:M01, D02:M11, D03:M22, D04:M27, D05:M23 | analogy only |

World/dossier references: universe:konvergence-koali, world:konvergence-koali/orgo-events. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R010, R014, R084, R085, R086, R090 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| circle-coordination | circle-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| circle-coordination | circle-coordination-frames | optional | reference | kontexte.mission-frames |
| circle-coordination | circle-coordination-owner | required | handoff_proposal | akor.collaborative-mission |
| circle-coordination | circle-coordination-optional | optional | handoff_proposal | konnaxion.civic-context |
| interest-collections | interest-collections-patterns | required | reference | koa-workflow.role-rehearsal |
| interest-collections | interest-collections-frames | optional | reference | kontexte.mission-frames |
| interest-collections | interest-collections-owner | optional | handoff_proposal | konnaxion.civic-context |
| small-events | small-events-patterns | required | reference | koa-workflow.role-rehearsal |
| small-events | small-events-frames | optional | reference | kontexte.mission-frames |
| small-events | small-events-owner | optional | handoff_proposal | akor.collaborative-mission |
| contribution-follow-up | contribution-follow-up-patterns | required | reference | koa-workflow.role-rehearsal |
| contribution-follow-up | contribution-follow-up-frames | optional | reference | kontexte.mission-frames |
| contribution-follow-up | contribution-follow-up-owner | optional | handoff_proposal | koa-wormhole.context-navigation |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| akor.collaborative-mission | Akor_Code_snapshot.zip / docs/wiki/Integration-Contracts.md | fdb60ce7b7ee5767efcb801aa154b72881b330deea02835dfeb75f27f61656ed | Learning participation, no automatic role/teacher grants. |
| koa-wormhole.context-navigation | kOA-Wormhole_Code_snapshot.zip / kOA-Wormhole-Navigation.md | 2709a6bb1343d7ace5738ee3f57c10c00dbda13e8fcabec6ddc1cfafe133619e | Offline demo; owner resolver rechecks permissions and return point. |
| karacter.fictional-characters | Karacter_Code_snapshot.zip / README.md | bded73161a3feb5ebc3cc8d960f53ecf5dbe92be91e9ead1600a1ffd3e0834cb | Fictional characters only; no inference of real traits. |
| kamel.card-composition | Kamel_Code_snapshot.zip / AGENTS.md | d0931089b3376c1b4d2f21322a0251049ef61d6cc3739dc9af1b3deb0f145db2 | Mixed artifacts, API unverified; safe reference only. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-friends-interests/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-friends-interests/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
