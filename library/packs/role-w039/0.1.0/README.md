# W039: Two drafts of the client’s covering letter

**Assignment R039 | role-w039@0.1.0 | Candidate design only**

## Capability and roles
The lawyer can trace each disputed line back to the client’s instructions before authorizing a single version for release. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Lawyer** (lawyer): checkpoint proposals: Hold both drafts out of the outgoing queue and assign each a version label.; Prepare version C using the verified address and register and mark both changes for review.; Compare the package to the approved preview and authorize only version C for dispatch.. Receives prerequisite evidence for D04, D06. Source references: workflow:W039. No role title confers owner permissions.
- **File clerk** (file-clerk): checkpoint proposals: Locate the latest dated return address supplied by the client and cite the source.. Receives prerequisite evidence for D02. Source references: workflow:W039. No role title confers owner permissions.
- **Legal assistant** (legal-assistant): checkpoint proposals: List the approved attachments and match each to its document reference.; Deliver C through the agreed channel and obtain confirmation of the letter and enclosures.. Receives prerequisite evidence for D03, D07. Source references: workflow:W039. No role title confers owner permissions.
- **Client** (client): checkpoint proposals: Check the new address and enclosure list and confirm the exact preview approved.. Receives prerequisite evidence for D05. Source references: workflow:W039. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M41 | Lawyer | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | File clerk | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M09 | Legal assistant | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M30 | Lawyer | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M07 | Client | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M35 | Lawyer | step-06 | Requires fictional review evidence; not permission | D05 |
| D07 | M53 | Legal assistant | step-07 | Requires fictional review evidence; not permission | D06 |

Original exception before D06 (step-06), pattern M14, owner Lawyer: A tracked comment appears on the print copy. Recovery: Remove the comment from the export and compare the result with the approved preview again. Proof: Clean recipient preview matching the approved wording.

Source success measure: **Count attachment or address differences found after the client approves the final preview.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A client approved a covering letter for a document package. A second draft has a different attachment list and an older return address. | The client confirms receipt of a single approved letter and its matching attachments. Both earlier drafts remain traceable. |
| Alternative context | Two versions of an administrative covering letter circulate; select the reviewed copy without legal advice. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A print-only comment contains restricted content; hold sharing and review the sanitized version. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W039, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w039/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w039/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w039/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use invented correspondence and document labels. Restrict drafts to the file team and send only the approved package to the client.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `notice-ambigue` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; orgo.operational-work. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved.; Skope (skope.source-discovery): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
