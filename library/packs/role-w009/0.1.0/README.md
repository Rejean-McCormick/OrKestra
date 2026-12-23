# W009: Three repairs for a portfolio

**Assignment R009 | role-w009@0.1.0 | Candidate design only**

## Capability and roles
The applicant can explain which parts of a shared repair were their own work. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Job seeker** (job-seeker): checkpoint proposals: Select the requested skill in hand stitching and identify three matching repairs.; Select approved close-ups and remove patron tags from the application view.; Match the witness note to the samples and describe the contribution in one sentence.; Check the recipient and release the selected packet to the simulated vacancy.. Receives prerequisite evidence for D03, D04, D05. Source references: workflow:W009. No role title confers owner permissions.
- **Volunteer coordinator** (volunteer-coordinator): checkpoint proposals: Check the shift log and describe the stitches the applicant personally completed.. Receives prerequisite evidence for D02. Source references: workflow:W009. No role title confers owner permissions.
- **Hiring coordinator** (hiring-coordinator): checkpoint proposals: Return a receipt listing the vacancy and the attachments received.. Receives prerequisite evidence for D06. Source references: workflow:W009. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M03 | Job seeker | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Volunteer coordinator | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M14 | Job seeker | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M09 | Job seeker | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M35 | Job seeker | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M26 | Hiring coordinator | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M23, owner Volunteer coordinator: A repair has two contributors. Recovery: Ask both contributors to check the revised note and omit any disputed claim. Proof: Separate credits for the seam and handle.

Source success measure: **Count skill claims in the submitted application that lack a matching work sample or witness note.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A library volunteer applying for a wardrobe assistant job wants to show three bag repairs from a mending session. | The applicant receives a submission receipt and can see exactly which repair evidence went with the application. |
| Alternative context | A candidate assembles a portfolio of bicycle repairs with contributor attribution. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A coauthor withdraws display permission; retain the internal attribution but remove the restricted sample from a proposal. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W009, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w009/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w009/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w009/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use a fictional vacancy. Exclude patron names, unrelated volunteer shifts and photographs without permission.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `reparer-pour-un-autre` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
