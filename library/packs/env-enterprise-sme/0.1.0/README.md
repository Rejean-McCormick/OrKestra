# E029 — SME management and commerce

Customer request, delivery, back-office, personnel and owner oversight. Local fictional composition base, not deployed software or a statement of institutional authority.

## Scope and reuse
Primary work scope: order-case-a. Each model is a distinct data/work boundary within a candidate assembly; participating roles have proposed responsibilities only, subject to local owner permission checks. A second organization/territory uses a separate scope even when selecting the same recipe. Role IDs are never grants. Existing apps own their source records and lifecycle; OrKestra owns recipe metadata, design plans and references.

| Model ID | Dossier/work record | Role analogies | Proposed owner | Local scope |
|---|---|---|---|---|
| commercial-desk | order request | W041, W045, W051 | orgo.operational-work | order-case-a/commercial-desk |
| operations | procurement and delivery plan | W050, W060, W059 | orgo.operational-work | order-case-a/operations |
| finance-and-administration | internal financial evidence | W053, W054 | orgo.operational-work | order-case-a/finance-and-administration |
| people-and-scheduling | coverage assignment | W056, W058 | orgo.operational-work | order-case-a/people-and-scheduling |

## Recipes
- Lean starter: commercial-desk + operations; default commercial-desk, bounded entry and review.
- Full environment: commercial-desk + operations + finance-and-administration + people-and-scheduling; default commercial-desk; typed references carry proposed scoped version references, not data.
- Variant: independent organization/territory B uses the lean recipe; configure actual mandates, scope, language and owner policy separately. Assembly fixture selects A/full and B/lean. The French parameter is a locale request, not a translated dataset.

## End-to-end fictional scenario
A customer order changes two scoped requirements; procurement and delivery coordinate, and internal notes are not published.

Entry: candidate revision r2 in order-case-a with r1 historical baseline. Input: order v2 changes quantity and delivery day for SKU A.
Each model scopes its relevant artifact, records evidence and checks source identity in parallel, reviews evidence and acknowledges exact scoped revision. The next owner may consume at most a proposed candidate receipt, not private data. Expected candidate projection after scope/version match and explicit simulated review: **confirmed customer-facing scoped order update**.
Measure: one accepted or held receipt per affected model, zero unaccepted native effects, no restricted field in any proposed cross-context handoff. Scope and revision explicit.

Exception: unaffected SKU B proceeds; procurement needs acceptance. Affected review stays held until independently reviewed correction; unrelated evidence unchanged and history retained. Private owner-local: internal notes and personnel details. No publication or transfer authorized. The rehearsal fixture specifies receipt references and expected positive/negative cases, not an executed native replay.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenarios use M03 scope, M38 source verification, M22 documentation, M33 second review and M26 acknowledgement. These are fresh local design scenarios, not verbatim native workflow runs.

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

## Binding matrix
| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| commercial-desk | commercial-desk-patterns | required | reference | koa-workflow.role-rehearsal |
| commercial-desk | commercial-desk-frames | optional | reference | kontexte.mission-frames |
| commercial-desk | commercial-desk-owner | required | handoff_proposal | orgo.operational-work |
| commercial-desk | commercial-desk-optional | optional | handoff_proposal | keyflow.parameter-forms |
| operations | operations-patterns | required | reference | koa-workflow.role-rehearsal |
| operations | operations-frames | optional | reference | kontexte.mission-frames |
| operations | operations-owner | optional | handoff_proposal | orgo.operational-work |
| finance-and-administration | finance-and-administration-patterns | required | reference | koa-workflow.role-rehearsal |
| finance-and-administration | finance-and-administration-frames | optional | reference | kontexte.mission-frames |
| finance-and-administration | finance-and-administration-owner | optional | handoff_proposal | orgo.operational-work |
| people-and-scheduling | people-and-scheduling-patterns | required | reference | koa-workflow.role-rehearsal |
| people-and-scheduling | people-and-scheduling-frames | optional | reference | kontexte.mission-frames |
| people-and-scheduling | people-and-scheduling-owner | optional | handoff_proposal | orgo.operational-work |

All owner handoff proposals unresolved; no endpoint, actual data access, adopted contract or native receipt inferred. Proposed receipt fields are owner identity, scoped immutable revision, operation, separate consent/policy decision, correlation. Native contract must be owner-qualified.

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| katalyse.research-return | Katalyse_Code_snapshot.zip / README.md | 7b700aadb5272e4606faafdadd00976236c9c6e479cf6add775d7a5d5be6175a | Authorized context and reviewed candidate return; Keen Konnect authority retained. |
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |
| koali-spaces.host-surfaces | Koali-Spaces_Code_snapshot.zip / docs/02-architecture/01-authority-boundaries.md | ade0566733687e63a328adbad539ee94c8daae73d894d3fdbb0ed8ecfff125cb | Host owns admitted routes/Space lifecycle; no duplicate shell. |
| koali-spaces.host-surfaces | Koali-Spaces_Code_snapshot.zip / contracts/koa/route-contribution.schema.json | 1a7df65aee752f9f9bc486bdc4c70b2d3ceb3fd8a5c9fbe5747ee15a797d1471 | Host owns admitted routes/Space lifecycle; no duplicate shell. |

## Provenance and rights
Fictional inputs and receipt expectations. Source hashes verify identity, not rights or current factual accuracy. Actual mandates, responsible office, policy, data definitions, source freshness/issuer, retention and access require context-specific owner review. No current primary-source candidate added.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-enterprise-sme/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-enterprise-sme/0.1.0/assembly-request.json

Inspect no native effect, no native import, independently scoped plans and both required and optional unresolved owner paths. Review.md describes results and limits.
