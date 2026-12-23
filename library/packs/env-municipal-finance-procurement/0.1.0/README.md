# E010 — Municipal finance and procurement

Budget records, procurement design, project accountability and controlled disclosure. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: purchase-case-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| budget-coordination | budget change | W054, W051 | orgo.operational-work | purchase-case-a/budget-coordination |
| procurement-evidence | procurement scope | W060, W053 | mediatheque.evidence-custody | purchase-case-a/procurement-evidence |
| contract-administration | contract milestone and approval request | W059, W060 | konnaxion.civic-context | purchase-case-a/contract-administration |
| public-reporting | public summary | W054, W097 | konnaxion.civic-context | purchase-case-a/public-reporting |

## Recipes
- Lean starter: budget-coordination + procurement-evidence; default budget-coordination, bounded entry and review.
- Full environment: budget-coordination + procurement-evidence + contract-administration + public-reporting; default budget-coordination; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A changed project scope affects one procurement record and requires reviewed new authorization; public summary omits private bid details.

Entry: candidate revision r2 in purchase-case-a with r1 historical baseline. Input: scope revision changes one requested quantity; approval v1 no longer applies.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **scope changed and review pending, no bid details**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: revised scope awaits independent authorization. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: private bidder details and draft terms. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| budget-coordination | W054 — Accountant | data/roles/W054.json | D01:M16, D02:M38, D03:M17, D04:M23, D05:M56, D06:M33 | analogy only |
| budget-coordination | W051 — Administrative assistant | data/roles/W051.json | D01:M04, D02:M10, D03:M30, D04:M35, D05:M47, D06:M54 | analogy only |
| procurement-evidence | W060 — Procurement officer | data/roles/W060.json | D01:M16, D02:M38, D03:M35, D04:M06, D05:M33, D06:M25 | analogy only |
| procurement-evidence | W053 — Bookkeeper | data/roles/W053.json | D01:M04, D02:M17, D03:M38, D04:M23, D05:M33, D06:M41 | analogy only |
| contract-administration | W059 — Project manager | data/roles/W059.json | D01:M04, D02:M12, D03:M13, D04:M29, D05:M07, D06:M48 | analogy only |
| contract-administration | W060 — Procurement officer | data/roles/W060.json | D01:M16, D02:M38, D03:M35, D04:M06, D05:M33, D06:M25 | analogy only |
| public-reporting | W054 — Accountant | data/roles/W054.json | D01:M16, D02:M38, D03:M17, D04:M23, D05:M56, D06:M33 | analogy only |
| public-reporting | W097 — Records officer | data/roles/W097.json | D01:M09, D02:M38, D03:M14, D04:M58, D05:M49, D06:M32 | analogy only |

World/dossier references: world:levis/levis-finances, world:levis/levis-approvisionnement-immobilier, world:levis/levis-affaires-juridiques-greffe. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R051, R053, R054, R059, R060, R097 may be considered after I001, never assumed now.

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| budget-coordination | budget-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| budget-coordination | budget-coordination-frames | optional | reference | kontexte.mission-frames |
| budget-coordination | budget-coordination-owner | required | handoff_proposal | orgo.operational-work |
| budget-coordination | budget-coordination-optional | optional | handoff_proposal | konnaxion.civic-context |
| procurement-evidence | procurement-evidence-patterns | required | reference | koa-workflow.role-rehearsal |
| procurement-evidence | procurement-evidence-frames | optional | reference | kontexte.mission-frames |
| procurement-evidence | procurement-evidence-owner | optional | handoff_proposal | mediatheque.evidence-custody |
| contract-administration | contract-administration-patterns | required | reference | koa-workflow.role-rehearsal |
| contract-administration | contract-administration-frames | optional | reference | kontexte.mission-frames |
| contract-administration | contract-administration-owner | optional | handoff_proposal | konnaxion.civic-context |
| public-reporting | public-reporting-patterns | required | reference | koa-workflow.role-rehearsal |
| public-reporting | public-reporting-frames | optional | reference | kontexte.mission-frames |
| public-reporting | public-reporting-owner | optional | handoff_proposal | konnaxion.civic-context |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-municipal-finance-procurement/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-municipal-finance-procurement/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
