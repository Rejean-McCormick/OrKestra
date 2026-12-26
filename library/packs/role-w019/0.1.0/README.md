# R019 — University professor: Who drew the cafeteria map?

**Candidate design only.** All artifacts, learner/team labels, dates, version histories, handoff accounts, rubric criteria, decisions, explanations, receipts and credit wording are fictional. No actual student data, grade, institutional appeal decision, academic credential, source scan or publication.

## Purpose and role boundaries

W019 demonstrates how a professor reviews contribution to a group design made away from the presentation by considering a private dispute, dated drafts, final submission history, corroboration and explicit gaps. A shared login is not individual author proof. The student's private decision and team credit wording must be separately reviewed.

| Local role | Sees / receives | Owns or proposes in this fictional lab | Handoff / acceptance boundary |
|---|---|---|---|
| university-professor | Scoped dispute, rubric revision, permitted evidence, comparison and private explanation; agreed caption for privacy check | Criterion-level contribution review and private reasoned fixture decision, closure check; no actual grade | Requesting learner receives own explanation; assistant reviews team caption separately; owner institutions retain approval |
| student | Own private request, sketch/draft and evidence, own explanation and team-agreed credits | Original dated contribution claims and private appeal, fictional individual attempt evidence | Professor reviews claims; independent team account corroborates only specified components |
| course-assistant | Restricted artifact history and authorized handoff candidate, agreed team wording | Retrieve submission history, mark shared-login ambiguity, recover with explicit gaps, coordinate caption wording | Professor compares current history; team separately agrees exact wording |
| team-contributor | Own fictional handoff account and team credit wording, not another learner's private assessment | Independent account of listed draft components and agreement to team credit caption | Professor considers account as one piece of authored fixture evidence, not actual truth/authorization |

First three labels are exact W019 actors. Team contributor is a material collaborator in W019's team handoff and caption agreement, not a source step actor; W013 University student is a verified closest student/team evidence analogy, not a native W019 mandate. Transfer uses adult participant/facilitator analogies rather than university authority. Role label, author label, artifact hash or shared login does not authenticate any person or grant a role.

## Source-to-local coverage

W019: `kOA-Workflow_Code_snapshot.zip / data/roles/W019.json` (1.2.1), SHA-256 `561e441c8ceb327e2c31ae795198a9684c6fb6e12676dade8ec52e053bbe14a5`. W013 analogy verified separately in source-verification.json. Historical source origins include `ksm-university` and `ksm-math-atlas`; neither is a resolved institutional site, membership or World in this pack. Native decisions are mapping annotations only, not local runtime IDs.

| Source decision | Pattern | Actor | Local step / replay evidence | Source guard and needs |
|---|---|---|---|---|
| D01 | M46 | University professor | step-01 / initial_state.request, rubric | false; private disputed criterion and exact rubric revision |
| D02 | M09 | Student | step-02 / sketch, draft, attachments | false; needs D01; two dated versioned contributions linked to own request and attempt |
| D03 | M38 | Course assistant | step-03 / history_before, history_after, handoff, independent_account | true; needs D01; exact final submission and version chain; shared-login hold, explicit synthetic history review |
| D04 | M23 | University professor | step-04 / contributions, recovery | false; needs D02/D03; each disputed component recorded as corroborated or unresolved, linked to exact final map |
| D05 | M43 | University professor | step-05 / private_decision | true; needs D04; reasoned criterion-level explanation, current version link if supported, explicit gap otherwise; no numeric grade |
| D06 | M42 | Course assistant | step-06 / caption_record, team_agreements | true; needs D04; exact separate team-agreed credit wording; no private appeal details |
| D07 | M59 | University professor | step-07 / private_receipt, closure | true; needs D05/D06; fictional private receipt and exact clean caption, closure review |
| Exception before D04 | M33 | Course assistant | interruption / recovery | Final legend saved under shared login. Attach original fictional handoff and independent account; mark unsupported attribution unresolved. |

At pre-D04 hold only D01/D02 complete; held D03 history guarded and D04–D07 blocked. Student's independently completed D02 artifacts and attachments remain byte-identical. A scoped history revision with explicit handoff/account or gap unblocks D04; D05 and D06 are independent branches after D04. A contaminated caption candidate holds D06/D07 but not completed D05 private decision. An absent private decision likewise does not silently revoke an independently agreed caption; D07 remains blocked until both branches have their own current evidence. No silent acceptance or reassignment.

**Source success measure:** Count disputed assessment criteria that still lack an explanation linked to a versioned contribution.

## Concrete fictional rehearsal cases

The map/guide components are fictional symbol labels and ordering strings, not actual campus maps or copied course content. Dates are authored 2030 fixture dates. Every version has an ID, date, author label, component payload and parent digest; version/byte link alone does not prove authorship. The fictional independent handoff account identifies the exact draft digest and specific acknowledged components. A shared login label never supports attribution on its own.

| Case | Trigger and versioned evidence | Scoped recovery / result | Expected measurement |
|---|---|---|---|
| original / academic-a | Fictional C4 design-legend dispute; sketch-v1 and draft-v2 show legend symbols; submitted-v3 uses shared login and initial presenter-only caption. | Dated handoff of legend before final matched with separate team-peer account and identical submitted legend. | 0 of 1 disputed criteria lack a linked explanation. Credits: contributor legend design, presenter presentation. |
| transfer / workshop-b | Adult community archive guide workshop: icon key and listing order disputed in a group-designed exhibit guide, not a grade appeal. | Two independent component references on shared-login submission corroborated through original draft and account. | 0 of 2 criteria lack linked explanation. Two component credits and presenter credit. |
| correction / academic-c | Fictional C4 legend and scale design disputed. Legend corroborated; scale component changed in final and no component-specific handoff. | Record explicit scale gap; refuse unsupported scale credit and contaminated caption; retain initial versions and private explanation. | 1 of 2 disputed criteria still lacks an explanation linked to a corroborated versioned contribution. Further review required. |
| caption-review / academic-c | Candidate team caption includes private assessment note and unsupported scale attribution. | Reject; reconstruct exact mutually agreed credit wording based on supported component. | Clean team credit fixture only; no actual publication or additional learner assessment. |

A missing independent account for a component is insufficient evidence, not a finding of misconduct. A different final component from the draft is contradictory to an asserted unchanged contribution. The explicit gap explanation in correction is private and counted as lacking a linked contribution; it is not silently converted into a supported explanation or grade. Authored counts do not describe actual academic outcomes. Presenter credit records agreed presentation wording only, not design authorship.

### Inspect and replay

`replay.json` includes the initial private request and fictional rubric, versioned sketch/draft/submission components, attachment digests, held and reviewed submission history, original fictional handoff message and separate peer account, scoped recovery/gaps, contribution records, private decision and receipt, rejected draft caption, two team wording agreements, revised caption, closure and expected checkpoint states/count. No actual personal data or grade: private numeric_grade field is null. A local fixture marker is not a real decision, consent, receipt, signature or permission.

Run from repository root:

```sh
python library/packs/role-w019/0.1.0/check_replay.py
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python -m orkestra preview library/packs/role-w019/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w019/0.1.0/assembly.json
# Expected rejection, exit 2:
python -m orkestra assembly library/packs/role-w019/0.1.0/negative-binding-pin.json
```

The intentionally narrow offline checker verifies the authored document structure and scope, dates, exact version links, component equality, independent fictional account, explicit gap, private recipient and receipt, mutually agreed caption and separate branches. It counts explicit unresolved criteria, not people or point scores; rejects absent per-criterion review, stale/mismatched links, unsupported credits and private caption fields. It does not authenticate a person or message, infer real authorship from matching content, interpret arbitrary prose, resolve plagiarism, evaluate academic merit, grade, transfer records, publish or execute workflows.

Owner-native rehearsal inspection (not executed): authorized developers may open pinned `kOA-Workflow-Studio.html` offline → 100 roles → W019 → Brief → Rehearse the interruption. The README and `wiki/Command-Line.md` document Node.js 24: `node tools/cli.js rules W019`, `node tools/cli.js plan W019 R1`, `node tools/cli.js session W019 R1 > W019-session.json`, then Studio Files → Open a saved session or `node tools/cli.js replay W019-session.json`. Inspect owner rules for R1 first and use owner's fictional session format, not this pack replay. No adapter, import compatibility or native qualification claimed.

## Model and recipe matrix

| Recipe | Models and keys | Default | Boundary |
|---|---|---|---|
| focused | capability / lab | lab | Professor, learner, assistant and team collaborator; private dispute and separately agreed caption |
| review-context | capability / lab; team-credit-review / review | lab | Separate team credit projection boundary; typed references only, no private appeal/history transfer |

Both recipes use organization, territory and language parameters. Assembly reuses identical pack and overlay in academic-a, workshop-b and academic-c; only correction context selects fuller recipe. The preview illustrates two-model composition. Real Worlds belong within separately resolved institution/site, course, team and individual attempt scope; a team materialization/release boundary may be composed only with authorized owner review. No one-role native World, civic-academic identity merger, direct cross-Universe edge or global appeal repository.

Candidate reuse: W013 university learner evidence practices (not automatic team permission), W015/W016 private feedback review, E036/E037 reviewed education compositions. Cross-pack dependencies remain proposal only; no earlier candidate merged.

## Privacy projection

| Evidence | Restricted review | Learner's own view | Team credit audience |
|---|---|---|---|
| Private appeal, request, rubric and individual attempt identifiers | Professor restricted review | Own criterion explanations only, not private rubric keys | Never |
| Drafts, version digest chain, author labels, handoff message/account, disputed contribution and gaps | Professor/assistant according to separately authorized scope | Own permitted evidence in owner design; no other learner's data | Never on caption |
| Private decision, receipt, reason and unresolved count | Professor and requesting learner | Own explanation with criterion/status/reason/linked version digest if available; no score | Never |
| Exact agreed credit wording | Assistant/team review and professor closure | Team caption | Only `credits[].contributor` and `credits[].contribution` agreed fictional wording, no appeal linkage, grade, reasons, raw evidence or internal metadata |
| Other context / unknown viewer | Denied | Denied | Denied even if learner/team label repeated |

Learner's fictional attempt is separate from course professor and team accounts. Private feedback/decision linked to own request and attempt; no actual student data or grading. Team membership alone does not grant private review. The checker uses explicit fictional recipient cases and fixed authored wording, not authentication, production authorization or a general privacy scrubber. Actual contributor consent/rights, audience, re-identification and release review plus owner receipt must be qualified before any materialization. No real grade or independent credential transfer.

## Owner bindings and authority gaps

Candidate Kontexte neutral catalogue `data/trames/catalogue-neutral-v0.2.json`: `photo-ou-pas` (author/visibility choice) and `carte-incomplete` (complementary map evidence), suggested primary-4 and primary-3. Limited analogies, not university course approval. Selected local contexts are fictional university review and adult archive workshop. UCKK academic-site capability is distinct from civic universe; actual resolved site/course/enrollment/learner attempt and rights unresolved. No genuine C4 course identifier or asset selected from the captured academic materials; C4 is the W019 source label only.

- Workflow and Kontexte required references preserve W/M and candidate frame IDs; no Studio or mission-bank replacement.
- UCKK required handoff proposal: resolved site and admitted course, academic scope/membership, private learner attempt and academic delivery/receipt remain owner-controlled (Moodle owns learner data/roles). UCKK's scoped projection contract does not grant epistemic truth or academic authority by materialization. No real appeal interface established.
- UCKK-Assets optional content reference: versioned documentation/course assets, not software, private state or operational grades; actual licensed C4 content not established.
- Inkuisite required handoff proposal: rubric/attempt/private feedback authority; exact criterion review/receipt interface and actual institutional appeal authority not established; no scores, grade or credential transfer.
- Skope optional discovery reference only: authorized acquisition candidates, no unsanctioned scans, no private message collection, no inference of truth. Skope pull contract is not a private handoff lookup interface.
- LattiK optional knowledge navigation reference: derived candidate links are not proofs, canonical claims or global shell; no attempt to turn derived navigation into authorship evidence.
- Team credit review model has UCKK reference and required handoff proposal: actual team wording authority, audience, rights, appropriate publication mechanism and receipt unresolved.
- Source stations name Ekole, Kor and Orgo; this preserves them as source labels only. No exact adopted private assessment/evidence/handoff contract asserted. Operational task ownership remains Orgo; actual course state and allowed views remain academic owners.

All seven prompted owner archives and every selected evidence byte verified; source-verification.json identifies extra owner documents and null adopted contracts. Required handoffs remain blocked. DaaT external only (zero active connections declared), IK only with exact owner-adopted profile. No publication, native activation, external paid generation, public factual claims, private source scans or deployment.
