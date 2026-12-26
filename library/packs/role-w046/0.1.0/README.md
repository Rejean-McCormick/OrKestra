# R046 — Restaurant server: Dessert goes to table twelve

`role-w046@0.1.0` · Candidate design only · Offline fictional rehearsal

## Role-centered work capability

The server sees both the guests' new seats and the order already moving through the kitchen. The transferable concern is to move a party as one unit without losing an in-progress dessert ticket, double-booking a table, or duplicating the bill. OrKestra supplies a design-time capability/model and a local evidence rehearsal, not a restaurant management, kitchen, payment, reservation or workflow application.

| Role | Verified W references and authority caveat | Sees / receives | Owns or proposes in the rehearsal | Handoff / receiver |
|---|---|---|---|---|
| Restaurant server | W046 exact focal role | Party's joint move request, open bill reference, current table/seat plan, host confirmation, original kitchen destination acknowledgement | Proposes move, links original bill/ticket destination, verifies once-only delivery and bill lines | Host accepts reservation request; kitchen expediter reads back original ticket; server reviews served-item evidence. Actual transfer/receipt requires owner authorization. |
| Host | W046 authored collaborator; W048 Hotel front desk clerk analogy for availability and guest acceptance; W085 Event coordinator analogy for venue and capacity coordination | Private booking history, arrival times, capacity and both groups' decisions | Proposes provisional hold, reviews overlapping booking conflict, obtains explicit acceptance of suitable alternatives, confirms updated distinct reservations | Server accepts confirmed table and seating plan only. Guest contacts stay with reservation owner; no guessed consent. |
| Kitchen expediter | W046 authored collaborator; W047 Cook analogy for coordination and labeling of kitchen preparation, not an exact expediter mandate | In-progress original ticket, portion/seat identities and readiness, revised destination | Retains original ticket, proposes readback of exact revised destination before release | Server receives acknowledged destination and scoped completion evidence. No ability to reissue a ticket or bypass real kitchen controls is implied. |

The guests are fictional participants who provide consent evidence, not invented W roles. The other group's refusal/choice must be explicit. W047, W048 and W085 are verified upstream workflow refs, not exact role equivalents; their duties and permissions do not transfer. No role title, translation or proof label grants authority.

## Source-to-local decision mapping

Exact source W046: `kOA-Workflow_Code_snapshot.zip/data/roles/W046.json`, digest in REVIEW.md. The following source-native IDs are a mapping note; local step IDs are deliberately distinct. A source true guard requires reviewed fictional evidence here, not real permission. False guards still require proof and prerequisites.

| Source | Pattern | Actor | Local ID / fixture | Prerequisites | Guard / evidence |
|---|---|---|---|---|---|
| D01 | M01 | Restaurant server | step-01 / move_request | none | false; all eight consent, originally open bill, party/seats |
| D02 | M10 | Host | step-02 / provisional_booking, confirmed_bookings | D01 | false; table held, capacity, current separate confirmations; provisional hold invalidated by conflict |
| D03 | M17 | Kitchen expediter | step-03 / initial.ticket | D01 | false; original ticket with eight portion/seat IDs and ready/in-progress state |
| D04 | M29 | Restaurant server | step-04 / move_receipt, moved_bill, moved_ticket | D02, D03 | false; one bill and one original ticket revised to table twelve (or accepted alternative) |
| D05 | M26 | Kitchen expediter | step-05 / confirmed_readback | D04 | true; exact current table, ticket revision and seat acknowledgement before release |
| D06 | M53 | Restaurant server | step-06 / delivery_receipts, bill_review | D05 | true; each of eight portions served to one seat, lines unchanged, one open bill |
| before D04 | M23 | Host | interruption | overlapping booking detected | Separate confirmed tables for both bookings; hold until later group agrees to a suitable alternative and update both bookings. |

Source exception specifically asks the host to check both arrival times before moving the party. The fixture uses overlapping integer-minute reservation intervals and party capacity. The historical D02 provisional hold is retained as evidence but is no longer valid current completion while the affected booking is disputed; D01 and independent D03 remain complete and their original ticket and readiness evidence remain unchanged. After recovery, D02 has current confirmed evidence, D04–D06 can proceed. Nothing here changes a real booking or releases plates.

The scoped handoff model maps local `review-bookings` to D02/M10 plus M23, `confirm-destination` to D04/M29, `readback` to D05/M26. It consumes the correction fixture as a subset, without claiming independent execution of D01/D03 or actual delivery.

## Rehearsals and measurable outcomes

All people, organizations, object IDs, dates/minutes, contact placeholders, bill lines, receipts and events are fictional. No prices, payment data, guest identifiers or live facts. Integer minutes are fictional relative clock values. Each scenario carries a unique organization scope and independent reservation, service, kitchen and billing evidence.

| Scenario | Concrete trigger and interruption | Scoped recovery | Expected outcome / metric |
|---|---|---|---|
| original / willow-dining | Eight diners move from table 7; original eight-portion ticket in progress. Four-person later booking overlaps provisional table 12. | Host records the hold; later group accepts adequate table 15; first party confirms 12. Both current bookings revised separately. | Eight desserts at 12, one original open bill, one original ticket, no repeated line. Measure 0. |
| transfer / community-supper | Six members move from hall table 3; prepaid supper allocation ledger and original paper dessert routing card in progress. Later three-person group overlaps indoor table 8. | Later group accepts table 9, moving group confirms 8. Revise original routing card, not issue another. | Six desserts at 8, original prepaid service ledger remains open for allocation reconciliation, not a charge. Measure 0. |
| correction / lakeside-dining | Eight guests plan 7 → 12; five-person later booking refuses table 15 and retains table 12. Stale kitchen readback still says 12. | Explicit refusal recorded; moving group accepts table 14; host updates both bookings. D05 remains blocked until acknowledgement on original ticket revision 2 says 14. | Eight desserts at 14, original bill/ticket preserved, no misdelivery or duplicated lines. Measure 0; stale acknowledgement rejected, not a delivered ticket. |
| destination-handoff | Scoped subset of correction | Review booking acceptance, revised destination and corrected readback | Three local proof checkpoints, no separate delivery or charge |

**Source success measure:** Count of dessert tickets reissued or delivered to the old table after the move.

The fixture counts distinct ticket IDs in the union of post-move reissue events and old-table delivery receipts, so the same ticket is not counted twice. A destination revision of the original ticket is not a reissue. Negative checks introduce a reissue or wrong-table delivery and measure one while blocking the completion. This is a modeled success measure, not an operational claim or a rule that hides failed deliveries. The fictional ledger also verifies unique seats/portions/receipts, unchanged line IDs and quantities, same bill/ticket IDs, receipt ordering and one open bill.

### Local replay

From repository root:

```sh
python library/packs/role-w046/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w046/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w046/0.1.0/assembly.json
python library/packs/role-w046/0.1.0/check_assembly.py
```

1. Inspect `replay.json` → `scenarios[]` → `initial`, `move_request`, `evidence`, `interruption`. The original provisional hold and later claim overlap in time at the same table. D01/D03 are retained; D02 is provisional/disputed and D04–D06 are blocked. Before recovery both bill and ticket still point to old table, no desserts served.
2. Review the hold, explicit guest choices, capacities and both current confirmed booking revisions. Missing consent or a stale revision is unavailable evidence; same-table overlap is actual conflicting evidence. No silent change to either reservation. Compare the original kitchen ticket across the hold; its state remains unchanged.
3. Review the receipt and exact original bill/ticket at destination, then kitchen readback. For correction, `candidate_readback` is stale and rejected, `confirmed_readback` is current. D05/D06 cannot pass on the stale readback.
4. Inspect the unique per-seat delivery receipts, original bill review and ticket history; measure via `source_measure`. The executable checker verifies the declarative evidence, including multiple negative mutations; no owner command or effect is executed.

Native inspection, only if qualified by source owner: the supplied owner's `kOA-Workflow-Studio.html` can be opened locally, select **100 roles**, W046, Brief, then Rehearse the interruption before D04. Review the owner `docs/roles.md` and `docs/contract.md`; this pack does not implement Studio, import this fixture natively or claim source-owner replay qualification. Source labels and Orgo place references are pointers, not deployed routes.

## Privacy projection

Source boundary: **Share the table and seat numbers with service staff. Keep guest contact details in the reservation.**

| Owner/context | Private fields and evidence | Candidate service projection |
|---|---|---|
| Reservation | Guest contact placeholder, reservation ID, party ID, arrival/end minute, booking history, acceptance/refusal, capacity review | Current table number and seats only, after separate confirmation |
| Kitchen | Original ticket ID, portion readiness, bill link and acknowledgement/evidence receipts | Table and seat numbers for service only; scoped ticket evidence remains with owner |
| Billing/service | Bill ID/lines, party and move receipt, payment/settlement information (not collected), served evidence | Table and seat numbers only |
| Public / other contexts | All private data and links | None |

`project_service` returns a closed two-field candidate view (`table_number`, `seat_numbers`) only for the exact same organization/service scope and explicit reviewed, active fictional access. The supplied record may contain a fictional contact marker, but it is never projected. Wrong scope, inactive/absent review, wrong role, wrong destination or another organization's record yields no view. No real authorization, public release, shared identity or cross-Universe records. The stronger real grant/role and field policy must be established by owners.

## Reusable models and recipes

| Model | Dossiers | Scenarios | Functional boundary |
|---|---|---|---|
| capability | intake, review, revision | original, transfer, correction | Multi-actor seating/order continuity in a local service context |
| table-handoff | destination | destination-handoff | Reservation conflict and minimum destination/seat handoff; private booking and service roles remain bounded |

Dossiers are fictional/not_applicable, scope/question included. Unavailable acceptance, readiness or readback is not contradictory evidence; a same-table overlap, wrong revision or destination mismatch is a specific conflict. No external source record or factual assertion.

| Recipe | Local models / default | Relationship |
|---|---|---|
| focused | lab = capability (default) | Bounded multi-role lab, no relationship |
| review-context | lab = capability (default), handoff = table-handoff | handoff references lab; current confirmed table/seat reference with an owner-reviewed receipt boundary. No shared private source access. |

Both accept organization, territory and language parameters. English is the fixture language, not a language-based authority. Assembly reuses the same exact pack/overlay in willow-dining (focused) and community-supper (fuller) scopes, demonstrating independent contexts, not two deployed Worlds. Real context owners choose restaurant, event, hotel or community-service boundaries and manage lifecycle. Composition could later reference R045 customer service, R047 cook, R048 hotel front desk clerk or W085 event coordination when their independently reviewed models and owner contracts are available. These are proposed combinations, no sibling pack import or dependency and no publication, actual receipt, cross-Universe merge or shared reservation.

## Candidate ecosystem bindings

- `koa-workflow.role-rehearsal`: required design reference for each model, source W/M graph.
- `kontexte.mission-frames`: optional reference to observed shared-meal frame `repas-partage` (existing title “Le repas partagé”), analogy only, not created or adopted mission.
- `orgo.operational-work`: required handoff proposals for both models, scoped move/hold/acknowledgement work and receipt. Orgo owns Case/Task/effect lifecycle; no direct state write to Orgo, booking, kitchen or billing owner.
- `kor.mobile-projection`: optional design reference for fuller handoff to a future owner-filtered service-staff mobile projection. No separate inbox, native projection, cross-tenant access or role-derived grants. None required for the offline replay.
- `keyflow.parameter-forms`: not bound; a future local move-request form may be useful, but no additional form engine is necessary. No owner-adopted submission or effect contract.
- Actual reservation/point-of-sale/kitchen control and ticket delivery interfaces remain unknown. No competing engines, DaaT connection, IK adoption, owner-native links or actual permissions inferred.

See REVIEW.md for provenance, exact pins, test results and qualification gaps.
