# W094 — The filter that forgot page two

**R094 | role-w094@0.1.0 | Revised candidate, not an admitted immutable revision**

A local synthetic regression lab makes an interrupted search defect reproducible from a pinned work note. It exercises a small in-memory fictional catalogue; no live library, production software, Orgo, Konductor or Workflow Studio executes here.

## Roles, evidence and authority

| Role | Sees/receives | Owns/proposes | Hand-off and review |
|---|---|---|---|
| Software developer (focal W094) | Failing revision/query, sample, product lead criteria, independent report | D01 saved failing search; D03 exact sample; D04 numbered build, preserved navigation; D06 linked review record | Gives reviewer a scoped pinned note/sample, proposes reviewed record; no release authority |
| Product lead (named W094 actor; W059 project manager analogy for arranging dependent checks) | Reader behavior and return criteria, fictional walkthrough | D02 forward/back and reset acceptance examples; M55 recovery review | Agrees return example with reviewer; only fixture consent, not a real product decision |
| Reviewer (named W094 actor; W080 quality inspector analogy for holding exact failed evidence) | Saved note/sample/build; own independent trace, not developer's expected outcomes during blind rehearsal | D05 dated replay, refusal of incorrect/withdrawn build | Returns own scoped observation, no owner approval or release |

No exact independent Product lead or Reviewer W role was found in the captured authored workflow index. W059 and W080 are narrow verified analogies, not role equivalence, mandate or grant. Actual owner permissions and acceptance remain unresolved.

## Source-to-local decision coverage

All native references map to local evidence only. See replay.json decision_mapping and each scenario's evidence.

| Native decision | Pattern | Actor | Local step | Needs | Proof and guard |
|---|---|---|---|---|---|
| D01 | M31 | Software developer | step-01 | — | Pinned failing revision, query and real faulty trace; source unguarded |
| D02 | M08 | Product lead | step-02 | D01 | Forward/back/clear criteria and page reset; source unguarded |
| D03 | M15 | Software developer | step-03 | D01 | Pin of fictional sample, total three pages, deterministic title plus ID order; source unguarded |
| D04 | M42 | Software developer | step-04 | D02, D03 | Numbered local corrected build and exact sample/note pins, expected result IDs; source unguarded, interruption gate |
| D05 | M32 | Reviewer | step-05 | D04 | **Guarded**: independent itinerary report, date, exact build, sample and note, fictional reviewed evidence |
| D06 | M58 | Software developer | step-06 | D05 | **Guarded**: exact starting revision, build, note/query, sample and reviewer report hash; fictional reviewed evidence |

M55 interruption **before D04**: “Readers use the back button too” (Product lead). Source recovery: “Repeat the walk-through on the sample catalogue and agree on a return example with the reviewer.” Proof: “The page change test includes the reader’s return path.” Before recovery, D01–D03 remain complete and D04–D06 are blocked in all three scenarios. The fixture verifies both page-two→page-one and reset→back return examples, including same branch, exact scope, note, build and sample fingerprints. If D02 fails, independently prepared D03 remains complete; no fabricated approval or role reassignment.

## Executable local search and scenario results

The model state is a query, selected branch (or explicit null), and one-based page. Each next action pushes the prior state; back pops and restores it; clear resets branch and page while preserving query. The data algorithm filters by case-folded title substring and branch, sorts by case-folded title and stable ID, then slices. A separate expected-result method pre-orders IDs, selects all matching IDs then splits into branch IDs; the literal expected itinerary is independently authored in fixture data. Broken start versions deliberately drop the branch during forward or return; the corrected algorithm must match *both* page IDs and navigation state, not a generic success token.

| Scenario | Sample / defect | Expected filtered page 1 → 2 | Reset / return proof |
|---|---|---|---|
| Original: fictional library | 12 fictional guides, 4/page; lost branch A on next | F01,F03,F05,F07 → F09,F11 | Reset F01,F02,F03,F04 (both branches); back restores filtered page 1 |
| Transfer: fictional museum | 9 fictional exhibit entries, 3/page, repeated titles and reversed input order, selected site B lost on next | F02,F04,F06 → F08 | Reset F01,F02,F03 (both sites); ties stable, back restores B |
| Correction: fictional training catalogue | 12 manuals, 4/page; starting revision drops A on back. Earlier report has the same result IDs but withdrawn build identity. | F01,F03,F05,F07 → F09,F11 | Both return paths corrected; report with unchanged trace but wrong build must be refused until current receipt is generated |

Source measure: **Minutes a reviewer needs to repeat the search from the saved work note without asking the developer for details.** Fictional walkthrough clocks are 09:00→09:03, 09:00→09:04 and 09:00→09:05, respectively (3/4/5 minutes, zero fictional questions). These are illustrative scripted values, explicitly not measured human durations. To measure with a real authorized reviewer of this synthetic exercise, deliver ONLY the packet; start a timer when they receive it, stop after the six actions and record elapsed minutes, number of clarifying questions, report identity and any missing information. No human timing or actual organization acceptance is claimed.

## Reproduction

From repository root, Python 3.11+ standard library:

```sh
python library/packs/role-w094/0.1.0/check_replay.py
python library/packs/role-w094/0.1.0/check_replay.py --packet original > /tmp/w094-packet.json
python library/packs/role-w094/0.1.0/check_replay.py --replay-packet /tmp/w094-packet.json
python library/packs/role-w094/0.1.0/check_replay.py --review original
python -m orkestra preview library/packs/role-w094/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w094/0.1.0/assembly.json
```

Use a suitable scratch path. Use transfer or correction in place of original for the other cases. The packet contains only the closed saved work note and exact sample, not the expected IDs, developer trace, or review result; the replay-packet operation loads those two data objects only and computes the actual trace. The full check independently compares the trace and tests deliberately malformed or stale inputs. The hashes are deterministic local SHA-256 over sorted compact JSON, not owner signatures or real production version hashes. In an authorized native-source inspection, open supplied kOA-Workflow standalone kOA-Workflow-Studio.html, select 100 roles and W094, then Brief/Rehearse to examine M55 before D04. Owner docs/contract.md describes 1.1 role exercises. No native tooling was run, no adapter or native execution is implied.

## Models and reuse

| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Bounded developer/product lead/reviewer fictional sample lab |
| capability | review-context | lab (default), review | Separate preparation and independent review contexts; typed references relation for proposed permitted note/receipt only |

Organization, territory, language parameters support reuse. composition.json pins the fuller recipe; assembly.json plans focused in fictional library A and separate-review recipe in fictional museum B. No shared record, permission inheritance, native World creation, cross-Universe edge or actual deployment. Possible later reviewed combinations: W080 exact inspection evidence and W059 dependency coordination; the associated sibling role packs are proposals only, not runtime dependencies. A real preparation World may retain the sample and development record; review authority and evidence remain with a separate owner-governed review context. A returned scoped receipt is a proposed handoff, not publication.

## Privacy and owner composition

Source boundary: **Work on a local sample catalogue with fictional entries. Keep patron searches and live library records out of the review.** All fixtures have fictional rows and scopes. Private: raw query, sample, trace, starting revision, reviewer report; real patron searches and live records are prohibited, not ingested. Local candidate projection after full verified recovery and exact fictional permit allows only scope, build, sample_sha256, note_sha256 and status. Missing/wrong scope, wrong build, missing review or alleged real public release yields no projection. No actual publication or authority.

| Owner capability | Decision / authority gap |
|---|---|
| koa-workflow.role-rehearsal | Required design reference to W094/M IDs, no native execution. |
| kontexte.mission-frames | Required design reference to existing notice-ambigue frame, a documented analogy for unclear instructions, not an adopted native mapping. |
| konductor.agent-run | Required unresolved handoff **only for planned owner-native automated regression review**, not the manual/offline checker. The archived reference ABI 2.0 is structural, not qualified/adopted; owner authority, policy, exact contract/mode and receipt needed. No RunMandate or execution. |
| katalyse.research-return | Omitted: no research/canon return needed for regression evidence. |
| interaction-kernel.adopted-profile | Omitted: no exact adopted bilateral profile/TCK or need for a bus. |
| koa-graph.architecture-view | Omitted: C0 read-only architecture projection is not a runtime registry; no need to query it to reproduce sample search. |

The selected bindings connect candidate references only; planner blocks required Konductor handoff in both scopes. See REVIEW.md for exact evidence and integration caveats.
