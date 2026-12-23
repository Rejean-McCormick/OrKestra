# E005 — Housing community and residence

Shared building issues, neighborhood consultation, tenancy services and access continuity. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: building-a-entrance-2. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| resident-service-requests | resident request | W001, W004 | keyflow.parameter-forms | building-a-entrance-2/resident-service-requests |
| building-maintenance | entry maintenance record | W069, W005 | orgo.operational-work | building-a-entrance-2/building-maintenance |
| shared-consultation | building consultation | W036, W100 | konnaxion.civic-context | building-a-entrance-2/shared-consultation |
| scoped-notices | rescheduling notice | W069, W001 | kor.mobile-projection | building-a-entrance-2/scoped-notices |

## Recipes
- Lean starter: resident-service-requests + building-maintenance; default resident-service-requests, bounded entry and review.
- Full environment: resident-service-requests + building-maintenance + shared-consultation + scoped-notices; default resident-service-requests; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A maintenance request affects one building entrance, not every resident; private visit details are revoked after rescheduling.

Entry: candidate revision r2 in building-a-entrance-2 with r1 historical baseline. Input: visit moved from Day A to Day C; old visit token revoked.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **only entrance-2 notice scope**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: entrance-1 records remain unchanged. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: individual visit time and access token. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| resident-service-requests | W001 — Resident | data/roles/W001.json | D01:M40, D02:M17, D03:M22, D04:M42, D05:M48, D06:M54 | analogy only |
| resident-service-requests | W004 — Tenant | data/roles/W004.json | D01:M01, D02:M10, D03:M26, D04:M22, D05:M36 | analogy only |
| building-maintenance | W069 — Building superintendent | data/roles/W069.json | D01:M01, D02:M38, D03:M10, D04:M13, D05:M48, D06:M47 | analogy only |
| building-maintenance | W005 — Homeowner | data/roles/W005.json | D01:M03, D02:M52, D03:M52, D04:M23, D05:M06 | analogy only |
| shared-consultation | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| shared-consultation | W100 — Real estate broker | data/roles/W100.json | D01:M39, D02:M17, D03:M18, D04:M07, D05:M49, D06:M37 | analogy only |
| scoped-notices | W069 — Building superintendent | data/roles/W069.json | D01:M01, D02:M38, D03:M10, D04:M13, D05:M48, D06:M47 | analogy only |
| scoped-notices | W001 — Resident | data/roles/W001.json | D01:M40, D02:M17, D03:M22, D04:M42, D05:M48, D06:M54 | analogy only |

World/dossier references: world:levis/levis-urbanisme, world:levis/levis-communications-citoyens. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R001, R004, R005, R069, R100, R036 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| resident-service-requests | resident-service-requests-patterns | required | reference | koa-workflow.role-rehearsal |
| resident-service-requests | resident-service-requests-frames | optional | reference | kontexte.mission-frames |
| resident-service-requests | resident-service-requests-owner | required | handoff_proposal | keyflow.parameter-forms |
| resident-service-requests | resident-service-requests-optional | optional | handoff_proposal | konnaxion.civic-context |
| building-maintenance | building-maintenance-patterns | required | reference | koa-workflow.role-rehearsal |
| building-maintenance | building-maintenance-frames | optional | reference | kontexte.mission-frames |
| building-maintenance | building-maintenance-owner | optional | handoff_proposal | orgo.operational-work |
| shared-consultation | shared-consultation-patterns | required | reference | koa-workflow.role-rehearsal |
| shared-consultation | shared-consultation-frames | optional | reference | kontexte.mission-frames |
| shared-consultation | shared-consultation-owner | optional | handoff_proposal | konnaxion.civic-context |
| scoped-notices | scoped-notices-patterns | required | reference | koa-workflow.role-rehearsal |
| scoped-notices | scoped-notices-frames | optional | reference | kontexte.mission-frames |
| scoped-notices | scoped-notices-owner | optional | handoff_proposal | kor.mobile-projection |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |
| kor.mobile-projection | Kor_Code_snapshot.zip / README.md | e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f | Owner-filtered projection; no cross-tenant inbox. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-community-housing/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-community-housing/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
