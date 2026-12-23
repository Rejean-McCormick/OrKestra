# W086: A duet in the background

**Assignment R086 | role-w086@0.1.0 | Candidate design only**

## Capability and roles
The spectator who recorded both acts knows where one performance ends and the next begins. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Spectator** (spectator): checkpoint proposals: Offer the puppet bow for a reading-room display and describe what follows it.; Mark the start of the bow and stop before the first note of the duet or view of the crowd.; Export only the agreed interval and add the show title and date to a separate card.. Receives prerequisite evidence for D02, D04. Source references: workflow:W086. No role title confers owner permissions.
- **Archivist** (archivist): checkpoint proposals: Ask the festival’s permissions lead which part of the act the archive may show.; Watch the excerpt with sound and compare its limits with both permissions.; Enable playback at the agreed station and test the visitor view and the public index.. Receives prerequisite evidence for D03, D05, D06. Source references: workflow:W086. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M03 | Spectator | step-01 | False; normal fixture evidence still required | none |
| D02 | M17 | Spectator | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M28 | Archivist | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M20 | Spectator | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M32 | Archivist | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M49 | Archivist | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M14, owner Spectator: The player suggests the next act. Recovery: Export the excerpt as an independent file and play it through to the end. Proof: Playback stops on the bow without a suggestion.

Source success measure: **Seconds of material outside the agreed interval that a visitor can see or hear in the reading room.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A spectator offers footage of a puppet bow to the local archive. A duet from the next act starts as the camera swings towards the crowd. | The archive plays one agreed excerpt in its reading room, with the show title and date. The spectator keeps the full recording. |
| Alternative context | A recording submitted for one artwork captures another performer; check what can be shared. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | An auto-suggestion includes an unrelated recording; do not follow it or expand consent. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W086, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w086/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w086/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w086/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Release only the excerpt covered by the contributors’ permissions. Keep the crowd, the duet and the rest of the recording private.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `photo-ou-pas` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; kor.mobile-projection. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konnaxion (konnaxion.civic-context): no direct dependency required for local rehearsal; owner contract unresolved.; Iconik (iconik.visual-assets): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
