# R012 · Two suns at the same minute

**role-w012@0.1.0 — revised candidate design only, awaiting maintainer admission**

A secondary-school student sees the same icon in a control and a measurement log and needs to communicate that a request is not an observation. This laboratory provides reusable evidence literacy: retain original field labels, values, units and times, align only supported time references, propose two distinct symbols and let a peer classify four unseen entries. It is a fictional paper/model activity, not device control, an operational greenhouse, a general time-series engine, a real school assessment or a new native World.

## Roles and authority

| Local role | Verified source relationship | Receives/sees | Owns/proposes/hands off | Acceptance boundary |
|---|---|---|---|---|
| Secondary school student | W012 focal role D01/D03/D04/D05 | Own scoped mock logs, original field label from lab partner and current time-reference evidence | Flags issue, copies reading, proposes captions, revised key and practice rows; hands practice projection to peer | Peer tests the legend; student cannot approve device operation, school permissions or publication |
| Lab partner | W012 authored actor D02 and M23 interruption | Source control row and scoped common-start evidence | Checks the actual request field; locates recorded start or repeats only a simulated trial; refuses stale export | Provides fictional reviewed reference to student; cannot infer permission or fill missing data |
| Peer reviewer | W012 authored actor D06 | Revised key and four unseen fictional rows, no private source key while attempting | Independent classification and prompt flags; afterwards compares to original source with authorized reviewer fixture | Returns fictional ambiguity/count observation, not a school grade |
| Secondary school teacher | W016 focal role; separate analogy for reviewing missing-data uncertainty | Exact permitted individual attempt reference and current revision only | Proposed private suggestion and review of unknown interval; no credentials or marks | Learner acknowledges suggestion, real learning/assessment authority stays with school and appropriate owners |

Lab partner and peer reviewer are named W012 source collaborators, not independently asserted native focal-role IDs. W012 in their workflow_refs means participation in the authored route, not separate authority. W016 concerns gaps in simulated greenhouse readings; its W016 teacher role is verified, but local feedback actions are analogies (M38, M57, M54), not new native W012 or W016 decisions. R016 remains a separate assignment. Guardian/teacher/school participation and age applicability require real owner review; no school approval is represented here.

## Exact source-to-local coverage

W012 is the pinned source identity. Local step identifiers have meaning only under this pack and scenario. Source guard booleans are authored confirmation flags, not credentials or permissions.

| Decision | Pattern | Native actor | Local step and payload | Prerequisites | Guard review |
|---|---|---|---|---|---|
| D01 | M40 | Secondary school student | step-01: two raw row references with question about identical symbol | none | false |
| D02 | M38 | Lab partner | step-02: exact original request field and raw row | D01 | true; require fictional actor, matching scope/revision and confirmation |
| D03 | M17 | Secondary school student | step-03: raw measured value, unit and elapsed sample minute; origin unknown until reviewed | D01 | false |
| D04 | M23 | Secondary school student | step-04: pair IDs, aligned wall minute, separate REQUEST/READING captions, historic alignment status | D02 AND D03 | false; hold until exact common marker and both scoped sources match |
| D05 | M18 | Secondary school student | step-05: revised key and four new unlabelled items, distinct from training examples | D04 | false |
| D06 | M54 | Peer reviewer | step-06: exactly four independent responses; compare to private source fields, exclude prompted correct labels | D05 | true; require fictional peer, exact revision, scope and confirmation |

D02 and D03 are independent branches after D01; if one is refused or absent, the other remains available and D04/D05/D06 remain held. The preserved W012 exception is before D04, M23, Lab partner, **One clock starts at zero**. The source action seeks the recorded start and matches elapsed minutes to the wall clock; if missing, repeat the simulated trial with a shared start marker. A common time reference is the proof. The actual source action/proof/prerequisites/places and exception are captured in replay.json, with verified source hashes.

Source success measure: **Count how many of four unseen log entries a classmate labels correctly without prompting.** The replay counts authored fixture answers; it neither measures a real student nor calculates a formal grade.

## Illustrated fictional cases

All times are integer minutes on invented classroom-paper timelines; no real device timestamps or equipment IDs. The marker contains a scoped run, revision, shared wall minute and elapsed zero. Matching timestamps by appearance alone is insufficient. A request does not imply action occurred; a measured value is an observation only. Integrity pins do not establish actual truth.

| Case / scope | Original evidence and interruption | Scoped recovery | Authored trial and expected count |
|---|---|---|---|
| original / s6-classroom | Both yellow-sun icons: request at wall minute 720 (noon) and fictional 12 lx reading at elapsed 0; elapsed origin is absent | Preserve both raw rows, leave their historic alignment unknown; new fictional run has shared marker 735 and elapsed sample 2, giving matching wall minute 737 with new 14 lx reading | Four unseen entries, two request/two reading, all right without prompts: 4/4 |
| transfer / theatre-paper-lab | Youth theatre paper rehearsal: bell cue at wall 900 and fictional sound sample 42 dB at elapsed 5; no confirmed start yet | Retrieve same-run recorded start 895; 895 + 5 = 900. Original rows can now be paired with separate cue and measured-sound captions. No physical sound or equipment claim. | A peer substitutes REQUEST for one READING; 3/4 unprompted, one incorrect item identified; legend needs review |
| correction / s6-clock-correction | Request at minute 730 and raw 18 lx reading with reset elapsed zero. A later export inserts a zero for a missing interval and is withdrawn, not used as a sample. | Partner explicitly refuses withdrawn export; retain raw rows and historic interval as unknown (null), preserve independent completed note by digest; new fictional run marker 750 + elapsed 3 = wall 753, new 20 lx reading | Four correct classifications but one prompted; 3/4 unprompted, prompted ID flagged. No claim of recovering the historic minute |
| individual-review / s6-clock-correction-feedback | Teacher receives a candidate attempt reference that may name withdrawn export | Hold at prepare-feedback until source scope, current run, revision and exact fictional attempt digest match; private suggestion and acknowledgment | Individual response only; no grade, real learner, inferred mastery or public release |

All three source-route scenarios retain D01/D02/D03 and block D04–D06 prior to recovery. A revised legend is proposed even when the peer trial reveals an incorrect/prompted item: test completion is not successful mastering, owner acceptance or final publication. The case-specific replay catches absent or mismatched marker, incorrect arithmetic, cross-scope records, wrong unit, stale revisions, actor or guard mismatch, duplicate/pre-seen items, incorrect icons, incomplete attempts, and unauthorized preview.

### Peer trial activity

The two-part revised key uses ASCII symbols `[>]` for REQUEST and `[~]` for READING, with words as well as symbols. In each case practice rows are separately authored and have stable IDs distinct from the training pair. To rehearse manually, inspect the D05 payload in replay.json (key and unlabelled examples only), label the four rows without looking at practice_source_private, then compare the label to the original field and value/unit shape in the fictional private source records. Count correct labels only where prompted=false. For the theatre analogy, "request" means a mock sound cue, not a measured sound level. Report an incorrect classification as a candidate ambiguity for revision, not an academic judgment.

The checker verifies this fixed W012 rehearsal and authored evidence; it is not an assessment engine or a clock synchronization service. No external field values, APIs, device addresses, secrets, named children or host records are used. The private source and peer responses exist only as synthetic internal fixture data.

## Model and recipe matrix

| Model | Roles and scenarios | Recipe |
|---|---|---|
| capability | Student, lab partner, peer reviewer; original, theatre, correction; three dossiers | focused: lab default |
| feedback | Secondary teacher and student; individual-review; one dossier | review-context: lab default + private review |

Both recipes specify organization, territory and language. The minimal lab may reside inside an existing educational context; the fuller recipe adds a distinct individual-feedback work boundary, with a typed references edge for an exact candidate receipt, never a shared log or automatic World. Real independent Worlds only where owner-controlled authority, context and lifecycle justify them. The assembly request reuses the design bytes in three independent organizations, including a French locale parameter demonstration; there is no claim of translated content or language-based permissions.

Possible reuse: a reviewed R016 secondary teacher lab, R011 paper-model correction capability or starter-education environment can complement the evidence-literacy capability through approved references. These are suggestions only; none is a dependency or merged contribution. R011's separate paper-route fixture provides no R012 source or data. For a placement/host context, the classroom should use original fictional extracts, not access equipment or import host records; any real report/receipt needs owner-approved audience and rights.

## Privacy projection

| Information | Classroom peer trial | Individual learner / teacher review | External/public/other organization |
|---|---|---|---|
| Current key and four unlabelled synthetic rows (ID, symbol, value, unit, fictional minute) | Explicit fixture-only preview after exact D05; same scope and revision | Permitted only under owner policy in real use | Denied |
| Original field names, raw rows, hidden correct labels, prompt flags, trial responses, individual count | Hidden during trial; reviewer privately compares sources after responses | Exact authorized attempt/role only | Denied |
| Teacher feedback | Denied | Current attempt revision + feedback only for exact fictional recipient | Denied |
| Placement host equipment/access information | Never included | Not needed; never imported or requested | Denied |
| Missing historic interval, independent note and withdrawn export | No raw private history | Owner-scoped review only if needed, retain unknown status | Denied |

The class preview constructs an allowlist rather than serializing the source or answer/attempt data. Separate individual feedback checks source scope, revision, run, recipient and exact attempt digest. Wrong scope, stale revision, incomplete evidence or publicly requested preview yields no payload. Fictional private sentinels represent equipment/access data to exclude, not actual access information or credentials. No grant, authentication result, formal assessment, external credential/grade transfer, receipt or publication is manufactured.

## Owner selection and unresolved contracts

Kontexte frame `lumiere-et-couleurs` is verified in the pinned index and neutral catalogue v0.2. It is a fictional representation and observation theme; the source suggests primaire-3, not secondary education. Use as candidate thematic analogy only; do not imply validated applicability, copy course material or adopt a frame as an executable mission.

| Owner capability | Disposition |
|---|---|
| koa-workflow.role-rehearsal | Required source references W012 and W016 analogy; native Workflow Studio remains owner tooling |
| kontexte.mission-frames | Required frame reference; no mission bank or native deployment |
| akor.collaborative-mission | Required proposal for owner-native coordination; no auto-participation, task or teacher grant; Orgo owns real operational tasks |
| ekole.learning-workspace | Required proposed native learning-attempt and individual-review handoffs; learner state and school/owner review stay with Ekole |
| inkuisite.assessment | Optional reference for distinguishing private answers and learner projection; no exam, grading, results or credential transfer performed |
| ekole-quebec.quebec-curriculum | Not selected: independent content owner; no verified secondary course, licence, or grade-level suitability |

All six owners' archive and catalogue evidence bytes verified. Additional source contract locators and hashes (including Inkuisite's private projection rules, Ekole and Akor authority) are recorded in source-verification.json. No adopted contract in the capture; each required proposed native handoff remains blocked. The local fixture is not school-ready.

## Reproduce

From repository root:

```sh
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python library/packs/role-w012/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w012/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w012/0.1.0/assembly.json
# Expected rejection (exit nonzero): forged binding pin
python -m orkestra assembly library/packs/role-w012/0.1.0/negative-binding-pin.json
```

For authorized owner-tool inspection use the original snapshot's local kOA-Workflow-Studio.html, choose 100 roles and W012 (or local hash #W012/D01), then Brief and Rehearse the interruption. The source docs/roles.md and docs/contract.md document authored role decisions, confirmation flags and R1 recovery. Observe that D02 and D03 can proceed independently, then exercise R1 before D04. No native session replay, import, execution or owner adapter is attempted here. Owner tooling must be qualified for any real handoff.

See REVIEW.md and checkpoint-digests.json: the original checkpoint and revised content have different hashes. The reserved 0.1.0 identity is an alternate candidate, not a silently replaced admitted immutable version.
