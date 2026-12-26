# R013 · Lunch lines on opposite sides of campus

**role-w013@0.1.0 — revised candidate design only, awaiting maintainer admission**

A university learner can map two observed waits without converting observations at different times into a forecast or erasing collaborators' contributions. This capability supports an aggregate-observation schematic, a reader interpretation trial, and a local exhibit preview with verified contributor wording. It is fictional, not a live campus map, a routing or prediction service, an academic record system or a publisher. No actual visitor, student, assessment, queue or geographic coordinate is used.

## Roles and handoffs

| Local role | Verified source relationship | Sees/receives | Owns/proposes/hands off | Acceptance boundary |
|---|---|---|---|---|
| University student | W013 focal actor D01/D03/D04/D06 and M24 interruption | Scoped aggregate field sheets, schematic, peer note and exact agreed-credit wording | Defines observation scope, drafts map, attaches evidence and credits, proposes corrected exhibit preview | Field partner checks current caption, peer checks inference; owner alone authorizes real publication |
| Field partner | W013 named collaborator D02; also partner checks recovery preview | Original aggregate observation sheets and exact candidate map/credit revision | Checks start/end separately; records fictional agreement or refuses stale wording; reviews exact narrow preview | Supplies scoped evidence and review, never publication or real credentials |
| Peer reviewer | W013 named collaborator D05 | Fictional map points, dated windows, legend and caveat | Reader interpretation note and individual fictional reader-response list; flags invalid forecast implication | Returns a local trial summary, not a school grade or authority to publish |
| University professor | W019 verified focal role, separate contribution-review analogy | Only an explicitly permitted versioned individual contribution reference and course review context | Private suggestion about contribution history, not actual assessment criteria/grades | Learner acknowledges privately; course owner retains academic record, grant and release decisions |

Field partner and peer reviewer occur as W013 actors, not separate verified focal-role W IDs; their workflow_refs refer to the authored scenario not role mandates. W019 is "Who drew the cafeteria map?" and distinguishes private appeal/review from agreed team credits. The new model uses M38/M23/M24 by analogy, not a W019 native graph or new W013 decision. R019 remains an independent assignment. No source actor establishes a real user identity, role membership or right to access course records.

## Exact W013 decision mapping

| Native decision | Pattern | Native actor | Local step / evidence | Prerequisites | Source guard review |
|---|---|---|---|---|---|
| D01 | M03 | University student | step-01: two observation IDs, two-dated-observations-only scope | none | false |
| D02 | M38 | Field partner | step-02: separately bounded dated start/end sheets, aggregate only | D01 | true; require matching fictional partner, scope, revision, confirmation |
| D03 | M20 | University student | step-03: independent 9-by-5 schematic with two distinct positions | D01 | false |
| D04 | M30 | University student | step-04: both calculated waits attached to their exact sites, date/time, agreed fieldwork/design roles and observation-only caveat | D02 AND D03 | false |
| D05 | M33 | Peer reviewer | step-05: separate reader-response list and check for misleading forecast implication | D04 | true; require fictional reviewer, current map revision and confirmation |
| D06 | M48 | University student | step-06: full caption and two dated points in corrected exact preview, partner check and precise scoped review digests | D05 | true; require fictional confirmation plus M24 recovery; no actual posting |

Actual source IDs and flags are in replay.json, including native action, proof, place, prerequisites and the original exception. Local IDs are stable only in this pack. D02 and D03 are independent after D01; withholding one does not erase the other. D04 depends on both. **Before D06: The exhibit crops the credits (M24, University student).** Source action: check map and contributor line at the narrowest exhibit width. Recovery: move credits into the caption and ask field partner to check the new preview. Proof: full credits visible with the two points.

Source success measure: **Count readers who can locate both observations and explain why the map cannot predict tomorrow’s wait.** The check counts only readers meeting both conditions. Trial responses are explicitly authored fictional evidence, not real user research or observed school performance.

## Rehearsal scenarios

| Scenario / scope | Explicit fictional observations | Interruption and recovery | Expected fixture result |
|---|---|---|---|
| original / c4-campus | C4 paper campus: East counter, 2030-05-10 11:30–11:33 (3 min), West 12:40–12:47 (7 min). Dates/windows chosen for simulation, not historical claims. | 40-character exhibit footer visibly cuts the credit; replace footer with separately wrapped caption lines and obtain fictional partner review of exact current map and preview digests. | D01–D05 retained; D06 held until recovery; all 3/3 authored readers locate both points and explain nonprediction. |
| transfer / library-workshop | Fictional community library volunteer workshop: North desk, 2030-06-01 09:00–09:05 (5 min); South desk, 2030-06-02 10:15–10:17 (2 min). Different venue, purpose and days. | Bulletin crops contributor footer; new caption includes both agreed roles and different-date/time limit. | 2/3 fictional readers meet both conditions; one predicts tomorrow's wait and is flagged for further explanation. |
| correction / campus-credit-correction | Fictional C4 aggregate windows retained, separate location sketch retained. Old map used a withdrawn design-credit alias. | Refuse withdrawn exhibit, maintain the source-sheet and location-sketch hashes, substitute current agreed role-only credit, check exact successor preview. | D06 held until full successor credit and review; 2/3 readers meet both conditions (one locates only one point). |
| private-contribution-review / campus-course-review | Fictional learner asks for a private contribution explanation after a credit wording revision. | Withdrawn reference holds individual feedback; verify exact current map and sketch digest, source scope and recipient. | Individual suggestion and acknowledgment only, no grade/appeal/real academic decision, no assessment in exhibit. |

The local test uses a small integer schematic (columns 0–8, rows 0–4). It places A and B at the exact independent locations, calculates elapsed minutes from the start/end sheets, checks distinct windows and requires neutral OBS markers rather than a ranking or forecast. The 40-character ASCII preview demonstrates actual content truncation using a long one-line footer and then wraps role credits into separate caption lines. See exhibit-preview.txt, which is generated from replay.json and checked byte-for-byte; open in a monospaced text editor. In the corrected preview both points, date/time/duration, caveat and full current credit words are visible. This is a bounded character-cell fixture, not a tested website, responsive layout or actual campus floor plan.

To reproduce by hand: compare start/end minute fields, locate A/B in the schematic, read each timestamp and count, answer "Can this predict tomorrow's wait?" using the separate time windows; inspect draft footer versus corrected caption. Reader trial is deliberately independent of any actual user and requires both observation IDs plus the explanation of why future waiting times are unknown. Incorrect forecasts or missing location remain review findings; a completed local rehearsal does not imply mastery, final admission or actual publication. No inference about tomorrow is computed.

## Model / recipe matrix

| Model | Roles, scenarios and dossiers | Recipe |
|---|---|---|
| capability | Student, field partner, peer reviewer; original, library and correction, three dossiers | focused: lab default |
| contribution-review | Professor and student; private-contribution-review; one dossier | review-context: lab default + review |

Both recipes carry organization, territory and language. The fuller recipe adds a private contribution-review boundary referencing the exact candidate map contribution without copying assessment state. Use existing native course/learning contexts where appropriate; actual World separation is determined by owner lifecycle and independent scope, not by role or model count. Three independent contexts in assembly.json reuse exact design bytes; the library French locale is a parameter example, not a claim of multilingual content or authority. No cross-context private data access.

Potential reuse with reviewed R019 professor contribution-review work, R012 evidence comparison, or an educational composition; these are proposed references, not dependencies or admission. No R011 or R012 revised contribution is merged. For an actual academic exhibit, editorial publication and receipt depend on owner-approved rights, policy, identity, current revision and exact disclosure scope. No receipt is produced by this lab.

## Privacy, credit and projection

| Information | Fictional exhibit preview | Individual course review | Other organization or actual public |
|---|---|---|---|
| Two aggregate observed points, dates/windows, duration, schematic positions, limitation | Only current allowed points and wording after D06, exact scope and revision | Relevant individual reference only under real owner policy | No actual release |
| Agreed fieldwork/design wording | Only both current agreed role labels, visible in validated caption | Contribution reference if authorized | Denied absent separate owner publication |
| Withdrawn/unagreed credit, contributor private identity | Excluded; stale version refused | Owner-owned history only if authorized | Denied |
| Raw source sheets, reader responses/counts, individual assessment notes | Not projected; aggregate derived observations only | Separate source/attempt scope if authorized | Denied |
| Private course feedback and acknowledgment | Never included | Exact source scope/revision, map and sketch digests, recipient only | Denied |

An exhibit-shaped local view is built with an allowlist (revision, points, credits, caveat, preview_lines), not a copy of private fixtures. The preview audience is an explicitly fictional exhibit reviewer, not a public endpoint. The field partner check must reference exact current preview and map hashes, not just a token or role label. Unagreed wording, withdrawn credit, stale or mismatched revision and incomplete recovery hold the preview. Separate individual course feedback checks scope, exact recipient and contribution/map digests. Fake private sentinels exist only to test non-disclosure; no actual identity, grade, assessment or contribution dispute is recorded. Real permissions, authentication, consent and owner release policy remain unimplemented and unresolved.

## Owner selection and authority gaps

Kontexte frame journal-exploration is verified in the actual pinned index and neutral catalogue v0.2. Its exploration-journal theme concerns observation precision and recording measurements, with suggested primary-3 level. It is only a thematic analogy, not a university-validated course, native mission or right to reuse content.

| Owner capability | Candidate disposition |
|---|---|
| koa-workflow.role-rehearsal | Required reference W013 and W019 analogy; native owner tooling retains actual rehearsal authority. |
| kontexte.mission-frames | Required frame reference only; no mission bank or live frame execution. |
| uckk.academic-site | Required proposed academic exhibit and separate contribution-review handoffs; Moodle/course owner retains learner state and permission, publisher/editorial owner retains actual publication. UCKK is a separate academic scope, not a civic universe or accredited university claim. |
| uckk-assets.academic-content | Optional versioned content/corpus and rights reference, no copied assets, contracts or software assumption. |
| inkuisite.assessment | Optional reference for private attempt and feedback projections, not invocation, exams, grades or credentials. |
| lattik.knowledge-navigation | Reviewed but not selected; its derived knowledge maps are not physical campus maps, global shells, proof or authorization. No semantic data acquisition required. |

All six owner archives and every corresponding frozen catalogue evidence locator verified. Actual UCKK projection contracts documented for specified consumers do not establish adoption of an OrKestra exhibit or course-record bridge; version-specific grant and native contract remain missing. UCKK-Assets is content, not software or runtime state. Source snapshot statements about sites are archival, not checked live claims. Additional owner file references in source-verification.json.

## Reproduce the local evidence

From the original consolidated repository with only this candidate staged:

```sh
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python library/packs/role-w013/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w013/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w013/0.1.0/assembly.json
# Expected rejection: forged binding pin
python -m orkestra assembly library/packs/role-w013/0.1.0/negative-binding-pin.json
```

Use the source owner's standalone kOA-Workflow-Studio.html offline, if authorized, choose 100 roles and W013 (or local #W013/D01 hash); use Brief and Rehearse the interruption. Observe independent D02/D03, then R1 before D06 and owner tooling's guarded confirmation. docs/roles.md and docs/contract.md document the actual exercise. No native owner session execution or adapter here; only assignment-specific executable fixture validation.

See REVIEW.md and checkpoint-digests.json. Changed bytes are an alternate reserved 0.1.0 candidate, not permission to replace immutable admitted bytes. No operational deployment, publication, real grade or permission.
