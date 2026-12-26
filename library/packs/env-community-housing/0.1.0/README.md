# E005 — Housing community and residence

Fictional, reusable housing coordination base; no institutional mandate or deployment. Four independent work boundaries, not four people or four live Worlds.

## Model and dossier map

| Model | Roles | Dossiers | Work boundary |
|---|---|---|---|
| resident-service-requests | Resident (W001), Tenant (W004) | request-intake, scope-correction | One minimal entrance-2 request reference accepted by maintenance intake or held; no tenancy details transferred. |
| building-maintenance | Building superintendent (W069), Homeowner (W005) | maintenance-plan, revoked-visit | One owner-local rescheduling record r2 and minimal notice candidate; old private visit reference revoked before any new projection. |
| shared-consultation | Public service counter clerk (W036), Real estate broker (W100) | consultation-options, consultation-review | Two options and one scoped consultation summary ready for owner review; no inferred vote, decision or tenancy advice. |
| scoped-notices | Building superintendent (W069), Resident (W001) | notice-candidate, notice-exception | Only authorized entrance-2 audience can receive a minimal r2 notice candidate; stale, revoked or other-entrance requests return no content or metadata. |

## Recipes and contexts

- Lean starter: request intake and maintenance; default intake. Maintenance depends on an explicitly accepted, version-pinned request reference, not on access to the request database.
- Full environment: adds consultation and notices. Consultation references a minimal maintenance candidate; notices coordinate with consultation without inferring publication permission. Default intake.
- Variant: a fictional housing cooperative may use the full recipe while a separate small residence uses lean intake; each independently configures organization, territory, language, membership, scope, policy, retention and actual mandates. The French language parameter is a selection, not an existing translation.
- Assembly case-alpha and case-beta are independent. No native cross-Universe edge; any future cross-context read requires an authorized versioned publication reference from its owner.

## Rehearsal and handoff boundary

Entry: a fictional entrance-2 obstruction report. Intake records the observation and scope correction r1 → r2; tenant/resident are reporters only. Maintenance intake separately accepts the request reference, checks capacity and mandate, and proposes the new visit. The homeowner supplies shared impact observations, not approval. The private visit r1 is withdrawn before a successor projection. The clerk and broker contribute a scoped consultation summary/observations only; institution decision authority remains unverified. The notice owner must separately accept the source, revision, audience and policy before a minimal candidate projection. The resident may acknowledge receipt, never grant access.

Exit: one minimal candidate notice with scope, revision and rescheduled status for entrance-2 only; other entrance records unchanged. Individual visit time, unit, booking details, credentials, resident identity and private feedback remain owner-local; denied/stale views emit no content, count, IDs or metadata. The current revision must match, prior private visit must be withdrawn, correction must be reviewed, policy must be current and owner must accept. A correction creates a successor; stale projections fail closed. No actual publication or token revocation occurred.

Intermediate evidence: request correction and intake receipt; maintenance prerequisite review and revocation evidence; attributed consultation options/hold; minimal notice candidate plus separate recipient acknowledgement. A proposed receipt would carry owner/instance, exact source identity/version/digest, scope, operation, correlated acceptance and policy decision; no private payload. Exact native receipt format remains unresolved.

Decision table in rehearsal.json: output is the allowlisted minimal notice only when entrance scopes both equal entrance-2, exact source/current version matches, prior revocation, fixture allow policy, acceptance, owner match, reviewed correction and current cache all hold, and no private fields are requested. Otherwise empty projection. rehearsal-results.json records the scratch evaluator results; it is not a native policy implementation.

## Role and pattern mapping

Native decision IDs below are source analogies. Scenario step pattern IDs in pack.json are explicit local choices, not source-native workflow execution.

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

Kontexte candidate frame mecanisme-en-panne and the universal RoleFrame are design references; no exact housing mission mapping verified. Lévis World references are archival analogies only, not current municipal housing authority. R001/R004/R005/R069/R100/R036 remain candidate reuse after I001.

## Binding matrix

| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| resident-service-requests | resident-service-requests-patterns | required | reference | koa-workflow.role-rehearsal |
| resident-service-requests | resident-service-requests-frames | optional | reference | kontexte.mission-frames |
| resident-service-requests | resident-service-requests-owner | required | handoff_proposal | keyflow.parameter-forms |
| resident-service-requests | resident-service-requests-optional | optional | handoff_proposal | konnaxion.civic-context |
| building-maintenance | building-maintenance-patterns | required | reference | koa-workflow.role-rehearsal |
| building-maintenance | building-maintenance-frames | optional | reference | kontexte.mission-frames |
| building-maintenance | building-maintenance-owner | required | handoff_proposal | orgo.operational-work |
| shared-consultation | shared-consultation-patterns | required | reference | koa-workflow.role-rehearsal |
| shared-consultation | shared-consultation-frames | optional | reference | kontexte.mission-frames |
| shared-consultation | shared-consultation-owner | optional | handoff_proposal | konnaxion.civic-context |
| scoped-notices | scoped-notices-patterns | required | reference | koa-workflow.role-rehearsal |
| scoped-notices | scoped-notices-frames | optional | reference | kontexte.mission-frames |
| scoped-notices | scoped-notices-owner | required | handoff_proposal | kor.mobile-projection |
| resident-service-requests | resident-service-requests-policy | required | handoff_proposal | konfid.policy-binding |
| building-maintenance | building-maintenance-policy | required | handoff_proposal | konfid.policy-binding |
| scoped-notices | scoped-notices-policy | required | handoff_proposal | konfid.policy-binding |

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

KeyFlow is a candidate form/field structure, not a case owner; Orgo owns operational cases where adopted; Konnaxion retains civic decisions; Konfid policy bridge is not adopted and local app authorization controls; Kor only projects authorized owner surfaces. Workflow and Kontexte are references, never grants. All required handoffs blocked; optional paths unavailable. No endpoints, native profile or authorization inferred.

## Sources and review

No actual public-source candidate added. All dossiers are fictional and not evidence of current rules, tenancy rights, accessibility obligations, ownership, institutional mandates or actual building operations. Local owner must confirm these facts, record rights, freshness, responsibilities, source identity, correction and retention. Source bytes establish identity only. No copied upstream data or license grant.

## Reproduce from repository root

    python -m orkestra validate
    python -m orkestra preview library/packs/env-community-housing/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-community-housing/0.1.0/assembly-request.json
    python -m orkestra assembly library/packs/env-community-housing/0.1.0/assembly-reversed.json

Read REVIEW.md and validation.json before admission.
