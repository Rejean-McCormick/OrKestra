# W097: Two files called final

**Assignment R097 | role-w097@0.1.0 | Candidate design only**

## Capability and roles
The records officer keeps a draft available for review without letting it stand in for the approved minutes. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Records officer** (records-officer): checkpoint proposals: Register the two originals as C and D with their dates, sources and room references.; File D as approved and C as a restricted draft. Link both to the motion for review.; Give the clerk the reader view and check which entry appears in a date search.. Receives prerequisite evidence for D04, D05. Source references: workflow:W097. No role title confers owner permissions.
- **Committee clerk** (committee-clerk): checkpoint proposals: Match the approval entry to the file reference and room named in the signed motion.; Search by date as a reader and check the room against the signed motion.. Receives prerequisite evidence for D02, D06. Source references: workflow:W097. No role title confers owner permissions.
- **Archive administrator** (archive-administrator): checkpoint proposals: Test separate reader and reviewer views with a sample draft and an approved sample.. Receives prerequisite evidence for D03. Source references: workflow:W097. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M09 | Records officer | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Committee clerk | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M14 | Archive administrator | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M58 | Records officer | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M49 | Records officer | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M32 | Committee clerk | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M51, owner Archive administrator: An old bookmark opens the draft. Recovery: Remove the shared folder shortcut and repeat the reader test before opening the index. Proof: Reader denied on the old link while the reviewer retains C.

Source success measure: **Time how long the clerk takes to find the approved copy by meeting date alone.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A committee clerk finds two copies of the May minutes marked final. They name different rooms for the next meeting. | The clerk retrieves the approved minutes from the archive. A records reviewer can still trace the earlier draft. |
| Alternative context | Two documents have the same 'final' label; compare exact version identifiers and review status. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A stored link opens the superseded draft; invalidate that projection without deleting historical evidence. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W097, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w097/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w097/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w097/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Keep draft comments in the restricted archive. Give committee readers access only to the approved copy.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `notice-ambigue` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; mediatheque.evidence-custody. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Spek (spek.editorial-recipes): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
