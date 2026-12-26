# W058 — One absence before the parcel rush

Assignment R058 | role-w058@0.1.0 | Revised candidate design only; maintainer review required.

## Capability and work boundary

The team supervisor coordinates a bounded collaboration: update capacity after one absence, group two timed loads and deferrable parcels, obtain exact relief acceptance, allocate within confirmed hourly capacity, review departure scans, and hand off all remaining parcels to an accepting incoming shift. The personal reason for absence remains restricted. This is a fictional rehearsal of coordination, not an actual staffing, parcel, scheduling, warehouse or transport engine, employment advice or owner action. All parcel IDs, times, people, organizations, offers and scans are fictional.

| Actor | Verified W reference | Receives/sees | Owns or proposes locally | Accepts / handoff |
|---|---|---|---|---|
| Team supervisor | W058 exact focal actor | Available capacity, exact timed groups, relief acceptance, scan evidence, waiting set; only designated private absence evidence | Proposes capacity update, allocation, revised sequence and scan review; does not disclose personal reason | Dispatch lead confirms booked departure and supplies scan evidence; incoming supervisor accepts waiting set |
| Dispatch lead | W058 exact authored D02/M05 actor | Loads, deadlines, workload, deferred parcels; not absence reason | Groups inventory by booked time, provides collection confirmation and dated-hour scan receipts | Supervisor reviews timed groups and later actual departure evidence |
| Relief sorter | W058 exact authored D03/M13 actor | Specific station/time offer and assigned workload; no personnel explanation | Accepts or withdraws own coverage, versioned | Supervisor relies only on currently accepted coverage |
| Incoming supervisor | W058 exact authored D06/M27 actor | Counted waiting parcel IDs, relevant shift and station; no private reason | Accepts exact waiting set, names next shift/first station and accountable owner | Supervisor verifies handover receipt; no assumption of acceptance from label |

All material actors occur directly in W058. No separate focal W IDs invented. The W058 source related origin ksm-police-ops/D08 is only the source's historical actor-reference label; no operational guidance, World reuse or mandate inferred. Real application permissions, dispatch, workload and employment authority stay with their owners. No assignment authority by role label, translation, source place or fictional acceptance.

## Source decision coverage

kOA-Workflow_Code_snapshot.zip / data/roles/W058.json, SHA-256 acf0598256dfca83a9cadea2c9a5b524f5320466507332471d4e2022e861726d. The native IDs below map to local step IDs only. Actual native decision/pattern/actor/guard/prerequisite/source place are verified, not recreated.

| Source | Pattern | Actor | Local step and evidence (replay.json per scenario) | Guard review / prerequisite |
|---|---|---|---|---|
| D01 | M17 | Team supervisor | step-01 — revised base capacity per hour, unavailable position count | false; none; no private reason on board |
| D02 | M05 | Dispatch lead | step-02 — two exact timed loads and separate deferred IDs/count | false; D01; independent of relief acceptance |
| D03 | M13 | Relief sorter | step-03 — accepted station, hours, parcel capacity and version | true; D01; actual fictional acceptance not a role label |
| D04 | M11 | Team supervisor | step-04 — initial allocation, named load owners and separate waiting IDs | false; D02 and D03; each parcel exactly once; no unaccepted station/hour |
| D05 | M54 | Team supervisor | step-05 — on-time departure scans against revised plan, counted waiting parcels | true; D04 + explicit source exception recovery |
| D06 | M27 | Incoming supervisor | step-06 — accepted exact remaining set, count, shift, owner and first station | true; D05; no silent transfer |

Original interruption before D05: M29, Team supervisor, first van arrives early. Check with dispatch; keep booked departure if earlier pickup would leave part of first load behind. Proof: confirmed collection time and revised load sequence. The fixture calculates exact first-load parcels not ready at the requested early hour; revised plan prioritizes first load without exceeding any confirmed station/hour capacity, keeps booked departure, and preserves previous independent grouping and coverage evidence. The correction variant reopens affected D03/D04 when one relief hour is withdrawn while retaining independent D01/D02; no automatic replacement worker. Native IDs remain documentary.

Source success measure: **Number of parcels left without an assigned shift after the handover.** Count inventory IDs less actually scanned departures and exact, accepted incoming-shift parcel IDs. Before handover, measure unknown (null). A partial/rejected acceptance blocks local success; diagnostic set-difference test detects one missing parcel rather than reporting zero.

## Rehearsal and variants

Times are illustrative integer local hours for one fictional day. A sorting slot starting at h completes at h+1; fixed capacity counts per station/hour, no production staffing model. Parcels are unit-count fictional records, not real packages or tracking data.

| Scenario | Specific trigger / exception | Booked departures | Departed parcels | Waiting / accepted | Unassigned after handover |
|---|---|---|---:|---:|---:|
| original, fiction-a | Parcel depot absence, first van arrives 10:00; first load cannot be completed then | 11:00, 12:00 | 12 (7 + 5) | 4 / 4 | 0 |
| transfer, fiction-b | Community donation packing volunteer absence; different station capacities and collection windows, first vehicle arrives 09:00 | 10:00, 11:00 | 11 (6 + 5) | 3 / 3 | 0 |
| correction, fiction-c | Campus mailroom relief withdraws first hour after initial allocation; new acceptance for 10:00 and 11:00 only, early pickup at 10:00 | 11:00, 12:00 | 12 (6 + 6) | 5 / 5 | 0 |

In original, base capacity [3,3,3], relief adds 2 at 09:00 and 10:00; first load has 2 parcel IDs still incomplete at 10:00 after prioritization. Transfer base [2,3,2], relief adds 2 each slot (08:00–10:00); two parcels still incomplete at 09:00. Correction base [3,3,3], old accepted relief 09:00/10:00 superseded; new accepted 10:00/11:00, three first-load parcels not ready at 10:00. Confirm booked departure and exact revised allocation before considering scan evidence. All 12, 11 and 12 departed IDs are verified against both exact load manifests; waiting IDs are the inventory complement. No parcel disappears, duplicates or is counted as accepted by assignment intent alone.

### Local inspection

From repository root:

    python library/packs/role-w058/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w058/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w058/0.1.0/assembly.json

Read replay.json decision_mapping, source_exception and per-scenario initial/evidence/interruption/board_projection/expected_before/expected_after. Every evidence record is fictional and includes scope, case and actor. Per-hour rows identify station, owner and exact parcel IDs. D02 and D03 remain independent after D01 and D04 needs both. Before source recovery, D01–D04 retained and D05/D06 blocked. In correction, D01/D02 retained while D03/D04 must be reviewed against new accepted coverage; D05/D06 remain blocked. In all cases initial plan and revised plan are preserved with hashes and the dispatch-confirmed booked departure. D05 proves both scans and waiting complement, D06 exact acceptance.

The local checker is a fixed W058 proof verifier, not an optimizer, live board, scheduling engine or native executor. It rejects capacity overflow, double assignments, wrong station/owner, stale/withdrawn coverage, early/incomplete scan, inaccurate waiting count, refused/partial incoming acceptance, cross-scope evidence and private reason projection. Measure only after successful handover; explicit diagnostic checks find unassigned parcel IDs if an acceptance is incomplete.

Actual owner tooling: if authorized and qualified, kOA-Workflow docs/studio.md (English edition 1.2) instructs opening supplied kOA-Workflow-Studio.html in a recent desktop browser, selecting 100 roles, searching W058, opening Brief/Open and Rehearse the interruption (R1 before D05). Review sample evidence, source guard and History using fictional data only. No owner-native run or qualified conversion executed here; no invented adapter or native workflow.

## Privacy projection

| Field | Restricted absence record | Shift board / scoped dispatch | Incoming shift |
|---|---|---|---|
| Personal reason, restricted record scope/reader list | Designated fictional supervisor only | Never | Never |
| Available base/relief station capacity and absence position count | Not required to reveal reason | Approved workload capacity; board does not include personal reason | Only relevant workload |
| Load manifests, booked hour, assigned owner and per-slot allocation | No private record linkage | Scoped work records; board exposes named load owner/IDs and workload | Only relevant workload/receipt |
| Scans and waiting parcel IDs/count | Not private absence evidence | Scoped departure/remaining proof | Exact waiting set and receipt |
| Incoming shift, owner, first station and accepted count | No shared private record | Authorized handover projection | Exact scoped acceptance |

No public release authorized. The board_projection is an explicitly allowed fixture projection, not a real policy or permission. Personal reason and absence metadata never go to a cross-context inbox or generic public board. The checker verifies only fixture scope and field equality; app-local policy, actual membership, real identity, retention, station safety, staffing authority and receipt integrity remain owner responsibilities.

## Models, recipes and reuse

| Model | Recipe | Candidate keys / default | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-role morning coordination and incoming receipt with private absence reason isolated |
| capability | review-context | lab (default), review | Independent context instances of same model, typed references edge only for separately authorized workload/handover receipt, never private personnel evidence |

Both recipes accept organization, territory, language. composition.json pins focused for fictional parcel depot. assembly.json uses exact pack and sidecar digests for fiction-a depot and independent fiction-b donation distribution. Real Worlds should follow actual operational, depot and shift ownership; one role does not imply one World. An incoming work context may be distinct from outgoing shift and private personnel workspace. Explicitly reviewed scope-limited receipt is a proposal only. Candidate reuse with W051 administrative scheduling, W055 payroll correction only where independently authorized, W056 confidential coordination and W057 collective roster question; do not share personnel reasons, roster details or grant associated permissions. No sibling dependency, cross-Universe edge or merged record.

## Owner binding selection

- kOA-Workflow koa-workflow.role-rehearsal: required documentary source reference preserving exact W058 native decision/pattern IDs; no Studio duplication or adopted converter.
- Kontexte kontexte.mission-frames: optional existing horaires-contradictoires (Le calendrier des groupes) planning analogy only, not an adopted shift mission or staffing rule.
- Orgo orgo.operational-work: required handoff proposal for work assignments, scope-specific load and waiting receipts. Orgo owns case/task/effect; actual supported capacity, dispatch scan/roster and handover interfaces, versions, grants and receipts unadopted. Both assembly scopes correctly blocked.
- Kor kor.mobile-projection: optional dependent handoff proposal because D03 source place names Kor shift offer. Captured Kor 0.7.0 README and owner rules specify owner-filtered authorized surfaces, owner domain authority and fail-closed behavior; kor.surface/1.2 capability description is not a qualified R058 offer/acceptance interface. No transport or success inferred from delivery, no cross-tenant inbox. Actual projection and owner binding unresolved.
- KeyFlow keyflow.parameter-forms: inspected but not selected; fixed scoped workload proof does not need a form engine. A future local form requires pinned owner definition and explicit scope. Other owners are not required; no DaaT/IK activation, global identity, native World creation or direct state write.

See REVIEW.md for verified evidence and test results; changes.json lists exact checkpoint/revision hashes. This revised candidate is not an admitted immutable version; maintainer approval required.
