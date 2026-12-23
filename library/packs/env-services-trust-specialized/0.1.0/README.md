# E040 — Justice, finance, insurance and property services

Specialized professional documentation, request/appointment handling, evidence review and scoped correction. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: client-case-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| professional-intake | professional request | W098, W100 | keyflow.parameter-forms | client-case-a/professional-intake |
| evidence-and-review | document revision and review | W039, W099 | mediatheque.evidence-custody | client-case-a/evidence-and-review |
| client-coordination | rescheduled visit | W053, W054 | orgo.operational-work | client-case-a/client-coordination |
| record-continuity | record continuity | W040, W098 | mediatheque.evidence-custody | client-case-a/record-continuity |

## Recipes
- Lean starter: professional-intake + evidence-and-review; default professional-intake, bounded entry and review.
- Full environment: professional-intake + evidence-and-review + client-coordination + record-continuity; default professional-intake; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A private document is superseded and a visit rescheduled; stale links fail, no personal financial/legal advice or real mandate.

Entry: candidate revision r2 in client-case-a with r1 historical baseline. Input: private document d2 supersedes d1; visit moves Day B.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **no public client record; authorized confirmation only**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: d1 link rejected; old booking revoked. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: all client records and drafts. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| professional-intake | W098 — Bank customer adviser | data/roles/W098.json | D01:M01, D02:M04, D03:M07, D04:M19, D05:M32, D06:M26 | analogy only |
| professional-intake | W100 — Real estate broker | data/roles/W100.json | D01:M39, D02:M17, D03:M18, D04:M07, D05:M49, D06:M37 | analogy only |
| evidence-and-review | W039 — Lawyer | data/roles/W039.json | D01:M41, D02:M38, D03:M09, D04:M30, D05:M07, D06:M35, D07:M53 | analogy only |
| evidence-and-review | W099 — Insurance claims adjuster | data/roles/W099.json | D01:M40, D02:M38, D03:M52, D04:M42, D05:M32, D06:M53 | analogy only |
| client-coordination | W053 — Bookkeeper | data/roles/W053.json | D01:M04, D02:M17, D03:M38, D04:M23, D05:M33, D06:M41 | analogy only |
| client-coordination | W054 — Accountant | data/roles/W054.json | D01:M16, D02:M38, D03:M17, D04:M23, D05:M56, D06:M33 | analogy only |
| record-continuity | W040 — Judge | data/roles/W040.json | D01:M04, D02:M10, D03:M09, D04:M35, D05:M47, D06:M48, D07:M32 | analogy only |
| record-continuity | W098 — Bank customer adviser | data/roles/W098.json | D01:M01, D02:M04, D03:M07, D04:M19, D05:M32, D06:M26 | analogy only |

World/dossier references: world:konvergence-koali/desjardins, world:levis/levis-affaires-juridiques-greffe, world:levis/levis-approvisionnement-immobilier. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R039, R040, R053, R054, R098, R099, R100 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| professional-intake | professional-intake-patterns | required | reference | koa-workflow.role-rehearsal |
| professional-intake | professional-intake-frames | optional | reference | kontexte.mission-frames |
| professional-intake | professional-intake-owner | required | handoff_proposal | keyflow.parameter-forms |
| professional-intake | professional-intake-optional | optional | handoff_proposal | orgo.operational-work |
| evidence-and-review | evidence-and-review-patterns | required | reference | koa-workflow.role-rehearsal |
| evidence-and-review | evidence-and-review-frames | optional | reference | kontexte.mission-frames |
| evidence-and-review | evidence-and-review-owner | optional | handoff_proposal | mediatheque.evidence-custody |
| client-coordination | client-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| client-coordination | client-coordination-frames | optional | reference | kontexte.mission-frames |
| client-coordination | client-coordination-owner | optional | handoff_proposal | orgo.operational-work |
| record-continuity | record-continuity-patterns | required | reference | koa-workflow.role-rehearsal |
| record-continuity | record-continuity-frames | optional | reference | kontexte.mission-frames |
| record-continuity | record-continuity-owner | optional | handoff_proposal | mediatheque.evidence-custody |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| skope.source-discovery | Skope_Code_snapshot.zip / README.md | 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d | Source acquisition candidates only; no unsanctioned scans. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-services-trust-specialized/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-services-trust-specialized/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
