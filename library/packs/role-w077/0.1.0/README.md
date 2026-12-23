# W077: Yesterday’s acknowledgement

**Assignment R077 | role-w077@0.1.0 | Candidate design only**

## Capability and roles
The mechanic can keep a useful historical clue without letting it answer a question about a different visit. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Automotive mechanic** (automotive-mechanic): checkpoint proposals: Match the model and report time to session S8 and locate the first observation O1.; Check the original date and request number on acknowledgement O2.; Match O3 to O1 by model, session and request ID and record what remains unknown.; Explain which record applies today and promise a noon update on the appendix.. Receives prerequisite evidence for D02, D04, D06. Source references: workflow:W077. No role title confers owner permissions.
- **Service adviser** (service-adviser): checkpoint proposals: Collect today’s records under their original request numbers and preserve their dates.. Receives prerequisite evidence for D03. Source references: workflow:W077. No role title confers owner permissions.
- **Review mechanic** (review-mechanic): checkpoint proposals: Verify the session match and identify the missing appendix for the customer update.. Receives prerequisite evidence for D05. Source references: workflow:W077. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M04 | Automotive mechanic | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Automotive mechanic | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M09 | Service adviser | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M23 | Automotive mechanic | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M33 | Review mechanic | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M52 | Automotive mechanic | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M04, owner Automotive mechanic: Two visits share the same date. Recovery: Ask the adviser for the source receipt and keep the observation unassigned until the ID matches. Proof: One visit ID links the original request and acknowledgement.

Source success measure: **Number of observations from another session cited as current in the review file.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The garage receives a new report for vehicle file D27. A record marked “request received” looks useful until its date comes into view. | The customer gets an explanation based on today’s session and a follow-up time for the missing documentation. |
| Alternative context | A service acknowledgement references a previous visit; find the corresponding booking without repair instructions. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | Two appointments share a date; require separate visit references before closure. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W077, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w077/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w077/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w077/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use fictional observations only. The assignment covers a record review and customer update. It authorizes no repair or purchase.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `notice-ambigue` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
