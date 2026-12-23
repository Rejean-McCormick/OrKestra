# W088: Can another lab count the edges?

**Assignment R088 | role-w088@0.1.0 | Candidate design only**

## Capability and roles
A researcher can preserve the exact drawing and assumptions needed to repeat a count after the atlas changes. The role lab supports a bounded collaboration, not a native World per role. All participants are fictional. Each actor proposes or supplies checkpoint evidence; any real approval belongs to the designated owner.

- **Researcher** (researcher): checkpoint proposals: Pin the cited revision and its rule that each new tile shares exactly one full edge.; Record four grid positions in placement order and tally the exposed edges after each tile.; Bundle both placement lists, their credits and the pinned statement without the counts.; Compare the two records and attach the verified count and its limits to the cited edition.. Receives prerequisite evidence for D02, D04, D06. Source references: workflow:W088. No role title confers owner permissions.
- **Lab assistant** (lab-assistant): checkpoint proposals: Lay the same four tiles in a square and note the final tile’s two shared edges.. Receives prerequisite evidence for D03. Source references: workflow:W088. No role title confers owner permissions.
- **Independent researcher** (independent-researcher): checkpoint proposals: Rebuild both shapes and report the counts and the step that breaks the rule.. Receives prerequisite evidence for D05. Source references: workflow:W088. No role title confers owner permissions.

## Source-to-local coverage
Native references identify the source graph, not native operations implemented here. Checkpoint labels and proof descriptions refer to the source pattern only.

| Decision | Pattern | Actor | Local step | Guard review | Source prerequisites |
|---|---|---|---|---|---|
| D01 | M16 | Researcher | step-01 | False; normal fixture evidence still required | none |
| D02 | M22 | Researcher | step-02 | False; normal fixture evidence still required | D01 |
| D03 | M17 | Lab assistant | step-03 | False; normal fixture evidence still required | D01 |
| D04 | M09 | Researcher | step-04 | False; normal fixture evidence still required | D02, D03 |
| D05 | M57 | Independent researcher | step-05 | Requires fictional review evidence; not permission | D04 |
| D06 | M48 | Researcher | step-06 | Requires fictional review evidence; not permission | D05 |

Original exception before D05 (step-05), pattern M56, owner Researcher: The grid axes are reversed. Recovery: Label the axes and origin in the packet and repeat the practice placement. Proof: Both labs place the practice point in the same cell.

Source success measure: **Number of undocumented choices the second lab needs to make to reconstruct both shapes.** No numeric result is asserted from simulation.

## Rehearsal matrix

| Scenario | Trigger | Expected checkpoint result |
|---|---|---|
| Original | A math atlas links a proof about exposed tile edges to a drawing that has since changed. A second lab wants to reproduce the example. | A second lab rebuilds the four-tile staircase with ten exposed edges and explains why the square with eight falls outside the revised rule. |
| Alternative context | Another group tries to reproduce a count from an original paper grid; compare methods and axes. | Evidence reviewed specifically for the alternate organization, not inherited from the original. |
| Correction/refusal | Reversed axes produce a different result; retain both observations and mark alignment unresolved. | Hold the affected route, keep independent evidence, require revised source version and scoped recovery before local completion. |

`replay.json` contains explicit fictional per-step evidence tokens and scope/version checks, interruption, retained/checkpoint-blocking expectations and final expected state. The alternative context replaces the subject but uses the same source graph as a pattern analogy, not a new verified workflow. The correction case uses explicit missing or withdrawn evidence; the original source exception is not silently discarded.

To inspect native-source examples, authorized developers may open the supplied kOA-Workflow source's standalone Workflow Studio, select 100 roles, then W088, Brief and Rehearse the interruption. That native exercise is not executed here, and this pack offers no adapter. To check this pack locally: `python library/packs/role-w088/0.1.0/check_replay.py`, then `python -m orkestra preview library/packs/role-w088/0.1.0/composition.json` and `python -m orkestra assembly library/packs/role-w088/0.1.0/assembly.json`.

## Model and recipe matrix
| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-actor local work context |
| capability | review-context | lab (default), review | Independent contexts using the same reusable model; candidate reference to authorized publication receipt only. |

All recipes carry organization, territory and language parameters. The second assembly fixture reuses the model in an independent fictional organization. No cross-Universe read, permission inheritance, native import or actual publication is proposed. A useful future combination is a reviewed role pack for an exact collaborating workflow (where reference matches); such reuse remains proposed.

## Privacy and scope
Source-specific boundary: **Treat the review as a classroom exercise. Credit the original drawing and the counterexample separately. Make no claim about priority.** The only data projected by the local checker is a fictional case reference and review state; all domain details remain private fixture evidence. The named allowed projection is a demonstration, not real authority to publish. Real editions must map permitted fields to owner policy and review before a publication receipt; no source permission is inferred from roles or translated labels.

## Owner references and reuse
Kontexte frame `journal-exploration` is an existing frame ID in the catalogue's pinned index. Candidate analogy only, not a mission created or adopted by the owner.
Selected bindings: koa-workflow.role-rehearsal; kontexte.mission-frames; katalyse.research-return. The domain handoff is required for owner-native use but remains unresolved; references never imply grants. Source evidence dates are capture dates, not live status. Omitted alternatives: Skope (skope.source-discovery): no direct dependency required for local rehearsal; owner contract unresolved.; Mediatheque (mediatheque.evidence-custody): no direct dependency required for local rehearsal; owner contract unresolved.; Kristalizer (kristalizer.knowledge-staging): no direct dependency required for local rehearsal; owner contract unresolved.; Kristal-Manager (kristal-manager.federation-registry): no direct dependency required for local rehearsal; owner contract unresolved..

See REVIEW.md for exact source pins, tests, and qualification gaps.
