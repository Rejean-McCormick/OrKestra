# W051: Two agendas for the same Tuesday

**Assignment R051 | role-w051@0.1.0 | Candidate design only**

## Capability and roles
The assistant can trace edits from different contributors and update the invitation people already saved. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Administrative assistant** (administrative-assistant): checkpoint proposals: Find the Tuesday event and the last agenda the committee approved.; Merge the vote and guest slot into a draft linked to both Tuesday versions.; Update the existing event with the new date, room and approved agenda link.; Open the invitation as an attendee and check the date, room and both agenda items.. Receives prerequisite evidence for D03, D05, D06. Source references: workflow:W051. No role title confers owner permissions.
- **Room coordinator** (room-coordinator): checkpoint proposals: Reserve a room for the new time and release the Tuesday booking.. Receives prerequisite evidence for D02. Source references: workflow:W051. No role title confers owner permissions.
- **Committee chair** (committee-chair): checkpoint proposals: Check the room, timing and order of business and approve the final copy.. Receives prerequisite evidence for D04. Source references: workflow:W051. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M04 | Administrative assistant | step-01 | False; normal fixture evidence still required | none |
| D02 | M10 | Room coordinator | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M30 | Administrative assistant | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M35 | Committee chair | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M47 | Administrative assistant | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M54 | Administrative assistant | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M34, owner Committee chair: The speaker and vote overlap. Recovery: Move the vote to an agreed open slot and return the revised agenda for approval. Proof: Revised running order with distinct time slots.

Source success measure: **Count of active invitations or links still pointing to Tuesday after the update.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A committee moves its meeting to Thursday. One Tuesday agenda includes a vote and another adds a guest speaker. | The Thursday invitation opens one approved agenda with the vote, the speaker and the correct room. |
| Alternative context | Two versions of a volunteer meeting agenda circulate; reconcile the speaking and decision windows. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A later item overlaps a confirmed slot; propose revision without overriding the accepted item. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W051, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w051/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w051/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w051/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Put the approved agenda in the invitation. Keep draft comments and the chair’s private notes in the committee workspace.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `horaires-contradictoires` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
