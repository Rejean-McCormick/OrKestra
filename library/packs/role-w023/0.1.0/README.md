# W023: A new cover sheet for report S14

**Assignment R023 | role-w023@0.1.0 | Candidate design only**

## Capability and roles
The specialist can confirm what changed under the new signature without obscuring the first report. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Specialist physician** (specialist-physician): checkpoint proposals: Open a correction request for the clinic code and link it to signed report S14.; Correct the cover sheet and preserve S14 with a link to the proposed revision.; Compare both versions, sign S14B and release it to the confirmed office.. Receives prerequisite evidence for D03, D04. Source references: workflow:W023. No role title confers owner permissions.
- **Referral clerk** (referral-clerk): checkpoint proposals: Confirm the new office code against the current entry for the referring team.. Receives prerequisite evidence for D02. Source references: workflow:W023. No role title confers owner permissions.
- **Referring physician** (referring-physician): checkpoint proposals: Open the signed revision and return an acknowledgement naming the version received.. Receives prerequisite evidence for D05. Source references: workflow:W023. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Specialist physician | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Referral clerk | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M42 | Specialist physician | step-03 | False; normal fixture evidence still required | D02 |
| D04 | M35 | Specialist physician | step-04 | Requires fictional review evidence; not permission | D03 |
| D05 | M26 | Referring physician | step-05 | Requires fictional review evidence; not permission | D04 |

Original exception before D04 (step-04), pattern M32, owner Specialist physician: The preview still shows the old footer. Recovery: Regenerate the preview from S14B and compare every page before signing. Proof: Cover and footer carry the same current code.

Source success measure: **Minutes between the revised signature and acknowledgement of that exact version.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The referring office spots its old clinic code on the cover of signed report S14. The specialist receives a correction request. | The referring office acknowledges signed revision S14B and can distinguish it from the archived S14. |
| Alternative context | A revised document cover sheet changes the reference code; verify recipient acknowledgement only. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A cached print preview carries the prior code; withhold the print proposal until its version matches. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W023, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w023/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w023/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w023/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use fictional report references. Only the cover sheet routing changes. Keep report content inside Klinik.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `notice-ambigue` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; klinik.clinical-simulation. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Pathos (pathos.pathology-reference): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
