# W085: The quartet moves indoors

**Assignment R085 | role-w085@0.1.0 | Candidate design only**

## Capability and roles
An event coordinator can check that the performers and audience are heading to the same door before the old signs come down. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Event coordinator** (event-coordinator): checkpoint proposals: Compare the concert length, audience count and access needs with the hall offer.; Match both confirmations and assign a courtyard greeter and a hall contact.; Update the event page and send ticket holders the new address and entrance.; Follow the signs as a visitor and confirm the quartet’s arrival at the named door.. Receives prerequisite evidence for D04, D05, D07. Source references: workflow:W085. No role title confers owner permissions.
- **Hall attendant** (hall-attendant): checkpoint proposals: Reserve the room and confirm the available entrance and audience capacity.. Receives prerequisite evidence for D02. Source references: workflow:W085. No role title confers owner permissions.
- **Quartet leader** (quartet-leader): checkpoint proposals: Check that the four players and their stands fit the proposed stage and time.. Receives prerequisite evidence for D03. Source references: workflow:W085. No role title confers owner permissions.
- **Courtyard greeter** (courtyard-greeter): checkpoint proposals: Post directions at the courtyard and the turn towards the hall.. Receives prerequisite evidence for D06. Source references: workflow:W085. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M06 | Event coordinator | step-01 | False; normal fixture evidence still required | none |
| D02 | M10 | Hall attendant | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M13 | Quartet leader | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M29 | Event coordinator | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M47 | Event coordinator | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M19 | Courtyard greeter | step-06 | False; normal fixture evidence still required | D04 |
| D07 | M54 | Event coordinator | step-07 | Requires fictional review evidence; not permission | D05, D06 |

Original exception before D07 (step-07), pattern M41, owner Courtyard greeter: An old poster points down the alley. Recovery: Cover the old arrow and station the greeter at the turn until the route is clear. Proof: The poster for this show has a visible relocation notice.

Source success measure: **Minutes between confirmation of the new room and verification of the last sign or message.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | Tonight’s concert has lost its courtyard venue. The hall next door is free for one hour. Tickets still show the courtyard address. | The quartet checks in at the hall and a visitor starting at the courtyard can follow the updated directions to the correct door. |
| Alternative context | A performance moves indoors; reconcile independently approved venue and audience notice. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A previous poster points to another entrance; hold outdated projection and request revised signs. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W085, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w085/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w085/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w085/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Keep ticket holder details in the booking system. Announce the new location only after the hall and performers confirm the change.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `spectacle-imprevu` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konnaxion (konnaxion.civic-context): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Iconik (iconik.visual-assets): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
