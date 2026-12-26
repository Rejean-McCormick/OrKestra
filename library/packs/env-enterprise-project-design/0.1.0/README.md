# E032 — Engineering, construction and design firms

**Candidate design only · 0.1.0.** A local-first, reusable working composition for project management, design review, bid scope, site coordination and evidence. All sample records are fictional; no engineering, procurement, inspection, occupancy or work-release authority is asserted. The templates describe four functional World boundaries, not installed applications or a native Universe import. The baseline planner owns only composition and evidence of its local checks.

## Functional boundaries, membership and dossiers

| Model | Working responsibility | Participating roles (fictional responsibilities) | Dossiers | Owner-local private material |
|---|---|---|---|---|
| project-coordination | Project office receives scoped change notice; project manager proposes milestones, obtains planning acknowledgement; procurement preserves bids and offers comparison, carpenter lists affected order copies. No award. | W059, W060, W066 | project-plan, bid-scope | Supplier submissions, draft prices and contractor discussions |
| design-and-engineering-review | Design office receives planning reference; architect reconciles sheet labels, engineer records inclusion/exclusion, carpenter reports stale packets; separate reviewer acknowledges exact candidate set. No design issuance. | W063, W070, W066; review-architect (W070 collaborator analogy) | revision-register | Draft sheet contents and internal review notes |
| site-work-and-handoff | Field office receives design reference only; foreperson coordinates held document duties, worker reads back hold, electrician tracks host status, plumber flags quote, labourer records labels; separate incoming lead accepts documentary handoff only. | W061, W062, W067, W068, W065; incoming-lead (W062 collaborator analogy) | shift-handoff | Staffing reasons/refusals, entry credentials, quote terms |
| quality-evidence | Quality office receives handoff reference; foreperson offers corrected evidence, labourer lists page labels, inspector checks consistency, project manager acknowledges receipt only. No reopening or official inspection clearance. | W064, W062, W065, W059 | inspection-packet, exception-history | Original page payloads and private inspector notes |

Each role has a W reference in pack.json. Local participation is a proposed responsibility, not membership, credentials, approval authority or an owner identity binding. W070's review architect and W062's incoming crew lead are observed source collaborators, not separately verified focal W IDs. The review role is independent of the preparer in the fictional fixture; actual designated reviewers and staffing mandates must be established by the relevant local owner. The W059 project manager at quality receipt is an analogy to W064's city project officer, NOT a city officer or official signatory. Actual customer, panel chair, city authority, qualified service team and authorized host retain decisions; their mandates and interfaces are gaps rather than invented W IDs. Project manager cannot admit late bid material unilaterally; fictional comparison-only review is explicitly supplied as a fixture condition, no procurement decision or award.

The full recipe's desks are separate work/data boundaries in case-alpha. A real firm, client, municipality, supplier, design subcontractor or independent inspection institution must have separate instance, Universe, identity, membership and policy boundaries appropriate to its actual ownership. A second organization uses case-beta, never shares A's data even when role, package and revision labels match. Template scope strings in pack.json are the case-alpha sample, not a runtime grant or universal scope resolver. Rebind through owner-reviewed configuration; no sibling pack is a dependency.

### Recipes

| Recipe | Local models / default | Typed relation intent | Use |
|---|---|---|---|
| lean-starter | project-coordination, design-and-engineering-review / project-coordination | design references planning | Independent small design office, bid and revision register without field/quality desks |
| full-environment | all four / project-coordination | design references project, field references design, quality references field, quality proposes publication back to project | Multidisciplinary firm with split office, site and evidence desks |

Both accept organization, territory and language. Full case-alpha uses fictional North Workshop / District North / en. Lean case-beta uses fictional River Design Cooperative / District River / fr: different organization and application instances; scope and policies independent. The fr parameter is a locale request only; English artifacts and stable IDs are retained, translated fields and content need owner-reviewed localization. No cross-Universe edges are declared. If a real client or independent inspector needs a reference, a future owner-authorized publication/candidate receipt must bind issuer, subject, audience, exact version/digest, allowed scope and operation, expiry/revocation and verification; no private payload or native access edge. A receipt is not a grant, signature, authorization or truth determination.

## Documentary rehearsal: one package revised, independent evidence retained

Entry: FJ-17, case-alpha, package A's historical r1 and rejected candidate r2, B-DOC already complete under B1. A-P and A-S disagree in r2. Other organization case-beta deliberately has an A/r3 label too: no shared identity or data is implied. Inspect rehearsal.json and dossier-seeds.json. Stage records include independent preceding decisions, exact synthetic proof, hold on interruption and descendants, superseded evidence, corrected successor and accepting role. All times and labels are fictional. No worker executes physical work, no design is issued, no inspection or reopening is approved.

| Checkpoint | Entry / hold | Corrected evidence and exit | Metric |
|---|---|---|---|
| Project | r2 late note cites wrong room; bid BID-A1 frozen | NOTE-A3 permitted for comparison only in fixture; A milestone revised; planning acknowledgement R-PC3 offered to design | 0 stale active A comparison links; B-DOC complete |
| Design | R-PC3 and r2; conflicting A labels and late edit before review | r3 successor with A-P and A-S both A-204; distinct review role checks exact local digest, R-DR3 offered to field | 0 conflicting labels; no real issue |
| Field | R-DR3; A/r3 remains held; initial relief unavailable | Replacement accepts documentary coverage; incoming lead acknowledges A/r3 and hold; R-ST3 offered to quality | 4 min (12:00–12:04) from offer to acknowledgement; no work release |
| Quality | R-ST3; B-Q1 misfiled in A/r3 packet | Reject B-Q1 for A, retain historical evidence, obtain A-Q3, check exact scope, R-QA3 offered to project desk | 0 wrong-package pages; actual inspection/reopening pending |

Expected exact result: A's **documentary** candidate reference r3; r1/r2 historical; BID-A1 unchanged; B-DOC complete under B1 with identical evidence object; beta unchanged; host and quote remain pending; four fictional scoped acknowledgements; native effect, publication, actual design issue, actual work release and inspection clearance all false. See rehearsal.json for immutable fictional revision payloads, local SHA-256 and exact expected values. The three transitions and final feedback share only allowlisted receipt metadata (id, scope, package, revision, digest, from/to model, status, classification, explicit false effect/grant/adoption). The publishes_to recipe relation is topology proposal only; NO actual publication. A digest establishes byte identity under this local encoding, not a native signature, engineering truth or Kristal canonical commitment. Missing permission, reviewer designation, replacement, exact source version or evidence leaves relevant path held. A mismatched page is contradictory evidence for A; missing replacement is unavailable evidence, not proof of failure. Never discard B's completion or silently reassign another duty.

### Populated seeds & adaptation

dossier-seeds.json contains six original fictional records keyed to model/dossier IDs, intermediate proof references, local private fields and actual facts to confirm. Questions in pack.json are prompts for real owner review, not policy. Retain historical source versions, explicit acceptance and corrected successor links; owner must specify expiry/withdrawal/revocation, professional mandates, authorizations, retention, custody, applicable policies and real version identities. No actual public-source candidate included.

## Source-to-local decision/pattern matrix

Source workflows and source guards were read from exact pinned kOA-Workflow archive members; each row was checked against those bytes. The W/D/M relationship is observed; local choice is ANALOGY ONLY, never a native workflow ID or certified procedure. Confirming a source guard does not authorize the local action; fictional receipts still require scope/designation/version conditions.

| Local model / step | Local role | W / D | Pattern | Native actor | Source guard |
|---|---|---|---|---|---|
| project-coordination / identify-change | w059 | W059 / D01 | M04 — Identify the case | Project manager | false |
| project-coordination / freeze-bid | w060 | W060 / D01 | M16 — Create a baseline version | Procurement officer | false |
| project-coordination / find-orders | w066 | W066 / D03 | M09 — Assemble the case file | Carpenter | false |
| project-coordination / verify-note | w060 | W060 / D02 | M38 — Verify the source | Procurement officer | true |
| project-coordination / coordinate | w059 | W059 / D04 | M29 — Coordinate teams | Project manager | false |
| project-coordination / accept-plan | w059 | W059 / D05 | M07 — Obtain consent | Project manager | true |
| project-coordination / send-candidate | w060 | W060 / D06 | M25 — Transfer a case | Procurement officer | true |
| design-and-engineering-review / flag-conflict | w070 | W070 / D01 | M40 — Report an anomaly | Architect | true |
| design-and-engineering-review / check-scope | w063 | W063 / D04 | M03 — Set the scope | Civil engineer | true |
| design-and-engineering-review / locate-copies | w066 | W066 / D03 | M09 — Assemble the case file | Carpenter | false |
| design-and-engineering-review / reconcile | w070 | W070 / D04 | M42 — Correct and resubmit | Architect | false |
| design-and-engineering-review / second-review | review-architect | W070 / D05 | M35 — Authorize a step | Review architect | true |
| design-and-engineering-review / offer-reference | w063 | W063 / D06 | M16 — Create a baseline version | Civil engineer | true |
| site-work-and-handoff / hold-a | w062 | W061 / D02 | M39 — Put a case on hold | Construction foreperson | true |
| site-work-and-handoff / read-back | w061 | W061 / D04 | M37 — Confirm understanding | Road construction worker | false |
| site-work-and-handoff / verify-host | w067 | W067 / D04 | M29 — Coordinate teams | Electrician | true |
| site-work-and-handoff / check-quote | w068 | W068 / D01 | M40 — Report an anomaly | Plumber | true |
| site-work-and-handoff / count-evidence | w065 | W065 / D01 | M17 — Record observations | Construction labourer | false |
| site-work-and-handoff / appoint-coverage | w062 | W062 / D04 | M29 — Coordinate teams | Construction foreperson | false |
| site-work-and-handoff / accept-handoff | incoming-lead | W062 / D05 | M27 — Take over a shift | Incoming crew lead | true |
| quality-evidence / open-finding | w064 | W064 / D01 | M40 — Report an anomaly | Site inspector | true |
| quality-evidence / replace-page | w062 | W064 / D02 | M42 — Correct and resubmit | Construction foreperson | false |
| quality-evidence / check-labels | w065 | W065 / D02 | M23 — Match records | Construction labourer | true |
| quality-evidence / check-evidence | w064 | W064 / D04 | M32 — Check against criteria | Site inspector | true |
| quality-evidence / document-finding | w064 | W064 / D05 | M22 — Document the work | Site inspector | true |
| quality-evidence / acknowledge | w059 | W064 / D06 | M26 — Acknowledge receipt | City project officer | true |

All eleven source focal workflows are represented; source-mapping.json includes complete observed decision/pattern/actor/guard lists, exact per-workflow source locators/hashes, mapping rows and boundaries. W059 timeline dependencies; W060 bid clarification; W061 local hold; W062 scoped acceptance/coverage; W063 scope delimitation; W064 evidence revision; W065 labels/counts; W066 stale order links; W067 visit coordination; W068 quote discrepancy; W070 exact sheet review. New local role compositions, not a native decision graph.

Upstream World references are design inspiration only:
- world:koali-scenario-mosaic/ksm-roadworks (candidate synthetic pack 0.5.0) provides the idea of role-filtered shifts, refusal, isolated holds and quality before reopening; no activation or native host-contract adoption.
- world:levis/levis-genie (0.5.0, baseline dated 2026-09-29) illustrates municipal design/planning responsibilities; no statement about the city's current organization or permission.
- example:street-composition-input (Workflow 1.2.1) supplies distinction between A/B and separate review, staff and public channels. Local composition does not reproduce the example event or native format.
- Kontexte neutral frames stock-et-commande (coordination), carte-incomplete and notice-ambigue (design), stock-et-commande (field), notice-ambigue and ponts-a-tester (quality) are educational/neutral analogies, not actual construction missions or engineering criteria. The frame document defines independent role/mission structure, multilingual realization and no server permissions from classroom faculties. No exact owner-reviewed mapping to E032 or native production mission exists in this capture.
- Candidate role lab reuse R059, R060, R061, R062, R063, R064, R065, R066, R067, R068, R070 after I001; E008/E009/E019/E013 may compose selected boundaries after separate review. No sibling pack, candidate revision or previous-turn contribution imported or assumed admitted.

## Owner selection and capability matrix

| Model | Binding ID | Need / mode | Exact capability | Evidence locator | Local prerequisites |
|---|---|---|---|---|---|
| project-coordination | project-coordination-patterns | required / reference | koa-workflow.role-rehearsal | docs/roles.md | none |
| project-coordination | project-coordination-frames | optional / reference | kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | none |
| project-coordination | project-coordination-owner | required / handoff_proposal | orgo.operational-work | README.md | project-coordination-patterns |
| design-and-engineering-review | design-research-optional | optional / handoff_proposal | katalyse.research-return | README.md | design-and-engineering-review-patterns |
| design-and-engineering-review | design-and-engineering-review-patterns | required / reference | koa-workflow.role-rehearsal | docs/roles.md | none |
| design-and-engineering-review | design-and-engineering-review-frames | optional / reference | kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | none |
| design-and-engineering-review | design-and-engineering-review-owner | required / handoff_proposal | orgo.operational-work | README.md | design-and-engineering-review-patterns |
| site-work-and-handoff | site-work-and-handoff-patterns | required / reference | koa-workflow.role-rehearsal | docs/roles.md | none |
| site-work-and-handoff | site-work-and-handoff-frames | optional / reference | kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | none |
| site-work-and-handoff | site-work-and-handoff-owner | required / handoff_proposal | orgo.operational-work | README.md | site-work-and-handoff-patterns |
| quality-evidence | quality-evidence-patterns | required / reference | koa-workflow.role-rehearsal | docs/roles.md | none |
| quality-evidence | quality-evidence-frames | optional / reference | kontexte.mission-frames | docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | none |
| quality-evidence | quality-evidence-owner | required / handoff_proposal | mediatheque.evidence-custody | README.md | quality-evidence-patterns |

Required patterns resolve only as design references. Required Orgo/custody handoffs remain unresolved; optional Katalyse research-return cannot unblock them. Alpha requires four native handoffs (project, design, field, evidence custody); beta requires two (project and design); each has one optional research path. Neither can activate. Kontexte is optional source reference. Dependencies are local reference prerequisites, not cross-scope routing or execution guarantees.

**Critical capture gap:** the catalogue's Orgo README and AGENTS describe LevelUpDiag-Orgo, a standalone diagnostic overlay for an external actual Orgo checkout, not a qualified operational workflow runtime or integration contract. Its documentation cannot establish Orgo case/task handoff support for E032. Keep the required proposal blocked and request the actual Orgo owner contract and target checkout when owner qualification is needed. No claim of a native application endpoint. Mediatheque owns source custody and instance permissions, not factual/inspection authority; its pinned IK/Kristal 1.1 boundary schemas are not adoption of an E032 handoff. Katalyse 0.3.0 consumes authorized context and returns candidates to Keen Konnect, which owns canonical return; optional only, no external research/effects requested. Workflow owner 1.2.1 provides a local Codex/Studio; no competing engine. KeyFlow's 0.1.0 local preview is not a live grant or published form; E032 needs no native form handoff, so not bound. Iconik 0.2 manages approved assets and optional charged provider generation; documentary reconciliation does not require assets, so not bound. Worlds Manager/Konnaxion owner release, Konfid/local grants, Konductor runs, Kristal/diK semantics and Wormhole/Spaces/Kor navigation stay with owners and are not needed for local replay. DaaT external only (zero active connections declared 2026-12-12); no IK adoption presumed. Future adoption requires owner-qualified contract/profile/version/digest, operation, allowed scope, identity/policy, actual mode, receipts, expiry, revocation/correction, correlation and no-effect/unknown-effect policy. No endpoint or native contract fabricated.

### Pinned evidence

| Capability | Archive locator | SHA-256 | Status |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | snapshot reference only |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | snapshot reference only |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | snapshot reference only |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | snapshot reference only |
| katalyse.research-return | Katalyse_Code_snapshot.zip / README.md | 7b700aadb5272e4606faafdadd00976236c9c6e479cf6add775d7a5d5be6175a | snapshot reference only |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | snapshot reference only |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | snapshot reference only |
| iconik.visual-assets | Iconik_Code_snapshot.zip / README.md | 0b9d03dbd4737c82528328ac034c8e833904b55395c0bb013f0290f4614dfd93 | snapshot reference only |

See owner-source-evidence.json for supplemental observed owner instructions/contracts and exact World/example member hashes. Source byte checks cover both pins and the expanded 55-repository SmartDump; establish identity only, not live facts, signatures, license, adoption or authorization. No upstream source contents republished other than exact identifiers, short titles and mapping facts/scope descriptions. All fictional records are original sample descriptions. Actual institutional facts, mandates, authoritative releases and applicable rules require separately approved local owner review. Translation is not authority.

## Reproduction and inspection

From repository root, with candidate staged in its reserved directory:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python -m orkestra preview library/packs/env-enterprise-project-design/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-enterprise-project-design/0.1.0/assembly-request.json

The preview produces four candidate World keys; assembly produces independent alpha/full and beta/lean plans with exact pack/overlay pins, blocked required paths and distinct optional unresolved paths. Inspect native_effect=false, native_importable=false, cross_scope_data_access=false, owner_approval=false and all permission_granted=false. See validation.json for actual results and digest changes.

replay-check.md contains the exact finite offline checker used for the fictional documentary specimen and its 22 refusal mutations. Extract the fenced Python into a temporary local script as documented; no executable payload included. This is an assertion-based fixture audit, NOT an engine, native role session, authorization or integration. To inspect original role exercises in an independently authorized kOA-Workflow owner checkout (version 1.2.1; package declares Node >=24), the owner documents CLI roles, plan and session, and local role hashes such as #W062/D05. Consult docs/contract.md and CLI help for supported forms; do not pass the new E032 fixture as native input. Owner tooling and native conversions were not executed/qualified by this assignment. No physical work or professional advice is given.
