# W017: A different pickup on Friday

**Assignment R017 | role-w017@0.1.0 | Candidate design only**

## Capability and roles
The educator who greets the family can carry a one-day change through a shift handoff without making it permanent. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Early childhood educator** (early-childhood-educator): checkpoint proposals: Record the family’s request for Friday only and refer it to the centre lead.; Attach the approved change to Friday and retain the regular weekly entry.; Check that Monday shows the regular entry and the Friday note has expired.. Receives prerequisite evidence for D03, D05. Source references: workflow:W017. No role title confers owner permissions.
- **Centre lead** (centre-lead): checkpoint proposals: Review the request through the centre’s approval process and record its scope.. Receives prerequisite evidence for D02. Source references: workflow:W017. No role title confers owner permissions.
- **Closing educator** (closing-educator): checkpoint proposals: Open the Friday note and confirm the approved arrangement with the outgoing educator.. Receives prerequisite evidence for D04. Source references: workflow:W017. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Early childhood educator | step-01 | False; normal fixture evidence still required | none |
| D02 | M35 | Centre lead | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M16 | Early childhood educator | step-03 | False; normal fixture evidence still required | D02 |
| D04 | M27 | Closing educator | step-04 | Requires fictional review evidence; not permission | D03 |
| D05 | M54 | Early childhood educator | step-05 | Requires fictional review evidence; not permission | D04 |

Original exception before D03 (step-03), pattern M43, owner Centre lead: The family narrows the pickup window. Recovery: Ask the family to confirm the exact hours and replace the earlier approval before the shift changes. Proof: Revised Friday approval with the shorter window.

Source success measure: **Check how many outdated pickup entries remain visible on the next regular attendance day.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A family requests a one-day pickup change for Friday. The usual arrangement should resume on Monday. | The closing educator can find Friday’s approved change and the regular schedule returns on Monday. |
| Alternative context | A child’s fictional pickup arrangements vary for one event; validate the documented permission window. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The caregiver narrows the time window; retract the earlier candidate handoff and seek a current permission receipt. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W017, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w017/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w017/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w017/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use fictional records and the centre’s simulated approval process. Keep names and contact details off the shared activity board.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `horaires-contradictoires` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; ekole.learning-workspace. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Kolor (kolor.role-illustrations): no direct dependency required for local rehearsal; owner contract unresolved.; Akor (akor.collaborative-mission): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
