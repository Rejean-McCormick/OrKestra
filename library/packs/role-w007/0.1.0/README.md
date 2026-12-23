# W007: The return shuttle after three

**Assignment R007 | role-w007@0.1.0 | Candidate design only**

## Capability and roles
The patient knows which language and format will be useful on the trip home. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Patient** (patient): checkpoint proposals: Request a later ride and choose Innu-aimun audio with a printed backup.; Listen to the recording and point out the same time and door on the card.; Open the saved audio offline and use the card to confirm where to meet the shuttle.. Receives prerequisite evidence for D05, D06. Source references: workflow:W007. No role title confers owner permissions.
- **Travel coordinator** (travel-coordinator): checkpoint proposals: Reserve a later seat and confirm the departure time and pickup door.; Print the updated time, door and booking reference on a pocket card.. Receives prerequisite evidence for D02, D04. Source references: workflow:W007. No role title confers owner permissions.
- **Interpreter** (interpreter): checkpoint proposals: Prepare the requested audio from the confirmed itinerary and check the door name.. Receives prerequisite evidence for D03. Source references: workflow:W007, workflow:W030. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Patient | step-01 | False; normal fixture evidence still required | none |
| D02 | M10 | Travel coordinator | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M24 | Interpreter | step-03 | Requires fictional review evidence; not permission | D02 |
| D04 | M22 | Travel coordinator | step-04 | False; normal fixture evidence still required | D02 |
| D05 | M37 | Patient | step-05 | Requires fictional review evidence; not permission | D03, D04 |
| D06 | M54 | Patient | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M45, owner Patient: The phone still plays the first recording. Recovery: Ask the travel coordinator to resend the checked recording and try it offline again. Proof: Saved recording bearing the current trip reference.

Source success measure: **Time the patient’s first successful lookup of the new door and departure without a connection.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | An Innu patient on trip V26 learns the three o’clock shuttle will leave before the visit ends. | The patient can find the new pickup time and door in the chosen language with the phone offline. |
| Alternative context | A return shuttle after an event changes time; inspect the offline information copy. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The paper copy is current but an audio copy is stale; stop reliance on the stale projection. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W007, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w007/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w007/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w007/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Ask the patient to choose the language. Share trip details with the travel team and keep clinical information out of the itinerary.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `transport-commande` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; keyflow.parameter-forms. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved.; Klinik (klinik.clinical-simulation): no direct dependency required for local rehearsal; owner contract unresolved.; Pathos (pathos.pathology-reference): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
