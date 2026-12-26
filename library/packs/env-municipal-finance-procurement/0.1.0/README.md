# E010 — Municipal finance and procurement

A design-only reusable municipal work base. All project, institution, authorization and bid records in the rehearsal are fictional. Nothing here provides financial or legal advice, a spending decision, contract award or publication authority.

## Model boundaries and proposed responsibilities

| Model | Roles | Owner-local records and acceptance |
|---|---|---|
| budget-coordination | W051 intake; W054 reconciles a change | Financial institution retains ledger, estimates and delegation; Orgo may coordinate work after owner adoption. Budget receipt is review evidence, never spending authority. |
| procurement-evidence | W060 proposes amendment; W053 checks evidence | Procurement department retains bids and options; Médiathèque candidate custody receipt is integrity evidence, not permission or award. |
| contract-administration | W059 coordinates candidate amendment; W060 receives scoped evidence | Contract owner independently resolves mandate holder, approval and effect. Konnaxion owns civic decision state where applicable; Orgo owns operational case/task state where adopted. Neither is assumed to own an actual municipal financial ledger. |
| public-reporting | W054 drafts status; W097 checks audience and version | Records/publication owner controls release, correction and withdrawal. Role names alone do not grant authority. |

All four models belong to candidate scope case-alpha (fictional purchase-case-a); case-beta is an unrelated institution with its own members, owner instances, data and policy. Neither a shared model nor translation confers membership. Upstream Lévis Worlds are archival inspirations only, not current institutional claims. Native reuse requires owner review. A future cross-Universe read is a separately authorized publication reference, never a native relation. No private bids, scores, draft terms, supplier identities or internal identifiers enter a public projection. Denial exposes no record metadata. Local decision-table diagnostic reasons are for authorized fictional reviewers, not for public display.

## Recipe and scenario map

- Lean starter: budget coordination + procurement evidence for an independent small organization; default budget coordination. Hold before any amendment that needs a contract workflow.
- Full environment: includes all four models; default budget coordination. Typed local planning prerequisites express evidence and acceptance sequencing; the proposed publishes_to edge is only a design reference.
- Variant: case-beta uses the lean recipe with its own territory, organization and French locale request. No translation, shared records or real access implied. A multi-institution deployment would require separately qualified native contracts.

| Model | W analogies | Local M sequence | Scenario |
|---|---|---|---|
| budget-coordination | W054, W051 | M04, M16, M38, M33, M26 | Budget variance and scope pin |
| procurement-evidence | W060, W053 | M16, M38, M06, M33, M25 | Single procurement amendment |
| contract-administration | W059, W060 | M04, M13, M33, M35, M26 | Reviewed authorization before contract action |
| public-reporting | W054, W097 | M09, M24, M14, M32, M42 | Controlled public projection and correction |

## Mandatory rehearsal

1. Fictional storage project PR-A changes quantity from 10 to 12; estimate changes from 1000 to 1200 fictional accounting units. W051 registers r2; W054 reviews estimate delta 200 separately from commitments. No accounting write.
2. Procurement officer identifies P-A only. W053 checks B2 evidence and review; P-B/r1 is unchanged. Offer P2 reference only; recipient acceptance must cover r2.
3. Prior authorization A1 covers r1, not r2. W059 requests separate mandate-holder review, W060 checks acceptance. A2 is fictional and must match current scope/revision; no signature, contract modification or award.
4. W054 drafts status and W097 checks allowlist/audience, source, policy and separate receiver acceptance. With pending authorization, separately reviewed pending status may be drafted; otherwise no projection. Even success produces a draft, not publication.
5. A withdrawn source suppresses previous public draft. Corrected r3 requires re-review and new acceptance; prior revision remains owner-local history.

Expected outcome: exactly P-A is affected, no P-B change, rejected stale/foreign/denied cases stay held or unavailable, and any public draft has only title, status and public_revision. No native effect. The decision table and 19 cases are in rehearsal.json and rehearsal-results.json. These are local authored fixture checks, not execution of native role decisions.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios select pattern IDs individually below. Exact source IDs are not native grants. These are fresh local design scenarios, not verbatim native workflow runs.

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


## Model-to-capability binding matrix

| Model | Binding | Need | Mode | Capability | Exact evidence locator |
|---|---|---|---|---|---|
| budget-coordination | budget-coordination-patterns | required | reference | koa-workflow.role-rehearsal | docs/roles.md |
| budget-coordination | budget-coordination-frames | optional | reference | kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md |
| budget-coordination | budget-coordination-owner | required | handoff_proposal | orgo.operational-work | README.md |
| budget-coordination | budget-coordination-optional | optional | handoff_proposal | konnaxion.civic-context | README.md |
| procurement-evidence | procurement-evidence-patterns | required | reference | koa-workflow.role-rehearsal | docs/roles.md |
| procurement-evidence | procurement-evidence-frames | optional | reference | kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md |
| procurement-evidence | procurement-evidence-owner | required | handoff_proposal | mediatheque.evidence-custody | README.md |
| contract-administration | contract-administration-patterns | required | reference | koa-workflow.role-rehearsal | docs/roles.md |
| contract-administration | contract-administration-frames | optional | reference | kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md |
| contract-administration | contract-administration-owner | required | handoff_proposal | konnaxion.civic-context | README.md |
| public-reporting | public-reporting-patterns | required | reference | koa-workflow.role-rehearsal | docs/roles.md |
| public-reporting | public-reporting-frames | optional | reference | kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md |
| public-reporting | public-reporting-owner | required | handoff_proposal | konnaxion.civic-context | README.md |
| budget-coordination | budget-coordination-keyflow | optional | reference | keyflow.parameter-forms | README.md |
| contract-administration | contract-administration-orgo | required | handoff_proposal | orgo.operational-work | README.md |
| contract-administration | contract-administration-konfid | required | handoff_proposal | konfid.policy-binding | docs/BRANCH08_POLICY_BRIDGE.md |
| public-reporting | public-reporting-konfid | required | handoff_proposal | konfid.policy-binding | docs/BRANCH08_POLICY_BRIDGE.md |
| procurement-evidence | procurement-evidence-keyflow | optional | handoff_proposal | keyflow.parameter-forms | README.md |

Each handoff proposal remains unresolved. Required handoffs block release planning; optional KeyFlow form handoff and optional civic support do not authorize data. KeyFlow is a local draft/form preview, not a submitted form service. Konfid observed policy wire mismatch requires a reviewed adapter, no local grants. Orgo case/task/effect and Konnaxion civic decision authority stay separate; observed target IK profiles are not adopted by this pack. Kontexte frame index is a reference and does not prove an exact municipal frame. Médiathèque custody is not truth or publication permission. Proposed receipt requirements: issuer/instance, scope, source object and exact immutable version/digest, action, verified authority, audience, correlation, receiving-owner acceptance and expiry/revocation. All native contract versions, policy/identity, resolver and receipt semantics must be supplied by owners; no guessed endpoints.

## Public reference research

Retrieved 2026-12-24; next proposed applicability review 2027-01-24. These four official references are candidates only; no legal rules encoded, no copied text, no license asserted. Dated source metadata and exact links remain in source-evidence.json. Where an exact publication date is absent the closed schema uses null, never a guessed day. Verify local mandate, consolidated legal texts, transitional rules, financial period, disclosure restrictions, retention and source rights before adoption.

| Candidate | URL | Date and applicability caveat |
|---|---|---|
| financial-manual | https://www.quebec.ca/gouvernement/gestion-municipale/finances-fiscalite-municipales/information-financiere/presentation/manuel | Page update 2026-12-15; original publication and effective date not established. Review reporting period, organization type and edition. |
| contract-attribution | https://www.quebec.ca/gouvernement/gestion-municipale/gestion-contrats-municipaux/a-propos | Page update 2026-04-01; page also notes later 2026 changes; stated LCOM effective date 2026-04-01. Verify actual consolidated law, transitional scope and municipal regulation. |
| contract-guide | https://cdn-contenu.quebec.ca/cdn-contenu/adm/min/affaires-municipales/publications/muni_express/GUI_muni_express_lcom.pdf | Copyright and legal deposit 2026; exact publication day not established. Guide anticipates effective 2026-04-01; verify later amendments and local authorization policy. All rights reserved. |
| access-request | https://www.cai.gouv.qc.ca/actualites/semaine-droit-dacces-linformation-2025-acces-documents-formuler-demande-a-lorganisme | Dated informational article; effective date not applicable. Verify actual disclosure restrictions and competent records owner separately. |

## Reproduce

From repository root run:
- python -m orkestra validate
- python -m orkestra preview library/packs/env-municipal-finance-procurement/0.1.0/composition-request.json
- python -m orkestra assembly library/packs/env-municipal-finance-procurement/0.1.0/assembly-request.json
- python -m unittest discover -s tests -v
- node --test tests/launchpad.test.js

Inspect exact digest pins, candidate-only preview and both independent blocked contexts. Rehearsal result files document local decision-table outcomes; they are not a native or reusable workflow executor. Review and admission remain separate.
