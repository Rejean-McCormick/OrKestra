# W056: A quieter place for the morning brief

**Assignment R056 | role-w056@0.1.0 | Candidate design only**

## Capability and roles
The adviser can translate an individual request into a practical booking while keeping the explanation private. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Human resources adviser** (human-resources-adviser): checkpoint proposals: Ask what would help during the briefing and record the employee’s preferred setup.; Send only the agreed room features, time and duration to the coordinator.; Check the employee’s response and verify what colleagues can see on the calendar.. Receives prerequisite evidence for D03, D06. Source references: workflow:W056. No role title confers owner permissions.
- **Employee** (employee): checkpoint proposals: Review the proposed room request and agree on the wording and recipients.; Try the room during the brief and report privately whether it meets the request.. Receives prerequisite evidence for D02, D05. Source references: workflow:W056. No role title confers owner permissions.
- **Room coordinator** (room-coordinator): checkpoint proposals: Reserve a quiet room with a connection to the team briefing for the trial.. Receives prerequisite evidence for D04. Source references: workflow:W056. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Human resources adviser | step-01 | False; normal fixture evidence still required | none |
| D02 | M07 | Employee | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M14 | Human resources adviser | step-03 | Requires fictional review evidence; not permission | D02 |
| D04 | M10 | Room coordinator | step-04 | False; normal fixture evidence still required | D03 |
| D05 | M55 | Employee | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M54 | Human resources adviser | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M40, owner Human resources adviser: The calendar copied a private note. Recovery: Restrict the event, replace the copied note with the agreed title and follow up on any prior exposure. Proof: Clean team preview and a restricted incident record.

Source success measure: **Number of people outside the designated review group who can see the reason for the request.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | An employee asks privately for a quieter place to join the morning team briefing. | The employee confirms the trial arrangement works and the team calendar reveals only the room booking. |
| Alternative context | A private request for a quieter meeting location requires a scoped calendar change. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A shared calendar includes the private reason; hide the reason and keep only the permitted room change candidate. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W056, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w056/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w056/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w056/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Simulate coordination of a trial arrangement only. The employee reviews the wording before the adviser shares any scheduling request.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `photo-ou-pas` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
