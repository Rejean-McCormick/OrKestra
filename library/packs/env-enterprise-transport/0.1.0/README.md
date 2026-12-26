# E033 — Transport, warehouse and logistics

**env-enterprise-transport@0.1.0 — revised candidate design only**

Reusable design and executable local evidence rehearsal for dispatch, arrival counting, picking/packing and loading documentation, shipment handoff, receipt, partial acceptance and exception follow-up. OrKestra owns composition and evidence metadata only. No native World, dispatch engine, inventory ledger, physical logistics system, identity system or execution authority is implemented. All records, IDs, locations, times, scans, policies, signatures and permissions in the fixture are explicitly fictional.

## Functional boundaries and role map

One work model per functional boundary, not per role. Each model has its own authority and context; reuse of a role title does not create membership or shared identity. Within a real organization, application instances and carrier, warehouse, shipping site and receiving institution are independently accountable; the institution alone decides final acceptance. Orgo would own operational work and effects under separate approved contracts. The model owner cannot interpret another owner's private record without a permitted explicit reference and accepted receipt.

| Model | Roles (source refs) | Local evidence and responsibilities | Exit / receiving authority |
|---|---|---|---|
| dispatch | Transport dispatcher W074/W071; Truck driver W071; Receiving clerk W071; Carrier coordinator W074; Bus driver, Transit dispatcher, Shuttle attendant W073 | Verify slot, amend booking, preserve completed leg, carrier custody of delayed item, driver readback. Separate passenger bulletin scenario never shares cargo data. | Warehouse receiving clerk may acknowledge planning-only receipt; no claim of actual receipt. |
| warehouse-operations | Warehouse material handler, Warehouse supervisor, Receiving clerk W075/W071 | Count unique arrival tags, exclude missing and delayed items, review follow-up, correct duplicated scan, sign partial warehouse receipt. | Shipping clerk may acknowledge count-only receipt; no content disposition or institutional acceptance. |
| shipping-receiving | Shipping and receiving clerk W076; Delivery courier, Shop receiver, Delivery coordinator W072 | Draft packing slip and room allocation, correct label, retain courier custody and reconcile partial handoff. Delivery coordinator is a supporting proposed role for rescheduling; no new native mandate. | Institutional receiver may acknowledge scoped partial slip; no loading, shipment or signature disclosure. |
| delivery-acceptance | Quality inspector W080/W076; Institution receiving clerk W075/W071 (analogy); Shipping clerk W080/W076 | Check received and eligible tags separately from shipping records; institution reviews explicit partial policy and signs exact partial acceptance; retain open items. | Institution alone may approve partial/final acceptance; this fixture explicitly denies final acceptance. |

Source actors are verified W roles/actors; titles adapted to this environment are analogies, not verified staff appointment or new upstream role IDs. Actual receiver mandate, carrier authority, quality criteria, booking policy, custody contract, warehouse records, shipping rule, partial-acceptance policy, rights and retention must be confirmed by each owner. Bus/transit/shuttle roles belong exclusively to independent passenger-service variant, not the freight flow.

## Dossiers (six fictional seeds)

| Model / dossier | Question / review | Private scope |
|---|---|---|
| dispatch / booking | Which booking is current? Is transfer delay linked to the open leg? | Carrier trip, booking history, dock access |
| dispatch / passenger-bulletin | Which approved stop entry is valid at transfer? | Separate passenger service; no rider contacts in notices |
| warehouse-operations / count-register | Does each arriving item appear exactly once; which items lack evidence? | Scan and review history, local counts |
| shipping-receiving / packing-slip | Which received tags are eligible and which room labels are corrected? | Customer contact/signature, labels, custody documentation |
| delivery-acceptance / acceptance | Is partial acceptance expressly permitted and exact scoped receipt available? | Receiving decision and inspection notes |
| delivery-acceptance / exception-review | What follow-up is required for missing versus delayed items? | Institution exception history and permitted follow-up |

All dossiers fictional/not_applicable freshness. Absence of the missing item's evidence is **unavailability** (not damage, refusal, theft or contradiction); repeated ID, obsolete booking and incorrect label are concrete contradictions to proposed current records. Do not infer current external facts from partial archives.

## End-to-end fictional scenario (case-alpha, ALPHA-10-FICT)

Entry: ten numbered order tags 01–10, partial receipt policy not assumed; explicit scoped simulated institution policy must be checked at acceptance. Tag 09 is unlocated; tag 10 has separately documented delayed-held custody. Eight tags physically observed only in documentary simulation. Initial booking r1, duplicate scan, wrong room label and overbroad acceptance draft are preserved; successor revisions must hash-link to predecessor. No native objects or receipts fabricated.

| Checkpoint / actor | Local proof and acceptance | Scoped interruption / correction |
|---|---|---|
| Dispatch / dispatcher, dock clerk, carrier, driver | One current appointment r2 replacing r1; held custody for 10 independent; driver readback at scheduled stop | Stale mobile r1 blocks appointment/receipt; retain history and verify r2. |
| Warehouse / handler, supervisor, receiving clerk | Raw scan contains duplicate 08; corrected r2 counts 01–08 once; review marks 09 missing, 10 delayed | Duplicate raw scan blocks unique count; retain and sign corrected r2. Independent dispatch/custody evidence retained. |
| Shipping / clerk, courier, receiver | Draft room label wrong on 08; correction r2 yields 5 hall, 3 annex; delayed 10 remains held in depot | Wrong label or unavailable custody blocks handoff; retain earlier evidence, resubmit r2. |
| Institution / inspector, shipping clerk, receiving clerk | Eight documentary observations and eligible tags; accepted current slip and explicit fixture-only partial policy; successor partial decision | Complete-order draft rejected. Without policy, scope, valid version or current inspection, no partial decision. |

**Expected exit:** 10 requested; 8 received and accepted (01–08); 1 unlocated (09); 1 delayed in custody (10). Five hall and three annex. Order remains open; final acceptance false. No actual shipment, loading, booking, custody, signed delivery or operational state change. Conservation: 8 + 1 + 1 = 10; no duplicate or fabricated count. Measures: eight unique received/accepted, two outstanding under distinct reasons, three distinct accepted **candidate** receipts, zero actual effects. The W076/W080 original one-complete-delivery requirement is not altered: this **separate fictional order** permits partial acceptance explicitly; W076/W080 remain source analogies only. A full-only real policy would block partial acceptance.

Independent passenger variant (passenger-beta/dispatch): W073 bulletin r1 expires before fictional transfer; window held independent of stop review; r2 valid at meeting, both services acknowledge current fictional T8. No cargo receipt, shared scope or private contact. This makes bus driver's function relevant without substituting passenger service for freight.

## Verified source-to-local pattern matrix

These are source-specific local adaptations, not verbatim upstream native decision runs. Exact source actors, guards and dependencies are audited in validation/source-audit.json; local steps retain distinct IDs, and source-mapping.json maps all 25 local steps. Each pack scenario has a DAG and explicit interruption, reviewer and recovery proof.

| Local scenario | Local step : source decision/pattern (source role) |
|---|---|
| dispatch / transfer-amendment | flag-delay: W074 D01/M04 dispatcher; verify-slot: W071 D02/M38 receiving clerk; hold-transfer: W074 D02/M10 carrier coordinator; amend-booking: W071 D04/M43 dispatcher; ack-trip: W071 D05/M37 driver |
| dispatch / mobility-connection | request: W073 D01/M01 bus driver; verify-bulletin: W073 D02/M38 transit dispatcher; hold-window: W073 D03/M10 attendant; match-meeting: W073 D04/M29 bus driver; ack-transfer: W073 D06/M26 attendant |
| warehouse / partial-arrival | count-tags: W075 D01/M17 handler; hold-exceptions: W075 D02/M41 handler; assign-review: W075 D03/M11 supervisor; partial-receipt: W075 D04/M36 receiving clerk; reconcile: W075 D05/M23 handler |
| shipping / partial-slip | gather: W076 D01/M09 shipping/receiving clerk; retain-custody: W072 D02/M39 courier; draft-slip: W076 D02/M22 shipping/receiving clerk; review-label: W076 D05/M23 clerk; handoff: W072 D06/M53 shop receiver |
| acceptance / partial-acceptance | observe: W080 D01/M41 inspector; review-packing: W080 D06/M23 shipping clerk; verify-eligible: W080 D02/M35 inspector; accept-partial: W075 D04/M36 receiving clerk; reconcile-open: W076 D06/M53 clerk |

Source snapshot inspiration: world:levis/levis-mobilite is v0.5.0 municipal transport/accessibility seed, not current stop or operational policy; example:furniture-plan is Workflow 1.2.1 example, not current manufacturing order; world:fakeplant/fp-electromecanique-informatique v1.0.0 explicitly synthetic World projection, not organizational truth. Do not copy their structure or seed state. Candidate Kontexte frame analogies (existing exact IDs): dispatch transport-commande, warehouse stock-et-commande, shipping parcours-livraison, acceptance colis-egare. No mission-bank replacement or claim of exact adopted mission. Konnaxion-Worlds retains seed/release control plane; no release built.

## Recipes and scoped reuse

| Recipe | Model keys | Default and type |
|---|---|---|
| lean-starter | dispatch, warehouse-operations | dispatch default; warehouse references dispatch candidate receipt only; no shipping or acceptance |
| full-environment | dispatch, warehouse-operations, shipping-receiving, delivery-acceptance | dispatch default; warehouse references dispatch, shipping references warehouse, acceptance references shipping, all typed references, not reads or grants |

Set organization, territory and language. composition-request.json selects full for fictional community supply cooperative; assembly-request.json also selects lean for independent exhibition distribution workshop, case-beta, language fr as preference only (no translated UI asserted). No data, receipt or identity shared. A real different organization may use full recipe with fewer item types and different receiving rooms; it must establish own actual owner contracts and policy. Existing role lab identifiers R071/R072/R073/R074/R075/R076/R080 are **candidate** reusable fragments after I001 review only; neither current environment nor test imports siblings.

## Local candidate receipt boundaries

The fixture grants are made-up assertions used to test denial; no real permission. Receipt pins current source-record digest, issuer role, single order, revision, from/to scopes, purpose and allowlisted payload; separate simulated recipient-specific grant and acknowledgement pin exact receipt digest. Producer and accepter are different model scopes. Remove any grant, change target scope, source version or payload and acceptance blocks. Fingerprints are local canonical JSON, not credentials, signatures, Kristal integrity claims or native contract. No generic bus, connector, identity or runtime. Upstream history retained separately; stale receipts must be reissued and reaccepted, never silently updated.

| Receipt | Permitted candidate payload | Recipient |
|---|---|---|
| dispatch-warehouse | current booking ID, delayed tag list, custody reference (not dock details) | warehouse receiving clerk |
| warehouse-shipping | unique received/missing/delayed tag lists only | shipping clerk |
| shipping-acceptance | received tags, room counts, missing/delayed lists only | institutional receiver |

Private fields listed in dossier map never projected; public projection empty. A real cross-Universe operation would require future authorized publication/receipt reference with owner-signed scope, profile/version, grant and recipient validation; no native edge. Source scope and target scope are explicit distinct fixture scopes even within case-alpha. The separate case-beta assembly and passenger-beta never consume alpha receipts.

## Selected owner binding matrix

| Model | Required reference | Required unresolved handoff | Optional only |
|---|---|---|---|
| dispatch | koa-workflow.role-rehearsal (docs/roles.md) | orgo.operational-work (README.md) | kontexte.mission-frames, kor.mobile-projection |
| warehouse-operations | same | orgo.operational-work | kontexte.mission-frames |
| shipping-receiving | same | orgo.operational-work | kontexte.mission-frames, mediatheque.evidence-custody |
| delivery-acceptance | same | orgo.operational-work | kontexte.mission-frames |

Workflow patterns and Kontexte frame locators are design references. Orgo owns task/case/lifecycle and effect, not assumed operational. Optional Kor (README.md, 0.7.0) filters owner-authorized mobile/offline projection; no cross-tenant inbox, current trip proof requires owner contract. Optional Médiathèque (README.md, engine 0.5.1) could custody slip versions in separately approved content instance; integrity receipt not semantic authority or publication grant. Orgo-Worlds optional fixture owner not bound because fixed local rehearsal suffices; KeyFlow 0.1.0 local form preview inspected but no form-engine coupling needed. Konnaxion-Worlds canonical WorldRelease owner consulted for seed analogy, no native release requested. No DaaT, IK or gratuitous coupling. Exact owners, archive and evidence bytes, supplemental instructions, native-contract gaps in validation/source-audit.json. Each required handoff is unresolved per selected model, and optional unavailable paths independently reported. No live endpoint, permission, contract adoption or runtime qualification.

## Reproduce

From extracted review copy root:

    python -B library/packs/env-enterprise-transport/0.1.0/check_rehearsal.py
    python -B library/packs/env-enterprise-transport/0.1.0/check_evidence.py /path/to/expanded/SmartDump.zip
    python -m orkestra preview library/packs/env-enterprise-transport/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-enterprise-transport/0.1.0/assembly-request.json

rehearsal.json defines fictional records and exact expected state. rehearsal-result.json records corrected end-to-end proof and 35 negative cases (including each checkpoint's pre-recovery state, independent evidence retention, wrong scope/version, absent acknowledgement, denied grant, injected private field, duplicate/missing counts, premature/full acceptance). Checker is standard-library fixed-fixture validation, not a new workflow engine. Actual Workflow Studio source rehearsal, operational permissions and owner qualification not run. For authorized source inspection refer to kOA-Workflow docs/roles.md and standalone Studio > 100 roles > relevant W ID > Brief/Rehearse. See REVIEW.md for recorded results and REVISION.json for byte changes.
