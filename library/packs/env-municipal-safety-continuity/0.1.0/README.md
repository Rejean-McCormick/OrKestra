# E012 — Municipal public safety and continuity

Nonoperational public-safety information, continuity, records and approved public alerts. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: continuity-demo-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| continuity-planning | continuity scenario record | W037, W036 | orgo.operational-work | continuity-demo-a/continuity-planning |
| public-information | approved public information | W038, W036 | kor.mobile-projection | continuity-demo-a/public-information |
| records-and-review | revision register | W039, W040 | konnaxion.civic-context | continuity-demo-a/records-and-review |
| resident-feedback | resident question log | W081, W097 | konnaxion.civic-context | continuity-demo-a/resident-feedback |

## Recipes
- Lean starter: continuity-planning + public-information; default continuity-planning, bounded entry and review.
- Full environment: continuity-planning + public-information + records-and-review + resident-feedback; default continuity-planning; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A fictional authorized public notice is superseded; old version is withdrawn; no tactical or confidential detail appears.

Entry: candidate revision r2 in continuity-demo-a with r1 historical baseline. Input: notice n2 supersedes n1; n1 withdrawn.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **n2 approved informational text only, no operational detail**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: unreviewed draft remains excluded. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: confidential internal continuity notes. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| continuity-planning | W037 — Police officer | data/roles/W037.json | D01:M01, D02:M22, D03:M38, D04:M24, D05:M32, D06:M53 | analogy only |
| continuity-planning | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| public-information | W038 — Firefighter | data/roles/W038.json | D01:M17, D02:M38, D03:M22, D04:M42, D05:M19, D06:M59 | analogy only |
| public-information | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| records-and-review | W039 — Lawyer | data/roles/W039.json | D01:M41, D02:M38, D03:M09, D04:M30, D05:M07, D06:M35, D07:M53 | analogy only |
| records-and-review | W040 — Judge | data/roles/W040.json | D01:M04, D02:M10, D03:M09, D04:M35, D05:M47, D06:M48, D07:M32 | analogy only |
| resident-feedback | W081 — Journalist | data/roles/W081.json | D01:M04, D02:M22, D03:M17, D04:M23, D05:M33, D06:M48 | analogy only |
| resident-feedback | W097 — Records officer | data/roles/W097.json | D01:M09, D02:M38, D03:M14, D04:M58, D05:M49, D06:M32 | analogy only |

World/dossier references: world:levis/levis-securite-civile, world:levis/levis-police, world:levis/levis-incendie. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R036, R037, R038, R039, R040, R081, R097 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| continuity-planning | continuity-planning-patterns | required | reference | koa-workflow.role-rehearsal |
| continuity-planning | continuity-planning-frames | optional | reference | kontexte.mission-frames |
| continuity-planning | continuity-planning-owner | required | handoff_proposal | orgo.operational-work |
| continuity-planning | continuity-planning-optional | optional | handoff_proposal | konnaxion.civic-context |
| public-information | public-information-patterns | required | reference | koa-workflow.role-rehearsal |
| public-information | public-information-frames | optional | reference | kontexte.mission-frames |
| public-information | public-information-owner | optional | handoff_proposal | kor.mobile-projection |
| records-and-review | records-and-review-patterns | required | reference | koa-workflow.role-rehearsal |
| records-and-review | records-and-review-frames | optional | reference | kontexte.mission-frames |
| records-and-review | records-and-review-owner | optional | handoff_proposal | konnaxion.civic-context |
| resident-feedback | resident-feedback-patterns | required | reference | koa-workflow.role-rehearsal |
| resident-feedback | resident-feedback-frames | optional | reference | kontexte.mission-frames |
| resident-feedback | resident-feedback-owner | optional | handoff_proposal | konnaxion.civic-context |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| kor.mobile-projection | Kor_Code_snapshot.zip / README.md | e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f | Owner-filtered projection; no cross-tenant inbox. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-municipal-safety-continuity/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-municipal-safety-continuity/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
