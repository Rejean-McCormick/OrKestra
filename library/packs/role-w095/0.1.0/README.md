# W095: The help ticket changed desks

**Assignment R095 | role-w095@0.1.0 | Candidate design only**

## Capability and roles
A support technician can carry the failed task across a handoff and let the person who needs the schedule confirm the result. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **IT support technician** (it-support-technician): checkpoint proposals: Accept the ticket and tell the requester how to follow the same reference.; Restore the assigned printing service in the exercise and test the sample week.; Attach the requester’s confirmation and return a closure note on the original ticket.. Receives prerequisite evidence for D03, D04, D06. Source references: workflow:W095. No role title confers owner permissions.
- **Service desk agent** (service-desk-agent): checkpoint proposals: Record that viewing works and printing fails, then classify the request for print support.; Transfer the ticket with its prior checks and request acceptance by the new technician.. Receives prerequisite evidence for D02. Source references: workflow:W095. No role title confers owner permissions.
- **Staff member** (staff-member): checkpoint proposals: Print the same week from the usual desk and confirm the dates and page count.. Receives prerequisite evidence for D05. Source references: workflow:W095. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M02 | Service desk agent | step-01 | False; normal fixture evidence still required | none |
| D02 | M25 | Service desk agent | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M26 | IT support technician | step-03 | Requires fictional review evidence; not permission | D02 |
| D04 | M50 | IT support technician | step-04 | False; normal fixture evidence still required | D03 |
| D05 | M54 | Staff member | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M59 | IT support technician | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M04, owner IT support technician: Two printers share a display name. Recovery: Repeat the sample print at the correct destination and replace the trial note. Proof: The test record names the printer serving the requester’s room.

Source success measure: **Number of times the staff member must repeat the original problem after reassignment.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A staff member can open the room calendar but cannot print the weekly schedule. The service desk needs to hand the ticket to a second team. | The staff member prints the correct weekly schedule from the usual desk and receives the closure note under the original ticket number. |
| Alternative context | A support request moves between work areas; preserve the original correlation and new authorized assignment. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | Two devices have identical display names; require their distinct inventory references before proposing assistance. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W095, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w095/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w095/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w095/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use a sample schedule and a simulated support queue. Keep credentials, participant names and private meeting details out of the ticket.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `message-fragmente` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved.; kOA-Linux-Koali (koa-linux-koali.platform-admission): no direct dependency required for local rehearsal; owner contract unresolved.; kOA-Audit (koa-audit.private-audit): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
