# R014 · The square I left on the kitchen table

**role-w014@0.1.0 — revised candidate design only, awaiting maintainer admission**

An independent adult learner resumes a paper-tile comparison after an interruption by preserving a marked diagram and an explicit question. The learner restores a fresh version from the correct private notebook page, verifies the outside and shared edges and obtains optional study-partner feedback only after independent resumption. The pack is a fictional learning-continuity foundation, not a replacement notebook, navigation shell, assessment engine, Math Atlas course, physical construction plan or owner runtime.

## Roles, ownership and feedback

| Local role | Verified W-source relationship | Sees/receives | Owns/proposes/hands off | Acceptance boundary |
|---|---|---|---|---|
| Adult learner | W014 focal actor D01/D02/D03/D05 and M45 exception | Own private notebook, saved marked diagram and question; scoped partner recount | Saves open question, restores exact current page without overwriting history, traces outer/internal edges, requests optional feedback and explains comparison | Study partner independently checks counts; learner chooses sharing only, not owner permission |
| Study partner | W014 authored actor D04; no separate asserted focal W identity | Only two selected diagrams and selected question, after unaided resumption; no raw notebook or history | Independent fictional recount and explanation of extra shared edge | Feedback returned within fixture scope; not assessment, credential, owner approval or publication |
| Vocational instructor / optional facilitator | W020 verified focal role; analogy for distinguishing guided from independent practice | Exact selected diagram/question reference only after learner opts in; no full notebook | Private fictional suggestion and acknowledgment; does not score or certify | Individual learner can acknowledge; actual education owner controls assessment/authorization |

W020 concerns a sewing-workshop practice sample and assistance, not tile mathematics; M38/M57/M37 in the extra feedback model are analogies rather than an upstream W014 route or a claim of instructor suitability. No actual trade instruction, grade, certification or academic judgment. The W014 Study partner is a named collaborator, not an invented native role ID.

## Exact source decision mapping

| Native decision | Pattern | Native actor | Local step / evidence | Prerequisite | Source guard |
|---|---|---|---|---|---|
| D01 | M22 | Adult learner | step-01: exact marked row, ten outside edges and open question, linked saved page/version/digest | none | false |
| D02 | M31 | Adult learner | step-02: two-by-two arrangement beside earlier row, same question and row digest | D01 | false |
| D03 | M17 | Adult learner | step-03: fresh linked entry digest, all eight outer and four shared edge segments | D02 | false; held until valid M45 recovery and unaided resume |
| D04 | M33 | Study partner | step-04: independent authored recount marks, counts and exact diagram digests | D03 | true, fictional actor/scope/revision/guard |
| D05 | M56 | Adult learner | step-05: own explanation referencing both diagrams and number of removed outer sides | D04 | true, fictional actor/scope/revision/guard |

Original exception before D03: M45, Adult learner, **The saved page opens an older sketch**. Source action: match the paper drawing to the saved question using ten edge marks. Required source recovery: copy the marked row into a fresh entry and link the earlier sketch for comparison. Proof: restored row and question on one notebook page. The verified source actions, proof, actor, places, prerequisites, confirmation flags and exception are captured in replay.json.

W014's source graph is linear. Preserve D01 and D02 upon interruption and leave D03–D05 held; there is no invented parallel source branch. The correction variant demonstrates a separate previously completed private note preserved by digest as well as preserving original notebook history.

Source success measure: **Count earlier pages reopened before the learner can resume the unfinished comparison unaided.** For this local fixture, count earlier-page reopen events (including repeated opens) before the first valid unaided resume. Also report distinct earlier pages separately to disambiguate repeated opens. The new fresh-entry opening and later peer feedback do not count. Events are authored fictional, never user tracking data. This explicit operational interpretation is a reviewable decision, not a claimed source-owner metric definition.

## Paper geometry and concrete rehearsals

Cells are integer [column,row] positions on a small schematic. Edge marks are canonical pairs of endpoints, not guessed totals. Every unit edge belongs to either one square (outside) or two squares (shared); count each shared edge once. For n tiles and s distinct shared edges, outside = 4n - 2s.

| Case / scope | Trigger and arrangement | Interruption and recovery | Authored metric and counts |
|---|---|---|---|
| original / private-math-notebook | Pause the four-tile row (1×4) after marking ten outside edges. Arrange four tiles 2×2 after returning. | Old sketch is a different three-tile drawing; reopen it and the verified marked row, make a new linked page containing the same row and question. | 2 earlier-page reopen events / 2 distinct; row 10 outside, 3 shared; square 8 outside, 4 shared. |
| transfer / community-numeracy | Fictional community numeracy workshop paper exercise comparing a strip of six tiles with a 2×3 rectangle. The bookmark retrieves the older instruction/sketch page. | Reopen old page and marked strip twice (four events), preserve history, restore question and fresh linked entry before feedback. | 4 reopen events / 2 distinct; strip 14 outside, 5 shared; rectangle 10 outside, 7 shared. Two extra shared edges remove four outer sides. |
| correction / private-correction | Four-tile self-study notebook has obsolete sketch and a later rejected draft marking a shared edge as outside. | Refuse bad draft, preserve rejected history and independent completed note, restore verified marked row/question into fresh entry, trace correct square. | 3 reopen events / 3 distinct; 10→8; exact rejected-page refusal, no overwrites, independent note digest preserved. |
| individual-feedback / private-facilitator-review | After independent resumption a learner chooses to request feedback; an old reference can point to rejected sketch. | Hold suggestion until selected current two diagrams/question digest and exact individual recipient match. | Private suggestion and acknowledgment only; no real assessment or notebook access. |

See diagram-preview.txt for a readable tile view (each [#] is a square); replay.json contains complete outside/shared endpoint lists, saved page IDs, raw page digests and exact fictional reopen/resume/feedback events. Inspect D01 and D02, then confirm M45 recovery copies rather than replaces the saved row, links its exact history, and precedes D03. Trace the edge lists or count each tile's four sides, subtract twice each shared side. The independent study-partner fixture recounts exact marks, and D05 verifies the explanation formula on the two diagrams. The check rejects duplicated/missing tiles, shared edges marked as outside, wrong version/question, overwritten history, forged source link, prompt before claimed unaided resumption, wrong guard/actor, stale or invalid count, and cross-scope projections.

The checker is a bounded assignment-specific fixture check, not general geometry software, actual notebook synchronization, a personal history collector, workflow runtime, grading or authority engine. It cannot establish whether a real learner resumed unaided. All counts are from authored events, not individual learner records.

## Models and recipes

| Model | Role/scenario coverage | Recipe |
|---|---|---|
| capability | Adult learner and study partner; original four-tile, six-tile workshop, correction; three dossiers | focused: lab default |
| feedback | Optional instructor analogy and adult learner; individual-feedback; one dossier | review-context: lab default + feedback |

Recipes use organization, territory and language parameters. The fuller recipe proposes an exact reference to the selected diagram/question material for individual feedback, not a shared notebook or automatic new World. Existing personal or educational owner contexts should be reused where appropriate; real World boundaries require owner-specific independent data/lifecycle/authority. Three assembly contexts reuse the same design digest across separate fictional organizations; the workshop French locale is a parameter case, not translated content or language-based permission.

Suggested reuse: a reviewed R011 shape/route-correction laboratory, R012 evidence-revision exercise, or R020 practice/assistance review may complement an independent learning environment, but no sibling or previous revised candidate is a dependency. Other contexts require their own scope and owner policy. The candidate handoff references only exact selected material with a separately authorized owner receipt if ever qualified. No native receipt or real notebook publication is produced.

## Explicit privacy projection

| Information | Selected study-partner feedback view | Individual learner/facilitator | Actual public / other context |
|---|---|---|---|
| Two diagrams (cells and marked edges) and chosen question | Exactly these three fields once valid current resumption is established | Selected material only if appropriate owner policy and authorization | Denied |
| Rough work, whole notebook, page IDs/history and reopen events | Excluded | Owner private; not required for feedback | Denied |
| Rejected sketch, unrelated completed note, private personal notes | Excluded | Separate learner history only if owner permits | Denied |
| Private feedback/acknowledgment, any individual assessment | Excluded from selected diagram view; no actual assessment | Exact current selection digest and recipient-specific fictional feedback only | Denied |

The selected projection constructs exactly row_diagram, comparison_diagram and question, with no page history, reopen counts, private notes, explanations, grade or other attempts. The individual feedback preview checks exact source scope, revision, selection digest and recipient; no cross-context or public response. Fake private sentinels are authored solely to verify non-disclosure. No identity, consent, grant, real authorization, actual policy compliance or publication is established.

## Owner references and boundaries

The actual Kontexte neutral catalogue v0.2 verifies both the checkpoint's ponts-a-tester (bridge-model resistance, primary-4) and journal-exploration (observation journal, primary-3). Selected journal-exploration as a closer thematic analogy for preserving a precise question; the old frame is retained as a mapping/decision note, not silently discarded. Neither is an approved adult-learning course or actual mission; no content copied or curriculum alignment claimed.

| Owner capability | Disposition |
|---|---|
| koa-workflow.role-rehearsal | Required W014 source reference and W020 analogy; native Workflow Studio retains source role rehearsal. |
| kontexte.mission-frames | Required existing frame reference; no mission bank or executable native frame. |
| ekole.learning-workspace | Required proposed learning continuation and individual feedback handoffs; owner learning state and scoped permission remain unresolved. |
| keyflow.parameter-forms | Optional reference for stable multilingual IDs and local draft form preview; not a new engine, submission, API or grant. Source v0.1 supports local draft, not official publication or multiuser authority. |
| lattik.knowledge-navigation | Reviewed, not selected; derived knowledge navigation is not a private notebook restoration service or global shell. |
| uckk.academic-site | Reviewed, not selected; possible separate educational context, no owner bridge or school status claim; Moodle/course owner retains permissions and state. |

All six owner archives and every catalogue evidence file for those owners verified. Additional owner contract/instruction locators and hashes recorded in source-verification.json, including KeyFlow IMPLEMENTATION_STATUS.md. Actual owner-specific contracts do not imply OrKestra adoption. Required handoffs remain blocked. No actual learner data, grading, credential, live source, translation or deployment.

## Reproduce

From repository root after installing baseline dependencies:

```sh
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python library/packs/role-w014/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w014/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w014/0.1.0/assembly.json
# Expected digest mismatch rejection:
python -m orkestra assembly library/packs/role-w014/0.1.0/negative-binding-pin.json
```

For authorized owner inspection, use original snapshot local kOA-Workflow-Studio.html, choose 100 roles, W014 (or hash #W014/D01), Brief and Rehearse the interruption. Check D01/D02; exercise the R1 recovery before D03 and then guarded D04/D05 in the owner's tooling. docs/roles.md and docs/contract.md describe the role exercise. Owner-native rehearsal/adapters were not run here. No simulated or native owner action is manufactured.

See REVIEW.md and checkpoint-digests.json. The revised bytes at reserved ID/version 0.1.0 require explicit maintainer review or a successor version decision; do not silently replace an admitted immutable revision.
