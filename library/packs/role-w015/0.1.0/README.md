# R015 — Primary school teacher: Twelve rolls, two packing plans

**Candidate design only.** Offline, fictional paper-token evidence; no real pupil record, grade, school authorization, native connection, or deployment.

## Purpose and role boundary

The original W015 asks whether a teacher can recognize understanding of equal groups despite different representations. Two drawings can each contain twelve marks while failing to account for twelve distinct objects. The teacher must listen to the explanation and give each learner individual feedback. The class may see only anonymous packing diagrams.

| Local role | Sees / receives | Owns or proposes in this fictional lab | Handoff and acceptance boundary |
|---|---|---|---|
| primary-school-teacher | Criteria, separately scoped first and second attempts, each permitted explanation | Criteria, two distinct observations, proposed individual feedback and anonymous exemplar | Learners answer privately; real review, assessment and display require owner permissions and receipts |
| first-pupil | Criteria, own diagram and own feedback, anonymous class examples | First grouping and explanation, response after feedback | Teacher reviews that attempt only |
| second-pupil | Criteria, own diagram and own feedback, anonymous class examples | Second grouping and explanation; scoped redraw/recount; response after feedback | Teacher reviews replacement revision; independent first attempt stays intact |

All three roles are exact authored actor labels in `workflow:W015` (not three separate upstream W records); first and second pupil are material collaborators, not independently assigned native role IDs. In the community variant these labels represent facilitator/participant analogies only. The separate exemplar model's first-pupil reader is a W015 audience analogy, not a native publication reviewer. No teacher title or translation proves identity or consent. The local teacher confirmation is an authored fixture, never a genuine owner approval.

## Source mapping

W015: `kOA-Workflow_Code_snapshot.zip / data/roles/W015.json`, version 1.2.1, SHA-256 `c83b62a7005216640f49cd025c16c3fd3a11ab93601a22be26a9f3c434e2efad`. Source graph and pattern references checked against supplied bytes and frozen index. Native IDs below are source annotations only; local steps have their own IDs. Native source origin records refer to `ksm-ekole` / Julie / teacher, but do not prove a provisioned World or a real identity.

| Source decision | Pattern | Actor | Local step and replay evidence | Source guard / local review |
|---|---|---|---|---|
| D01 | M08 — Define completion criteria | Primary school teacher | step-01 / initial_state.criteria | false; visible criteria: equal groups, twelve distinct items, explanation |
| D02 | M20 — Produce a first example | First pupil | step-02 / first_attempt | false; depends on D01, validate all twelve distinct roll IDs |
| D03 | M20 — Produce a first example | Second pupil | step-03 / second_attempt_before → second_attempt_after | false; depends on D01, ambiguous version not usable for comparison |
| D04 | M57 — Evaluate work | Primary school teacher | step-04 / observations | true; depends on D02 and D03; two scoped current revision observations with synthetic explicit confirmations |
| D05 | M24 — Adapt the result to its audience | Primary school teacher | step-05 / replies | true; depends on D04; two private replies linked to individual feedback digest |
| Exception before D04 | M37 — Confirm understanding | Second pupil | interruption / recovery | Original: roll on line between bags. Redraw outline and recount all twelve with teacher. Proof: exactly one group for disputed roll, retained first-attempt digest. |

The interruption holds the affected D03 evidence for the D04 comparison and its D05 dependent; it does not revoke the completed first attempt. Evidence absence or ambiguous placement is insufficient proof, not a claim of incorrect mathematical understanding. A duplicated roll with twelve marks is a structural contradiction. The recovery proves only the fictional arrangement and explicit synthetic confirmation.

**Source success measure:** Count pupils who can name both the number of bags and the rolls per bag after feedback.

## Rehearsal cases

| Case | Trigger and work | Expected evidence and recovery | Expected fictional measurement |
|---|---|---|---|
| original / classroom-a | Twelve paper rolls. First diagram 3 bags × 4; second 4 × 3. | r12 on line between bags 3/4; clear bag 4 only, recount 12 unique tokens; retain first digest. | 2 of 2 replies name both quantities correctly. |
| transfer / community-b | Fictional community garden: paper seed cards, not actual garden work. Two participants plan 6 packets × 2 versus 2 × 6. | r12 off work mat diagram; locate, draw correct packet and recount; private facilitator observations. | 2 of 2 correct replies. No classroom record or school approval inherited. |
| correction / classroom-c | Two pupils draw 2 bags × 6 versus 3 × 4. Second submits twelve marks but repeats r11 instead of r12. | Revoke use of revision 1 for comparison, retain history privately; revision 2 replaces duplicate, recount and review; first revision 1 remains unchanged. | 1 of 2 replies names both quantities: second transposes 4 and 3. Further individual feedback proposed, not completion of real learning. |
| projection-review / classroom-c | Annotated display candidate contains private note. | Reject; separately authored anonymous shape candidate is checked; no private fields or publication receipt. | Allowlist passes; no real release, no additional learner score. |

All instances are original synthetic exercises, not additional native workflow records. Before recovery: only step-01 and step-02 complete; step-03 held and step-04/05 blocked. After successful recount step-03 complete, step-04 available and step-05 still blocked; after two observations and replies the authored fixture route finishes. A complete rehearsal is not a claim that every pupil met the measure. The private feedback follow-up in the correction case remains pedagogically unresolved.

### Offline inspection and replay

Open `replay.json`; each case contains initial criteria/state, exact local checkpoint/pattern/role/scope/prerequisites, fictional attempt groups, withheld revision, recovery proof/digests, two observation and reply records, expected statuses and expected measure. Run the commands below from repository root. The checker validates the fixed domain example, not an arbitrary workflow engine. It counts distinct roll IDs, equal sizes, group count and rolls per bag; checks context, revision, explicit review markers and private feedback linkage; tests absent, contradictory, stale, mismatched and contaminated evidence. It does not infer competence from drawing alone or grade an open explanation.

```sh
python library/packs/role-w015/0.1.0/check_replay.py
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python -m orkestra preview library/packs/role-w015/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w015/0.1.0/assembly.json
# Expected rejection, exit 2:
python -m orkestra assembly library/packs/role-w015/0.1.0/negative-binding-pin.json
```

Owner-native inspection (not executed): in the authorized W015 snapshot open `kOA-Workflow-Studio.html` offline, choose 100 roles → W015 → Brief → Rehearse the interruption. The source's README and `wiki/Command-Line.md` document Node.js 24 and `node tools/cli.js rules W015`, `node tools/cli.js plan W015 R1`, `node tools/cli.js session W015 R1 > W015-session.json`, then Studio Files → Open a saved session or `node tools/cli.js replay W015-session.json`. Confirm R1 in the owner rules first and use an owner-format session, not this replay fixture. Owner tooling is simulation only; no adapter, import compatibility, native permission or execution qualification is asserted.

## Models and recipe matrix

| Recipe | Model(s) and key | Default | Scope |
|---|---|---|---|
| focused | capability / lab | lab | Private three-actor rehearsal; isolated learner attempts |
| review-context | capability / lab; anonymous-exemplars / review | lab | Lab plus distinct class display review boundary; typed references relation, anonymous shape proposal only |

Both recipes accept organization, territory, language. Fictional organization/class/context identifiers are not school IDs. Assembly reuses the exact same pack in classroom-a, community-b and classroom-c; review-context is selected only for classroom-c. `composition.json` previews that fuller context. Relations don't grant access, import Worlds, or carry private records. The classroom guidance is to place the private teacher/learner activity in the appropriate owner-managed education session/context and a display review boundary where owner policy allows; actual World identity, membership, lifecycle, curriculum and publication remain owner-managed. Separate institutional sessions never share private attempts. Prospective reviewed combinations: W011 learner preparations or W012 learner evidence practice; E036/E037 education settings after integration review; no sibling pack dependency or cross-Universe edge is present.

## Privacy projection

| Fixture evidence | Teacher's restricted review | Individual learner | Class display / other contexts |
|---|---|---|---|
| Group criteria | yes | yes, permitted instructions | generic criteria only |
| Attempt ID, token assignment, revision, explanation, correction history | own-session review fixture | own attempt only in owner design; checker returns scoped feedback view only | never |
| Observation, feedback, post-feedback replies, private note and guard | scoped fictional review | own feedback and observed quantities only | never, no grades or comparative ranking |
| Display shape | proposed anonymous diagram review | anonymous shape | only `diagrams[].groups` synthetic anonymous group sizes in that class; no identity, notes, order keyed to learner, IDs, timestamps, scores or replies |
| Cross-scope access | denied | denied | denied even when role labels are identical |

The test projection sorts diagrams by shape, not learner, and rejects extraneous fields. A fresh display candidate across contexts would require its own policy and owner-authorized release. A shape alone is not de-identification assurance in a real small class. Live sharing requires owner review of re-identification risk, audience, rights, accessibility, content approval, retention and a verifiable receipt. No actual publication occurs. Teacher/learner visibility is conceptual, not authentication or a production access mechanism. All fixture identifiers are deliberately fictional.

## Source owner bindings and authority gaps

Reference candidate: Kontexte neutral catalogue `data/trames/catalogue-neutral-v0.2.json`, frame `repas-partage` (primary suggested levels 1–6; portion planning). The grouping problem is a small mathematical analogy, not a new native mission or approved curricular activity. Select a fictional primary institution/class or community workshop locally only. Curriculum content pack/release, actual institution, age/access requirements and course/objective mapping are unresolved. No official curriculum or school alignment asserted.

- Workflow and Kontexte exact references preserve W/M graph and frame provenance; no Studio replacement.
- Ekole required handoff proposal: owner learning workspace/session, learning state, teacher and individual learner views; actual institution, content and contract, permission and receipts missing.
- Inkuisite required handoff proposal: individual attempt/feedback boundary, not automatic grading, external grades, credentials or assessment authority.
- Akor optional participation and Kompose optional local rehearsal references: no role grant, learner identity or dispatched task. Orgo owns operational Tandem. No owner adoption.
- Anonymous exemplar model: required Ekole reference and handoff proposal; authorized publication mechanism/risk review, permitted audience and receipt unavailable.

All six owner archives and every selected catalogue evidence file were byte verified; see `source-verification.json` for exact evidence, docs and digest pins. Required owner handoffs remain blocked. This is local composition, not a native workflow, authority engine, global identity or content bank. Rights are reference-only; no real private data, external public-source claim, canonical source reproduction or source redistribution permission. DaaT external only (zero active connections declared); IK only if the owners adopt the exact profile. See REVIEW for evidence, limitations and revision pin changes.
