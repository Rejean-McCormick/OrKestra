# W006: Two places on the wharf road

**Assignment R006 | role-w006@0.1.0 | Candidate design only**

## Capability and roles
The driver can identify which bend was visible from the approach and explain the difference in their own words. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Driver** (driver): checkpoint proposals: Request a paper copy in Spanish and mark the two locations that need separate labels.; Describe the sign beyond the bend and the meeting point by the wharf gate.; Read both labels on paper and acknowledge receipt of the checked revision.. Receives prerequisite evidence for D02, D06. Source references: workflow:W006. No role title confers owner permissions.
- **Records clerk** (records-clerk): checkpoint proposals: Find the dated location note and identify who recorded the meeting point.; Label each location by source and retain the earlier wording in the history.. Receives prerequisite evidence for D03, D04. Source references: workflow:W006. No role title confers owner permissions.
- **Language reviewer** (language-reviewer): checkpoint proposals: Check that the two Spanish labels preserve the source and location of each entry.. Receives prerequisite evidence for D05. Source references: workflow:W006. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Driver | step-01 | False; normal fixture evidence still required | none |
| D02 | M17 | Driver | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M38 | Records clerk | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M42 | Records clerk | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M32 | Language reviewer | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M26 | Driver | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D06 (step-06), pattern M24, owner Records clerk: The printer drops the map key. Recovery: Print the key on a second page bearing the same revision and deliver both pages together. Proof: Preview with both pins and their key.

Source success measure: **Count requests the driver makes before both locations are labelled correctly on the copy.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | After a mock roadside conversation, the driver requests a Spanish copy. The record places the sign at the meeting point. | The driver can distinguish the meeting point from the reported sign location on the revised Spanish copy. |
| Alternative context | Two pickup locations share a translated waterfront label; reconcile their distinct map keys. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A translation loses the discriminator; hide the ambiguous map excerpt until a revised legend is accepted. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W006, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w006/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w006/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w006/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use fictional encounter Q17. Limit the exercise to language access and record correction. Leave any legal finding open.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `carte-incomplete` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; kor.mobile-projection. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Orgo (orgo.operational-work): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
