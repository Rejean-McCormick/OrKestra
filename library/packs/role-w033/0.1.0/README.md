# R033 — Mayor: commitments missing from a street renewal

**Candidate design only | role-w033@0.1.0 | W033 | English**

This laboratory reconciles an approved decision with a draft work list, proposes two delivery assignments, checks dated field observations and prepares a minimal notice. It is a reusable work boundary, not a native World per mayor. All organizations, records, assignments, dates, locations and observations in the fixtures are fictional. The source scenario is not a live council event. No publication, acceptance, authorization or installation is claimed.

## Role and authority coverage

| Functional role | Verified source and analogy | Sees / receives | Owns or proposes in rehearsal | Recipient and real acceptance boundary |
|---|---|---|---|---|
| Mayor | W033 focal role and D01/D05/D07 | Approved decision extract, discrepancy, two proposed assignments, two eligible field observations | Requests reconciliation; proposes progress and completion notices; performs fictional guard review | Council/clerk confirms the record; civic publication owner accepts or refuses a notice. The mayor label grants no mandate. |
| Council clerk | W033 D02 and recovery collaborator; no dedicated focal W for Council clerk; W035 permit clerk is a related record-validation analogy only | Adopted wording, locations, decision date, map crosswalk | Supplies dated extract and confirms the intended corner; does not amend the adopted decision | Works coordinator receives only scoped extract/crosswalk; civic records owner validates exact document version and rights. |
| Works coordinator | W033 D03/D04/D06 and M23 exception; W035 Municipal project coordinator is a verified adjacent focal workflow, not an exact role match | Current works order, drawing, availability and permitted decision extract | Proposes assignments, seeks owner acceptance, records observations and correction; cannot finalize a civic decision | Orgo operational owner accepts actual work/assignments/receipts; notice reviewer receives only a minimized projection. |

W033 contains all three source actors. The 100 focal-role inventory has no exact Council clerk or Works coordinator title; no invented W identifiers are needed. W035 is indexed and source-byte verified for the adjacent municipal coordination analogy. Any actual mandate, staff assignment, fiscal approval, work-site safety decision, or publication requires the competent owner. Residents and members are readers, not hidden decision actors.

## Source-to-local route

The following mapping is exact for the original source graph; local IDs are not native decision IDs. Source guard=true means an additional evidence review condition in this fixture, not permission. All stages require scoped evidence even when source guard=false.

| Native decision | Pattern | Source actor | Local step and evidence in replay.json | Source prerequisites | Guard review |
|---|---|---|---|---|---|
| D01 | M40 | Mayor | original/step-01: discrepancy against decision ref and omitted IDs | none | false |
| D02 | M38 | Council clerk | original/step-02: dated minutes extract and locations | D01 | false |
| D03 | M09 | Works coordinator | original/step-03: draft order, current drawing and availability | D01 | false |
| D04 | M18 | Works coordinator | original/step-04: two proposed location-specific owner/date rows | D02, D03 | false |
| D05 | M48 | Mayor | original/step-05: both fictional acceptances and progress notice | D04 | true: both owners, exact versions and dates |
| D06 | M17 | Works coordinator | original/step-06: two linked field observations | D05 | false; M23 recovery still required |
| D07 | M59 | Mayor | original/step-07: completion projection linked to both observations | D06 | true: references and matching locations |

Original interruption **before D06**, M23, Works coordinator: drawing uses an old stop number. Ask the clerk to confirm the intended corner and annotate the drawing before the field round. Proof: old and current stop references linked to one location. The fixture crosswalk moves STOP-OLD-07 to STOP-CURRENT-17 for BENCH-B at Paper Lane only. BENCH-A's independently scoped dated observation stays available, and D01–D05 remain complete; aggregate D06 and D07 are blocked until recovery. The check is documentary: it does not autonomously determine real installation status.

Source measure (unchanged): **Days from the council decision to the first public update naming an owner for both benches.** Here the first *candidate* progress notice stands in for the public update; the calendar-day results below are synthetic, not measured live publication times.

## Concrete rehearsal cases

| Scenario / scope | Trigger and evidence | Hold, recovery and independent evidence | Expected result / metric |
|---|---|---|---|
| original / fiction-market | Fictional Market Borough decision F-MARKET-DEC-01, 2030-04-01, BENCH-A Lantern Lane and BENCH-B Paper Lane; resurfacing-only draft | D06/D07 held pending clerk-confirmed stop crosswalk for B. D01–D05 and A's observation retained. | 2030-04-04 candidate progress notice naming Works Units A and B: 3 days; 2030-04-13 completion candidate for both. |
| transfer / fiction-coop | Fictional cooperative board resolution F-GARDEN-RES-02, 2030-05-06; access rest seats at greenhouse and tool-library omitted from maintenance estimate | Changed volunteer work and governance context; map gate revision for SEAT-S; SEAT-N observation retained. Board chair/secretary/facilities lead are analogies to mayor/clerk/coordinator, not public officers. | Member-only candidate with Garden Facilities and Path Steward Team: 5 days; both observations and member-only completion candidate. Member details remain private. |
| correction / fiction-quay | F-QUAY-DEC-03, 2030-06-01; two quay benches omitted and second proposed delivery owner declines | D05/D06/D07 held, no valid progress candidate before both acceptances. Q1 assignment revision 1 remains; Q2 refusal on June 5, replacement Parks Delivery acceptance revision 2 on June 7. | First eligible candidate progress notice after 6 days; 2 days from refusal to replacement. Both current-revision observations support later completion. |
| projection-review / fiction-market | Draft progress notice includes a synthetic resident contact field | Reject notice-v1; allowlisted notice-v2 only for correct scope/version; completion notice-v3 checked separately. | Reviewed candidate only; no authorized publication. |

Dossier seeds cover source decision/work list, stop crosswalk, garden member context, declined quay assignment and notice scope. Missing a crosswalk is missing evidence, not proof of a contradictory location; the explicit Q2 refusal is a recorded fictional contradiction to the proposed owner. No external current facts or actual source records are asserted.

## Rehearsal and inspection

From OrKestra repository root:

```sh
python library/packs/role-w033/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w033/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w033/0.1.0/assembly.json
```

Read replay.json: decision_mapping and source_exception are the source map; each scenario has separate initial decision/order/private stubs, step evidence bodies, expected held and completed statuses, recovery and independent retained evidence. Follow D02 and D03 separately; compare the two proposed work rows with minutes, verify both fictional accepts before progress review, then compare each dated observation and completion candidate. In correction, a refused proposal is not acceptance: see explicit refusal/replacement and the unchanged first row. Evidence from any other scope is rejected. The checker is a read-only set of local assertions for these specific fixtures, not a native workflow runner, security engine, permission resolver or new state store.

For authorized inspection of the original graph, use the supplied kOA-Workflow snapshot's standalone kOA-Workflow-Studio.html: open locally, choose **100 roles**, search W033, open **Brief**, follow prerequisites, then **Role brief → Rehearse the interruption**. Its R1 checkpoint precedes D06 (M23). Source documentation: docs/roles.md. The original source no-network simulator is not invoked by this branch; these local JSON rows are not native session imports. Any exact owner import/extension needs its versioned contract and qualification.

## Models and recipes

| Model | Recipe / world key | Purpose |
|---|---|---|
| capability | focused / lab (default) | One multi-role rehearsal boundary holding decision extracts and private work evidence. |
| capability | review-context / lab (default) | Full operational accountability model in the local candidate context. |
| notice-review | review-context / review | Independently scoped notice review: only candidate projection; no works order or contact data. |

Recipe parameters: organization, territory, language, English fixture. The owner may localize visible labels independently; W/M IDs, reference versions, evidence and authorization stay unchanged. The candidate relation review depends_on lab records a review prerequisite; lab publishes_to review is a proposed handoff, **not** a real publication. Native WorldRelease boundaries must be decided by Worlds and institution owners: a small town may keep all roles together; separate works and communications boundaries only if their actual data/permissions/lifecycle differ. No native World per role, no cross-Universe edge or shared private rows.

The assembly fixture reuses the identical pinned pack across two independent fictional organizations (Market Borough focused, Garden Cooperative review-context), with distinct world keys and no inherited grants. In a cooperative the eligible audience is members, not presumed public. Future candidate reuse: R035 municipal project coordinator (W035); starter-civic public-works and citizen-communications; reviewed E006 municipal direction and council, E008 public works and mobility, and E013 integrated municipality. These are design proposals, not declared runtime dependencies. A reader in an unrelated context can request an authorized publication reference through Wormhole but must resolve it with its owner, never copy private drafts.

## Privacy and projection contract (local fixture only)

| Private internal evidence | Candidate public/member fields |
|---|---|
| Resident contact stub, private comment, crew availability, draft order/work details, unapproved assignments, internal receipt, old map reference | Fictional marker; decision reference, date, subject; exactly two commitment rows (item, approved location, delivery team, target date, status; observed date only for completion); as-of, next update, notice kind |

The checker matches each projection against exact decision/assignment/field rows and rejects extra fields at both notice and row level, stale revisions, wrong scope and absent/refused ownership. The private fields here are fictional placeholders only, never real contact records; no live ACL or audience membership exists. In a real implementation filter before count/search/render and verify revocation/policy/version/owner receipt; do not infer rights from role labels, language, relationship or the fixture's success. Every notice has candidate status; **public_release_authorized=false**.

## Owner references, no adopted integration

| Capability | Use and boundary |
|---|---|
| koa-workflow.role-rehearsal | Required design reference; W/M source route; no new engine. |
| kontexte.mission-frames | Required design reference: existing frame conseil-du-village, verified in index and neutral catalogue; analogy only. |
| konnaxion.civic-context | Required unresolved civic decision and notice handoff; finalized decisions, actual publications and receipts remain owner-owned. |
| orgo.operational-work | Required unresolved delivery proposal and observations; Orgo owns Organization, Case, Task, business authorization and effects. |
| konnaxion-worlds.world-pack | Optional unresolved native release proposal; actual build/admission/activation belongs to Worlds. |
| koa-wormhole.context-navigation | Optional reference for same-context notice and return; native resolver must recheck permissions; no automatic reads. |

See REVIEW.md for source/evidence pin verification, exact native qualification gaps, validation results, and digest changes. No direct app data exchange, adopted IK profile, identity or actual permissions are available; no DaaT connection, no source acquisition or authority transfer is proposed.
