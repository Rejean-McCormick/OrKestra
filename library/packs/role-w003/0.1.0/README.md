# R003 — Saturday at the kitchen table

**role-w003@0.1.0 · revised candidate design only · fictional non-clinical coordination**

A caregiver wants time away while a host chooses two invited visitors and activities. The reusable capability is a bounded multi-actor conversation around availability, overlap, host consent, a handoff and actual covered minutes. It is neither a clinical care plan nor a native workflow or World deployment. The host remains the person whose choices matter; a caregiver is not automatically their representative.

## Role and acceptance boundary

| Local role | Source mapping | Sees / receives | Owns or proposes | Acceptance boundary |
|---|---|---|---|---|
| family-caregiver | W003 focal actor D01/D04/D06, exception M29 | Host choice, only invited commitments, actual handoff and private feedback | Proposes requested and revised break; compares actual minutes; never approves for the host | Host accepts choice and plan; both visitors acknowledge their own availability and handoff |
| host | W003 trigger/finish/boundary, D01/D04/D05/D06 evidence participant; **not** a separately authored W role or decision actor | Own choices, invited names, proposed times and feedback | Chooses visitors, activities and revised break; may refuse a substitute or withdraw consent | Caregiver receives explicit local evidence; cannot infer permission from kinship |
| first-visitor | W003 authored D02 actor; W010 community-volunteer and W029 home-support-worker are limited handoff analogies only | Own slot plus necessary invited handoff information | Confirms early availability; acknowledges actual handoff | Host chooses visitor; second visitor confirms arrival; no task reassignment |
| second-visitor | W003 authored D03/D05 actor; W010/W029 as above | Own slot and necessary invited handoff information | Confirms late availability, reports change, acknowledges arrival | Host accepts revised choice; first visitor confirms handoff |
 
No separate native W ID exists in the captured role list for the host or the two visitor labels. W003 is the verified route containing all four participants; W010 and W029 are distinct lead roles, not evidence of professional authority or an identity mapping. The visitor analogies apply only to scoped coordination and handoff. W029 involves a missed home support visit; this laboratory does not reproduce that professional workflow. Review any adapter with its owner.

## Source-to-local decision coverage

Source file: kOA-Workflow snapshot, data/roles/W003.json. Native decision IDs are exercise-local references only, not OrKestra steps or API operations. Source guards mean explicit manual confirmation in Workflow Studio, not ACLs. All local records require evidence; guarded steps require an additional fictional confirmation. The original outcomes are source descriptions, not claims about a real person.

| Source | Pattern | Actor | Local fixture reference (each scenario) | Source prerequisites | Guard |
|---|---|---|---|---|---|
| D01 | M07 | Family caregiver | step-01: host's invitee, activity and requested window choice | none | true: named host choice |
| D02 | M10 | First visitor | step-02: early slot and overlap | D01 | false: specific time commitment still required |
| D03 | M10 | Second visitor | step-03: current late slot, prior withdrawn record preserved | D01 | false: current evidence still required |
| D04 | M30 | Family caregiver | step-04: agreed revision, overlap, three acknowledgments | D02, D03 | true: host and visitor acceptance |
| D05 | M27 | Second visitor | step-05: arrival, departure and common handoff minute | D04 | true: host and both visitors acknowledge |
| D06 | M55 | Family caregiver | step-06: host feedback and union of actual coverage | D05 | true: host feedback confirmed |
| Exception before D04 | M29 | Family caregiver | interruption, held_evidence, recovery | D02/D03 review | source recovery requires revised overlap accepted by host and visitors |

The source names Kor stations; they are historical design references, not live routes. Original interruption: delayed second visitor bus. Original recovery: shorten to the confirmed interval and ask the host to approve the new plan. The fixture adds a narrower second-visitor end time and a confirmed ten-minute overlap so the shortened plan is concrete. D01 and D02 survive; withdrawn D03 is preserved as history, not current evidence. D04 and descendants stay held until current D03 and scope/revision-correct acceptance of the revised plan.

Kontexte's pinned index includes frame `coup-de-main` (also referenced by `grand-menage-chez-mamie.json`). It is an optional analogy for reciprocal help in the community variant, not a verified W003 conversion or an adopted mission.

## Rehearsal matrix

All minutes are offsets on a fictional clock, half-open intervals. The values are invented test cases and not actual visits.

| Scenario and scope | Initially asked | Interruption and distinct recovery | Agreed after revision | Actually covered | Shortfall vs revised / initial |
|---|---:|---|---:|---:|---:|
| original / fiction-family-a | 120 | Early 0–70; late originally 50–120; delayed arrival 60, confirmed end 110. Preserve early slot; ask host and visitors to accept 0–110. | 110 | 110 | 0 / 10 |
| transfer / fiction-circle-b | 90 | Early 0–55 and late 45–90 already confirmed. Reject wrong-household approval; obtain this household's current acknowledgments. Second visitor actually leaves at 88. | 90 | 88 | 2 / 2 |
| correction / fiction-family-c | 120 | Early 0–70; late 60–120 withdrawn; host refuses substitute. Same invited visitor later offers 60–95. Fresh acceptance, never silently reassign. | 95 | 95 | 0 / 25 |

**Source success measure:** compare the agreed break with the minutes actually covered by visitors. The checker clips intervals to the agreed window, merges overlap, and reports uncovered minutes rather than adding both visitor durations. The transfer outcome records the shortfall, not a fully uninterrupted break. The correction remains held in the refusal phase with no uninvited visitor access. Each case reports the initial request separately so a shortened plan cannot conceal lost minutes.

### Local reproduction

From repository root, run:

```sh
python library/packs/role-w003/0.1.0/check_replay.py
python -m orkestra validate
python -m orkestra preview library/packs/role-w003/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w003/0.1.0/assembly.json
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
```

Read replay.json in order: initial state; initial step-specific evidence; interrupted/held state (including historical evidence and rejected reply); recovery acceptance; revised evidence for D04–D06; expected counts. The inherited check_replay.py is a manually invoked local fixture test, not a new native executor or pack runtime. It verifies the graph, actual interval arithmetic and local counterexamples: stale scope/revision, wrong actor, missing guard, withdrawn offer, refused consent, gap, failed handoff and denied projections. It does not execute owner effects or verify human identities. No automatic executable pack payload is introduced.

For owner-native inspection only, the verified snapshot includes `kOA-Workflow-Studio.html`, `docs/studio.md` and `docs/contract.md`. An authorized reviewer may open the offline Studio, choose **100 roles**, select W003, inspect Brief, then **Rehearse the interruption** (R1), record fictional evidence with explicit confirmation, inspect Layout and History. The snapshot also supports W003 via CLI plan/session per the owner contract. No native Studio session/import was executed here; the OrKestra fixture is not represented as its native session format.

## Model and recipe matrix

| Model | Recipe | Candidate World keys | Appropriate boundary |
|---|---|---|---|
| capability | focused | lab (default) | One household invitation and handoff context; all four roles cooperate inside one scope |
| capability | review-context | lab (default), review | Two independent instances of the same design: household rehearsal and separate support-circle review of its own synthetic case; only a proposed status-receipt reference |

Both recipes accept organization, territory and language. A household's case/guest list is not the community group's record. If the same household merely changes who participates, do not create a World for each role. Use independent native Worlds only if owner-approved data/lifecycle boundaries justify them. In the supplied assembly, the family and circle scopes reuse identical design bytes yet have distinct parameters and no cross-scope access. The reviewer instance is never granted access by the recipe relation.

Candidate later reuse: role-w010 (community volunteer handoff, only if organizational scope matches), role-w029 (missed visit and scoped replacement review, not clinical duties), starter-personal/personal-followup (owner-authorized status pointer), R007 (patient transport coordination only when relevant). These are suggested review targets, not required sibling dependencies. Independently review E038/E018 before any shared recipe or interface decision.

## Privacy projection and owner boundaries

| Field group | Synthetic invited group | Host/caregiver | Independent reviewer | Public |
|---|---|---|---|---|
| Address token, invitees, activity, schedule, case reference | Only within matching invited scope and current revision; minimal necessary information | Yes | No | No |
| Feedback and interruption reason | No | Private host/caregiver review only | No | No |
| Case reference plus review status | No separate cross-context publication | Candidate status | Only if explicitly authorized for the specific scope/revision by the owner; fixture defaults to denied | No |

A refusal does not create a record for the refused person. An invitee from a different household or stale revision has no fields; default external/public result is empty, not even hidden names/counts. In the local counterfactual reviewer test only, explicit fictional authorization reveals two status fields. An actual owner would still need identity, versioned policy, minimized fields and scoped publication/withdrawal receipts. No grants travel with a role title or language.

| Selected owner capability | Need / mode | Reason and gap |
|---|---|---|
| koa-workflow.role-rehearsal | required reference | W003 route and guards; no Studio reconstruction; owner import/fixture qualification missing |
| kontexte.mission-frames | optional reference | coup-de-main analogy for support-circle transfer; no adopted mission |
| konfid.policy-binding | required reference | scope/identity authority remains with application and policy owner; bridge decision not adopted; no grants |
| kor.mobile-projection | required handoff proposal | Required only for the proposed native invitation/status delivery; owner-filtered source, exact schema, admission and receipt unresolved; blocked |
| Orgo | not selected | Operational Case/Task authority not needed for local family scheduling; later collaboration requires owner contract |
| KeyFlow | not selected | No form engine needed to demonstrate an interval and acknowledgment; future approved form may reuse native definitions |

No source evidence asserts current owner availability. No new Konnaxion World, Orgo state, Kor surface, Konfid decision or Kontexte mission was created. Read REVIEW.md and source-verification.json for exact pins and limits.
