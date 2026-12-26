# R085 — Event coordinator: The quartet moves indoors

Version 0.1.0, **candidate_design_only**. All event names, venues, capacities, timestamps, receipts and outcomes in this laboratory are fictional. This pack is a reusable composition boundary, not a native World, venue booking application, mailing service, publication authority or workflow executor.

## Capability and role boundaries

The focal coordinator receives aggregate attendance/access requirements, a hall offer and performer layout confirmation; sees only the scoped move plan, public notice draft, sign locations and opaque receipt; proposes an agreed schedule and staffing posts after both owners confirm; reviews consistency and the final visitor walk/check-in. The coordinator owns the local draft and its review record, not the hall calendar, performers' decisions, ticket roster, civic publication or Orgo Task. The exact accepting owner must recheck authorization at every real handoff.

| Role | Verified references and nature | Local contribution and receiving boundary |
|---|---|---|
| Event coordinator | W085 exact focal role | D01, D04, D05, D07; proposes move and checks route; hall, performer, communications and work owners separately accept their effects. |
| Hall attendant | W085 exact source actor; W069 building superintendent analogy, not equivalent mandate | D02: supplies room/time/entrance/capacity approval candidate to coordinator; calendar owner retains actual reservation. |
| Quartet leader | W085 exact source actor; W084 artist analogy | D03: checks performer layout/time and passes confirmation candidate; actual performer representative decides. |
| Courtyard greeter | W085 exact source actor; W052 receptionist analogy | D06 and M41: places sign and reports obsolete-arrow recovery candidate; route/site owner accepts. |
| Hall contact | W085 D04 named post, not a separate source decision; W052 analogy | Receives arrival information at agreed door; no invented decision or reassignment. |
| Booking service steward | W082 newsletter correction scope analogy; no exact W085 title or upstream grant | Retains roster and individual details; returns same-event opaque receipt or refusal; coordinator can review receipt, cannot send from this pack. |
| Notice reviewer | W082 exact source focal title News editor is editorial analogy only; W085 M47/M54 design refs | Separate notice-review context compares public fields and receipt; cannot perform editorial or booking authority. |

All role titles are functional labels for rehearsals, not identity claims or ACLs. Closest analogies require domain/owner review; the source actor names are retained in mapping, not assigned new W identifiers.

## Models and recipes

| Recipe | Local model(s) | Default | Purpose |
|---|---|---|---|
| focused | capability | lab | Multi-actor relocation rehearsal with all source decisions; no separate native role World. |
| review-context | capability + notice-review | lab | Independent communications review boundary receives only authorized candidate public fields and a scope-specific receipt reference. Reference relation is design-only, not a cross-Universe grant. |

Both take organization, territory and language parameters; English initial content can be locally inspected offline. Local field IDs and enum meanings stay stable across translations; no permission by translation. A concert festival or municipal culture World could compose the first model with its venue operations and public communications Worlds; a separate library organization could reuse the same recipe without shared history, roster or identity. Possible future references: R084 (performer coordination), R082 (correction continuity), R069 (facility notices), R052 (visitor reception). These are only proposals; this assignment neither imports nor requalifies siblings. Native World boundaries remain with Worlds Manager and the release owner. Real notice publishing, receipt dispatch, booking, and task assignment remain within their respective owners.

## Exact W085 decision coverage

Source: data/roles/W085.json in kOA-Workflow_Code_snapshot.zip, 1.2.1, SHA-256 76411b3fcf4feff8d1f4ae12c3eb35a913db9b730c67cce354ebebaf175a89ca. The mapping table and replay decision_mapping use original D/M IDs as reference labels; step IDs are local, not native IDs.

| Native decision | Pattern | Actor | Local step / replay evidence | Source guard and local review |
|---|---|---|---|---|
| D01 | M06 | Event coordinator | step-01 | false; setup + performance + departure within hour, capacity and aggregate access needs fit |
| D02 | M10 | Hall attendant | step-02 | true; exact event, room, entrance, capacity and confirmation |
| D03 | M13 | Quartet leader | step-03 | true; exact scope/door/time, four players and stands fit, confirmation |
| D04 | M29 | Event coordinator | step-04 | true; both independent confirmations, matched references, agreed start, two posts |
| D05 | M47 | Event coordinator | step-05 | false; page and original event's message match; scoped receipt candidate |
| D06 | M19 | Courtyard greeter | step-06 | false; two sign positions and same destination, no stale arrow |
| D07 | M54 | Event coordinator | step-07 | true; visitor route and performer arrival at same door after both branches |
| Before D07 | M41 | Courtyard greeter | interruption/replacement | source exception: cover obsolete arrow, station greeter at turn, event-specific visible relocation notice |

D01 splits into D02 and D03; D04 needs both. D05 and D06 are independently reviewable; D07 needs both. Source guard=false does not waive evidence or actual authorization. In the original M41 rehearsal D06 placement evidence survives as history, but the current route evidence is invalidated until the old arrow is covered; D05 remains complete. The correction variant instead voids D05 alone, retaining signs. The transfer/correction variants adapt the pattern graph; they are not new native W records. The Kontexte neutral frame spectacle-imprevu is present in the verified INDEX_TRAMES_EXISTANTES.md (and neutral catalogue pin in source-verification.json); analogy only, not an existing operational mission or World.

## Local rehearsals and expected results

| Fixture | Trigger and objective | Evidence and exception | Expected local measure |
|---|---|---|---|
| original | Courtyard quartet relocated to Hall A, East door; 38 audience, four players/stands, 10+40+10 minute plan | Both venue and performer confirmations; digital notice matches; alley poster old arrow must be covered and greeter at turn | 16 minutes |
| transfer | Library garden reading moves to Reading Room B, Ramp entrance; 16 attendees, three readers, 8+30+7 minute plan | Separate library scope; garden board points at stairs, event-specific ramp notice and covered-walkway greeter restore route | 19 minutes |
| correction | Matinee moves to Studio C, North door; 24 attendees, 15+30+10 minute plan | Booking steward rejects another event's receipt; approved-in-fixture signs remain, replace only wrong notice receipt with correct event/revision | 24 minutes |
| receipt-only | Separate reviewer receives mismatched notice receipt | Deny different event or revision; same-scope replacement verified without contacts | 6 minutes from receipt-review candidate arrival (auxiliary) |

The precise W085 success measure is **Minutes between confirmation of the new room and verification of the last sign or message.** The first three compute max(message verified_at, sign verified_at) minus room-confirmation at, after recovery if applicable. The final walk or late check-in cannot extend this measure. All timestamps are synthetic and timezone-explicit. No safety/capacity certification is inferred from the numerical checks; actual access and venue suitability belong to venue/performer owners.

The explicit replay is inspectable in replay.json. Review before/after status, fixture-only records, expected candidate projection and required recovery; run the checker rather than assuming a fictional approval. It rejects incompatible duration, capacity, access, layout, missing guards, mismatched context, stale replacement, leaked private fields, wrong door, and cross-scope proofs. This is a set of fixed data assertions, not a replacement Studio or generic workflow runtime.

## Privacy projection and scope

| Custody | Permitted candidate projection | Not included |
|---|---|---|
| Booking service | Event-scoped receipt token/revision and verification status to an authorized reviewer only | Holder names, contact details, identifiers, tickets, individual access requests and recipient lists remain in booking system; not even synthetic contact values supplied. |
| Venue and performer | Aggregate counts and scoped confirmation refs for coordinator | Actual room calendar, private performer records, staff contact and internal policy stay with owner. |
| Public candidate | Only event, room, address, door, start, only after D04's two valid confirmations | Internal confirmation refs, private access details, recipient scope/receipt metadata and roster. Candidate is never actually released. |
| Independent review context | Separately authorized projection and opaque receipt reference, exact event/revision | No shared private data or authority from role reuse. Different contexts and IDs reject copied proof. |

Missing receipt is unavailable evidence, while a contradictory event/door is conflicting evidence; neither implies a holder should be contacted or consent inferred. Fictional dossiers are not_applicable freshness with null review dates and no public-source candidates. Source records are reference-only; no real venue claims or facts from archive.

## Owner references and unresolved handoffs

- Required Workflow reference (native W/M, 1.2.1) and Kontexte reference (neutral frame index). Source pins are design metadata only.
- Required Orgo proposal: operational Case/Task/move-plan review; contract specifies organization-scoped work and immutable workflow versions, effects through owner service/outbox/receipt; no adopted native request profile, resolver, authorization or qualification here. Notice-review also needs a scoped Orgo review proposal; does not confer mailing or booking authority.
- Optional Konnaxion civic-context proposal only if a public/community calendar owner accepts the candidate; no finalized civic decisions, native publication or ticket API asserted. Requires explicit owner contract and receipt; current dependency blocked.
- KeyFlow local preview is optional in concept but omitted: three recipe parameters and small fixture data suffice, no imported form required. Iconik omitted: plain textual directions avoid external image generation/asset ownership. Kor/source station names are mapping metadata, not navigation endpoints. No DaaT or IK connection, global policy, or replicated workflow engine.
- Booking provider/venue/performer owners and public page owner are unresolved, no supported interface or rights evidenced. Konfid/local authorities must recheck scoped identity and grants; owner adoption/versions, exact operations, policy, receipt schema, idempotency and qualification remain necessary. No automatic cross-World access.

## Reproducible local checks

From OrKestra root:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/role-w085/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w085/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w085/0.1.0/assembly.json

Composition selects the fuller recipe at an exact byte pin; assembly evaluates two independent organization scopes (focused and review-context) with exact pack and overlay hashes. Required handoffs must remain blocked with no permission, native import or effect. No default rights inheritance.

For an authorized copy of the captured owner Workflow Studio, open kOA-Workflow-Studio.html offline and select role W085 from 100 roles (or append #W085/D01). Review the original interruption at D07 and actor/guard evidence using the owner's own controls. Owner docs/contract.md documents role replay, manual guard confirmations, session import and retained unrelated branches; this fixture is not a koa.workflow/1.0 session and must not be imported as one. Owner tooling has not been executed or qualified in this assignment. Native installation, source license and owner workflow acceptance require separate owner review.
