# W071: Dock 4 replaces Dock 2

**Assignment R071 | role-w071@0.1.0 | Candidate design only**

## Capability and roles
The driver sees which booking is actually on the trip sheet and can catch a change that never reached dispatch. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Truck driver** (truck-driver): checkpoint proposals: Flag the two dock numbers against load L71 and request confirmation from dispatch.; Read back the load number, new dock and time to dispatch from the updated sheet.; Obtain the receiving clerk’s dated receipt and match its dock and load number to L71.. Receives prerequisite evidence for D05, D06. Source references: workflow:W071. No role title confers owner permissions.
- **Receiving clerk** (receiving-clerk): checkpoint proposals: Check the new dock assignment and appointment time against the receiving register.. Receives prerequisite evidence for D02. Source references: workflow:W071. No role title confers owner permissions.
- **Transport dispatcher** (transport-dispatcher): checkpoint proposals: Match the original Dock 2 reservation to the load and identify its reference.; Replace the old booking with the confirmed Dock 4 slot and issue one amended trip sheet.. Receives prerequisite evidence for D03, D04. Source references: workflow:W071, workflow:W074. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Truck driver | step-01 | Requires fictional review evidence; not permission | none |
| D02 | M38 | Receiving clerk | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M23 | Transport dispatcher | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M43 | Transport dispatcher | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M37 | Truck driver | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M53 | Truck driver | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M45, owner Truck driver: The mobile copy still shows Dock 2. Recovery: Refresh the trip from dispatch, retain earlier trip notes and verify the new booking again. Proof: One current trip sheet with the confirmed dock and time.

Source success measure: **Minutes from the driver’s query to a confirmed replacement dock and appointment.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A dock change arrives after departure. At a scheduled stop, the driver finds Dock 2 on the manifest and Dock 4 in a message. | Receiving signs for the shipment at Dock 4 and dispatch sees one completed booking under the original load number. |
| Alternative context | A delivery dock changes after a booking; reconcile offline arrival instructions. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The mobile projection remains on the old dock; flag it stale and withhold its use until corrected. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W071, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w071/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w071/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w071/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Handle the change at the scheduled stop. Keep movement instructions with the carrier and dock access details in the trip file.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `parcours-livraison` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
