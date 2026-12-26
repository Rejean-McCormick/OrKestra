# W100 — A viewing after the move

**R100 | role-w100@0.1.0 | Candidate design only.** A multi-actor local rehearsal of a viewing change, not a brokerage system or a native World. No real listing, address, URL, booking, entry credential, title/ownership fact or transaction is used. All identities, schedules, listing labels, replies and observations are fictional. The model is reusable offline; the evidence syntax is local, not an owner API.

## Capability and work roles

| Role | Sees/receives | Owns, proposes, reviews or hands off in rehearsal |
|---|---|---|
| Real estate broker (W100 focal role) | The private case, known obsolete IDs, owner availability, visitor options, two current replies, recipient-draft review and visitor read-back | Records hold/follow-up proposal, reconciles the exact slot/rooms, requests two confirmations, rebuilds then proposes timed copy and examines synthetic observations. The owner and visitor confirm independently; native operational/policy owners must accept any real effect. |
| Owner (W100 D02 collaborator) | Own fictional listing scope and proposed time/room terms, not the visitor's unrelated details | Supplies hours and rooms; confirms or narrows them by explicit revision; broker accepts evidence only for coordination. |
| Visitor (W100 D03/D06 collaborator) | Own proposals, agreed slot/rooms, permitted candidate copy | Supplies independent time options, confirms agreement, reads back the exact replacement. Never receives prior guest identities or unrelated owner schedule. |

Owner and Visitor are actual actor labels embedded in W100, not independent upstream W IDs. They reference W100 as collaborating roles only. A previous guest is a denied projection subject, not a collaborator or an approver; no role ID or authorization is invented. All labels are fictional role assignments and confer no real legal authority.

## Verified source mapping

Source: Workflow Codex snapshot member `data/roles/W100.json`, SHA-256 `0fc12d6f5a73b21ae21c3aff4366b3b9b16a61ba030b142c2dde6d687fc1d8f4`. Native IDs remain a mapping; local IDs are `step-01`–`step-06`. Exact pattern titles and dependency graph checked against owner bytes. Source place labels are evidence locators in the workflow, not native object IDs.

| Native decision / pattern | Actor and dependencies | Local step / replay evidence | Source guard and local review |
|---|---|---|---|
| D01 / M39 Put a case on hold | Broker; none | step-01, obsolete IDs and follow-up | true — exact suspension inventory and broker assignment; fictional only |
| D02 / M17 Record observations | Owner; D01 | step-02, owner hours and room scope rev 1 | false — independent attributed availability still required |
| D03 / M18 Develop a proposal | Visitor; D01 | step-03, two half-hour options | false — independent attributed proposal still required |
| D04 / M07 Obtain consent | Broker; D02+D03 | step-04, exact agreement digest & two replies | true — distinct owner/visitor confirmations match day, slot, rooms, scope and current revision |
| D05 / M49 Grant access to a result | Broker; D04 | step-05, rebuilt draft, invitation and observations | true — scoped recovery, current replies, recipient allowlist, timed observation matrix; no native grant |
| D06 / M37 Confirm understanding | Visitor; D05 | step-06, read-back of current invitation digest | true — exact current copy, start and rooms |

Original interruption: before D05 / M14 Restrict visibility, broker, source place Orgo · Viewing V6 → Recipients. The calendar includes a previous guest. Discard the copied guest list and build a fresh invitation from the confirmed reply. Evidence: visitor copy addressed only to the confirmed visitor. D05 and D06 remain blocked before recovery; D01–D04 remain completed. Owner and visitor branches are independent after D01. An unavailable owner proof blocks agreement and downstream steps without discarding the completed visitor proposal.

Source measure: **Count obsolete invitations that still reveal visit details after the change.** Count distinct obsolete IDs with at least one non-null observed detail. Unknown (null) until a complete synthetic inventory and post-change observation matrix exist; multiple leaking observations for one obsolete ID count once. A zero in this fixture is not proof of real revocation or cache erasure.

## Rehearsal and comparison

| Scenario | Trigger / evidence | Expected fictional outcome after recovery |
|---|---|---|
| original | Friday move; owner offers Saturday main floor 10:00–12:00, visitor offers 11:00 or 14:00; both confirm 11:00–11:30. Copied draft includes prior guest. | Discard draft, rebuild one visitor-only copy; 1 known obsolete ID, 0 leaking in matrix. |
| transfer | Cooperative exhibit installation shifts a private tutor/student viewing; two superseded invitations, copied group representative; room readiness and independent options differ. | Tuesday 14:00–14:30 display gallery; rebuild one recipient copy; 2 obsolete IDs, 0 leaking. Roles are analogous, not new native maps. |
| correction | After matching replies, owner withdraws study from 10:30–11:00 visit. Preserve suspension and visitor options, retain original owner and agreement history as superseded, require owner revision 2 and both fresh confirmations. | Saturday 10:30–11:00 living room only, revision 2; 1 obsolete ID, 0 leaking; stale or refused reply blocks D05 and D06. |

All times are synthetic local minutes after midnight, with half-open access periods [start, end). `replay.json` contains case-scoped structured records, explicit old IDs, actor assignments, agreement/reply digests, held drafts, fresh drafts, observation matrices, expected states and visitor read-back. Observations are deliberately constructed rather than sampled from any application. They include old invitation checks as confirmed visitor, previous guest and unrelated context; new invitation checks before, during, at expiration and on another day. The checker never serves a calendar or runs an access-control engine. It only validates recorded fixture observations. A leaked obsolete ID produces a nonzero count and blocks; unauthorized replacement details block even with zero obsolete leaks. Unknown/missing observations do not pass.

### Local commands (from repository root)

```sh
python library/packs/role-w100/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w100/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w100/0.1.0/assembly.json
```

For an authorized reviewer with the owner snapshot, inspect `docs/studio.md` and open the owner-provided offline `kOA-Workflow-Studio.html`. Select **100 roles**, search W100, open **Brief**, then **Open**; select **Rehearse the interruption**, inspect D05 and the recovery in **History**. Use fictional evidence only; save local rehearsal as supported by Studio. No owner execution, session import, adapter or browser qualification is claimed here.

## Privacy and scope projection

Source boundary: Use a fictional listing. Share visit details only with the confirmed visitor for the agreed period. Keep entry codes out of the calendar.

| Projection | Fields | Conditions |
|---|---|---|
| Private, case-local coordination | Owner availability and move/absence reason, visitor travel reason/options, prior guest, recipient draft, replies/digests, retired IDs, revision history | Need-to-know roles; real application must enforce permission. Entry codes are never collected (fixture marker means not stored). |
| Visitor-only sample calendar | day, start_minute, end_minute, rooms, listing_label | Exact confirmed recipient, case/scope, current agreement and agreed interval. No entry code, owner contact/schedule, other invitees, or prior IDs. |
| Separate review reference | obsolete_invitation_count, leaking_obsolete_count | Example aggregate only; would require owner-authorized redacted receipt. No public release authorized. |
| Public | none | All scenarios prohibit public calendar/details. |

Reject additional calendar fields, inherited recipients, expired access, unconfirmed scope, missing observations and stale replies. Real cached copies, copies forwarded outside apps and off-platform leakage cannot be certified by this lab.

## Model / recipe matrix and composition

| Model | Recipe | Local World keys | Design boundary |
|---|---|---|---|
| capability | focused | lab (default) | One scoped brokerage rehearsal with all three actors. |
| capability | review-context | lab (default), review | Independent instances of the capability, with typed references to a separately authorized redacted review receipt, not a shared record. |

Both recipes parameterize organization, territory and language; example composition selects focused in one fictional desk, while assembly repeats the model with review-context in an independent cooperative organization. Different scopes/identity bindings remain independent. In a real broader World, brokerage work belongs in its organizational work context; owner and visitor retain their personal contexts. Only an owner-mediated, authorized receipt/projection may cross boundaries, no native cross-Universe edge. A possible reviewed reuse: R052 front-desk appointment coordination (reception and handoff only), R051 administrative coordination, and an eventual office composition E010 if its reviewed model fits. These are candidate references, not dependencies, grants, or admission of those packs. Release/receipt boundary is the source owner's explicit acceptance; none exists here.

## Owner references and limits

- Required reference: kOA-Workflow, `koa-workflow.role-rehearsal`, W100 plus M39/M17/M18/M07/M49/M37/M14; owner Studio retains native rehearsal.
- Optional reference: Kontexte `kontexte.mission-frames`, exact existing frame `salle-a-configurer` (room readiness only, not real-estate access or an adopted mission). Universal frame evidence is design reference only.
- Required unresolved handoff: Orgo `orgo.operational-work` — native task/case/lifecycle owner at the source's Orgo stations. A viewing invitation/revocation endpoint and bilateral adapter are not verified; no direct state write.
- Required unresolved handoff: Konfid `konfid.policy-binding` — app-local policy, revocation/expiry, identity and scoped access review. Branch 08 notes incompatible raw envelopes and production transport decision required; no global grant or fallback.
- Optional unresolved handoff: Kor `kor.mobile-projection` — source Kor stations; owner-authorized visitor projection/read-back only. Kor owns its surface contract, not domain permissions. No new native surface or routing shell.
- Médiathèque not selected: useful only if a separately admitted archival receipt is needed, not invitation lifecycle or authorization. Skope not selected: no source discovery required for fictitious listing. KeyFlow not selected: no independent form engine needed; optional future parameter preview only with admitted owner profile. No DaaT connection or IK adoption is asserted.

Exact capability and file-locator bindings, pack/overlay digests and dependencies are in `bindings.json` and `assembly.json`. All owner handoff effects remain blocked. See REVIEW for source verification, decision record, tests and outstanding owner contracts.
