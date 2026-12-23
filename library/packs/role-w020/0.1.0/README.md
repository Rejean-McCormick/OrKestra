# W020: A second apron for the workshop

**Assignment R020 | role-w020@0.1.0 | Candidate design only**

## Capability and roles
The instructor can distinguish the apprentice’s own decisions from the help given during a demonstration. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Vocational instructor** (vocational-instructor): checkpoint proposals: Agree on pocket position, alignment and a usable opening with the apprentice.; Demonstrate the first pocket and mark where the apprentice received help.; Review the second pocket against each criterion and record any prompts separately.; Check the two sample labels and save the observation with the apprentice’s goal.. Receives prerequisite evidence for D02, D04, D06. Source references: workflow:W020. No role title confers owner permissions.
- **Apprentice** (apprentice): checkpoint proposals: Complete a second practice pocket and identify any point where help was needed.; Point to the unaided work and describe one improvement for the next attempt.. Receives prerequisite evidence for D03, D05. Source references: workflow:W020. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M08 | Vocational instructor | step-01 | False; normal fixture evidence still required | none |
| D02 | M20 | Vocational instructor | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M19 | Apprentice | step-03 | False; normal fixture evidence still required | D02 |
| D04 | M57 | Vocational instructor | step-04 | Requires fictional review evidence; not permission | D03 |
| D05 | M37 | Apprentice | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M58 | Vocational instructor | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M04, owner Apprentice: The sample tags came loose. Recovery: If the photos are inconclusive, make a fresh independent sample and document it separately. Proof: Two sample identities confirmed against the photos.

Source success measure: **Record the number of prompts needed on the second apron and the criteria met without help.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | An apprentice at a community sewing workshop wants feedback on placing a pocket independently after a guided example. | The apprentice can show which pocket met the agreed criteria unaided and name one skill to practise next. |
| Alternative context | A trainee submits labeled paper samples for a workshop proficiency rehearsal. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | Two labels are swapped; hold the affected sample assessment and keep other evidence independently reviewable. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W020, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w020/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w020/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w020/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use practice materials and a simulated workshop record. Describe observed work only and make no claim of trade certification.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `tuteurs-temporaires` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; ekole.learning-workspace. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Kompose (kompose.educational-rehearsal): no direct dependency required for local rehearsal; owner contract unresolved.; Orgo (orgo.operational-work): no direct dependency required for local rehearsal; owner contract unresolved.; Inkuisite (inkuisite.assessment): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
