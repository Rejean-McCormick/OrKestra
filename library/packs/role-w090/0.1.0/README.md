# W090: Practice moves to the east field

**Assignment R090 | role-w090@0.1.0 | Candidate design only**

## Capability and roles
The coach knows a family’s agreement to one practice time may not cover a later session at a different field. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Sports coach** (sports-coach): checkpoint proposals: Suspend the old practice notice and mark existing attendance replies for a new check.; Match the field booking and staff replies before replacing the west-field plan.; Ask each family to accept or decline the new arrangements in a private reply.; Compare arrivals with current confirmations and resolve any gap with the family privately.. Receives prerequisite evidence for D04, D05, D07. Source references: workflow:W090. No role title confers owner permissions.
- **Field scheduler** (field-scheduler): checkpoint proposals: Confirm the later booking and the meeting point at the east gate.. Receives prerequisite evidence for D02. Source references: workflow:W090. No role title confers owner permissions.
- **Assistant coach** (assistant-coach): checkpoint proposals: Check that the assigned adults can stay for the full proposed hour.; Record actual arrivals on the private attendance sheet at the east gate.. Receives prerequisite evidence for D03, D06. Source references: workflow:W090. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M39 | Sports coach | step-01 | False; normal fixture evidence still required | none |
| D02 | M10 | Field scheduler | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M13 | Assistant coach | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M43 | Sports coach | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M07 | Sports coach | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M17 | Assistant coach | step-06 | False; normal fixture evidence still required | D05 |
| D07 | M23 | Sports coach | step-07 | Requires fictional review evidence; not permission | D06 |

Original exception before D05 (step-05), pattern M42, owner Sports coach: The team calendar still says west. Recovery: Remove the stale occurrence and send a replacement linked to the later reservation. Proof: Saturday shows east and the following week keeps its own booking.

Source success measure: **Number of old attendance replies that carried over without fresh confirmation.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The west field closes before Saturday’s youth practice. The east field is available an hour later, after some families planned to leave. | Each participating family confirms the new time and location. The coach checks attendance against the revised replies at the east field. |
| Alternative context | A practice session moves to another field; reconcile schedule and participant notice. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The saved calendar is stale; publish only a candidate correction after owner review. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W090, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w090/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w090/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w090/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Keep family replies, travel plans and attendance private in this fictional team. Share only the confirmed venue and time with the team.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `horaires-contradictoires` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Akor (akor.collaborative-mission): no direct dependency required for local rehearsal; owner contract unresolved.; Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
