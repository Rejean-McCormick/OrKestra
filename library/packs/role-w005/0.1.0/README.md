# R005 — Homeowner: Do both quotes include the shelves?

**role-w005@0.1.0 · revised candidate design only.** Private scope-comparison laboratory; not procurement, budget advice, tender award, renovation instructions, or an operational transaction. All suppliers, dates, drawings, quotes, terms and responses are fictional. Drawings are conceptual numbered component sketches, not dimensioned or executable building plans.

## Functional roles

| Role | Sees / receives | Owns or proposes in exercise | Handoff and acceptance | Source basis |
|---|---|---|---|---|
| Homeowner | Own common scope and legally permitted private replies, current drawing and individual inclusions/exclusions | Number scope lines, ask for clarification, compare and review source evidence; no purchase decision | Each firm receives common drawing and its own questions only; homeowner accepts a reviewed informational grid, not a contract or award | W005 focal D01/D04/D05 |
| First contractor | Common current drawing and its own enquiry/response | Provide first line reply, identify finishes, repeat review on current drawing, supersede obsolete/withdrawn reply | Homeowner receives dated reply in own case; second firm never receives first firm's submission | W005 exact collaborator D02/M42; W066 Carpenter is related focal-role analogy, no automatic contractor mandate |
| Second contractor | Common current drawing and its own enquiry/response | Independently break down built-ins and identify removal responsibility | Homeowner receives dated second reply; first firm never receives second firm's submission | W005 exact collaborator D03; W066 analogy, not native equivalence |

The library and cooperative occupants are requester-role analogies, not homeowner identities or procuring authority. Treat each firm as an independent, scoped evidence author.

## Original source mapping

Source: kOA-Workflow_Code_snapshot.zip / data/roles/W005.json. REVIEW records the exact hash; local step IDs are authored references, not native operations.

| Source | Pattern | Actor | Local step and proof | Guard / dependencies |
|---|---|---|---|---|
| D01 | M03 | Homeowner | step-01: five numbered lines, dated diagram and exact SHA-256 | false; none |
| D02 | M52 | First contractor | step-02: first dated line reply and source drawing; archive as contested if stale or withdrawn | false; D01 |
| D03 | M52 | Second contractor | step-03: separate dated current reply, all scope lines | false; D01; independent of D02 |
| D04 | M23 | Homeowner | step-04: align both current replies by line ID and identify differences or missing detail | false; D02 and D03 plus correction |
| D05 | M06 | Homeowner | step-05: verify grid digest and reviewed-every-line marker against both dated replies | true; D04 |

Original M42 interruption before D04: first reply uses the two-shelf sketch. Ask for fresh copy, repeat line review, and reissue first reply against the three-shelf sketch. Replacement must cite current drawing bytes/date and superseded first reply. The earlier first reply is historical submission, not accepted comparison evidence; independently valid D03 remains complete. Missing reply (unavailable information) is distinguished from wrong or withdrawn drawing/reply (contradictory or stale provenance). No grid is usable until both current line sets match.

## Scenario comparison

| Scenario | Concrete scope | Interruption and recovery | Fictional clarification count |
|---|---|---|---:|
| original | Three distinct numbered shelves, lower cupboard, removal of current bookcase | First reply against two-shelf v1; fresh reply on v2; shelf 2 second finish unspecified, bookcase removal explicitly differs | 1 |
| transfer | Community library three-compartment reading bench, seat pad, and old bench removal | First supplier used two-compartment diagram; new reply includes one unclear compartment; second reply leaves removal responsibility unspecified | 2 |
| correction | Craft cooperative display cabinet, three display shelves, lower supply cabinet and old stand removal | First supplier withdraws even a current-drawing reply; issue new revision against same drawing, keep other firm valid. All inclusion, finish and removal answers explicit, despite differences | 0 |

Five short textual drawing fixtures (current and prior for original/transfer, current for correction) are readable and byte-pinned. They do not specify measurements, installation details or practical construction steps. Each reply is a structured private fictional source record with drawing reference/date/digest, reply date/revision, status, all lines and firm-private terms sentinel. The corrected first reply references the earlier reply; the second reply is retained unchanged.

**Original measure:** Count scope items that still need clarification after both replies arrive.

Count a numbered line once if either firm marks inclusion unclear, or relevant finish/removal detail remains unspecified. An explicit inclusion/exclusion difference, or two different fully specified finishes, is a known difference rather than a missing answer; it is flagged separately. A missing line, duplicate line or wrong drawing blocks the grid instead of guessing. The example counts are fictional, not real procurement or costs. A reviewed grid can explicitly retain unresolved scope questions without choosing a supplier.

## Local rehearsal

Run from repository root:

```sh
python library/packs/role-w005/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w005/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w005/0.1.0/assembly.json
```

Inspect replay.json beside the drawing files. The checker recomputes the two-column grid by stable line ID, not arbitrary source row ordering; checks the actual drawing bytes and dated reply matching, rejects stale or withdrawn replacement, verifies local deterministic JSON digests, and only exposes the private reviewed result after D05. These digest functions are local fixture checks, not a native signing or canonicalization contract. Tests check wrong scope/actor/version, missing/duplicate line, stale reply, altered grid, purchase-choice refusal, private projections and independent completed work. Native release is always false.

Authorized developers may inspect actual kOA-Workflow-Studio.html in the supplied owner snapshot: choose 100 roles, W005, Brief and Rehearse the interruption. Source docs/contract.md distinguishes exercise prerequisites from an actual mandate. This lab neither executes nor replaces that native tool.

## Models / recipes

| Model | Recipe | Boundaries |
|---|---|---|
| capability (homeowner + separate contractors) | focused | One private scope comparison context with separate firm-specific evidence paths |
| capability (same reusable design) | review-context | Private lab plus independent review instance; references edge proposes only a minimal owner-authorized review receipt, not quotes or supplier records |

Both recipes specify organization, territory, language and default lab. Example assembly reuses the model in separate home-alcove and community-library contexts. A real World boundary depends on owning organization, source rights and lifecycle; do not make a dedicated World per focal person or supplier. Candidate reuse with R004/W004 tenant (review of work identity), R066/W066 carpenter (drawing version), R060/W060 procurement officer (separate enquiry context; no award) and starter-personal is design-only. No cross-pack dependency, shared private quote store, or cross-Universe native edge.

## Privacy

| Audience | Candidate information | Not shared |
|---|---|---|
| Homeowner private | Common scope drawing, permitted own-case private replies, reviewed line comparison and unanswered count | no unrelated case data; no purchase, ranking or decision |
| First firm | Common drawing and its own response | second firm's quote, grid, private terms, identity or other case metadata |
| Second firm | Common drawing and its own response | first firm's quote, grid, private terms, identity or other case metadata |
| Public | none | all quotes, private terms, drawing, grid, receipt and decision history |

The fixture_view function illustrates scope/case/audience separation and rejects a denied marker or foreign scope. It does not authenticate a user or determine real rights; a private homeowner fixture report is not a public or contractor payload. Real source rights and owner-local policy remain required. No price, financial recommendation, winner, approval or purchase choice is modeled. No automatic receipt publication.

## Owner selection and review gaps

| Owner | Need/mode | Owner authority and rationale |
|---|---|---|
| kOA-Workflow | required reference | verified native W005/M refs, no workflow engine or replacement Studio |
| Kontexte | optional reference | existing atelier-metal work and carte-incomplete drawing frames, candidate analogies not adopted missions |
| Orgo | required handoff proposal for native use | independent enquiries, Task/Case review and correction; authority and authorization remain Orgo/appropriate domain owner, no actual assignment or purchase |
| Mediatheque | optional handoff proposal | if rights and contract permit, owner custody of exact private drawing/quote snapshots and custody receipt; no independent document authority or publication |

The checkpoint Konnaxion civic proposal is replaced by Orgo operational enquiry review: private work-scope comparison is not a civic decision. Skope not selected because no external discovery or source acquisition is requested; no unauthorized scans. No DaaT connection or IK adoption. No owner-native contract, live permission or receipt established. Review is needed for rights, applicable role mapping, native custody and interoperation before effects.

See REVIEW and validation-evidence.json.
