# W031: The extra opening day applies to two regions

**Assignment R031 | role-w031@0.1.0 | Candidate design only**

## Capability and roles
The minister can tie public wording to the exact regional commitment approved for the pilot. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Cabinet minister** (cabinet-minister): checkpoint proposals: Set the review scope to the two regions, Saturday hours and the effective date.; Read the three previews and authorize the dated text for the two-region pilot.. Receives prerequisite evidence for D05. Source references: workflow:W031. No role title confers owner permissions.
- **Programme analyst** (programme-analyst): checkpoint proposals: Check the region names and start date against the dated decision.; Draft a general notice naming both regions and separate local notices with matching dates.. Receives prerequisite evidence for D02, D04. Source references: workflow:W031. No role title confers owner permissions.
- **Web editor** (web-editor): checkpoint proposals: Identify the general page and both regional pages that carry the Saturday notice.; Publish the approved text and open each page from the public programme directory.. Receives prerequisite evidence for D03, D06. Source references: workflow:W031. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M03 | Cabinet minister | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Programme analyst | step-02 | Requires fictional review evidence; not permission | D01 |
| D03 | M09 | Web editor | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M24 | Programme analyst | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M35 | Cabinet minister | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M48 | Web editor | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D06 (step-06), pattern M51, owner Web editor: A homepage tile still promises all regions. Recovery: Remove the scheduled repeat and route any replacement wording back for review. Proof: Public homepage free of the superseded claim.

Source success measure: **Count public pages that still imply province-wide Saturday service after the release.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A draft public arts notice promises Saturday service everywhere. The approved pilot covers only Gull Inlet and Pine Valley. | Both regional pages carry the correct start date. The general programme page names the two participating regions. |
| Alternative context | An extended service day applies to two branches, not the entire consortium; reconcile scope. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A reused banner broadens coverage; hold publication until the branch-specific version is reviewed. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W031, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w031/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w031/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w031/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use fictional programme details. Publish the approved scope and service dates. Keep internal briefing comments in the review file.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `bulletin-local` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; konnaxion.civic-context. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Skope (skope.source-discovery): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved.; Kristal-Manager (kristal-manager.federation-registry): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
