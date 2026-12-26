# E029 — SME management and commerce

Fictional design-only work base for commercial intake, fulfilment, internal support and workforce coverage. It is not a deployed order system, accounting product, personnel scheduler or publication authority.

## Model boundaries and responsibilities

| Model | Role analogies | Owner-local records and acceptance |
|---|---|---|
| commercial-desk | W045 customer request and draft; W041 completeness/readiness review; W051 source and recipient checks | Commercial institution owns order, customer identity, confirmation and disclosure policy. Never promises delivery solely from a request. |
| operations | W060 procurement proposal; W059 delivery planning and coordination; W050 oversight review | Procurement and delivery owners retain stock, supplier terms, actual task state and commitments. Orgo may coordinate upon qualified adoption; no direct state write. |
| finance-and-administration | W053 reconciliation; W054 separate evidence review | Local financial records, estimates and mandate stay with owner. Only reviewed status crosses scope; never expose costs, make transactions or offer financial advice. |
| people-and-scheduling | W058 coverage check; W056 review restricted personnel information | Personnel owner retains roster, internal availability and permission. Only coverage status crosses scope; no assignment, timesheet or staffing action. |

case-alpha is fictional order-case-a; case-beta is a separate organization, territory, application instances, membership and permissions. Roles are analogies, not grants. Sales, procurement, finance and people records are distinct; accepted local receipts are proposals, not shared rows. A future cross-Universe read requires a separately approved publication reference, never a native edge. Customer projection is for the authorized fictional customer, not public Internet; denied scope/customer/audience/permission returns no record metadata. Internal diagnostic reasons remain owner-local. No internal notes, costs, supplier negotiations or personnel identities appear in the candidate customer update.

## Recipes and scenario map

- Lean starter: commercial-desk and operations, default commercial desk. A small team can rehearse intake, procurement and delivery; when finance or coverage review is needed, require explicitly injected owner receipts or hold. Do not depend on unavailable sibling models or invent authority.
- Full environment: all four models; after accepted commercial request, procurement and delivery run as parallel planning branches; finance and coverage review separately against the proposed operations revision; commercial receives accepted readiness statuses and reviews the customer draft. Typed local planning relations are not data grants; no recursive effect.
- Variant: an independent service cooperative uses case-beta lean starter and separate organization, territory, owner policy and French locale request. No actual translation or data reuse implied.

| Model | W analogies | Local M sequence | Scenario |
|---|---|---|---|
| commercial-desk | W041, W045, W051 | M04, M38, M13, M32, M25, M26, M33, M24 | Validate a two-field order amendment |
| operations | W050, W060, W059 | M04, M13, M12, M29, M32, M26 | Coordinate procurement and delivery |
| finance-and-administration | W053, W054 | M04, M23, M38, M33, M26 | Reconcile back-office review |
| people-and-scheduling | W056, W058 | M13, M14, M17, M33, M26 | Resolve staffing coverage without exposing personnel |

## Dossier map

All six dossiers are original fictional/not_applicable samples.

| Model | Dossier ID | Reviewer question |
|---|---|---|
| commercial-desk | customer-amendment | What two fields were requested and confirmed, and which line must remain unchanged? |
| commercial-desk | customer-projection | Which exact owner receipts allow the minimal update, and which internal notes must never appear? |
| operations | delivery-procurement | What shortfall and slot readiness evidence are required before a proposed confirmation? |
| operations | hold-recovery | How do insufficient units or missing delivery acceptance hold SKU-A independently of SKU-B? |
| finance-and-administration | internal-reconciliation | Which versioned internal evidence resolves changed quantity without posting transactions or disclosing costs? |
| people-and-scheduling | coverage-review | Is permitted slot capacity sufficient and separately accepted without disclosing employee records? |

## Mandatory rehearsal: two-field amendment

1. Entry: fictional ORD-A r1 has SKU-A quantity 8 and slot D3, SKU-B quantity 4 and slot D2. Customer proposes r2: SKU-A quantity 12 and slot D5. Exact source/predecessor and customer confirmation required. Only two changed fields are accepted; reject duplicate line, extra change or changes to SKU-B.
2. Procurement independently proposes 4 additional units on top of 8 available. Delivery plans capacity 12 in D5. Both receipts must match the same order, line, scope, revision, digest and recipient. A missing or obsolete receipt, shortfall or wrong slot holds A; B's unchanged plan is retained.
3. Separate back-office and people review supports readiness; costs and roster stay private. Oversight asks separate independent local mandate review; role label alone is insufficient. No transaction, actual shipment, task reassignment or commitment.
4. Customer desk rechecks current policy, exact accepted receipts and customer audience/recipient. Allowlisted candidate update contains only classification, order ID, revision, line, quantity, delivery slot and explicitly candidate status. Expected r2: quantity 12, D5, SKU-B unchanged. No internal notes or real publication, even on success.
5. Correction r3: quantity 11, slot D6; new exact source and separate review/acceptance required. Earlier r2 remains owner-local history, never current fallback. Unknown external effect stops retry pending owner reconciliation.

Six exact synthetic input files (three valid illustrative revisions and three intentionally invalid adversarial candidates), 32 local decision-table cases and observed results are included. No native execution. The lean/full assembly fixtures are separate from fictional receipt evaluation; all actual owner interfaces remain unresolved.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios select M patterns individually as mapped below. Source identities are design analogies, never native permission. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| commercial-desk | W041 — Shopkeeper | data/roles/W041.json | D01:M04, D02:M13, D03:M17, D04:M06, D05:M10, D06:M32 | analogy only |
| commercial-desk | W045 — Customer service representative | data/roles/W045.json | D01:M04, D02:M11, D03:M38, D04:M23, D05:M25, D06:M52 | analogy only |
| commercial-desk | W051 — Administrative assistant | data/roles/W051.json | D01:M04, D02:M10, D03:M30, D04:M35, D05:M47, D06:M54 | analogy only |
| operations | W050 — Small business owner | data/roles/W050.json | D01:M08, D02:M38, D03:M13, D04:M12, D05:M32, D06:M29 | analogy only |
| operations | W060 — Procurement officer | data/roles/W060.json | D01:M16, D02:M38, D03:M35, D04:M06, D05:M33, D06:M25 | analogy only |
| operations | W059 — Project manager | data/roles/W059.json | D01:M04, D02:M12, D03:M13, D04:M29, D05:M07, D06:M48 | analogy only |
| finance-and-administration | W053 — Bookkeeper | data/roles/W053.json | D01:M04, D02:M17, D03:M38, D04:M23, D05:M33, D06:M41 | analogy only |
| finance-and-administration | W054 — Accountant | data/roles/W054.json | D01:M16, D02:M38, D03:M17, D04:M23, D05:M56, D06:M33 | analogy only |
| people-and-scheduling | W056 — Human resources adviser | data/roles/W056.json | D01:M01, D02:M07, D03:M14, D04:M10, D05:M55, D06:M54 | analogy only |
| people-and-scheduling | W058 — Team supervisor | data/roles/W058.json | D01:M17, D02:M05, D03:M13, D04:M11, D05:M54, D06:M27 | analogy only |

World/dossier references: universe:fakeplant, world:fakeplant/fp-administration, world:fakeplant/fp-vente-pr-marketing. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R041, R045, R050, R051, R053, R054, R056, R058, R059, R060 may be considered after I001, never assumed now.


## Model-to-capability binding matrix

| Model | Binding | Need | Mode | Capability | Exact evidence locator |
|---|---|---|---|---|---|
| commercial-desk | commercial-desk-patterns | required | reference | koa-workflow.role-rehearsal | docs/roles.md |
| commercial-desk | commercial-desk-frames | optional | reference | kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md |
| commercial-desk | commercial-desk-owner | required | handoff_proposal | orgo.operational-work | README.md |
| commercial-desk | commercial-desk-optional | optional | handoff_proposal | keyflow.parameter-forms | README.md |
| operations | operations-patterns | required | reference | koa-workflow.role-rehearsal | docs/roles.md |
| operations | operations-frames | optional | reference | kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md |
| operations | operations-owner | required | handoff_proposal | orgo.operational-work | README.md |
| finance-and-administration | finance-and-administration-patterns | required | reference | koa-workflow.role-rehearsal | docs/roles.md |
| finance-and-administration | finance-and-administration-frames | optional | reference | kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md |
| finance-and-administration | finance-and-administration-owner | required | handoff_proposal | orgo.operational-work | README.md |
| people-and-scheduling | people-and-scheduling-patterns | required | reference | koa-workflow.role-rehearsal | docs/roles.md |
| people-and-scheduling | people-and-scheduling-frames | optional | reference | kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md |
| people-and-scheduling | people-and-scheduling-owner | required | handoff_proposal | orgo.operational-work | README.md |
| commercial-desk | commercial-desk-konfid | required | handoff_proposal | konfid.policy-binding | docs/BRANCH08_POLICY_BRIDGE.md |
| commercial-desk | commercial-desk-koali-spaces | optional | handoff_proposal | koali-spaces.host-surfaces | docs/02-architecture/01-authority-boundaries.md |
| operations | operations-katalyse | optional | handoff_proposal | katalyse.research-return | README.md |
| finance-and-administration | finance-and-administration-keyflow | optional | reference | keyflow.parameter-forms | README.md |
| people-and-scheduling | people-and-scheduling-konfid | required | handoff_proposal | konfid.policy-binding | docs/BRANCH08_POLICY_BRIDGE.md |

Required handoff proposals block planning; optional KeyFlow draft form, Koali Spaces host surface and Katalyse research return are explicitly unresolved, not mandatory live connections. KeyFlow local form preview is not a submission or ledger. Konfid observed policy interface mismatch is unresolved; app-local grants remain authoritative. Koali Spaces host authority and route-contribution schema concern admitted routes and module surfaces, not business authorization; no route or shell implemented. Katalyse requires authorized context and reviewed candidate return; Keen Konnect authority remains intact. Orgo owns local cases, task lifecycle and effects. Workflow Codex and Kontexte are design inspiration; mappings need owner review. Future proposed receipt requirements: actual owner/instance, receiving owner identity, scope, source ID/version/digest, action, exact line, audience, policy decision/expiry, independent reviewer, acceptance, correlation, correction and unknown-effect status. No guessed endpoints, active credentials, native grants or adopted profiles.

## Source and rights

The frozen FakePlant universe/World references are archival design inspiration, not real customers, business operations, deployments or data. No public source is needed for the fictional work lifecycle; none researched or asserted. Verify actual local business mandates, product/stock identifiers, order confirmation terms, capacity, procurement policy, finance evidence, data privacy, staffing and disclosure rules before using this candidate. Source hashes identify captured bytes only, not truth, rights or qualification. No reuse license or source content copy asserted.

## Reproduce

From repository root run: python -m orkestra validate; python -m orkestra preview library/packs/env-enterprise-sme/0.1.0/composition-request.json; python -m orkestra assembly library/packs/env-enterprise-sme/0.1.0/assembly-request.json; python -m unittest discover -s tests -v; node --test tests/launchpad.test.js.
Both independent context plans have required and optional unresolved paths and no native effects. External synthesized decision-table checker ran against the included fixtures; it is not included in the data-only pack. Review and admission are separate.
