# W082: The ferry date in yesterday’s inbox

**Assignment R082 | role-w082@0.1.0 | Candidate design only**

## Capability and roles
A news editor can follow a date from a headline into mailed copies that a page edit cannot change. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **News editor** (news-editor): checkpoint proposals: Compare the operator’s two notices and mark which date applies to passengers.; Check the date across both drafts and approve the page update before the mailing.; Open the received correction and follow both the new and original links to the story.. Receives prerequisite evidence for D04, D07. Source references: workflow:W082. No role title confers owner permissions.
- **Web producer** (web-producer): checkpoint proposals: Revise the headline, body and listing and add a dated correction to the preview.; Publish the revision and verify the article from its public listing.. Receives prerequisite evidence for D02, D05. Source references: workflow:W082. No role title confers owner permissions.
- **Newsletter producer** (newsletter-producer): checkpoint proposals: Draft a correction for the original mailing list with the stable article link.; Send the approved correction to the issue’s recipients and the newsroom test inbox.. Receives prerequisite evidence for D03, D06. Source references: workflow:W082. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M38 | News editor | step-01 | Requires fictional review evidence; not permission | none |
| D02 | M42 | Web producer | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M18 | Newsletter producer | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M35 | News editor | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M48 | Web producer | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M47 | Newsletter producer | step-06 | False; normal fixture evidence still required | D05 |
| D07 | M54 | News editor | step-07 | Requires fictional review evidence; not permission | D06 |

Original exception before D04 (step-04), pattern M51, owner Web producer: A station screen carries the old headline. Recovery: Ask the screen operator to pull the cached card and confirm its removal. Proof: The station preview no longer advertises a Monday sailing.

Source success measure: **Time between confirmation from the operator and delivery of the last correction to a test inbox.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | The newsroom announced a Monday ferry restart. The operator now says Monday is a test run and public service resumes Thursday. | The article, its listing and a follow-up to the original newsletter all point readers to the corrected public sailing date. |
| Alternative context | A revised event date conflicts with a scheduled newsletter; preserve correction history. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A digital display still uses the previous headline; mark it stale until corrected. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W082, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w082/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w082/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w082/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Keep the sent issue intact. Give the correction its own date and link. Keep subscriber addresses inside the mailing service.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `bulletin-local` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; spek.editorial-recipes. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved.; Skope (skope.source-discovery): no direct dependency required for local rehearsal; owner contract unresolved.; Konfid (konfid.policy-binding): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
