# W032: The unanswered transit pass enquiry

**Assignment R032 | role-w032@0.1.0 | Candidate design only**

## Capability and roles
The member can get a service office to own an overdue reply while leaving the underlying decision with that office. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Member of the National Assembly** (member-of-the-national-assembly): checkpoint proposals: Record the receipt number, missed update date and the question the constituent wants answered.; Ask the transit liaison to name the reply owner and provide a revised update date.; Relay the desk’s commitment and set a reminder to check for a reply on that date.. Receives prerequisite evidence for D03, D05. Source references: workflow:W032. No role title confers owner permissions.
- **Constituent** (constituent): checkpoint proposals: Approve a status enquiry using only the receipt reference and missed date.; Confirm the contact and next update date and check that the service enquiry remains open.. Receives prerequisite evidence for D02, D06. Source references: workflow:W032. No role title confers owner permissions.
- **Service liaison** (service-liaison): checkpoint proposals: Match the receipt to the open enquiry and return a contact and next update date.. Receives prerequisite evidence for D04. Source references: workflow:W032. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M01 | Member of the National Assembly | step-01 | False; normal fixture evidence still required | none |
| D02 | M07 | Constituent | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M44 | Member of the National Assembly | step-03 | False; normal fixture evidence still required | D02 |
| D04 | M26 | Service liaison | step-04 | False; normal fixture evidence still required | D03 |
| D05 | M52 | Member of the National Assembly | step-05 | False; normal fixture evidence still required | D04 |
| D06 | M26 | Constituent | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M04, owner Service liaison: Two service desks use the same receipt prefix. Recovery: Ask the constituent office for the receipt header and repeat the lookup with the desk code. Proof: One matching desk and submission date.

Source success measure: **Working days from permission to follow up to the desk’s first dated commitment.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A constituent’s transit pass enquiry has a receipt and no reply. The first promised update date has passed. | The service desk has a named contact and next update date. The constituent confirms receipt of both and knows the enquiry is still open. |
| Alternative context | A membership travel-pass enquiry needs a documented service response, not a promise. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | Two desks assign the same receipt prefix; correlate using full independent identifiers before following up. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W032, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w032/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w032/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w032/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **This fictional office tracks response dates only. Restrict correspondence to the constituent and the designated service contact.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `message-fragmente` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; konnaxion.civic-context. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Skope (skope.source-discovery): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved.; Spek (spek.editorial-recipes): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
