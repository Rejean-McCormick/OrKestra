# W076 — The blank line on packing slip B24

R076 | role-w076@0.1.0 | candidate_design_only | English | entirely fictional

## Capability and collaborator coverage

The clerk can keep an order's packing slip useful even when one line is open and catch a room mix-up before delivery receipt. This model joins a room plan, packing evidence, one complete booking, exact quality clearance, a final slip and a signed room-specific receipt. It never releases goods, runs an inspection, controls shipping, mutates inventory, makes a booking or grants rights in an owner system.

| Local role | Native source and mapping | Receives, sees, proposes, accepts and hands off in this lab |
|---|---|---|
| shipping-and-receiving-clerk | W076 focal actor D01/D02/D05/D06 and M42 interruption | Sees plan, physical tag and packing status; records draft gap, receives exact clearance from quality and complete appointment from coordinator, proposes final slip only when all tags clear, owns label correction, obtains and reconciles recipient's signed counts; no quality clearance or recipient signature on their behalf. |
| library-coordinator | W076 exact D03 actor; also source interruption's receiving collaborator | Supplies room plan for fictional order, confirms one dock appointment for both rooms, confirms fresh counts by room and signs fictional receipt; receives cleared assignments, never shop repair photos. In the theatre variant the role is analogous recipient coordinator, not a verified native theatre role or appointment authority. |
| quality-inspector | W076 exact D04 actor; W080 exact focal role in a separate quality workflow, no live mandate inferred | Checks dated, signed fictional reinspection, ties release to order, plan and held tag, sends the exact release to shipping and retains repair evidence at shop. Not the clerk or recipient. |

Role references are verified archive members, not app identities or owner-issued grants. The W080 reference is an analogous source workflow, not a native dependency. A role lab groups collaborators and work boundaries, not a separate native World for every role.

## Source-to-local decision coverage

Source archive: `kOA-Workflow_Code_snapshot.zip / data/roles/W076.json`; SHA-256 `dbc2e942fa0fdab4b8ff7f1ffde82dc36ad4f5ae848e9f086662a0bbec08b92f`. The native ID mapping in replay.json preserves actor, source place, pattern, actual prerequisites and guard flags. Local step identifiers remain independent of native IDs. The variants reuse the graph as design analogy, not native conversion.

| Decision | Pattern | Actor | Local proof (replay.json, scenarios[*].evidence) | Source guard / prerequisites |
|---|---|---|---|---|
| D01 | M09 | Shipping and receiving clerk | step-01: 24 scoped assigned tags under B24 and plan B, 23 packed, one open quality release | false; none |
| D02 | M22 | Shipping and receiving clerk | step-02: draft revision 1, hall 01–16, mezzanine 18–24 packed, line 17 open | true; D01 |
| D03 | M10 | Library coordinator | step-03: one confirmed booking for all 24 tags including 17, both rooms, 08:00–09:00 | false; D01 |
| D04 | M35 | Quality inspector | step-04: signed fictional reinspection and exact release for tag 17/B24/plan B, acknowledged by shipping | true; D01 |
| D05 | M23 | Shipping and receiving clerk | step-05: final revision 2, every assigned tag exactly once, same booking; linked draft, booking, release, plan | true; D02, D03, D04 |
| D06 | M53 | Shipping and receiving clerk | step-06: receipt signed by coordinator after both corrected counts; all 24 tags in expected rooms, 17 mezzanine | true; D05 |

A source guard is not a real authorization. The checker requires local scoped evidence for every step, even the false guard steps; true guard flags are recorded and checked. D02, D03 and D04 are independent siblings: if quality release is missing, retain the draft and booking but block D05 and D06. Original source exception before D06, M42, clerk: hall label appears on table 17. Preserve original conflicting printed label and unsigned receipt, replace label and repeat both room counts with coordinator before signing. Proof: corrected 17 matches mezzanine. Independent D01–D05 evidence remains complete; the final slip is a record of the cleared planned assignment, not proof that printed labels or receipt are already correct.

## Fully populated fictional rehearsals

**Source success measure: Number of missing, repeated or misrouted tags when the 24 entries are checked by room.**

Local metric: count the distinct expected tag IDs involved in any of these categories (union; not double-counted if one ID has multiple defects). Unknown identities or foreign order/plan/scope produce invalid evidence instead of an apparent low metric. The alternate context uses the same measure for its own expected set size; source wording remains unchanged. These are computed fixture results, not live KPIs.

| Scenario | Trigger, source concern and proof | Before recovery | After recovery |
|---|---|---|---|
| original | Fictional Alder Library/shop B24, 24 tables, 17 open. Quality release to exact plan B. Printed 17 incorrectly says main hall. | 1 misrouted tag; 17/7 physical label counts, receipt blocked | Correct 17; coordinator repeats both room lists; 16 main hall, 8 mezzanine. 0 discrepant IDs, receipt signed in fixture. |
| community | Fictional Cedar Theatre Cooperative CT12, 12 display stands, 09 open, two spaces stage/store-room. Local tag 09 also exists on independent CT13 with a different plan and room. | 1 misrouted tag, independent CT13 not used; no signed receipt | Correct 09 within CT12; 8 stage, 4 store-room, 0 discrepant IDs, one booking, CT13 unchanged. |
| correction | Fictional Birch Reading Pavilion BP24, 24 tables, 17 open. Printed 04 and 17 have swapped room labels after clearance. Aggregate label counts still equal 16 and 8. | 2 misrouted tags despite apparently correct room totals; receipt blocked | Replace both affected label IDs; recount both room lists; 16 reading hall, 8 upper gallery with correct exact identities, 0 discrepancies. |

Each fixture has initial expected assignments, held tag, step data with scope/order/plan and authorized-in-fixture actor, guard markers, draft packed/open rows, exact booking, signed reinspection and release, final slip with digest linkage, interruption with unverified receipt, original and replacement labels, repeat counts and signed receipt. Only the exact record set for the current scope/order/plan is considered. The source route is exercised; fictional signers and consent booleans are not identities or cryptographic signatures. Three shop-private synthetic PNG repair cards stand in for a private photo reference; none depicts a real repair, physical product, inspection or safety judgment.

## Reproduce and inspect

From repository root:

```sh
python library/packs/role-w076/0.1.0/check_replay.py
python library/packs/role-w076/0.1.0/check_evidence.py /path/to/expanded-SmartDump.zip
python -m orkestra preview library/packs/role-w076/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w076/0.1.0/assembly.json
```

Read replay-result.json for observed pre/post results and negative cases. Inspect original D02 state draft with open line 17. D04 accepts only an exact signed reinspection/clearance for that order/plan/tag. The historical draft is not changed to a final slip by a booking alone. D05 pins the separate proofs; before D06 examine observed_labels and unsigned_receipt; after recovery compare original and corrected label records plus both coordinator-confirmed recounts and signed receipt. Compare correction fixture's matching totals with the explicit misrouted tag set. The negative examples exercise release absence, wrong scope/order/plan, incomplete booking, premature finalization, duplicate final tags, corrupted evidence, missing recount, early signature and both cleared assignment and receipt projection denial. A missing or repeated tag cannot be repaired just by changing a room label.

For authorized source inspection, consult kOA-Workflow docs/roles.md. Open the supplied local kOA-Workflow-Studio.html, choose **100 roles**, select W076, then **Brief** and **Rehearse the interruption**. Inspect the original decision route and R1 exception checkpoint in native tooling only if qualified. No native exercise or import was executed; the included Python script is a reviewer-invoked, read-only test of fixed fictional artifacts, not an executor or app runtime. Local hashes establish consistency, not provenance or authority.

## Model and scope recipes

| Model | Recipe | World keys | Purpose |
|---|---|---|---|
| capability | focused | lab (default) | Local multi-actor order documentation/rehearsal |
| capability | review-context | lab (default), recipient | Separate candidate shop and receiving contexts; a typed reference to an owner-approved cleared room list or receipt only |

Recipes have organization, territory and language parameters and use only this pack's model. composition.json selects focused for Alder Library/shop. assembly.json selects the focused and fuller recipes in independently scoped fictional Alder and Cedar contexts (both exact pack and overlay digests); data is not shared by model reuse, language or relationship.

In an actual environment, manufacturing/inventory, quality review and shipping may share an organization context where the owner permits it; the receiving institution may retain its own calendar and receipt context. All handoffs need scoped identity, exact order/plan/tag/booking, an authorized minimal projection and receipt. A cross-Universe reference is design only; no native relation, shared business record, grant or synchronization. Candidate combinations: W075 warehouse material handler (exact label count and exception), W080 quality inspector (reinspection/release analogy), W071 driver and W074 dispatcher (appointment and transport analogies). They are verified source IDs, not sibling runtime dependencies or pack admission claims.

## Privacy and publication boundary

**Keep the slip in draft until all 24 tags are cleared. Share room assignments with the library and keep repair photos at the shop.**

| Classification | Fields and audience |
|---|---|
| Shop private | Repair photo/card, repair observations, reinspection detail, private packing records, provisional draft, original label history, private signer or signature details. Only scoped owner-authorized staff; no receiving/public projection. |
| Fictional receiving-coordinator projections | After D05: order_id, booking_id, room_assignments (tag and room only), slip_status; exact cleared-slip digest, explicit same-scope approval and coordinator acknowledgment. After D06: order_id, booking_id, room_assignments, room_counts, receipt_status; separate exact final-slip and signed receipt hashes and approval/audience. No real entitlement. |
| Public fields authorized | None. No public publication, disclosure or native release authorized. |
| Unresolved | Actual inspection conclusions, receipt authenticity, wearer/signatory identity authority, shipment or inventory status; absent evidence stays unavailable, not a contradiction. |

The room-assignment handoff is a design proposal. A separately approved fictional receiving projection after D05 provides the cleared plan (including tag 17) even when the wrong physical label holds the receipt at D06. A separate approval after D06 permits the signed-receipt summary. Neither is a release of repair evidence. Denied, foreign or stale scope/approval blocks the corresponding projection while preserving independent valid work; a draft never projects. Real sharing requires owner-authorized contracts. The four dossiers are fictional/not_applicable questions, no public claims or source rights established.

## Owner references and selected bindings

- **Required reference** koa-workflow.role-rehearsal, docs/roles.md: verified W/M source graph and rehearsal guidance; no competing Workflow Studio.
- **Optional reference** kontexte.mission-frames, docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md: archived frame `colis-egare` is a tracking/accounting analogy only; not the B24 mission, native adoption or replacement mission bank.
- **Required handoff proposal** orgo.operational-work, README.md: exact proposal for owner review of order-related work, release and receipt. Depends on workflow reference. Orgo Work owns canonical Case/Task state and lifecycle; native library calendar/receipt authority remains with its actual owner (source points to Konnaxion), no exact adopted interface, permissions or receipts established. No direct owner writes or invented adapters.
- **Omitted Orgo-Worlds** orgo-worlds.operational-simulation: fixture-only scenario reference; unnecessary for this local rehearsal. Actual activation/IdP/task authority not established.
- **Omitted KeyFlow** keyflow.parameter-forms: a future scoped form preview might help draft/receipt data collection, but local JSON is enough here; no general form engine, native version/profile, publication or owner grant is established. Owner's later local candidate Web evidence is not deployment proof.

All five assignment owner references have verified catalogue source evidence; none has an adopted connection in the capture index. No DaaT, IK, global permission, live network or owner-native activation. Owner authority, data access, exact supported operations and qualification remain separate. See REVIEW.md, validation/evidence.json and REVISION.json.
