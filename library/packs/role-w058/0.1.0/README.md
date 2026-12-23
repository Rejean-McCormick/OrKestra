# W058: One absence before the parcel rush

**Assignment R058 | role-w058@0.1.0 | Candidate design only**

## Capability and roles
The supervisor can weigh collection times against actual sorting capacity and protect the next shift from an invisible backlog. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Team supervisor** (team-supervisor): checkpoint proposals: Update the available sorting positions and record the gap before the next shift.; Assign both van loads within confirmed coverage and label the deferred parcels.; Check both departure scans and count parcels still waiting at shift change.. Receives prerequisite evidence for D04, D05. Source references: workflow:W058. No role title confers owner permissions.
- **Dispatch lead** (dispatch-lead): checkpoint proposals: Group the parcels by van departure and identify what can wait until the afternoon.. Receives prerequisite evidence for D02. Source references: workflow:W058. No role title confers owner permissions.
- **Relief sorter** (relief-sorter): checkpoint proposals: Confirm which sorting station and hours the relief shift can cover.. Receives prerequisite evidence for D03. Source references: workflow:W058. No role title confers owner permissions.
- **Incoming supervisor** (incoming-supervisor): checkpoint proposals: Accept the waiting list and assign its first sorting position.. Receives prerequisite evidence for D06. Source references: workflow:W058. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M17 | Team supervisor | step-01 | False; normal fixture evidence still required | none |
| D02 | M05 | Dispatch lead | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M13 | Relief sorter | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M11 | Team supervisor | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M54 | Team supervisor | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M27 | Incoming supervisor | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M29, owner Team supervisor: The first van arrives early. Recovery: Keep the booked departure if the earlier pickup would leave part of the first load behind. Proof: Confirmed collection time and revised load sequence.

Source success measure: **Number of parcels left without an assigned shift after the handover.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A sorter calls out before a busy shift. Two collection vans are due before the afternoon team arrives. | The first two van loads leave on schedule and the incoming team accepts the remaining sorting work. |
| Alternative context | One volunteer absence changes a planned packing shift; reconcile accepting roles before the rush. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The delivery arrives ahead of the revised schedule; preserve accepted shifts and escalate the uncovered interval. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W058, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w058/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w058/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w058/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Share assignments and workload on the shift board. Keep the personal reason for an absence off the board.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `horaires-contradictoires` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
