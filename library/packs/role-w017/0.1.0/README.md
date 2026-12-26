# R017 — Early childhood educator: A different pickup on Friday

**Candidate design only. Fictional documentation rehearsal.** No child, real family, contact, centre membership, attendance operation, actual authorization, release procedure, operational pickup instruction, or native effect. The fictional time and date fields are only evidence to test scope and expiry.

## Purpose and role boundaries

W017 demonstrates how a one-day request can be preserved across a shift handoff without becoming a permanent change. The educator records and proposes a scoped note after the centre lead's simulated review; the closing educator acknowledges the current note. The next regular attendance-day fixture checks expiry and unchanged routine. Keep all private request data off the shared activity board.

| Local role | Sees / receives | Owns or proposes in this fictional lab | Handoff / acceptance boundary |
|---|---|---|---|
| early-childhood-educator | Private scoped family request, fixture review, retained routine and day note | Documents request, proposes one-day attachment and next-day audit; does not approve family identity or real pickup | Centre lead reviews fixture request; closing educator checks exact note |
| centre-lead | Request revision and exact one-day scope | Simulated review, refusal of wrong/stale evidence, replacement review | Requester confirms changed scope; outgoing and closing educators receive only permitted documentation |
| closing-educator | Explicitly scoped current day note and fictional outgoing confirmation | Acknowledgement of the exact note/review/day, not an authorization to release a child | Educator checks next-day preview; owner governs actual roles and grants |
| family-requester | Own fictional request/revision only | Confirms exact revised fictional window, not a native approval | Lead accepts/reviews within authored exercise; no actual family identity verified |

The first three roles are exact authored W017 actor labels. Family requester is a material collaborator in W017's trigger/exception, not a source step actor; W002 Parent or guardian is a verified closest communication analogy (private learning request, different purpose), not authority for a pickup mandate. Centre lead and closing educator are W017 actors, not newly assigned native W IDs. Transfer's participant/coordinator/closing facilitator are analogies. No role title, visual, simulated approval or matching label creates authorization.

## Source-to-local coverage

W017: `kOA-Workflow_Code_snapshot.zip / data/roles/W017.json`, version 1.2.1, SHA-256 `826eec61417161d38289f7ad6f9c3fe135df27fcc96bba8c75cf27d3e1bf4d4a`. W002 source verified separately (see source-verification.json). Exact source decision identifiers are mapping annotations; local steps have separate IDs.

| Source decision | Pattern | Actor | Local step / replay evidence | Guard and dependencies |
|---|---|---|---|---|
| D01 | M01 | Early childhood educator | step-01 / request_before | false; dated one-day request, none |
| D02 | M35 | Centre lead | step-02 / approval_before → approval_after, refusal_record | true; needs D01; exact request revision, attendance token, one-day scope and explicit fictional review |
| D03 | M16 | Early childhood educator | step-03 / day_note, staff_day_preview | false; needs D02; current review digest, explicit end date, original routine unchanged |
| D04 | M27 | Closing educator | step-04 / acknowledgement | true; needs D03; current note and review digest, outgoing/closing role markers and exact date |
| D05 | M54 | Early childhood educator | step-05 / next_day_candidate, next_day_preview, audit | true; needs D04; next scheduled regular day, count obsolete visible rows and compare routine |
| Exception before D03 | M43 | Centre lead | interruption / recovery / request_after | Family narrows window; confirm exact fictional hours and replace earlier review before handoff. Retain old history privately, not usable for new note. |

Both D01 and initial D02 can complete before the interruption. When the window changes, D02 evidence is held and D03–D05 blocked; D01 request receipt and routine/independent record remain retained. A current request and replacement simulated review with narrower scope unblock D03 only. Exact day note, synthetic acknowledgement and next-day audit complete the authored route. Stale or foreign evidence remains refused. Missing confirmation is unavailable evidence, not implied acceptance; a mismatched date, context or approval version is contradictory. No automatic acceptance, reassignment or actual owner action.

**Source success measure:** Check how many outdated pickup entries remain visible on the next regular attendance day.

## Concrete fictional rehearsals

The dates are explicitly authored test calendar dates in 2030 (not live schedules); window integers are fictional minute offsets to verify the original source's exact-hours revision, not instructions for a real release. There are no real names, addresses, contact details or people.

| Case | Trigger | Interruption and scoped recovery | Expected fictional measure |
|---|---|---|---|
| original / centre-a | Friday May 3 exception; routine Monday May 6 | Family narrows fictional 15:00–16:00 window to 15:20–15:40; current simulated request/review replaces revision 1. | 0 outdated pickup entries visible Monday. |
| transfer / workshop-b | Paper activity-kit return (no child); Wednesday May 8 exception, Thursday May 9 routine | Staff room booking narrows fictional 13:00–14:00 window to 13:15–13:30; participant confirms, lead reviews kit only. | 0 obsolete one-day kit-return notes Thursday; independent regular entry unchanged. |
| correction / centre-c | Wrong-context copy with reused record ID; Friday-only request revision | Refuse foreign/stale copy; retain prior evidence privately. Current fictional 16:25–16:40 scope replaces 16:00–17:00. Next-day draft has two expired/superseded rows: reject and review separately authored regular-only preview. | 2 outdated rows in rejected candidate, 0 in corrected Monday preview. |
| board-review / centre-c | Candidate shared board includes synthetic requester/contact placeholders and note | Reject; reconstruct generic activity info only. | Clean board allowlist accepted locally, no publication or actual authorization. |

The regular entry and an independent routine record have immutable fixture digests throughout. The exceptional-day staff preview shows the note as the selected document for that day while retaining regular schedule reference; next regular-day preview selects the unchanged standing document. This is a documentation comparison only, not a decision about actual release, access or physical action. The count is per visible outdated exception row (not per reason). A contaminated candidate is explicitly rejected; corrected preview is separately authored, not edited by a real system.

### Reproduce the fictional replay

`replay.json` contains initial standing and independent records, fictional schedule dates, original and revised family request, linked simulated review revisions, explicit refusal, source-route checkpoint dependencies/roles/guards, scoped recovery digests, current day note, staff preview, shift acknowledgement, outdated candidate and corrected next-day preview, explicit audit, expected pre-interruption/blocked/unblocked states, final count, separate generic board and adult rehearsal feedback examples. `check_replay.py` validates these fixed example records, strict window scope, next regular scheduled weekday, review/revision linkage, unchanged standing/independent digest, visible obsolete rows and exact view cases. It does not approve people, evaluate real safety or family authority, control attendance, release a child, authenticate roles, infer authorization, automate a schedule or implement a workflow runtime.

Run from repository root:

```sh
python library/packs/role-w017/0.1.0/check_replay.py
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python -m orkestra preview library/packs/role-w017/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w017/0.1.0/assembly.json
# Expected rejection, exit 2:
python -m orkestra assembly library/packs/role-w017/0.1.0/negative-binding-pin.json
```

Owner-native rehearsal inspection (not executed): authorized developers may open pinned `kOA-Workflow-Studio.html` offline → 100 roles → W017 → Brief → Rehearse the interruption. Source README and `wiki/Command-Line.md` document Node.js 24: `node tools/cli.js rules W017`, `node tools/cli.js plan W017 R1`, `node tools/cli.js session W017 R1 > W017-session.json`, then Studio Files → Open a saved session or `node tools/cli.js replay W017-session.json`. Inspect owner rules for R1 and use the owner's own fictitious session format, not this pack replay. No adapter, import compatibility or native qualification is claimed. Actual centre policy and authorization are deliberately outside this educational rehearsal.

## Model and recipe matrix

| Recipe | Model(s) and World keys | Default | Boundary |
|---|---|---|---|
| focused | capability / lab | lab | Four-actor private request, review, limited note and handoff documentation |
| review-context | capability / lab; activity-board-review / review | lab | Separate generic activity-board review, typed references only, no private request or schedule transfer |

Both recipes accept organization, territory, language. Assembly reuses exact pack/overlay in centre-a, workshop-b and centre-c; centre-c uses fuller recipe, `composition.json` previews it. Candidate models do not create a native World for the educator. Real boundary would be the owner's separately authorized centre/organization, attendance or operational case and handoff, plus class/activity presentation audience as appropriate. Actual preschool attendance/child-release authority and supported contract are unresolved; no invented native attendance API. Orgo owns its operational case/task/role/lifecycle, Ekole owns learning state, and centre policies/actual approval remain with appropriate owners. No independent global record, direct native cross-Universe edge or shared request.

Candidate reuse: W002 family communication (analogy), W015/W016 educator private feedback (different purpose), E036/E037 education recipes after reviewed integration. No sibling work assumed, no dependency or cross-context native grant.

## Privacy and learning projection

| Evidence | Restricted fictional documentation | Self / staff view fixture | Shared activity board |
|---|---|---|---|
| Request label/contact dummy, record ID, current/prior window/day, history | Centre lead and authorized educator design only | Own requester view limited to revision/day/window | Never |
| Current note and review | Separate private staff compartment | Closing-role fixture returns day, end date, window, approval revision only, no name/contact or unrelated record | Never |
| Acknowledgement, old review, refusal, audit | Restricted context only | Authorized review design, not actual access | Never |
| Generic board | Review proposal | Generic activity information | Exactly activity and generic message; no personal, attendance or pickup data, schedule, counts or metadata identifying a family |
| Adult rehearsal attempt and feedback | Distinct fictional training scope | Own trainee reflection and feedback only; facilitator is not operational approver | Never |
| Cross-context / unrelated record | denied | denied even with same role label | denied |

No actual learner, individual child's attempt or grade exists. The two adult staff learners' synthetic reflections are distinct individual training attempts under separate training scope and a fictional facilitator (view check only); the facilitator does not approve attendance or actual release. Ekole owner must map actual learning identities, educator/trainee roles, attempt lifecycle, individual feedback and permitted views separately from operational documentation. The fixture check is not authentication, authorization, a production scheduler or de-identification guarantee. Real audience/rights/approval and safety policy require owner review and verifiable receipt before any effect. The generic board checker accepts only the exact authored phrases, not arbitrary free-text privacy scrubbing.

## Owner bindings and authority gaps

Kontexte candidate frame `horaires-contradictoires` in `data/trames/catalogue-neutral-v0.2.json` (calendar overlap and rescheduling, suggested primary-4 level) is a scheduling analogy for adult role rehearsal, not preschool policy or official curriculum. Fictional centre/organization and object-only workshop selected; no actual institution, content pack/release, learner record or school approval.

- Workflow and Kontexte required references preserve W/M and frame IDs, no replacement Studio or mission bank.
- Ekole required handoff proposal: training workspace, educator/learner views and private attempt/feedback contract only; no authority over actual pickup, attendance or operational approval.
- Orgo required handoff proposal: W017 explicitly places the authored source steps in Orgo. Catalogue and actual pinned Orgo owner docs confirm case/task and organizational authority boundaries; exact supported childcare attendance or pickup operation and external centre policy/adoption are **not** established. No direct state write, task dispatch, release or native authorization.
- Akor optional collaborative participation reference: no automatic role grants or operational task. Orgo retains operational Work.
- Kolor optional role illustrations reference: no asset copied, generation, paid API call or identity grant; existing 38 source roles are not permissions.
- Separate activity-board model uses Ekole reference and required handoff proposal; generic activity audience, release and receipt require owner review.

All six owner archive digests (five instructed sources plus relevant Orgo) and all selected catalogue evidence bytes verified. See `source-verification.json` and REVIEW. No owner-adopted interface; all required native handoffs blocked. DaaT external only (zero active connections declared), IK only with exact owner-adopted profile. Rights reference-only; no real personal data, public-source facts, real authorization, release, publication or deployment.
