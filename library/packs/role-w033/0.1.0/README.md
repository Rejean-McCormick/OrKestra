# W033: The benches missing from the street renewal

**Assignment R033 | role-w033@0.1.0 | Candidate design only**

## Capability and roles
The mayor can ask for a public account of every item council approved, including the ones absent from a draft work list. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Mayor** (mayor): checkpoint proposals: Identify the two benches missing from the draft and request a comparison with the minutes.; Verify both owners and publish the commitments, next update and council decision link.; Compare the two records with the minutes and update residents on the completed commitments.. Receives prerequisite evidence for D05, D07. Source references: workflow:W033. No role title confers owner permissions.
- **Council clerk** (council-clerk): checkpoint proposals: Locate the adopted wording and its two bench locations in the approved minutes.. Receives prerequisite evidence for D02. Source references: workflow:W033. No role title confers owner permissions.
- **Works coordinator** (works-coordinator): checkpoint proposals: Gather the current resurfacing order, site drawing and crew availability.; Add a delivery owner and target date for each approved location and submit the revised list.; Record each installed bench against its location and send the dated observations for review.. Receives prerequisite evidence for D03, D04, D06. Source references: workflow:W033. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M40 | Mayor | step-01 | False; normal fixture evidence still required | none |
| D02 | M38 | Council clerk | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M09 | Works coordinator | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M18 | Works coordinator | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M48 | Mayor | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M17 | Works coordinator | step-06 | False; normal fixture evidence still required | D05 |
| D07 | M59 | Mayor | step-07 | Requires fictional review evidence; not permission | D06 |

Original exception before D06 (step-06), pattern M23, owner Works coordinator: The drawing uses an old stop number. Recovery: Ask the clerk to confirm the intended corner and annotate the drawing before the field round. Proof: Old and current stop references linked to one location.

Source success measure: **Days from the council decision to the first public update naming an owner for both benches.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | Council approved two shaded benches for Market Street. The draft works list shows resurfacing alone. | Each bench has a location, delivery owner and dated field record. Residents can see how the work relates to council’s decision. |
| Alternative context | A proposed park renewal lists seating locations; connect the approved record to evidence of installation. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | A plan uses an outdated stop reference; decline a completion proposal until the current location is checked. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W033, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w033/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w033/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w033/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Use a fictional council record. Share the decision and delivery status publicly and keep residents’ contact details private.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `conseil-du-village` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; konnaxion.civic-context. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Konnaxion-Worlds (konnaxion-worlds.world-pack): no direct dependency required for local rehearsal; owner contract unresolved.; Orgo (orgo.operational-work): no direct dependency required for local rehearsal; owner contract unresolved.; kOA-Wormhole (koa-wormhole.context-navigation): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
