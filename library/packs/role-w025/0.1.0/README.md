# W025: The afternoon clinic moves upstairs

**Assignment R025 | role-w025@0.1.0 | Candidate design only**

## Capability and roles
The administrator can bring room capacity and transport commitments together before a new time is announced. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Hospital administrator** (hospital-administrator): checkpoint proposals: List the six bookings, expected end times and the last van departure.; Match each room slot to a return seat and clear any overlapping times.; Check the six replies against the revised schedule before closing the room change.. Receives prerequisite evidence for D04, D06. Source references: workflow:W025. No role title confers owner permissions.
- **Room scheduler** (room-scheduler): checkpoint proposals: Reserve an upstairs room for the revised clinic window and confirm its capacity.. Receives prerequisite evidence for D02. Source references: workflow:W025. No role title confers owner permissions.
- **Transport coordinator** (transport-coordinator): checkpoint proposals: Compare return windows with the last van and reserve later seats where needed.. Receives prerequisite evidence for D03. Source references: workflow:W025. No role title confers owner permissions.
- **Booking clerk** (booking-clerk): checkpoint proposals: Send each person their revised room, time and pickup point and collect replies.. Receives prerequisite evidence for D05. Source references: workflow:W025. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M12 | Hospital administrator | step-01 | False; normal fixture evidence still required | none |
| D02 | M10 | Room scheduler | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M10 | Transport coordinator | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M30 | Hospital administrator | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M47 | Booking clerk | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M59 | Hospital administrator | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M04, owner Room scheduler: The room calendar uses a temporary alias. Recovery: Ask the floor desk to confirm the door label and correct the room reservation. Proof: Verified cross-reference for both room labels.

Source success measure: **Count bookings still missing either a room or a ride when the revised notices go out.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A delayed clinic needs a room for six bookings after its ground-floor reservation ends. The last community van leaves at 5 pm. | All six bookings have a confirmed room and return plan. Each affected person has received the change. |
| Alternative context | Six anonymous appointment slots move to another room; verify updated administrative notices. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A room alias conflicts with a different booking; retain unaffected slots and hold the ambiguous ones. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W025, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w025/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w025/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w025/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Share booking codes and time windows with transport. Keep individual contact details with the booking desk.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `salle-a-configurer` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
