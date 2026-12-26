# W095 — The help ticket changed desks

**R095 | role-w095@0.1.0 | Revised candidate, not an admitted immutable revision**

A support technician carries the original failed task across a reassignment and lets the person who needs the weekly schedule confirm the output from the usual desk. The capability is a bounded multi-role, fictional work laboratory. No actual service desk, calendar, operating system, printer, identity provider or Orgo state is connected.

## Role boundary and collaboration

| Fictional role | Sees and receives | Owns, proposes or approves in this exercise | Hand-off |
|---|---|---|---|
| Service desk agent (named W095 actor, W045 customer service representative analogy) | Original failing task, successful viewing check, synthetic week and desk reference | D01 record and categorize; D02 propose transfer, preserve original ticket and prior history | Remains the single active owner until the intended technician explicitly accepts; cannot accept on the technician's behalf |
| IT support technician (focal W095) | The same ticket, checks, pending assignment, permitted fictional room/device directory, requester reply | D03 guarded acceptance and same follow reference; D04 provisional synthetic service restoration and trial; M04 correct destination and replace trial; D06 guarded closure proposal | Returns current trial to requester for independent D05; may close only after exact scoped confirmation; cannot grant actual permission or modify a real printer |
| Staff member (named W095 actor, W051 administrative assistant analogy for calendar/agenda work) | Same reference, active fictional owner, sample schedule and corrected room/desk output | D05 guarded confirmation of current trial, all dates and page count; can withhold confirmation | Receives a simulated closure note on the original reference; does not acquire queue or inventory browsing rights |

W095 names the collaborators; no separate authored W role exactly matches either collaborator. W045 is a verified analogy for preserving an initial account across support teams; W051 concerns preserving a calendar's identifier and version. Neither is a role-equivalence mapping or authorization. Any actual role assignment, access decision, effect and closure receipt remains owner governed.

## Source-to-local decision coverage

Native IDs remain archived design references. Each event in replay.json has a closed payload, exact scope and ticket, pinned context digest, sequence, prior history digest, role and source-guard fixture. No owner action is executed.

| Native decision | Pattern | Actor | Local step/event | Prerequisite | Evidence and guard |
|---|---|---|---|---|---|
| D01 | M02 | Service desk agent | step-01 / D01 | — | Original issue, viewing works/print unavailable, sample week, desk and category; source unguarded |
| D02 | M25 | Service desk agent | step-02 / D02 | D01 | Intake/history hashes and pending technician; original active owner retained; source unguarded |
| D03 | M26 | IT support technician | step-03 / D03 | D02 | **Guarded**: explicit exact transfer acceptance, one active owner and same requester follow reference |
| D04 | M50 | IT support technician | step-04 / D04 | D03 | In-memory print availability changes only in exercise, all seven dates rendered; provisional trial recorded; source unguarded |
| D05 | M54 | Staff member | step-05 / D05 | D04 | **Guarded**: requester confirms exact current trial from usual desk, seven dates, page count and destination |
| D06 | M59 | IT support technician | step-06 / D06 | D05 | **Guarded**: closure note links current trial and exact requester reply on original reference |

Source exception M04 **before D05**: “Two printers share a display name” (IT support technician). Required recovery: “Repeat the sample print at the correct destination and replace the trial note.” Proof: “The test record names the printer serving the requester’s room.” The provisional D04 record initially shows seven days on a wrong-room printer; it is not accepted proof of intended-destination output. D01–D03 and the recorded D04 trial are retained; D05–D06 remain blocked. M04 resolves an unambiguous scoped room and device ID, repeats the simulated render and replaces the active note while preserving superseded evidence. Only then may the requester confirm and the technician propose closure. No automatic D05 or D06 and no silent reassignment.

## Local behavior and scenario matrix

The lab processes a closed list of exercise events in memory. A synthetic queue is keyed by (scope, ticket) rather than display name alone. The pending owner cannot act as the active owner until D03. Exact sequence and SHA-256 of prior JSON history reject stale or duplicated events. Data is not persisted; the hash is a deterministic local fingerprint, not an owner's signature, canonical event ledger or policy decision.

The synthetic print-service availability gate starts with viewing available but printing unavailable; D04 restores availability in the exercise and renders seven minimal date/marker rows into pages of the configured size. The lab performs no print, driver, spooler, command, or hardware operation. Identical display labels are not identity. Both the provisional and replacement outputs can have the correct dates and page count: their unique device/room identity and exact trial digest still differ. The requester must independently observe the replacement from the usual desk and confirm exactly its pinned result.

| Scenario | Trigger and organization | Wrong → correct fictional device | Page count and recovery |
|---|---|---|---|
| Original | Office calendar view works; print fails; ticket transferred to second team | F-PRINTER-O2 → F-PRINTER-O1 | 1 page, seven dates, exact room and requester desk; closure note returned |
| Transfer | Independent museum gallery rota; multi-page schedule and same label at two work areas | F-PRINTER-M2 → F-PRINTER-M1 | 3 pages (3+3+1 dates); preserve work queue history and correct site |
| Correction/refusal | Training office has a two-page tentative reply for wrong-room device; requester has not confirmed corrected trial | F-PRINTER-T2 → F-PRINTER-T1 | 2 pages (4+3 dates); stale reply with matching page count refused; only current full confirmation permits closure |

The three fictional weeks are 2027-01-04, 2027-02-01 and 2027-03-01. Date labels are invented sample data, not live calendars. The same display ticket F-TICKET-001 is deliberately reused across three independent scopes; an actual peer event is refused by the local checker.

**Source success measure:** Number of times the staff member must repeat the original problem after reassignment. Count explicit requester repeat-original-problem events following D02, not confirmation events or follow-reference messages. Each successful synthetic replay measures zero repetitions. Separate negative/metric exercises actually insert one repeat after D03 and one during pending assignment, demonstrate a count of one, preserve the prior history and allow the valid acceptance to proceed. These are simulated observations, not measured actual production support performance.

## Reproduce and inspect

From repository root, Python 3.11+ standard library only:

```sh
python library/packs/role-w095/0.1.0/check_replay.py
python library/packs/role-w095/0.1.0/check_replay.py --scenario original
python library/packs/role-w095/0.1.0/check_replay.py --scenario transfer
python library/packs/role-w095/0.1.0/check_replay.py --scenario correction
python -m orkestra preview library/packs/role-w095/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w095/0.1.0/assembly.json
```

The checker reads only local fixture/pack JSON and uses an isolated memory state; the scenario switch displays the selected verified result, and the full test suite runs in all cases. Inspect replay.json's initial_state, context, events and expected_before/after_recovery with the source mapping. D04's deliberately wrong destination is retained, M04's recovery supplies prior trial digest and corrected output, D05 confirms the exact replacement, D06 references trial and reply hashes. The checker rejects wrong actor, missing guard, wrong ticket/scope, peer event, changed history, duplicate acceptance, same-name wrong replacement, stale/wrong-desk or incomplete confirmation, numeric substitute for guard confirmation, wrong page count, closure before confirmation, invalid post-closure event and privacy extra fields. A denied transition cannot mutate the input state. The measure is independently derived from event history.

Authorized owner developers can inspect the supplied archived kOA-Workflow standalone kOA-Workflow-Studio.html, choose the 100 roles view and W095, then Brief/Rehearse to locate M04 before D05. The archived docs/contract.md describes role exercise contract 1.1. No native UI, application or code was executed here, and this lab is not a native adapter or exact native workflow runtime.

## Model, recipes and composition

| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Small fictional service desk, technician and requester in one scoped work model |
| capability | review-context | lab (default), review | Two scoped uses of the same model; typed references relation for an owner-authorized ticket pointer and scoped closure receipt only |

Recipes have organization, territory and language parameters. composition.json previews the fuller recipe with exact pack bytes; assembly.json uses focused for fictional office A and review-context for fictional museum B with exact sidecar pin. No data, identity or permission is inherited by sharing the model, ticket label or recipe. Real support case/task state belongs in an owner-governed Orgo work boundary, and the requester-facing review belongs in a separately authorized view/context; D05's archived Kor reference is preserved, not a new UI or an asserted Kor integration. No real World is created. Future combinations might reuse the credited account preservation W045, calendar baseline W051, software regression W094 or exact version evidence W097, after independent review; no cross-pack dependency, native WorldRelation, data join or sibling completion is assumed.

## Privacy and candidate projection

Source boundary: **Use a sample schedule and a simulated support queue. Keep credentials, participant names and private meeting details out of the ticket.** Closed intake and sample shapes permit only the original issue code, synthetic checks and dates/markers; live schedules, credentials, identities, personal details or meeting text are excluded. Private fixture fields: schedule, directory, room, desk, event history, provisional/superseded trial, requester reply. A scoped synthetic requester view exposes only ticket, active owner role, status and, after closure, a simulated note with original reference and closure digest; no queue details. It denies a different scope, ticket or actor. The synthetic candidate projection allows only scope, ticket, status, closure_sha256 and repetitions_after_reassignment after exact scoped fictional permit and closure. Wrong scope/ticket/digest, missing permit or claimed real public release produces no projection. No real authorization, publication, owner records or acceptance receipts are inferred.

## Owner capabilities and scope

| Capability | Decision and unresolved authority |
|---|---|
| koa-workflow.role-rehearsal | Required design reference to W095 and M patterns. No Workflow Studio activation. |
| kontexte.mission-frames | Required reference to verified frame message-fragmente, analogy for preserving fragmented instructions; not a native mission mapping. |
| konfid.policy-binding | Required **reference only** for policy separation. Branch 08 explicitly requires an owner transport/profile decision; raw policy envelopes are incompatible. No live policy calls, grants or app-local authorization assumed. |
| orgo.operational-work | Required unresolved **handoff proposal** for eventual owner-native ticket/case/task/assignment/closure. Orgo owns business state and permissions; exact admitted profile/mode, scoped authority and owner receipt are missing. |
| koa-linux-koali.platform-admission | Omitted: no platform release, privilege, hardware repair or actual print service effect needed in the in-memory exercise. |
| koa-audit.private-audit | Omitted: technical repository diagnostic qualification is distinct from a support ticket's private history; no scan/import/publication needed. |

Assembly returns blocked for the required Orgo handoff in both fictional contexts. Nothing is connected, deployed, qualified or permissioned. For exact source pins, tests and known limitations see REVIEW.md.
