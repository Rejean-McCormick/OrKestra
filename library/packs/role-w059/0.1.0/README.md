# R059 — Project manager: A week lost on the gallery wall

Candidate design only · `role-w059@0.1.0` · W059 source rehearsal. This is a revised, **not admitted**, candidate at the reserved version. All example people, organizations, reservations, dates and evidence are fictional. No live Work, calendar or permission is created.

## Functional boundary and participants

Use this capability when a changed handover affects independent installation and measurement-dependent production tasks. The project manager reconciles their evidence into a plan, obtains agreement on the same revision and checks for stale dependencies. It belongs inside a project collaboration workspace, not in a native World for one role.

| Local role | Receives / sees | Proposes or owns in the fictional exercise | Handoff / acceptance | Verified source crosswalk |
|---|---|---|---|---|
| project-manager | Revised handover, affected task IDs, measurement slot, printer cutoff, both confirmations | Candidate milestone links; exact plan version; check calendar and stale task references | Installation and label leads accept the plan; authoritative project/calendar owner would approve release separately | W059 focal actor, D01/D04/D05/D06 |
| installation-lead | Handover, installation task list, approved dates | Crew slot and measurement time; confirmation of feasibility for installation team | Project manager accepts crew evidence; label team receives measurement time | W059 D02 collaborator; no separate exact focal W record; W062 construction foreperson is a crew-handoff analogy, not a native role match |
| label-designer | Measurement dependency, print availability, supplier response | Verified reservation and cutoff, replacement reservation after withdrawal; confirmation of print feasibility | Project manager accepts cutoff; installation team receives agreed milestone dates | W059 D03 and M06 exception collaborator; no separate exact focal W record; W079 production machine operator is a label-sample/version analogy, not a designer mandate |

The project manager owns only a *proposal* in this design. A fictional team confirmation does not grant any real authority, nor does the role title establish membership or delegation. Printer and contractor evidence originate outside the modeled actors; their authoritative operations are not modeled.

## Verified source-to-local decision coverage

Source: `kOA-Workflow_Code_snapshot.zip/data/roles/W059.json`, SHA-256 `14111bcab529616741fe671db433e5d35002642e7e8383b1c58e2355900d3bdd`. The source graph, actors, scopes, guards, exception and measurement were compared to actual archive bytes; see `validation/source-mapping.json`. The local step IDs are not native decision IDs. W059 is the direct authored workflow; the two supplemental contexts are analogies only.

| Source decision | Pattern | Actor | Local fixture | Prerequisites | Source guard / concrete replay check |
|---|---|---|---|---|---|
| D01 | M04 | Project manager | step-01 | none | false; old and revised handover, complete two-team affected-task list |
| D02 | M12 | Installation lead | step-02 | D01 | false; confirmed crew slot, measurement after revised handover and before installation |
| D03 | M13 | Label designer | step-03 | D01 | true; verified supplier response and reservation with cutoff before ready time |
| D04 | M29 | Project manager | step-04 | D02, D03 | false; withdrawn reservation cannot enter plan; reviewed replacement, exact scope/revision, matching plan digest, chronological feasibility |
| D05 | M07 | Project manager | step-05 | D04 | true; installation and label team confirmations both accepted on exact revised scope, version and SHA-256 |
| D06 | M48 | Project manager | step-06 | D05 | true; exactly one current plan, former plan superseded, exact complete task list and all old milestone references replaced, scoped fictional receipt |

Source interruption: before D04, M06, label designer; the printer drops a reserved slot. Compare remaining slots to production needs, obtain a replacement, communicate its cutoff to the project manager. D01 and D02 stay valid. D03 is retained as a historical observation; the cancelled slot is never eligible for the revised plan. D04–D06 remain blocked until replacement evidence is current.

**Source success measure:** Number of dependent tasks still scheduled against the old installation date.

## Three concrete fictional replays

Dates below are invented local calendar timestamps in 2030; no real calendar, job or supplier is contacted. Each example maintains its own organization, scope, plan versions and task IDs. The checker computes the count from each supplied task list rather than trusting an expected-number field.

| Scenario | Initial dependency | Recovery | Before → after stale tasks |
|---|---|---|---:|
| Original (fiction-a) | Gallery wall handover Apr 1 → Apr 8; old installation Apr 4, measurement Apr 9 09:00; printer drops print-a | print-b cutoff Apr 10 12:00, ready Apr 11 16:00; revised installation Apr 12 14:00 and opening Apr 13 10:00 | 3 → 0 |
| Transfer (fiction-b) | Offline training-board stand arrives three days late; volunteer refuses initial print slot for instruction cards, demonstration deadline held | Confirm card-run-b, cutoff Jun 7 12:00, ready Jun 8 16:00; installation Jun 9 and demonstration Jun 10 | 4 → 0 |
| Correction (fiction-c) | Study exhibit caption printer withdraws earlier cutoff evidence; crew remains booked; obsolete confirmation cannot release calendar | Accept caption-v2, cutoff Sep 5 12:00, ready Sep 6 16:00; installation Sep 7, opening Sep 8; two new exact-version confirmations | 3 → 0 |

The transfer is a separate cooperative context with instruction cards instead of gallery labels and a capacity refusal; the correction specifically exercises an evidence withdrawal and stale confirmations. Both preserve the W059 measurement-to-production-to-installation dependency rather than asserting a new native workflow.

Run from the repository root:

```sh
python library/packs/role-w059/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w059/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w059/0.1.0/assembly.json
```

Inspect `replay.json` and `replay-result.json` for initial tasks, each decision's actor/scope/evidence, retained and blocked steps, replacement reservation, revised plan and actual local stale-task counts. The checker also rejects foreign scopes (including actual fixture B evidence in fixture A), withdrawn reservations, stale versions, missing team confirmations, wrong digest, incomplete task lists, competing current plans and unauthorized projections. It checks static fictional evidence; it is not a scheduler, workflow engine, permission resolver or native connector.

For owner-tool inspection, an authorized developer may open the supplied kOA-Workflow standalone `kOA-Workflow-Studio.html`, choose **100 roles**, search W059, open **Brief**, and choose **Rehearse the interruption**. The source documentation says that the extra R1 checkpoint precedes the interrupted decision. No native tooling was executed or converted here.

## Model and recipe matrix

| Local model | Recipe | Worlds / candidate design boundary |
|---|---|---|
| capability | focused | lab (default): one multi-role project, private commercial evidence and shared milestone projection |
| capability | review-context | lab (default) and partner: two independently scoped project teams using the same full design; partner may reference only a separately reviewed milestone receipt, never a direct project data join |

Both recipes accept organization, territory and language. The second recipe is useful only if separate project lifecycles or independently managed authority justify isolation. Otherwise reuse the first recipe and model several participants in one World. The partner reference is a proposal within a recipe, not a cross-Universe native relation. The assembly example selects the minimal recipe for the fictional gallery and fuller recipe in an independent cooperative context; the scopes cannot inherit one another's permissions.

Potential future design reuse: W062 crew handover (`role-w062` candidate), W079 label/sample verification (`role-w079` candidate), and W085 event schedule coordination (`role-w085` candidate). These are verified source analogies and proposed pack references only; no sibling pack dependency or guaranteed admission. A gallery or demonstration environment could use this model inside an existing project coordination World with an owner-reviewed calendar handoff, rather than introducing a global calendar or single-role World.

## Privacy projection and owner handoff

Only approved milestone dates may travel to participating teams. The simulation's exact allowlist is:

| Private project fields (never projected) | Candidate date-only projection |
|---|---|
| Contractor discussions, draft estimates, supplier correspondence and print reservation details | measurement |
| Raw team confirmations, internal task IDs and unreconciled calendar revision history | installation |
| Independent project records and fixture receipts | opening |

`fixture_projection` requires exact scope, the same plan version and digest, an approved *fictional* receipt and an allowed destination team. Missing/refused/mismatched evidence yields null; a visitor or foreign scope sees nothing. Its output is only a minimization demonstration, not an actual cross-team publication, grant or signed receipt. The cross-project relation proposes a future owner-reviewed date-only projection; an actual World/publication boundary must resolve authority and receipt independently.

## Capability bindings

| Capability | Decision | Scope and missing authority |
|---|---|---|
| koa-workflow.role-rehearsal | Required reference | Exact W/M source mapping and owner Studio only; no native execution |
| kontexte.mission-frames | Optional reference | Existing frame `horaires-contradictoires` (group calendars) in `docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md`; scheduling analogy, not an adopted mission or required dependency |
| orgo.operational-work | Required native handoff proposal | Exact Case/Task/revision/receipt contract, tenant and role policy, authorized owner action, independent qualification absent. Required handoff must remain blocked. |
| konductor.agent-run | Not selected | No agent run or external effect necessary; the owner ABI is not proof of bilateral adoption |
| katalyse.research-return | Not selected | No research task or corpus required; no authorized context return contract here |

Bindings pin actual pack/catalogue bytes; the assembly request pins actual overlay bytes. All five cited owner capability entries and every pinned evidence file were verified against the SmartDump. Orgo's owning rules place canonical Case/Task mutations in Work; the pack never implements them. Kontexte's role-frame note distinguishes local exercises from authoritative acts. Konductor and Katalyse retain their own execution and canonical-return authorities. No IK profile adopted; DaaT external only; no active connector or service access implied. The owner contract, explicit operation, exact version/digest, policies, supported mode, receipt verification and independent qualification are still unresolved.

See REVIEW.md for actual tests, digest revisions, rights and remaining acceptance gaps.
