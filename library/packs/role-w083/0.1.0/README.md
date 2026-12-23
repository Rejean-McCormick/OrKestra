# W083: The bench that never moved

**Assignment R083 | role-w083@0.1.0 | Candidate design only**

## Capability and roles
A frequent rider can distinguish a moved bench from a change in where the bus stops. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Reader and witness** (reader-and-witness): checkpoint proposals: Select the sentence about the move and describe boarding beside the original stop sign.; Choose a private reply and withhold permission to publish the account or name.; Open the reply link and check the stop location and the absence of personal details.. Receives prerequisite evidence for D02, D06. Source references: workflow:W083. No role title confers owner permissions.
- **Local reporter** (local-reporter): checkpoint proposals: Check the stop number and boarding location against the current transit notice.; Correct the boarding point and cite the transit notice in the revised sentence.. Receives prerequisite evidence for D03, D04. Source references: workflow:W083. No role title confers owner permissions.
- **News editor** (news-editor): checkpoint proposals: Post the checked correction and send its link through the original private ticket.. Receives prerequisite evidence for D05. Source references: workflow:W083, workflow:W082. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Reader and witness | step-01 | False; normal fixture evidence still required | none |
| D02 | M14 | Reader and witness | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M38 | Local reporter | step-03 | Requires fictional review evidence; not permission | D02 |
| D04 | M42 | Local reporter | step-04 | False; normal fixture evidence still required | D03 |
| D05 | M52 | News editor | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M54 | Reader and witness | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D03 (step-03), pattern M04, owner Reader and witness: Both directions share the street name. Recovery: Describe the nearest public landmark and ask the reporter to match the stop register. Proof: The report names one stop and direction.

Source success measure: **Number of times the rider must disclose contact details before receiving a private response.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A neighbourhood story says the bus stop moved with its bench. A regular rider still boards at the old stop and wants to report it privately. | The rider finds the corrected boarding point on the public page and receives the newsroom’s reply without appearing in the story. |
| Alternative context | A location claim names a bench but conflicts with a recorded observation; keep claims attributed. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | Two directions share a street label; refrain from concluding agreement without unique locator evidence. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W083, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w083/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w083/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w083/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Keep the reply address and travel routine in the private ticket. Publish the stop number and the verified public location only.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `carte-incomplete` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; encyklopedia.encyclopedic-read. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konstellation (konstellation.native-knowledge-view): no direct dependency required for local rehearsal; owner contract unresolved.; diK (dik.lexical-alignment): no direct dependency required for local rehearsal; owner contract unresolved.; kOA-Wormhole (koa-wormhole.context-navigation): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
