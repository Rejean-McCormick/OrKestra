# W037: A French copy of the front desk conversation

**Assignment R037 | role-w037@0.1.0 | Candidate design only**

## Capability and roles
The officer who heard the account can distinguish the visitor’s words from the desk’s own observations. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Police officer** (police-officer): checkpoint proposals: Record the request for a printed French copy and the event reference supplied by the visitor.; Attribute the umbrella description to the visitor and record what the desk received.; Compare the draft with both sources and check that internal notes are absent before printing.; Hand over C15B and ask the visitor to locate the event reference and correction contact.. Receives prerequisite evidence for D02, D05, D06. Source references: workflow:W037. No role title confers owner permissions.
- **Desk clerk** (desk-clerk): checkpoint proposals: Check the event reference and locate the current contact for corrections.. Receives prerequisite evidence for D03. Source references: workflow:W037. No role title confers owner permissions.
- **Language reviewer** (language-reviewer): checkpoint proposals: Prepare the French text from the attributed account and the verified contact details.. Receives prerequisite evidence for D04. Source references: workflow:W037. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Police officer | step-01 | False; normal fixture evidence still required | none |
| D02 | M22 | Police officer | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M38 | Desk clerk | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M24 | Language reviewer | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M32 | Police officer | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M53 | Police officer | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D06 (step-06), pattern M42, owner Desk clerk: The printout omits the last line. Recovery: Switch to the full-page layout and repeat the paper comparison before handover. Proof: Complete contact line on the checked printout.

Source success measure: **Count copies reissued because the language, event reference or correction contact differs from the visitor’s request.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A visitor asks for a French copy of a station contact record after reporting a lost umbrella at a public event. | The visitor receives a reviewed French copy, recognizes the event reference and can point to the contact for corrections. |
| Alternative context | A recorded welcome-desk exchange requires a translated reference copy; check line coverage only. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | The final line is missing from the export; block release and preserve the original transcript privately. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W037, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w037/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w037/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w037/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Rehearse a front desk exchange only. Keep internal shift notes and unrelated visitor details out of the copy.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `invitation-multilingue` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved.; KeyFlow (keyflow.parameter-forms): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
