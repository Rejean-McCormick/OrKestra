# E004 — Association and nonprofit

Membership, volunteer roles, governance, events, resource coordination and accountability. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: association-hall. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| association-governance | association decision log | W034, W058 | konnaxion.civic-context | association-hall/association-governance |
| volunteer-desk | volunteer availability | W010, W085 | konnaxion.civic-context | association-hall/volunteer-desk |
| event-operations | event booking | W085, W089 | orgo.operational-work | association-hall/event-operations |
| public-accountability | non-sensitive accountability report | W087, W034 | konnaxion.civic-context | association-hall/public-accountability |

## Recipes
- Lean starter: association-governance + volunteer-desk; default association-governance, bounded entry and review.
- Full environment: association-governance + volunteer-desk + event-operations + public-accountability; default association-governance; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
An event booking conflicts with a volunteer shift; an authorized coordinator reassigns only after acceptance; publish a non-sensitive summary.

Entry: candidate revision r2 in association-hall with r1 historical baseline. Input: booking conflicts with shift A; alternative shift B proposed.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **event booking and accepted replacement shift**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: unaccepted reassignment remains pending. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: volunteer reasons and contact details. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| association-governance | W034 — Municipal councillor | data/roles/W034.json | D01:M01, D02:M22, D03:M17, D04:M06, D05:M24, D06:M48 | analogy only |
| association-governance | W058 — Team supervisor | data/roles/W058.json | D01:M17, D02:M05, D03:M13, D04:M11, D05:M54, D06:M27 | analogy only |
| volunteer-desk | W010 — Community volunteer | data/roles/W010.json | D01:M01, D02:M11, D03:M22, D04:M27, D05:M23 | analogy only |
| volunteer-desk | W085 — Event coordinator | data/roles/W085.json | D01:M06, D02:M10, D03:M13, D04:M29, D05:M47, D06:M19, D07:M54 | analogy only |
| event-operations | W085 — Event coordinator | data/roles/W085.json | D01:M06, D02:M10, D03:M13, D04:M29, D05:M47, D06:M19, D07:M54 | analogy only |
| event-operations | W089 — Community activity leader | data/roles/W089.json | D01:M05, D02:M17, D03:M15, D04:M21, D05:M45, D06:M32, D07:M48 | analogy only |
| public-accountability | W087 — Librarian | data/roles/W087.json | D01:M08, D02:M10, D03:M26, D04:M30, D05:M32, D06:M48 | analogy only |
| public-accountability | W034 — Municipal councillor | data/roles/W034.json | D01:M01, D02:M22, D03:M17, D04:M06, D05:M24, D06:M48 | analogy only |

World/dossier references: world:konvergence-koali/orgo-events, world:levis/levis-vie-communautaire. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R010, R034, R058, R085, R089, R087 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| association-governance | association-governance-patterns | required | reference | koa-workflow.role-rehearsal |
| association-governance | association-governance-frames | optional | reference | kontexte.mission-frames |
| association-governance | association-governance-owner | required | handoff_proposal | konnaxion.civic-context |
| association-governance | association-governance-optional | optional | handoff_proposal | orgo.operational-work |
| volunteer-desk | volunteer-desk-patterns | required | reference | koa-workflow.role-rehearsal |
| volunteer-desk | volunteer-desk-frames | optional | reference | kontexte.mission-frames |
| volunteer-desk | volunteer-desk-owner | optional | handoff_proposal | konnaxion.civic-context |
| event-operations | event-operations-patterns | required | reference | koa-workflow.role-rehearsal |
| event-operations | event-operations-frames | optional | reference | kontexte.mission-frames |
| event-operations | event-operations-owner | optional | handoff_proposal | orgo.operational-work |
| public-accountability | public-accountability-patterns | required | reference | koa-workflow.role-rehearsal |
| public-accountability | public-accountability-frames | optional | reference | kontexte.mission-frames |
| public-accountability | public-accountability-owner | optional | handoff_proposal | konnaxion.civic-context |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| skope.source-discovery | Skope_Code_snapshot.zip / README.md | 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d | Source acquisition candidates only; no unsanctioned scans. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-association-nonprofit/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-association-nonprofit/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
