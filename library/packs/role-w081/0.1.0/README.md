# W081: How many people came to the festival?

**Assignment R081 | role-w081@0.1.0 | Candidate design only**

## Capability and roles
A journalist can ask what the gate actually counted before an estimate becomes the headline. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Journalist** (journalist): checkpoint proposals: Find the release with the visitor claim and save its date, wording and edition.; Ask how the reader entered three times and record what may be quoted.; Match each number to its unit and use the reader’s experience to illustrate re-entry.; Ask a copy editor to test the headline and the quote against the source notes.. Receives prerequisite evidence for D03, D04, D05. Source references: workflow:W081. No role title confers owner permissions.
- **Box office manager** (box-office-manager): checkpoint proposals: Explain which scans count as admissions and how returns appear in the ticket total.. Receives prerequisite evidence for D02. Source references: workflow:W081. No role title confers owner permissions.
- **Copy editor** (copy-editor): checkpoint proposals: Publish the checked headline, figures and explanation of the counting limit.. Receives prerequisite evidence for D06. Source references: workflow:W081. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M04 | Journalist | step-01 | False; normal fixture evidence still required | none |
| D02 | M22 | Box office manager | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M17 | Journalist | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M23 | Journalist | step-04 | Requires fictional review evidence; not permission | D02, D03 |
| D05 | M33 | Journalist | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M48 | Copy editor | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D04 (step-04), pattern M38, owner Box office manager: The gate total includes a test run. Recovery: Separate the test interval and send the corrected tally back to the reporter. Proof: A dated export excludes all test scans.

Source success measure: **Number of claims about attendance that a second reader can trace to a source with a defined unit.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A festival release claims 420 visitors. The box office lists 307 distinct tickets, and one reader remembers going through the gate three times. | The story reports 420 admissions on 307 distinct tickets and tells readers why the headcount is unknown. |
| Alternative context | Two attendance estimates need matching scope and date; reconcile sample counts and caveats. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A practice scan is included in a gate total; preserve the raw count but exclude it from a proposed reviewed aggregate. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W081, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w081/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w081/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w081/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use aggregate figures. Keep the reader’s ticket and contact details out of the story. A single account can illustrate how re-entry worked.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `bulletin-local` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; skope.source-discovery. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved.; Spek (spek.editorial-recipes): no direct dependency required for local rehearsal; owner contract unresolved.; EncyKlopedia (encyklopedia.encyclopedic-read): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
