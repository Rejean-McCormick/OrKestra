# E002 — Family and household

Shared decisions, calendar, chores, meals, support and protected personal notes. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: household-circle. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| household-coordination | household calendar | W003, W005 | akor.collaborative-mission | household-circle/household-coordination |
| parent-and-guardian-communication | guardian availability note | W002, W003 | ekole.learning-workspace | household-circle/parent-and-guardian-communication |
| home-projects | home improvement quote | W004, W005 | akor.collaborative-mission | household-circle/home-projects |
| meal-planning | meal roster | W047, W003 | akor.collaborative-mission | household-circle/meal-planning |

## Recipes
- Lean starter: household-coordination + parent-and-guardian-communication; default household-coordination, bounded entry and review.
- Full environment: household-coordination + parent-and-guardian-communication + home-projects + meal-planning; default household-coordination; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A family changes a shared event, a caregiver declines availability, and a confidential individual note stays outside the shared projection.

Entry: candidate revision r2 in household-circle with r1 historical baseline. Input: shared event moves from Day A to Day B; caregiver declines Day B.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **shared event Day B and accepted cover only**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: caregiver remains unassigned until another member accepts. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: confidential personal note. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| household-coordination | W003 — Family caregiver | data/roles/W003.json | D01:M07, D02:M10, D03:M10, D04:M30, D05:M27, D06:M55 | analogy only |
| household-coordination | W005 — Homeowner | data/roles/W005.json | D01:M03, D02:M52, D03:M52, D04:M23, D05:M06 | analogy only |
| parent-and-guardian-communication | W002 — Parent or guardian | data/roles/W002.json | D01:M01, D02:M16, D03:M14, D04:M49, D05:M37 | analogy only |
| parent-and-guardian-communication | W003 — Family caregiver | data/roles/W003.json | D01:M07, D02:M10, D03:M10, D04:M30, D05:M27, D06:M55 | analogy only |
| home-projects | W004 — Tenant | data/roles/W004.json | D01:M01, D02:M10, D03:M26, D04:M22, D05:M36 | analogy only |
| home-projects | W005 — Homeowner | data/roles/W005.json | D01:M03, D02:M52, D03:M52, D04:M23, D05:M06 | analogy only |
| meal-planning | W047 — Cook | data/roles/W047.json | D01:M16, D02:M15, D03:M13, D04:M20, D05:M55, D06:M48 | analogy only |
| meal-planning | W003 — Family caregiver | data/roles/W003.json | D01:M07, D02:M10, D03:M10, D04:M30, D05:M27, D06:M55 | analogy only |

World/dossier references: world:koali-scenario-mosaic/ksm-recipes, world:koali-scenario-mosaic/ksm-ekole. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R002, R003, R004, R005, R047 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| household-coordination | household-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| household-coordination | household-coordination-frames | optional | reference | kontexte.mission-frames |
| household-coordination | household-coordination-owner | required | handoff_proposal | akor.collaborative-mission |
| household-coordination | household-coordination-optional | optional | handoff_proposal | konfid.policy-binding |
| parent-and-guardian-communication | parent-and-guardian-communication-patterns | required | reference | koa-workflow.role-rehearsal |
| parent-and-guardian-communication | parent-and-guardian-communication-frames | optional | reference | kontexte.mission-frames |
| parent-and-guardian-communication | parent-and-guardian-communication-owner | optional | handoff_proposal | ekole.learning-workspace |
| home-projects | home-projects-patterns | required | reference | koa-workflow.role-rehearsal |
| home-projects | home-projects-frames | optional | reference | kontexte.mission-frames |
| home-projects | home-projects-owner | optional | handoff_proposal | akor.collaborative-mission |
| meal-planning | meal-planning-patterns | required | reference | koa-workflow.role-rehearsal |
| meal-planning | meal-planning-frames | optional | reference | kontexte.mission-frames |
| meal-planning | meal-planning-owner | optional | handoff_proposal | akor.collaborative-mission |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |
| koa-wormhole.context-navigation | kOA-Wormhole_Code_snapshot.zip / kOA-Wormhole-Navigation.md | 2709a6bb1343d7ace5738ee3f57c10c00dbda13e8fcabec6ddc1cfafe133619e | Offline demo; owner resolver rechecks permissions and return point. |
| kor.mobile-projection | Kor_Code_snapshot.zip / README.md | e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f | Owner-filtered projection; no cross-tenant inbox. |
| ekole.learning-workspace | Ekole_Code_snapshot.zip / docs/ECOSYSTEME.md | ddabc8aa6489615dce22c132b208a82eb78bfa8633d9b78393712429843863c0 | Neutral pedagogical engine; owner local learning state. |
| akor.collaborative-mission | Akor_Code_snapshot.zip / docs/wiki/Integration-Contracts.md | fdb60ce7b7ee5767efcb801aa154b72881b330deea02835dfeb75f27f61656ed | Learning participation, no automatic role/teacher grants. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-family-household/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-family-household/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
