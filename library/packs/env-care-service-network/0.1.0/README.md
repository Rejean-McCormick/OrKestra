# E038 — Healthcare and community care coordination

Nonclinical appointment, handoff, accessibility, social support and continuity workflows. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: care-demo-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| access-and-reception | appointment access | W026, W007, W022 | keyflow.parameter-forms | care-demo-a/access-and-reception |
| team-handoff | accepted handoff | W021, W025, W023 | orgo.operational-work | care-demo-a/team-handoff |
| accessibility-and-interpreter | interpretation scope | W030, W028, W024 | keyflow.parameter-forms | care-demo-a/accessibility-and-interpreter |
| community-support | community support record | W003, W029, W027 | orgo.operational-work | care-demo-a/community-support |

## Recipes
- Lean starter: access-and-reception + team-handoff; default access-and-reception, bounded entry and review.
- Full environment: access-and-reception + team-handoff + accessibility-and-interpreter + community-support; default access-and-reception; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A fictional referral or visit time changes; consent and accepted handoffs preserve confidentiality; no clinical diagnosis or treatment.

Entry: candidate revision r2 in care-demo-a with r1 historical baseline. Input: visit moves from slot A to B; referral requires explicit consent and handoff acceptance.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **nonclinical confirmed time and accepted scope only**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: old slot and unaccepted handoff held; no clinical action. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: patient contact and household note. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| access-and-reception | W026 — Medical receptionist | data/roles/W026.json | D01:M01, D02:M04, D03:M10, D04:M07, D05:M42, D06:M32 | analogy only |
| access-and-reception | W007 — Patient | data/roles/W007.json | D01:M01, D02:M10, D03:M24, D04:M22, D05:M37, D06:M54 | analogy only |
| access-and-reception | W022 — Family physician | data/roles/W022.json | D01:M04, D02:M26, D03:M07, D04:M29, D05:M37 | analogy only |
| team-handoff | W021 — Registered nurse | data/roles/W021.json | D01:M40, D02:M38, D03:M38, D04:M23, D05:M27 | analogy only |
| team-handoff | W025 — Hospital administrator | data/roles/W025.json | D01:M12, D02:M10, D03:M10, D04:M30, D05:M47, D06:M59 | analogy only |
| team-handoff | W023 — Specialist physician | data/roles/W023.json | D01:M01, D02:M38, D03:M42, D04:M35, D05:M26 | analogy only |
| accessibility-and-interpreter | W030 — Interpreter | data/roles/W030.json | D01:M40, D02:M38, D03:M01, D04:M24, D05:M33, D06:M37 | analogy only |
| accessibility-and-interpreter | W028 — Social worker | data/roles/W028.json | D01:M01, D02:M07, D03:M10, D04:M25, D05:M26, D06:M37 | analogy only |
| accessibility-and-interpreter | W024 — Orderly | data/roles/W024.json | D01:M39, D02:M26, D03:M11, D04:M27, D05:M31, D06:M53 | analogy only |
| community-support | W003 — Family caregiver | data/roles/W003.json | D01:M07, D02:M10, D03:M10, D04:M30, D05:M27, D06:M55 | analogy only |
| community-support | W029 — Home support worker | data/roles/W029.json | D01:M40, D02:M11, D03:M07, D04:M25, D05:M22, D06:M59 | analogy only |
| community-support | W027 — Pharmacist | data/roles/W027.json | D01:M01, D02:M38, D03:M23, D04:M41, D05:M52, D06:M26 | analogy only |

World/dossier references: world:koali-scenario-mosaic/ksm-hospital-ops, world:koali-scenario-mosaic/ksm-health-continuity, example:w021-composition-input. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R003, R007, R021, R022, R023, R024, R025, R026, R027, R028, R029, R030 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| access-and-reception | access-and-reception-patterns | required | reference | koa-workflow.role-rehearsal |
| access-and-reception | access-and-reception-frames | optional | reference | kontexte.mission-frames |
| access-and-reception | access-and-reception-owner | required | handoff_proposal | keyflow.parameter-forms |
| access-and-reception | access-and-reception-optional | optional | handoff_proposal | orgo.operational-work |
| team-handoff | team-handoff-patterns | required | reference | koa-workflow.role-rehearsal |
| team-handoff | team-handoff-frames | optional | reference | kontexte.mission-frames |
| team-handoff | team-handoff-owner | optional | handoff_proposal | orgo.operational-work |
| accessibility-and-interpreter | accessibility-and-interpreter-patterns | required | reference | koa-workflow.role-rehearsal |
| accessibility-and-interpreter | accessibility-and-interpreter-frames | optional | reference | kontexte.mission-frames |
| accessibility-and-interpreter | accessibility-and-interpreter-owner | optional | handoff_proposal | keyflow.parameter-forms |
| community-support | community-support-patterns | required | reference | koa-workflow.role-rehearsal |
| community-support | community-support-frames | optional | reference | kontexte.mission-frames |
| community-support | community-support-owner | optional | handoff_proposal | orgo.operational-work |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |
| klinik.clinical-simulation | Klinik_Code_snapshot.zip / docs/PATHOS_INTEGRATION.md | e3b5c5e0bd20b833b8c083020d253141a082532beb72fcd9cb4c0306a7632d69 | Fictional engineering sandbox only; no clinical use or patient data. |
| pathos.pathology-reference | Pathos_Code_snapshot.zip / README.md | 013d2b3c67c2fa53fbf043d57f28903d91b8d882fdcaed5bf1c3e8bff87ad93c | Private candidate reference; no patient data or clinical use. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-care-service-network/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-care-service-network/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
