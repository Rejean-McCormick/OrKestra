# W062: Who has the noon shift?

**Assignment R062 | role-w062@0.1.0 | Candidate design only**

## Capability and roles
The foreperson can reconcile who is available with what the outgoing crew actually finished. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Construction foreperson** (construction-foreperson): checkpoint proposals: Record the last confirmed action on A12, the A13 dependency and the active plan.; Match the open duties to coverage and agree on the next reporting time.; Send the city the confirmed shift status and the 3 pm update commitment.. Receives prerequisite evidence for D04, D06. Source references: workflow:W062. No role title confers owner permissions.
- **Staffing coordinator** (staffing-coordinator): checkpoint proposals: Confirm available coverage for the listed duties and obtain the relief lead’s agreement.. Receives prerequisite evidence for D02. Source references: workflow:W062. No role title confers owner permissions.
- **Outgoing crew lead** (outgoing-crew-lead): checkpoint proposals: Check completed entries against the handover note and mark the first unfinished item.. Receives prerequisite evidence for D03. Source references: workflow:W062. No role title confers owner permissions.
- **Incoming crew lead** (incoming-crew-lead): checkpoint proposals: Restate the first open item, the hold and P2 before accepting the noon shift.. Receives prerequisite evidence for D05. Source references: workflow:W062. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M22 | Construction foreperson | step-01 | False; normal fixture evidence still required | none |
| D02 | M11 | Staffing coordinator | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M32 | Outgoing crew lead | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M29 | Construction foreperson | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M27 | Incoming crew lead | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M47 | Construction foreperson | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M11, owner Staffing coordinator: The relief lead is called away. Recovery: Obtain a replacement’s acceptance and revise the coverage entry before the outgoing lead signs off. Proof: Available lead recorded against every open duty.

Source success measure: **Minutes between the handover offer and the incoming lead’s acknowledgement of the first open task.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The morning crew is handing over sector A under plan P2. A12 is in progress and A13 still has to wait. | The incoming lead accepts the open work under P2 and the city receives a revised time for the next update. |
| Alternative context | The midday handoff has no accepted coordinator; reconcile the rota. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The replacement leader is unavailable; keep the accepted morning segment, do not infer afternoon responsibility. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W062, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w062/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w062/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w062/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Show coverage by role on the shift board. Keep personal reasons for a change of shift in the staffing file.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `horaires-contradictoires` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
