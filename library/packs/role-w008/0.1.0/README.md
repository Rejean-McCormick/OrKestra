# R008 — Public transit rider: An empty bay at the interchange

Candidate design only. A reusable multi-actor accessible-transfer evidence laboratory, not a journey planner, transport schedule, live dispatch service, accessibility certification or deployed World. All numbers, times, stops, services, people, access confirmations and acknowledgements in the examples are fictional. They must not be used to plan an actual trip.

## Roles and responsibility

| Actor | Verified W references | Receives, supplies, proposes, approves or hands off |
|---|---|---|
| Public transit rider | W008 focal | Sees own trip and current scoped dispatcher notice. Supplies missed connection report, off-bus/lift/bay observations, own reachability review and boarding acknowledgement. Hands observations to the planner through a minimized permitted note; never certifies service accessibility or authorizes an actual departure. |
| Transit dispatcher | W008 exact collaborating actor; W074 Transport dispatcher analogy | Receives scoped missed-transfer request and fixture schedule. Proposes accessible space, step-free path confirmation, departure and bay notice; checks changed bay and issues replacement notice. Accepts rider's acknowledgement of current notice. Actual transport owner, not OrKestra or a role label, authorizes the dispatch. |
| Service planner | W008 exact collaborating actor; W096 Data analyst analogy | Receives relevant stop numbers/trip times and validated transfer and boarding evidence. Matches scheduled connection, checks comparison, proposes planning note. Accepts the fictional comparison, not a timetable change. No contact or unrelated history. |

W074 is a verified focal-role analogy for rescheduling a return shuttle. W096 is a verified focal-role analogy for reconciling transport observations. Neither proves a collaborator is the same role or has any native permission. No precise independent W focal role called Service planner exists; W096 is the nearest relevant analytical analogy. W073 Bus driver is an adjacent reusable reference only.

## Source mapping and source guard review

W008 source: kOA-Workflow_Code_snapshot.zip / data/roles/W008.json, SHA-256 `d137bdcb68550ae3690be2aa495ac85934fe56e22cd1d5df0f3510ca80a54d9c`. Native decision identifiers are mapped to local step IDs, never executed as native commands.

| Native decision / pattern | Actor | Local step / proof | Prerequisites | Source guard and review |
|---|---|---|---|---|
| D01 / M40 | Public transit rider | step-01: two route numbers, two stop numbers, report and missed bay arrival linked to one schedule | None | false; verify scoped report, actual missed connection |
| D02 / M10 | Transit dispatcher | step-02: versioned replacement trip, bay, departure, confirmed accessible space and path | D01 | true; dispatcher review, schedule linkage |
| D03 / M17 | Public transit rider | step-03: time off inbound bus, lift wait and time at original missed bay | D01 | false; ordered observations and consistent scope |
| D04 / M26 | Public transit rider | step-04: exact current notice acknowledged, replacement bus trip/bay/boarding time | D02 | true; current review, rider accepts reachable replacement and confirms boarding |
| D05 / M23 | Service planner | step-05: matched schedule, original observations, replacement boarding and minimized note with allowed/observed minutes | D03, D04 | true; independently recalculate and require scoped note review |

M47 before D04, Transit dispatcher. Source condition: The connecting bus changes bays. Source action: Confirm the step-free path to the new bay and issue a replacement notice. Source recovery: If the rider cannot reach the new bay in time, confirm another departure together. Source proof: Current bay notice acknowledged by the rider. Preserve D01–D03; block D04/D05 until the current accessible notice and rider acknowledgement. D03 may complete independently of D02, and D04 independently of D03 (but D05 needs both branches). Source place labels (Kor and Orgo) are retained in replay mapping, not endpoints.

**Source success measure:** Compare the scheduled transfer allowance with the rider’s elapsed time between the two bays.

The local fixture uses integer minutes since midnight on a single fictional service day. Allowed minutes = scheduled connecting departure minus scheduled inbound arrival. Observed minutes = actual time at the **original missed bay** minus actual time off the inbound bus. Lift wait is part of this elapsed interval, not added a second time. Difference = observed minus allowed. Replacement boarding or waiting time must not be included in that difference. A zero difference does not prove that the original connection was reachable: late inbound service can also cause a miss.

## Rehearsal matrix

| Scenario / context | Trigger and original observation | Interruption and recovery | Expected comparison (allowed / observed / difference) |
|---|---|---|---|
| original / fiction-city-interchange | Routes 6 and 18, stops 610/182; scheduled 08:00–08:06, off bus 08:01, lift wait 4 min, at empty bay 08:09 | Initial 08:16 trip changes to bay 188 at 08:12; remaining path 7 min, too late. Withdraw notice; jointly confirm 08:28 departure, acknowledge at 08:14, board 08:24. | 6 / 8 / +2 min |
| transfer / fiction-campus-shuttle | Routes 3 and 41, stops 310/411; scheduled 12:00–12:10; off bus 12:00, lift wait 1 min, at bay 12:12 after long concourse | 12:22 trip changes to bay 414 at 12:15, 3 min estimated path; rider acknowledges 12:16 and boards 12:20. Same trip retained after reviewed reachable notice. | 10 / 12 / +2 min |
| correction / fiction-evening-feeder | Routes 9 and 27, stops 910/272; scheduled 16:00–16:08; inbound late, off bus 16:04, lift wait 2 min, original bay 16:12 | Bay 278 notice withdrawn: step-free path/access not confirmed. Rider does not accept stale notice; current 16:35 trip at bay 275 confirmed, acknowledged 16:18, boards 16:30. | 8 / 8 / 0 min |

Different transfer contexts and recovery strategies, not verified new native workflows. All scenarios use the same source-specific measure. A missing confirmation is unavailable evidence, a stale or wrong notice is contradictory evidence; neither permits actual boarding or accessibility assertions. Estimates and confirmations are manually populated fictional evidence, not inferred from a map, measured walking speed, device location or external API.

### Inspect and replay

`replay.json` contains the original source mapping, initial state, schedule, report, notice, independent observations, interruption, withdrawn/superseding notices, acknowledgement, boarding and planning evidence for each scope. Inspect the before/after result using `check_replay.py`. The checker requires exact scope, actor, revision, schedule/route/service-day linkage, guard review, chronological consistency, confirmed accessible space and path, reachable time interval, exact receipt and recalculated note. It is a fixed offline evidence regression fixture, not a generic workflow executor or actual field safety check.

From repository root:

```sh
python library/packs/role-w008/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w008/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w008/0.1.0/assembly.json
```

For actual source inspection, authorized developers can open the supplied kOA-Workflow standalone Workflow Studio, select 100 roles, W008, Brief and Rehearse the interruption. Do not import this JSON into the owner tool as a native format. No native execution or qualification was attempted.

## Model and recipe matrix

| Model | Recipe | Context keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Rider, dispatcher and planner multi-actor exercise within one scoped context |
| capability | review-context | lab (default), review | Independent review instance; typed references relation proposes a future minimal planning-note receipt, not access to the lab |

Organization, territory and language are explicit parameters. Composition pins the pack bytes. Assembly reuses the same local model in two separate fictional scopes with distinct organization and territory parameters, exact overlay digest and blocked native handoffs. A real deployment would separate participant's personal travel context, transport operator's operational dispatch context, and authorized service planner context; publication/receipt is owned by the transport data owner and reviewed for disclosure risk. Candidate reuse only: W073 bus driver, W074 transport dispatcher, W096 data analyst, W001 resident; no sibling dependency, cross-Universe read, native context grant or global records.

## Privacy projection

Source boundary: **Use stop numbers and trip times in the planning note. Keep the rider’s contact details and travel history private.**

| Data | Local fixture audience |
|---|---|
| Private contact, unrelated travel history, participant identifiers, internal event/case refs, raw reachability and acknowledgment evidence | Scoped rider and necessary authorized operator only; no planning/public projection |
| Two original stop numbers, replacement bay, scheduled and observed times, lift wait, replacement departure and boarding times, numerical comparison | Same-scope service planner only after validated local note and explicit fixture marker |
| Public | None |

Call `planner_projection` with same scope, transfer, planner audience and explicit fixture marker after successful replay. Any denial, foreign scope/case, other audience or incomplete result returns empty. Real trip times and stop numbers may themselves be identifying; transport owner must review data minimization, aggregation and applicable permissions before actual release. The local allowlist is not native enforcement or anonymization.

## Owner bindings and authority gaps

- kOA-Workflow required reference verifies W/M mapping; Kontexte optional reference to existing `itineraire-sur` frame (safe itinerary analogy only, not native mission).
- Orgo required handoff proposal covers operational coordination of replacement notices, acknowledgements and planner tasks. Native source W008 explicitly names Orgo for dispatch and planner places. No actual service schedule, accessible seat, path or transport status owned by this pack or Orgo by inference.
- Kor optional mobile projection: owner-filtered report and notice acknowledgement, locally cached stale notices do not establish current availability. No cross-tenant inbox or grant.
- Konnaxion omitted: no civic decision or public planning action required by this local capability. Wormhole omitted: context navigation is not physical route navigation, and no owner-approved link is necessary. Neither could confer access.
- Authoritative transport operator's exact schedule, dispatch/availability contract, accessible-path source, consent/permissions, freshness/revocation and independently verifiable receipt unresolved. No current data, contract adoption, network, release, real receipt or native effect.

See REVIEW.md, checkpoint-digests.json and validation-evidence.json.
