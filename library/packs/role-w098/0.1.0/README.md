# W098: One branch visit, two reminders

**Assignment R098 | role-w098@0.1.0 | Candidate design only**

## Capability and roles
The adviser can check the customer’s intent before a clerk releases a slot someone still needs. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Bank customer adviser** (bank-customer-adviser): checkpoint proposals: Record the two booking references and ask how many visits the customer intended.; Ask the customer to confirm keeping Thursday and releasing Tuesday.; Remove the Tuesday reminder and verify one active notice against the Thursday booking.. Receives prerequisite evidence for D03, D05. Source references: workflow:W098. No role title confers owner permissions.
- **Booking clerk** (booking-clerk): checkpoint proposals: Trace the Tuesday and Thursday references to the same rescheduling request.; Release Tuesday’s slot under the confirmed request and retain its change history.. Receives prerequisite evidence for D02, D04. Source references: workflow:W098. No role title confers owner permissions.
- **Customer** (customer): checkpoint proposals: Open the updated schedule and confirm that only the Thursday visit appears.. Receives prerequisite evidence for D06. Source references: workflow:W098. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Bank customer adviser | step-01 | False; normal fixture evidence still required | none |
| D02 | M04 | Booking clerk | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M07 | Bank customer adviser | step-03 | Requires fictional review evidence; not permission | D02 |
| D04 | M19 | Booking clerk | step-04 | False; normal fixture evidence still required | D03 |
| D05 | M32 | Bank customer adviser | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M26 | Customer | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M45, owner Booking clerk: The booking desk goes offline. Recovery: Set aside any conflicting entry and have the adviser reconfirm the latest choice before releasing a slot. Proof: One pending release for Tuesday and no later change to Thursday.

Source success measure: **Count unwanted reminders still queued after the customer confirms the appointment.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A customer receives reminders for Tuesday morning and Thursday afternoon after moving a single branch appointment. | The customer sees only Thursday’s visit and the branch has released Tuesday’s slot. |
| Alternative context | One mock branch appointment produces duplicate administrative reminders; reconcile the booking only. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The booking desk is unavailable; suspend rematching until an authoritative appointment receipt returns. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W098, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w098/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w098/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w098/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Simulate scheduling only. Use appointment references and times. Leave account details and financial decisions outside the exercise.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `horaires-contradictoires` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
