# W089: Two ways to vote on a mural

**Assignment R089 | role-w089@0.1.0 | Candidate design only**

## Capability and roles
The activity leader can keep the paper table open without giving people who change stations a second vote. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Community activity leader** (community-activity-leader): checkpoint proposals: Open paper voting first and give each participant one numbered slip usable at either station.; Match the paper record to the export and count identical repeats of a slip just once.; Post each design’s total and the number of unresolved slips without showing the register.. Receives prerequisite evidence for D05, D07. Source references: workflow:W089. No role title confers owner permissions.
- **Paper steward** (paper-steward): checkpoint proposals: Log the slip number and mural choice on paper and count the completed ballots.; Check the tally against the distinct completed slips and flag any conflicting choices.. Receives prerequisite evidence for D02, D06. Source references: workflow:W089. No role title confers owner permissions.
- **Tablet volunteer** (tablet-volunteer): checkpoint proposals: On arrival, load the same mural choices and clear the practice ballot before opening.; Collect slip numbers and choices, then export the completed entries at closing.. Receives prerequisite evidence for D03, D04. Source references: workflow:W089. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M05 | Community activity leader | step-01 | False; normal fixture evidence still required | none |
| D02 | M17 | Paper steward | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M15 | Tablet volunteer | step-03 | Requires fictional review evidence; not permission | D01 |
| D04 | M21 | Tablet volunteer | step-04 | False; normal fixture evidence still required | D03 |
| D05 | M45 | Community activity leader | step-05 | Requires fictional review evidence; not permission | D02, D04 |
| D06 | M32 | Paper steward | step-06 | Requires fictional review evidence; not permission | D05 |
| D07 | M48 | Community activity leader | step-07 | Requires fictional review evidence; not permission | D06 |

Original exception before D05 (step-05), pattern M04, owner Paper steward: A paper ballot has a torn number. Recovery: Keep the ballot outside the design totals and record it as unresolved if the stub cannot be matched. Proof: A verified slip number or an explicitly unresolved ballot.

Source success measure: **Number of slips still unmatched or counted twice when the paper and tablet totals are combined.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | At a community drop-in, the tablet volunteer is late. Residents can choose a mural on paper before the digital station opens. | The group sees a combined tally by design. Each anonymous voting slip counts once, even if someone switched stations. |
| Alternative context | Two modes of collecting preferences use separate identifiers; reconcile coverage without a binding vote. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | One paper token is damaged; mark that record unresolved rather than inferring its choice. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W089, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w089/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w089/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w089/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use one anonymous slip per participant. Never attach a name to a choice. Share only totals by design and the count of unresolved slips.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `vote-projet-commun` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; konnaxion.civic-context. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Akor (akor.collaborative-mission): no direct dependency required for local rehearsal; owner contract unresolved.; Kompose (kompose.educational-rehearsal): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
