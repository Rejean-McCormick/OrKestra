# W049: The hall key is missing

**Assignment R049 | role-w049@0.1.0 | Candidate design only**

## Capability and roles
The cleaner can separate work that can start in the corridor from work that requires entry to the hall. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Cleaner** (cleaner): checkpoint proposals: Report the empty key hook and the time the choir needs the hall.; Gather the reset supplies and open the choir’s seating plan outside the hall.; Clear the craft tables, clean the hall and arrange chairs in the requested rows.; Return the temporary key and attach its receipt to the accepted turnover.. Receives prerequisite evidence for D03, D04, D06. Source references: workflow:W049. No role title confers owner permissions.
- **Building attendant** (building-attendant): checkpoint proposals: Verify the hall assignment and issue a temporary key to the cleaner.. Receives prerequisite evidence for D02. Source references: workflow:W049. No role title confers owner permissions.
- **Choir organizer** (choir-organizer): checkpoint proposals: Compare the seating and clear floor area with the rehearsal plan.. Receives prerequisite evidence for D05. Source references: workflow:W049. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Cleaner | step-01 | False; normal fixture evidence still required | none |
| D02 | M35 | Building attendant | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M15 | Cleaner | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M19 | Cleaner | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M36 | Choir organizer | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M59 | Cleaner | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M41, owner Cleaner: A vendor left a box by the risers. Recovery: Have the attendant collect the box and recheck the cleared riser area with the organizer. Proof: Found-property receipt for the box.

Source success measure: **Minutes between the access request and handover of the reset hall.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A craft fair has ended. The cleaner arrives to reset the hall for choir practice and finds the key hook empty. | The choir organizer accepts the cleared hall and the authorized replacement key is back at the desk. |
| Alternative context | A reserved room cannot be accessed; record key custody and request authorized access. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | An obstacle report affects an adjacent room; keep the unrelated completed room confirmation intact. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W049, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w049/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w049/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w049/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **The building attendant controls replacement keys. Keep key identifiers and custody details out of the event calendar.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `salle-a-configurer` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Kor (kor.mobile-projection): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
