# W029: The missed Tuesday visit

**Assignment R029 | role-w029@0.1.0 | Candidate design only**

## Capability and roles
The home support worker can check with the resident what remains unfinished and record what actually happened. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Home support worker** (home-support-worker): checkpoint proposals: Record the resident’s report against V32 and flag the visit for replacement.; Link V33 to the missed visit and hand over only the agreed unfinished items.; Verify the resident’s confirmation and close the request with V32 still marked missed.. Receives prerequisite evidence for D04, D06. Source references: workflow:W029. No role title confers owner permissions.
- **Roster coordinator** (roster-coordinator): checkpoint proposals: Offer the Wednesday opening to a replacement worker and obtain a response.. Receives prerequisite evidence for D02. Source references: workflow:W029. No role title confers owner permissions.
- **Resident** (resident): checkpoint proposals: Check the replacement worker’s name and accept the proposed window.. Receives prerequisite evidence for D03. Source references: workflow:W029, workflow:W001. No role title confers owner permissions.
- **Replacement worker** (replacement-worker): checkpoint proposals: Record the visit time and review the completed items with the resident.. Receives prerequisite evidence for D05. Source references: workflow:W029. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Home support worker | step-01 | False; normal fixture evidence still required | none |
| D02 | M11 | Roster coordinator | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M07 | Resident | step-03 | Requires fictional review evidence; not permission | D02 |
| D04 | M25 | Home support worker | step-04 | False; normal fixture evidence still required | D03 |
| D05 | M22 | Replacement worker | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M59 | Home support worker | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M31, owner Replacement worker: An old roster still lists Tuesday’s worker. Recovery: Ask the roster coordinator to correct the assignment and refresh the visit list. Proof: V33 displays the agreed replacement worker.

Source success measure: **Hours from the missed-visit report to a replacement time accepted by the resident.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A resident reports that Tuesday’s agreed home support visit did not take place. A replacement worker has an opening on Wednesday. | The resident confirms the replacement visit took place. The missed Tuesday visit remains visible in the service record. |
| Alternative context | A missed volunteer visit is replaced with a different appointment; preserve the missed record. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The assignment roster references an old substitute; hold the replacement until an explicit current acceptance. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W029, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w029/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w029/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w029/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Keep entry details and household notes in the assigned worker’s private view. Use a visit code on the roster.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `horaires-contradictoires` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
