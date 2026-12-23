# E018 — Quebec public services and health-access coordination

Nonclinical service-access coordination, regional handoffs, public programmes and accessibility. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: service-region-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| service-access | service request | W003, W026, W030 | keyflow.parameter-forms | service-region-a/service-access |
| regional-coordination | regional appointment coordination | W025, W031 | orgo.operational-work | service-region-a/regional-coordination |
| appointment-continuity | referral confirmation | W007, W028 | orgo.operational-work | service-region-a/appointment-continuity |
| public-accountability | public accessibility summary | W021, W036 | konnaxion.civic-context | service-region-a/public-accountability |

## Recipes
- Lean starter: service-access + regional-coordination; default service-access, bounded entry and review.
- Full environment: service-access + regional-coordination + appointment-continuity + public-accountability; default service-access; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A programme schedule or referral scope changes; keep patient and household data separate; no clinical decisions.

Entry: candidate revision r2 in service-region-a with r1 historical baseline. Input: visit slot A moves to B; referral scope changes.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **nonclinical programme confirmation only**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: previous slot revoked; referral pending explicit acceptance. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: patient and household details kept separately. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| service-access | W003 — Family caregiver | data/roles/W003.json | D01:M07, D02:M10, D03:M10, D04:M30, D05:M27, D06:M55 | analogy only |
| service-access | W026 — Medical receptionist | data/roles/W026.json | D01:M01, D02:M04, D03:M10, D04:M07, D05:M42, D06:M32 | analogy only |
| service-access | W030 — Interpreter | data/roles/W030.json | D01:M40, D02:M38, D03:M01, D04:M24, D05:M33, D06:M37 | analogy only |
| regional-coordination | W025 — Hospital administrator | data/roles/W025.json | D01:M12, D02:M10, D03:M10, D04:M30, D05:M47, D06:M59 | analogy only |
| regional-coordination | W031 — Cabinet minister | data/roles/W031.json | D01:M03, D02:M38, D03:M09, D04:M24, D05:M35, D06:M48 | analogy only |
| appointment-continuity | W007 — Patient | data/roles/W007.json | D01:M01, D02:M10, D03:M24, D04:M22, D05:M37, D06:M54 | analogy only |
| appointment-continuity | W028 — Social worker | data/roles/W028.json | D01:M01, D02:M07, D03:M10, D04:M25, D05:M26, D06:M37 | analogy only |
| public-accountability | W021 — Registered nurse | data/roles/W021.json | D01:M40, D02:M38, D03:M38, D04:M23, D05:M27 | analogy only |
| public-accountability | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |

World/dossier references: legacy:ethikos-elections-quebec-2026-fr, dossier:immigration_capacity, world:koali-scenario-mosaic/ksm-hospital-ops. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R003, R007, R021, R025, R026, R028, R030, R031, R036 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| service-access | service-access-patterns | required | reference | koa-workflow.role-rehearsal |
| service-access | service-access-frames | optional | reference | kontexte.mission-frames |
| service-access | service-access-owner | required | handoff_proposal | keyflow.parameter-forms |
| service-access | service-access-optional | optional | handoff_proposal | konnaxion.civic-context |
| regional-coordination | regional-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| regional-coordination | regional-coordination-frames | optional | reference | kontexte.mission-frames |
| regional-coordination | regional-coordination-owner | optional | handoff_proposal | orgo.operational-work |
| appointment-continuity | appointment-continuity-patterns | required | reference | koa-workflow.role-rehearsal |
| appointment-continuity | appointment-continuity-frames | optional | reference | kontexte.mission-frames |
| appointment-continuity | appointment-continuity-owner | optional | handoff_proposal | orgo.operational-work |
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
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| klinik.clinical-simulation | Klinik_Code_snapshot.zip / docs/PATHOS_INTEGRATION.md | e3b5c5e0bd20b833b8c083020d253141a082532beb72fcd9cb4c0306a7632d69 | Fictional engineering sandbox only; no clinical use or patient data. |
| pathos.pathology-reference | Pathos_Code_snapshot.zip / README.md | 013d2b3c67c2fa53fbf043d57f28903d91b8d882fdcaed5bf1c3e8bff87ad93c | Private candidate reference; no patient data or clinical use. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-province-quebec-services/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-province-quebec-services/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
