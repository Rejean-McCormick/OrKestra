# W038: Cedar Room on the listing, Studio 3 at the door

**Assignment R038 | role-w038@0.1.0 | Candidate design only**

## Capability and roles
The firefighter visiting the venue can show the host exactly where a first-time workshop attendee loses the trail. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Firefighter** (firefighter): checkpoint proposals: Record the calendar’s Cedar Room label and the door’s Studio 3 sign on the visit sheet.; Link the mismatch to the calendar entry and agree on a review date with the host.; Compare the walkthrough with the sign and ask the host to confirm the fix before closing.. Receives prerequisite evidence for D03, D06. Source references: workflow:W038. No role title confers owner permissions.
- **Centre manager** (centre-manager): checkpoint proposals: Check the booking record and confirm the current name for the workshop room.; Update the workshop listing to Studio 3 and send the revised public link to the visitor team.. Receives prerequisite evidence for D02, D04. Source references: workflow:W038. No role title confers owner permissions.
- **Volunteer** (volunteer): checkpoint proposals: Start at reception and follow the revised listing, recording any wrong-room stops.. Receives prerequisite evidence for D05. Source references: workflow:W038. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M17 | Firefighter | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Centre manager | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M22 | Firefighter | step-03 | False; normal fixture evidence still required | D02 |
| D04 | M42 | Centre manager | step-04 | Requires fictional review evidence; not permission | D03 |
| D05 | M19 | Volunteer | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M59 | Firefighter | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M50, owner Centre manager: The lobby display still shows Cedar Room. Recovery: Replace the old feed link and watch a full cycle to confirm the updated slide. Proof: Lobby slide and public listing both show Studio 3.

Source success measure: **Count wrong-room stops when a volunteer follows the revised event listing from reception.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | During a scheduled community centre visit, a firefighter finds that the public workshop calendar and the meeting room door use different names. | The centre confirms a consistent room name on the door and calendar. A volunteer finds the workshop from the updated listing. |
| Alternative context | An event room listing uses a prior name; reconcile the venue signs and announcement. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The lobby display remains stale after the schedule revision; keep the mismatch visible to the responsible organizer. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W038, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w038/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w038/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w038/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **The visit concerns event directions only. Record the name mismatch as a calendar issue in the fictional centre’s files.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `salle-a-configurer` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
