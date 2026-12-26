# R048 — Hotel front desk clerk: A room with the right clearances

`role-w048@0.1.0` · Candidate design only · Offline fictional rehearsal

## Role-centered work capability

The front desk clerk can compare a guest's actual requested features for this stay with a room that has been inspected in person. The reusable capability preserves the guest's decision and privacy while coordinating available rooms, a current side-specific clearance measurement, an authorized recovery choice and one matching assignment/key receipt. It is a record rehearsal only: no physical furnishing work, room inventory, building compliance or booking/key application is implemented. The fictional clearance values below are **guest-specific requested measurements**, not accessibility standards, safety advice or universal suitability thresholds.

| Role | Verified W refs and authority caveat | Sees / receives | Owns or proposes in rehearsal | Acceptance / handoff |
|---|---|---|---|---|
| Hotel front desk clerk | W048 exact focal role | Private guest request, stay dates, room availability, current layout inspection, guest decision | Proposes feature request, candidate room, viewing, acceptance record and single reassignment/key receipt | Housekeeping receives requested features; guest decides on exact inspected room; actual reservation and key owners must authorize and issue any real changes. |
| Housekeeping lead | W048 authored collaborator; W049 Cleaner analogy for turnover and requested clear area (building attendant owns key); W064 Site inspector analogy for revised evidence; W069 Building superintendent analogy for room/access verification | Requested side, amount and features only; scoped room inspection reference and layout revision, authorized decision if any | Proposes in-person measurement, room-ready note, hold after layout change, obtains fictional owner authorization for removal of unused rollaway or requests another room inspection | Front desk accepts current inspection proof, not authority for guest consent or key issuance. No actual furniture, room or key action. |

The guest is a fictional subject with explicit decision evidence, not an invented upstream role. Property/booking/key owners remain external authorities represented only by scoped fictional records; no real identity, credential or grant. W049/W064/W069 are verified analogies, not exact Housekeeping lead workflows or transferable mandates.

## Source-to-local decision coverage

Verified source: `kOA-Workflow_Code_snapshot.zip/data/roles/W048.json`. Source-native IDs are mapping notes only. Source true guards require reviewed scoped fictional evidence, not native permissions; guard false still requires actual fictional prerequisites/proof.

| W048 | Pattern | Actor | Local step / fixture ref | Source prerequisites | Source guard / proof |
|---|---|---|---|---|---|
| D01 | M01 | Hotel front desk clerk | step-01 / request | none | false; private guest-confirmed requested side, clearance and features for stay |
| D02 | M06 | Hotel front desk clerk | step-02 / initial_candidate | D01 | false; candidate availability for complete stay, expected layout |
| D03 | M17 | Housekeeping lead | step-03 / initial_measurement, interruption.current_measurement | D02 | true; in-person side-specific measurement, fictional arrival date and relative minute, current layout revision and room-ready note |
| D04 | M07 | Hotel front desk clerk | step-04 / current_offer, guest_decision | D03 | true; exact current measurement shown, viewing offered/completed in fixture, explicit guest acceptance |
| D05 | M49 | Hotel front desk clerk | step-05 / final_assignments, key_receipts | D04 | true; one active assignment and one matching room/assignment receipt only |
| Before D04 | M42 | Housekeeping lead | interruption | changed layout | Rollaway changes measured space; remove unused rollaway only if authorized and measure again, or request another room inspection. Evidence: updated room layout with verified clearance. |

The source's graph is sequential. Original D01/D02/D03 work is retained as history during the interruption, but the old measurement is no longer eligible for a new room offer after the layout changes. D04/D05 remain blocked. If the selected room changes, current full-stay availability and its independent inspection must both be verified; prior room records are not rewritten. No unrelated stay is changed. The scoped inspection model's `inspect-current-layout` maps to D03/M17 plus M42, `review-guest-decision` maps to D04/M07; consumes the correction subset without a separate stay/key action.

## Rehearsal scenarios and measure

All organizations, inspection dates/stay day indices, guest IDs, room numbers, measures, relative minutes, decisions, clearance values and receipts are fictional. No personal explanation or credential. Time is relative to fictional arrival minute 0; stay dates are modeled as start/end day indices with checkout boundary exclusive. “Suitable” here means **matches this guest's fictional request and is accepted by that guest**, not certification of physical accessibility. No actual property or mobility assessment is made.

| Scenario | Trigger / interruption | Recovery | Expected fictional outcome |
|---|---|---|---|
| original / willow-hotel | Booked room 101 unavailable. Guest requests 92 cm on left side. Candidate 112 for full stay has measured 104 cm; rollaway reduces it to 67 cm. | Explicit fictional property authorization records unused rollaway, new layout revision and remeasurement at 102 cm. Viewing and guest acceptance of exact room 112. | Acceptance at minute 18, one active assignment to 112 and matching receipt. |
| transfer / campus-residence | Multi-day visiting residence stay, requested right side 105 cm and bedside outlet. Candidate 206 changes when the rollaway is needed for another booking. Another candidate has partial-stay availability only. | Owner denies removal; no removal record. Reject partial-stay candidate, inspect full-stay alternative 207 on correct side with requested feature; guest accepts exact inspection. | Acceptance at minute 27, one active assignment to 207 and receipt. |
| correction / harbor-lodge | Booked room 301 unavailable; initial room 312 changes when rollaway introduced. Guest requests left side 88 cm. | Authorized unused-rollaway recovery and fresh measurement meets numerical request, but guest declines after viewing. Record explicit refusal and inspect different full-stay room 314; fresh guest acceptance, never reuse prior evidence/consent. | Acceptance at minute 34, only room 314 assigned and matching receipt. |
| layout-handoff | Scoped subset of correction | Current alternate layout evidence and guest acceptance after refusal | Two local checkpoints, no separate stay or key issuance. |

**Source success measure: Minutes from arrival to the guest's acceptance of a suitable room.**

Computed only from an accepted current decision and arrival minute: 18, 27, 34 in the three positive fictional cases. Before recovery, or if the guest refuses/confirmation is missing, the measure is null (not zero). A failed key receipt does not erase a completed guest acceptance; the stay/key checkpoint is still blocked. These are synthetic elapsed times, not real service timings or universal targets.

### Reproduce the interruption and recovery

From repository root:

```sh
python library/packs/role-w048/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w048/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w048/0.1.0/assembly.json
python library/packs/role-w048/0.1.0/check_assembly.py
```

1. Inspect replay.json: initial.booking, request, initial_candidate, initial_measurement, evidence. Guest confirmation, candidate room availability for full stay, measured requested side/unit/feature and dated-in-fixture layout revision must match. The booked original room is unavailable/inactive, with no key receipt.
2. Inspect interruption.layout_change (new revision, presence of rollaway, reduced space). D01–D03 historical evidence stays intact; no current acceptance/assignment. If owner authorizes unused rollaway removal, exact scoped fictional authorization, removal record and new revision/measurement are required. If denied, no removal; inspect an alternative for entire stay.
3. For correction, inspect refused_inventory/refused_offer/refused_decision. Sufficient measured clearance does not equal consent. Current offer must use different room and current measurement/inventory revisions, following refusal. Show the exact measurement and record viewing plus guest's accepted decision.
4. Compare final_assignments/key_receipts. Booked unavailable room remains inactive; exactly one new active room assignment and exactly one matching receipt after acceptance, no credential value. Negative tests include wrong side/unit/revision, insufficient measurement, not-ready status, partial stay, absent authorization, refused or wrong guest decision, old-room/early/duplicate key, credential injection and scope/guard mismatch.
5. Observe `minutes_to_acceptance` separately from final key completion. This checker verifies local evidence records only; it does not update an inventory, change a room, move furniture, authenticate a guest, control access or send messages.

Native inspection if qualified: open owner `kOA-Workflow-Studio.html` from supplied source archive, select **100 roles**, W048, Brief and Rehearse M42 before D04. Consult owner `docs/roles.md` and `docs/contract.md`. No native owner replay, API or import qualification performed in this pack.

## Privacy and field projection

Source privacy boundary: Ask which features matter for this stay. Keep the guest's explanation in a private conversation and share only the requested features.

| Boundary | Kept private / owner-scoped | Candidate shared fields |
|---|---|---|
| Intake | Guest ID/contact, explanation, private notes, request/stay ID, acceptance/refusal | Requested side, guest-requested clearance value, requested features |
| Room inspection | Property room identity, measurement revision/receipt and authorization record | Above requested features; separate scoped measurement proof for front desk, not public |
| Booking/key desk | Guest identity, stay dates, assignments, decision and key receipt details; no actual key secret | No public or shared credential/assignment record |
| Public and other organizations | All private data | None |

`project_features` returns exactly three fields (`requested_side`, `clearance_cm`, `requested_features`) for the exact same organization/inspection scope, active reviewed fictional access with matching request ID, and current request values. Wrong scope, role, review, altered features or another organization yields no projection. Role and marker do not grant actual access. No publishing, no record of private medical details, no global identity or shared sensitive data. Owner-local policy and identity enforcement must be qualified separately.

## Models, dossiers and recipes

| Model | Dossiers | Scenarios | Functional boundary |
|---|---|---|---|
| capability | intake, review, revision | original, transfer, correction | Multi-actor guest room/inspection/acceptance coordination and single matching receipt |
| inspection-handoff | layout-review | layout-handoff | Separate feature projection and current inspected layout/decision reference, no private explanation or key controls |

Four dossiers are fictional/not_applicable and pose scoped questions. Missing measurement/authorization/decision is unavailable evidence, not consent; a stale layout, wrong side, insufficient clearance or unavailable date range is a specific conflict.

| Recipe | Selected local models / default | Typed relation |
|---|---|---|
| focused | lab = capability (default) | No relation; bounded multi-role rehearsal |
| review-context | lab = capability (default), review = inspection-handoff | review references lab; proposed exact scope-limited feature/inspection and decision receipt boundary, no private explanation or key data. |

Both carry organization, territory and language parameters; English fixture, no authority by translation. Composition previews focused; assembly reuses exact pinned pack and overlay in willow-hotel and campus-residence independent scopes. Real hotel, residence or accommodation service contexts must establish their own property/guest boundaries; not a native World per role. Future environment could consider R049/W049 cleaner for turnover, R046/W046 service context, R045/W045 private intake/response, W069 building coordination or W085 venue coordination after separate review. These are candidate combinations only, no sibling dependency or import, publication or shared private record.

## Candidate owner bindings and limits

- `koa-workflow.role-rehearsal`: required source references for both models; no Workflow Studio replacement.
- `kontexte.mission-frames`: optional existing frame `maquette-accessible` (inclusive model) as analogy for observing requested features; not an accessibility guarantee or adopted mission.
- `orgo.operational-work`: required handoff proposals for both models, scoped arrival/inspection/reassignment task and receipt review; Orgo owns work, tasks/effects, not automatically room assignment or physical keys. No direct state writes.
- `konfid.policy-binding`: required design reference for separate inspection model; app-local enforcement, no universal grants. Captured production transport SPEC_DECISION_REQUIRED, not an adopted bridge.
- `keyflow.parameter-forms`: omitted; possible future local field preview, not necessary to exercise scope and measurements. No independent form engine.
- No verified hotel property management, key issuance, clearance/room inspection or guest-consent interface contract is supplied. Actual removal authorization, current layout facts, booking availability, key/access control and guest decision must be verified by respective owners. No native access, operational deployment, DaaT or IK adoption implied.

See REVIEW.md for verified evidence, exact pins, actual tests and unresolved qualification.
