# R016 — Secondary school teacher: The greenhouse log with a gap

**Candidate design only.** Fictional five-minute logs and group evidence; no real student records, actual greenhouse controller, grading, school authorization, native connection, or deployment.

## Purpose and role boundaries

W016 asks whether a teacher can assess how learners handle uncertainty even when the original reading cannot be recovered. A blank means missing evidence, not a measured zero and not a confirmed steady value. The teacher reviews the evidence and each group's revised conclusions separately. Only anonymous simulated extracts are candidates for class discussion.

| Local role | Sees / receives | Owns or proposes in this fictional lab | Handoff and acceptance boundary |
|---|---|---|---|
| secondary-school-teacher | Rubric, scoped group notes, source view and current extract, each permitted report revision | Criteria, comparison timeline, separate feedback and review, proposed anonymous extract | Groups revise reports; actual learning state and authorized views/publication remain owner-controlled |
| first-group | Criteria, own display notes/report/feedback and permitted anonymous extract | Observed before/after values, initial claim and revision | Teacher reviews first group's report; independent notes retained during second group's interruption |
| second-group | Criteria, own sample view/extract/report/feedback and permitted anonymous extract | Locate blank, compare export, attach source view, correct affected revision, revise report | Teacher reviews comparison and feedback; no access to first group's private assessment |

All three labels are exact authored actors in `workflow:W016`; first and second group are material collaborators in that record, not independent native W IDs. In the community variant they represent facilitators/participants by analogy; class-extract reader is a W016 audience analogy, not a publication role. Group label is not identity, membership, permission or real teacher authority. Actual individual contribution/attempt ownership beneath a group and teacher access must be resolved by owner contracts; this exercise uses only fictional group reports, never individual learner records.

## Source-to-local coverage

W016 source: `kOA-Workflow_Code_snapshot.zip / data/roles/W016.json` (1.2.1), SHA-256 `07388d347501aa64580621c97cf135c3be6eb3bb98897c3a94c6e2e0816e9a8a`. Source graph and pattern file verified against frozen index. Source origins include `ksm-ekole-secondary` and `ksm-math-atlas`, historical authored teacher roles; neither is a provisioned World or identity in OrKestra. Native source decision IDs here are mapping annotations only.

| Source decision | Pattern | Actor | Local step and replay evidence | Source guard / local review |
|---|---|---|---|---|
| D01 | M08 | Secondary school teacher | step-01 / initial_state.rubric | false; minute, value, unit, gap, qualify uncertainty |
| D02 | M22 | First group | step-02 / display_notes | false; depends on D01, observed points before and after pause |
| D03 | M38 | Second group | step-03 / source_view, extract_before → extract_after | true; depends on D01; compare original view with corrected extract and explicit synthetic group guard |
| D04 | M06 | Secondary school teacher | step-04 / timeline | false; needs D02 and D03; exact comparison separating observed rows and missing minute |
| D05 | M57 | Secondary school teacher | step-05 / feedback | true; needs D04; two separate feedback records linked to initial reports and timeline |
| D06 | M54 | Secondary school teacher | step-06 / revised_reports | true; needs D05; revision linked to own feedback and current timeline, explicit guard; count gap-dependent claims |
| Exception before D04 | M42 | Second group | interruption / recovery | Export fills empty cells with zeros. Attach original view and manually mark affected cell if export still changes it; compare all rows. Corrected extract keeps null, first-group notes stay unchanged. |

Before recovery, step-01/02 are complete; step-03's affected evidence is held, step-04/05/06 blocked. Recovery requires exact source identity/byte-derived digest, matching unit, incremented extract revision, corrected cells, consistency with independently retained notes and synthetic guard confirmation. After recovery step-03 completes, step-04 becomes available, step-05/06 still blocked. The original reading at the gap is **never** recovered or imputed; only the export representation is corrected.

**Source success measure:** Count conclusions on the revised reports that still rely on the missing minute.

## Concrete fictional rehearsals

Relative minutes 00, 01, 02, 03, 04 are authored sample positions; not actual clock times. Blank source CSV cell becomes JSON null + missing status. Genuine zero is numeric 0 + observed. No sensor, personal or host-equipment data is present.

| Case | Original source values, in minute order | Interruption / scoped recovery | Expected count after feedback |
|---|---|---|---|
| original / greenhouse-a | 120, 120, blank, 120, 120 lux | Export writes 0 at 02. Attach original source view and mark 02 missing even if exporter remains faulty. | 0 of 2 conclusions rely on minute 02. Group A cites only recorded endpoints; B marks unknown. |
| transfer / workshop-b | 0, 0, blank, 0, 5 paper tokens | Toy counter log in fictional community workshop; blank converted to zero. Restore blank, preserve measured zero at 00/01/03. | 0 of 3 conclusions rely on missing minute; genuine zero explicitly cited. |
| correction / greenhouse-c | 180, 180, blank, 180, 210 lux | Withdraw revision 1: 0 inserted at 02, 200 substituted at 03. Replacement restores missing marker and 180; first group's display notes unchanged. | 2 of 4 conclusions rely on gap, both in group A: continuous constancy through pause and assumed zero. Group B acknowledges unknown. Teacher proposes further feedback. |
| extract-review / greenhouse-c | Separate anonymous relative-minute data only | Candidate has private feedback and zero-filled blank. Reject; reconstruct fictional allowlisted extract preserving null. | Projection checks pass; no publication receipt or additional learner assessment. |

The transfer concerns a fictional counter rather than another greenhouse and tests a genuine zero. Correction tests differing neighbouring evidence and withdrawn history as well as persistence of unsupported conclusions. The original source-specific measure counts **conclusions**, not groups; two conclusions in one report count twice. Merely acknowledging the missing minute does not count as reliance. Evidence unavailable is different from contradictory evidence (0-filled export vs source blank or changed neighbour). Matching observed endpoints cannot demonstrate uninterrupted constancy. Completed fixture review does not establish understanding.

### Inspect and replay

`replay.json` includes the initial rubric/state, six explicit local checkpoints/needs/guard/scope, relative-minute source CSV and altered CSV, independent notes, scoped correction revision and proof, exact timeline, separate initial reports/feedback/revisions, expected statuses, and final measure. `check_replay.py` is an intentionally narrow offline checker for the authored structured assertions. It parses strict CSV without a zero fallback; compares the original view and full extract; pins notes, revisions, feedback and timeline; checks explicit numeric or unknown claims, and counts once per conclusion depending on an unobserved minute. It does **not** interpret arbitrary prose, certify sensor evidence, grade learner work, infer mastery, interpolate data, authenticate roles or execute workflows. A claim about continuity without a gap still is not proven by discrete points; the checker measures gap reliance rather than proof of all claims.

Run from repository root:

```sh
python library/packs/role-w016/0.1.0/check_replay.py
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python -m orkestra preview library/packs/role-w016/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w016/0.1.0/assembly.json
# Expected rejection, exit 2:
python -m orkestra assembly library/packs/role-w016/0.1.0/negative-binding-pin.json
```

Owner-native inspection (not executed): authorized developers may open the captured `kOA-Workflow-Studio.html` offline, select 100 roles → W016 → Brief → Rehearse the interruption. The source README and `wiki/Command-Line.md` document Node.js 24: `node tools/cli.js rules W016`, `node tools/cli.js plan W016 R1`, `node tools/cli.js session W016 R1 > W016-session.json`, then Studio Files → Open a saved session, or `node tools/cli.js replay W016-session.json`. Inspect owner rules for R1 first and use owner-format sessions, not this pack replay. No native adapter, importer, runtime authority or qualification asserted.

## Model and recipe matrix

| Recipe | Model(s) and key | Default | Boundary |
|---|---|---|---|
| focused | capability / lab | lab | Teacher, two group compartments, simulated sample comparison and separate feedback |
| review-context | capability / lab; anonymous-timeline-review / review | lab | Distinct class-discussion extract preparation model; typed references relation, no private report transfer |

Both recipes have organization, territory and language parameters. Assembly reuses the same exact pack/overlay in greenhouse-a, workshop-b and greenhouse-c; only greenhouse-c selects the fuller recipe. The composition preview shows the fuller local two-model plan. Appropriate real boundaries would be the owner's class/session and scoped learning attempt/report review, with a class audience presentation/release boundary where policy permits. No independent native World is created because a role exists. Group identity, teacher membership, sessions, data and release lifecycle remain owner-managed. Separate classes and fictional community sessions never share private records.

Candidate reuse after review: W012 (student distinguishing two log symbols and measured versus requested value); W015 (teacher's separate learner feedback); E036/E037 educational compositions reviewed later. These are design references only, not dependencies, grants, native linking, or a merger with earlier contributions.

## Privacy projection

| Evidence | Teacher's restricted review | Individual group compartment | Class discussion / other contexts |
|---|---|---|---|
| Generic rubric | permitted fixture | criteria | generic criteria only |
| Raw source view, versioned export, annotations, digest/history | teacher/session review | own group evidence only as permitted | no raw source IDs, history, notes or private context |
| Reports, revisions, assertions, flagged IDs, group feedback and private note | teacher/session review | own feedback only in local fixture view; owner may expose own report under actual policy | never; no group identifier, score, ranking or conclusion |
| Anonymous extract | proposed class-review evidence | anonymous permitted extract | only unit and rows of relative minute, numeric value/null, observed/missing status in intended class |
| Cross-context access | denied | denied | denied even for repeated role labels |

The checker rejects extraneous fields and changes to recorded/missing values; it returns only allowlisted fields for explicit fictional viewers. No production identity check, actual access grant or de-identification assurance. Small groups, rare measurements and linked external knowledge can re-identify even anonymous extracts; actual audience, rights, risk review and owner receipt are required before publication. No real student data or external grade transfer.

## Source owner bindings and authority gaps

Kontexte candidate neutral catalogue `data/trames/catalogue-neutral-v0.2.json`: baseline frame `semis-compare` (successive observation, compare), additional `lumiere-et-couleurs` (light laboratory). Both have suggested primary levels; they are narrow analogies, **not** a verified secondary-level mission frame, curricula or school authorization. A fictional secondary class is selected for the local lab, fictional community workshop for transfer. No official course selection, content release or institution contract. Ekole-Quebec's pinned snapshot describes 202 courses/six pathways and primary course registry; appropriate secondary content/objective mapping not established. It is optional reference only, no unsupported official alignment.

- Workflow and Kontexte required references preserve W/M IDs and verified frame references; no Studio or mission-bank replacement.
- Akor required handoff proposal: separate group participation and evidence, no automatic teacher grant, operational task or role membership. Orgo retains operational task authority.
- Ekole required handoff proposal: owner learning workspace/session, teacher and learner/group views, institution/content release, identity, actual learning state and receipts unresolved.
- Inkuisite required handoff proposal: report/attempt and revision-specific private feedback, not grades or credentials.
- Anonymous timeline model uses Ekole reference and required handoff proposal: authorized display policy, audience, privacy and release receipt unresolved.
- Optional Ekole-Quebec content reference only, no approved school/course mapping.

All six owner snapshot archives and all selected catalogue evidence bytes were verified; `source-verification.json` records exact digests, owner documentation and null adopted contracts. Required unresolved native handoffs stay blocked. DaaT external only (zero active connections declared); IK only if exact owner-adopted profile. All artifacts are authored synthetic data, no upstream redistribution rights asserted, no external public-source claim. No real network, data access, publication, diagnosis, grade, approval or deployment. See REVIEW for tests, integrity and limitations.
