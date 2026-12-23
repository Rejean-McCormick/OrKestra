# E007 — Municipal resident services

Resident requests, services front counter, accessible communication, correction and feedback. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: counter-queue-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| request-intake | resident ticket | W036, W001 | keyflow.parameter-forms | counter-queue-a/request-intake |
| service-eligibility-review | service criteria record | W036, W045 | keyflow.parameter-forms | counter-queue-a/service-eligibility-review |
| resident-accessibility | accessible service route | W008, W095 | keyflow.parameter-forms | counter-queue-a/resident-accessibility |
| public-notices | approved response | W036, W097 | kor.mobile-projection | counter-queue-a/public-notices |

## Recipes
- Lean starter: request-intake + service-eligibility-review; default request-intake, bounded entry and review.
- Full environment: request-intake + service-eligibility-review + resident-accessibility + public-notices; default request-intake; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A service request is acknowledged, corrected and routed; contact details stay private; public response includes only approved scope.

Entry: candidate revision r2 in counter-queue-a with r1 historical baseline. Input: two attachments replaced by three confirmed; wrong route corrected.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **corrected acknowledged receipt and approved scope only**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: unverified contact information held from publication. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: resident contact and eligibility note. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| request-intake | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| request-intake | W001 — Resident | data/roles/W001.json | D01:M40, D02:M17, D03:M22, D04:M42, D05:M48, D06:M54 | analogy only |
| service-eligibility-review | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| service-eligibility-review | W045 — Customer service representative | data/roles/W045.json | D01:M04, D02:M11, D03:M38, D04:M23, D05:M25, D06:M52 | analogy only |
| resident-accessibility | W008 — Public transit rider | data/roles/W008.json | D01:M40, D02:M10, D03:M17, D04:M26, D05:M23 | analogy only |
| resident-accessibility | W095 — IT support technician | data/roles/W095.json | D01:M02, D02:M25, D03:M26, D04:M50, D05:M54, D06:M59 | analogy only |
| public-notices | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| public-notices | W097 — Records officer | data/roles/W097.json | D01:M09, D02:M38, D03:M14, D04:M58, D05:M49, D06:M32 | analogy only |

World/dossier references: world:levis/levis-communications-citoyens, world:levis/levis-direction-generale. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R001, R008, R036, R045, R095, R097 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| request-intake | request-intake-patterns | required | reference | koa-workflow.role-rehearsal |
| request-intake | request-intake-frames | optional | reference | kontexte.mission-frames |
| request-intake | request-intake-owner | required | handoff_proposal | keyflow.parameter-forms |
| request-intake | request-intake-optional | optional | handoff_proposal | konnaxion.civic-context |
| service-eligibility-review | service-eligibility-review-patterns | required | reference | koa-workflow.role-rehearsal |
| service-eligibility-review | service-eligibility-review-frames | optional | reference | kontexte.mission-frames |
| service-eligibility-review | service-eligibility-review-owner | optional | handoff_proposal | keyflow.parameter-forms |
| resident-accessibility | resident-accessibility-patterns | required | reference | koa-workflow.role-rehearsal |
| resident-accessibility | resident-accessibility-frames | optional | reference | kontexte.mission-frames |
| resident-accessibility | resident-accessibility-owner | optional | handoff_proposal | keyflow.parameter-forms |
| public-notices | public-notices-patterns | required | reference | koa-workflow.role-rehearsal |
| public-notices | public-notices-frames | optional | reference | kontexte.mission-frames |
| public-notices | public-notices-owner | optional | handoff_proposal | kor.mobile-projection |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| kor.mobile-projection | Kor_Code_snapshot.zip / README.md | e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f | Owner-filtered projection; no cross-tenant inbox. |
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-municipal-resident-services/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-municipal-resident-services/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
