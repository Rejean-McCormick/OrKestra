# W022: The referral with no return call

**Assignment R022 | role-w022@0.1.0 | Candidate design only**

## Capability and roles
The family physician can connect an intake receipt to a follow-up commitment the patient can check. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Family physician** (family-physician): checkpoint proposals: Match the patient’s receipt to the clinic and the date on referral H62.; Agree on the call date with intake and name the practice contact if the call is missed.. Receives prerequisite evidence for D04. Source references: workflow:W022. No role title confers owner permissions.
- **Intake coordinator** (intake-coordinator): checkpoint proposals: Confirm receipt of H62 and name the booking desk and its next call date.. Receives prerequisite evidence for D02. Source references: workflow:W022. No role title confers owner permissions.
- **Patient** (patient): checkpoint proposals: Choose a private callback channel and confirm whether a message may be left.; Read back who will call, when to expect it and whom to contact if the call is missed.. Receives prerequisite evidence for D03, D05. Source references: workflow:W022, workflow:W007. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M04 | Family physician | step-01 | False; normal fixture evidence still required | none |
| D02 | M26 | Intake coordinator | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M07 | Patient | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M29 | Family physician | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M37 | Patient | step-05 | Requires fictional review evidence; not permission | D04 |

Original exception before D04 (step-04), pattern M38, owner Intake coordinator: The booking desk moved. Recovery: Request the desk’s current extension and replace the old one on the call plan. Proof: Working extension verified by the booking desk.

Source success measure: **Days from the referral receipt to the patient confirming who will call and when.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A patient has a referral receipt for the hearing clinic but cannot tell which office will call about a booking. | The patient identifies the booking contact and date for the next call. The family practice has a named follow-up owner. |
| Alternative context | An administrative callback request lacks a receipt after a transfer between desks. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The receiving desk's contact route is withdrawn; hold closure and request a current owner acknowledgement. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W022, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w022/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w022/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w022/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use the referral number for scheduling. Keep the reason for referral in the restricted record.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `messagers-en-mouvement` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; klinik.clinical-simulation. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Pathos (pathos.pathology-reference): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
