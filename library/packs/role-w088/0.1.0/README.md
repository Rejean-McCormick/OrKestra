# W088: Can another lab count the edges?

**R088 | role-w088@0.1.0 | Revised candidate, not an admitted immutable revision**

A researcher preserves a specific drawing edition and its assumptions so another lab can independently reconstruct and count exposed edges, even after an atlas changes. This local exercise uses only fictional unit-square grids. It is not a replacement for Workflow Studio, Katalyse, Kristal Math, an owner evidence store or a publication service.

## Work boundary and collaborating roles

| Fictional role | Sees and receives | Owns and proposes | Review or handoff |
|---|---|---|---|
| Researcher (W088 focal role) | Cited edition, rule, own staircase notebook, assistant observation, blind lab report | D01 exact drawing/rule pin; D02 incremental count; D04 answer-free packet; D06 comparison and limitations | Requests independent D05 recount; proposes classroom review note to authorized research context; cannot grant publication or upstream changes |
| Lab assistant (W088 named actor; W019 course-assistant analogy only) | Same scoped rule and edition, own counterexample coordinates | D03 independently records square placement and rule violation | Returns counterexample observation with separate credit to researcher; no authority over D02 or D05 |
| Independent researcher (W088 actor, separately scoped assignment of the same focal capability) | Answer-free issued packet and recovery instructions; not the author tally, assistant answers or private notebook | D05 independently reconstructs and computes unit-segment counts; rejects ambiguous, stale or wrong-scope evidence | Returns scoped fictional review observation and limitations; does not accept canonical truth or publish |

W088 names both collaborators but supplies no separate role ID for lab assistant; W019 is a verified authored course-assistant reference, not an equivalence or permission. Native permission and reviewer acceptance require actual owner policy. All role descriptions are local responsibility proposals.

## Decision coverage and scoped interruption

See `replay.json` decision_mapping, source_exception and each scenario's evidence entries. Native IDs are references only, not activated operations.

| Source decision | Pattern | Actor | Local step | Prerequisites | Proof and guard treatment |
|---|---|---|---|---|---|
| D01 | M16 | Researcher | step-01 | — | Exact drawing revision/hash and full-edge rule; unguarded in source, fixture evidence required |
| D02 | M22 | Researcher | step-02 | D01 | Ordered staircase coordinates and incremental neighbor count; unguarded |
| D03 | M17 | Lab assistant | step-03 | D01 | Separate square/counterexample notebook and violating placement; unguarded |
| D04 | M09 | Researcher | step-04 | D02, D03 | Closed, answer-free packet with both ordered drawings, source pin and separate credits; unguarded |
| D05 | M57 | Independent researcher | step-05 | D04 | Guarded: actual independent segment reconstruction, exact scope/edition, recovered practice placement and fictional guard review |
| D06 | M48 | Researcher | step-06 | D05 | Guarded: comparison of actual records, exact revision and limitations, separate scoped fictional guard review |

Source interruption M56 **before D05**: “The grid axes are reversed.” Researcher labels axes and origin in the packet and repeats practice placement. Recovery proof: both labs place the practice point in the same cell. D01–D04 survive this interruption; D05 and D06 hold. A damaged D02 likewise does not erase the completed independent D03 branch. Guard evidence is fictional; it never establishes real approval.

## Three meaningful experiments

All coordinates, credits, editions and organization labels are synthetic, not claims about a real drawing or research finding. First tile has no prior neighbors; every following tile must share exactly one complete orthogonal unit edge with the occupied shape. Diagonal contact does not count. Count each placement in order, rather than accepting a final number alone.

| Scenario | Concrete trigger and test | Staircase / counterexample totals | Source measure before → after |
|---|---|---|---|
| Original (classroom atlas) | Original drawing changed; second lab initially exchanges axes and lacks origin. Four-tile staircase vs square; fourth square tile shares two edges. Recovery labels axes and reproduces practice cell [2,1]. | 10 / 8 | 2 → 0 |
| Transfer (museum tactile exhibit) | Different fictional organization and longer five-tile tactile pattern, with row-column coordinate convention. Square plus tail violates rule at fourth placement. Recovered coordinate key and practice cell must agree before independent report. | 12 / 10 | 2 → 0 |
| Correction (stale edition) | Superseded four-tile strip has the same exposed edge total as the pinned staircase but different coordinates and revision digest. Refuse apparently matching count; preserve both observations privately, reissue exact pinned drawing and check practice point. | 10 / 8 | 0 → 0 (stale edition still blocks despite complete instructions) |

Source success measure: **Number of undocumented choices the second lab needs to make to reconstruct both shapes.** The local metric counts missing or empty explicit choices among eight instruction fields (unit, origin, axis directions, pair order, placement order, rule, overlap policy). The correction variant shows why a zero metric is necessary but not sufficient. Scope, exact source revision/coordinates, practice placement and credits also matter.

The author method adds 4 − 2k exposed edges when k whole unit edges are shared with prior tiles. The independent method toggles the four undirected unit segments of each tile in a boundary set; the set's size is the perimeter. Both produce per-placement counts and detect the fourth-placement violation. Swapping axes preserves perimeter, so matching totals cannot establish coordinate agreement. Exact drawing fingerprint uses local sorted compact JSON SHA-256, not an owner signature or canonical truth.

## Run a local exercise

From repository root (Python 3.11+; standard library only):

```sh
python library/packs/role-w088/0.1.0/check_replay.py
python library/packs/role-w088/0.1.0/check_replay.py --packet original > /tmp/w088-packet.json
python library/packs/role-w088/0.1.0/check_replay.py --recount /tmp/w088-packet.json
python -m orkestra preview library/packs/role-w088/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w088/0.1.0/assembly.json
```

Use an appropriate private scratch path instead of /tmp if necessary. Repeat packet export for `transfer` or `correction`. For a blind human exercise send only the exported synthetic packet, not the replay file, this answer-bearing README or the author's notebook. The independent recount accepts only the supported fictional instruction format and does not certify the source independently; comparison to the pinned fictional drawing is a separate guard in the full replay. The script reads local fixture data, has no external effects and runs no upstream code. The full replay includes deliberate negative checks for wrong scope, stale revision, missing guard, bad count, wrong practice cell, answer leakage, changed attribution, independent branch retention, denied projection and axis-transpose invariance.

Qualified owner developers could inspect the supplied standalone kOA-Workflow source's `kOA-Workflow-Studio.html`, select the 100 roles view and W088, inspect its source and use Brief/Rehearse to locate the interruption before D05. The archived `docs/contract.md` describes the 1.1 role exercise contract; this instruction is a source-based inspection suggestion, not a tested native adapter or adopted profile. No native UI or code was executed for this branch.

## Models, recipes and scope

| Model | Recipe | World keys | Reusable boundary |
|---|---|---|---|
| capability | focused | lab (default) | Small multi-role preparation/recount exercise; author answers remain separate |
| capability | review-context | lab (default), review | Separate preparation and review contexts, same model; typed references relation proposes only an authorized answer-free packet pointer and later scoped receipt |

Each has organization, territory and language parameters. `composition.json` previews the fuller recipe with the exact pack hash. `assembly.json` previews focused in fictional classroom organization A and review-context in fictional museum organization B using the exact overlay digest; neither inherits any data, rights or identity. Neither model is a native World. A future owner World may hold the preparation work and a distinct independent review World may hold its own reconstruction; actual setup, relationship and data access require owners and policy. Potential reviewed combinations: R019 (credited course review analogy), R096 (reproducibility-related capability); no sibling implementation, dependency, grant or cross-Universe edge is assumed. Only local model IDs appear in recipes.

## Privacy and review boundary

Source rule: **Treat the review as a classroom exercise. Credit the original drawing and the counterexample separately. Make no claim about priority.**

Private fixture fields: author notebook, independent scratch notes, raw evidence, practice recovery, internal receipt, participant identities. The blind packet includes only fictional pins, instructions, practice point, placements and distinct credits; it excludes all answers. The local candidate projection permits only scope, revision, drawing_sha256, totals, excluded_placements, credits, undocumented_choices and status after full recovery, comparison and exact fictional scoped permit. The permit must explicitly deny real public release. Wrong scope/version/digest or missing permit yields no projection. No actual data, public publication, actual rights or priority claim; even candidate fields need real owner-specific permission before release.

## Owner composition and proposed handoffs

| Capability | Local decision | Owner boundary and unresolved gap |
|---|---|---|
| koa-workflow.role-rehearsal | Required reference | Exact W088/M graph only. Owner Workflow Studio remains authoritative; no execution or role grant. |
| kontexte.mission-frames | Required reference | Existing frame `journal-exploration` from the pinned frame index is a candidate analogy; not an adopted mission or replacement bank. |
| katalyse.research-return | Required handoff proposal for eventual native use | Reviewed candidate research return into an authorized context, not accepted canon; Keen Konnect authority retained. No contract adoption, permission or return receipt. |
| mediatheque.evidence-custody | Optional handoff proposal | Possible custody of permitted packet and receipt; does not establish truth or rights. No adopted contract or accepted receipt. |
| skope.source-discovery | Omitted | No source acquisition needed for known pinned fictional drawing; no scans. |
| kristalizer.knowledge-staging | Omitted | No semantic mapping/canon staging required for counting tile edges. |
| kristal-manager.federation-registry | Omitted | No private federation or canonical reconciliation needed. No canon copy. |

All seven are design references with verified pinned evidence, not active native connections. In both assembly contexts the required Katalyse handoff remains blocked; the optional Médiathèque one remains unresolved. No source-specific native interface, permission, qualified mode, receipt or deployment is fabricated. See REVIEW.md for verification, digests and tests.
