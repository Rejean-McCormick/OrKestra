# R073 — Bus driver: Which stop serves the community centre?

Candidate design only · `role-w073@0.1.0` · W073 source rehearsal. This revised reserved-version candidate is not admitted. All names, requests, routes, stops, access features, confirmations, notices and meeting times are fictional. No real stop guidance, route safety assertion, transportation, public notice, permission, operator instruction or native effect is provided.

## Capability and collaborators

Use this capability when a bus trip sheet names a temporary stop for a rider requiring a step-free transfer to a connecting shuttle. Confirm approved stop/access information effective for the entire transfer window, independently hold the shuttle reservation, reconcile both services on the exact bulletin version and meeting point, ask the rider to confirm the same stop and shuttle, and record a dated acknowledgement. An expired or inaccessible bulletin cannot justify informing the rider. The source bulletin and transport operations are authoritative only with their respective owners; the model is a multi-role design fragment, not a native World for one driver.

| Local functional role | Receives / sees | Candidate contribution and handoff | Source mapping / acceptance |
|---|---|---|---|
| bus-driver | Rider's trip request, required access, private request reference, dispatcher bulletin, shuttle held window | Documents request, reconciles current stop and exact window, obtains service agreement, explains confirmed change and records rider reply | W073 focal actor D01/D04/D05; dispatcher and shuttle independently confirm their evidence; rider confirms comprehension |
| transit-dispatcher | Approved stop bulletin and effective ranges, access entry, trip request | Checks current revision and verifies authoritative replacement when previous one expires; cannot fabricate access status | W073 D02 and M38 recovery; W074 transport dispatcher is a verified replacement-service analogy, not an exact standalone transit-dispatcher mandate |
| shuttle-attendant | Original request, held transfer window, approved connecting stop information | Holds a window pending stop confirmation, accepts exact stop/time, records actual meeting and acknowledges transfer | W073 D03/D06 and D04 agreement; W074 dispatcher appointment coordination is an analogy only, no separate exact attendant focal W record |
| transit-rider | Confirmed approved meeting point and connecting service, own request | Communicates step-free requirement and confirms meeting point; does not grant public data access | Supporting participant from W073 D01/D05; W008 public transit rider is a verified analogous focal role, not a new native W073 actor |

The rider's contact stays private. No label, translated title, role or fixture signature gives actual authority. Actual route and recorded access approval belong to transit/knowledge owners; safe operational decisions and real handoff remain owner responsibilities.

## Source-to-local coverage

Source: `kOA-Workflow_Code_snapshot.zip/data/roles/W073.json` SHA-256 `67694f1d636fc3ce8507b1b1a21078992eac641f61c0632ca782694d92b746c6`. `check_evidence.py` compares the actual archive against the frozen index and checks all six decisions, patterns, actors, place references, guards, dependencies, exception, source measure and privacy. Local step IDs are not executable native IDs.

| Decision | Pattern | Source actor | Local fixture | Prerequisites | Source guard / local evidence |
|---|---|---|---|---|---|
| D01 | M01 | Bus driver | step-01 | none | false; same trip/route/shuttle/request, requested start/end, private rider reference and step-free requirement |
| D02 | M38 | Transit dispatcher | step-02 | D01 | true; historical reviewed approved bulletin revision 1, recorded stop/access and effective range; expiration is not future validity |
| D03 | M10 | Shuttle attendant | step-03 | D01 | false; exact pending reservation, held window for same trip, no claimed stop approval |
| D04 | M29 | Bus driver | step-04 | D02, D03 | true; approved replacement revision covers entire held window, access recorded step-free; exact digest, matching bus and shuttle confirmations and window |
| D05 | M37 | Bus driver | step-05 | D04 | true; rider notification after shuttle confirms, same request/stop/meeting point/shuttle, confirmed reply; public-like projection separately reviewed |
| D06 | M26 | Shuttle attendant | step-06 | D05 | true; exact agreed request/window, actual meeting within window and dated matching acknowledgement |

Original exception is before D04, M38, transit dispatcher: bulletin expires before trip. Obtain an approved replacement, check its stop/access entry across the whole reserved interval and obtain new meeting-point confirmation before rider notification. D02 remains historical reviewed evidence but its expired revision cannot feed D04. D03's independently held window remains valid when bulletin availability changes; preserve D01 and D03 even if D02 itself is denied. D04–D06 are blocked without valid recovery. An unverified or non-step-free replacement is not treated as approved. The correction fixture includes an explicitly rejected revision.

**Source success measure: Minutes from the rider’s transfer request to confirmation by the connecting shuttle.** Local calculation is D04 shuttle confirmation timestamp minus D01 request timestamp. This is distinct from the D06 actual fictional meeting or acknowledgement. Invalid D04 yields no metric; a later missing rider reply, notice denial or missing handoff does not erase a previously confirmed appointment. These are simulated intervals, not real service performance.

## Fictional rehearsals

| Scenario | Request, held transfer and expired bulletin | Replacement and outcome | Request → shuttle confirmation |
|---|---|---|---:|
| Original, fiction-a | Apr 12, 09:55 Route 8 request; 11:00–11:15 held window; T8 bulletin expires 10:20 | Reviewed T8 meeting B (changed point under same source stop code), revision 2; both confirm; shuttle 10:29, rider reply 10:38 and acknowledged transfer 11:10 | 34 min |
| Transfer, fiction-b | Jun 8 13:00 event-loop E request; 14:00–14:20 hold; E2 bulletin expires 13:15; independent E18 hold remains intact | E4 revision 2 for E17 only; shuttle confirms 13:28; rider acknowledges same point, handoff acknowledged 14:14 | 28 min |
| Correction, fiction-c | Sep 3 08:50 Route C/library shuttle; 10:00–10:15 hold; C1 expires 09:10, proposed C2 revision 2 explicitly fails step-free requirement | C2 rejected; approved C3 revision 3 valid throughout window; shuttle confirms 09:30; rider reply and handoff acknowledged 10:11 | 40 min |

All timestamps are fictional local dates in 2030. The event cooperative adds a separate reservation and owner context; the correction adds a refused accessibility entry and superseding approved revision. Neither is an independently verified native workflow. No inferred real access conditions or travel instructions.

From the repository root with the revised pack staged:

```sh
python library/packs/role-w073/0.1.0/check_replay.py
python library/packs/role-w073/0.1.0/check_evidence.py PATH_TO_EXPANDED_SMARTDUMP.zip
python -m orkestra preview library/packs/role-w073/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w073/0.1.0/assembly.json
```

Inspect `replay.json` for initial status, trip and request identity, historical bulletin, independent reservation, approved replacement, rejected candidate, agreement digests, rider response and handoff. `replay-result.json` records retained/blocked decisions, elapsed minutes, replacement revision, final request status and minimized notice. Negative checks include access false, unapproved or expired bulletin, validity ending before window end, wrong scope/trip/request/reservation, conflicting service confirmation, stale digest/revision, early rider notification, wrong rider reply, out-of-window meeting, unauthorized notice review and foreign recipient scope. Static fixture checks do not implement an owner scheduler, transport operation, accessibility inspection, route finder, native connector or authorization engine.

For an owner-tool exercise, an authorized reviewer may open the supplied `kOA-Workflow-Studio.html`, select **100 roles**, W073, **Brief**, then **Rehearse the interruption**. Source docs describe extra R1 before the interrupted decision. Actual owner tooling was not executed and no native scenario conversion is asserted.

## Models and recipes

| Model | Recipe | Candidate design boundary |
|---|---|---|
| capability | focused | lab (default): one transit collaboration including bus driver, dispatcher, shuttle attendant and rider |
| capability | review-context | lab (default) and partner: independently managed transit and shuttle contexts reuse the same multi-actor model; reference only separately approved stop notice, never shared private transfer records |

Both recipes accept organization, territory and language. Real transit operator and connecting shuttle each retain their service schedules and authority; rider private requests remain in their owning context. Where scopes/lifecycles are independent, request an owner-reviewed notice reference rather than shared database or cross-Universe link. Where participants belong in one context, use the minimal recipe. Models are reusable capability designs, not native Worlds.

Source-verified potential design reuse: W008 rider accessible connection, W074 dispatcher replacement trip, W035 coordination of approved reopened entrance versus field evidence. Corresponding R008/R074/R035 are proposals only. No sibling pack import, inferred admission, or prior revised pack merged during R073 implementation. Civic notice and transit environment models may selectively reuse the reviewed capability.

## Privacy and approved notice boundary

Source: **Use only approved stop information in this simulation. Keep the rider’s contact details out of route notices.**

| Restricted context | Candidate notice allowlist |
|---|---|
| Rider reference/contact, request/trip/reservation IDs, rider reply, exact actual meeting, internal confirmation record, denied bulletin and location/access evidence history | Route, approved stop code, meeting-point label, recorded step-free feature, effective-from and effective-until only |
| Separate service request records and other scope's private data | No payload for denied/mismatched scope, bulletin digest/revision, approval or audience |

The static projection permits only exact reviewed approved bulletin valid throughout the held window and a scoped fictional notice review; it does not publish any information or authorize actual viewing. Expired/denied revisions produce no payload; private fields never appear in the candidate notice. A denied notice projection need not undo valid private rider confirmation or completed local handoff. Real access verification, publication review, source-owner policy, reader permission, revocation and retention are separate owner duties.

## Capability binding decisions

| Capability | Decision | Authority gap |
|---|---|---|
| koa-workflow.role-rehearsal | Required source reference | Verify W/M graph and inspect owner tooling; no recreated Workflow Studio |
| kontexte.mission-frames | Optional source reference | Existing `itineraire-sur` frame in `docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md`; journey-planning analogy only, not adopted mission or authoritative stop data |
| orgo.operational-work | Required native handoff proposal | Operational request, held reservation, exact service agreement, reply and acknowledged handoff require owner operation/version/digest, policy, authorized execution and receipt qualification. Native handoff blocked |
| kor.mobile-projection | Not selected | W073 uses dispatcher bulletin and confirmed rider communication; mobile surface not necessary to static rehearsal. Captured Kor filtered surface and fail-closed actions need separate owner-adopted interface and permission if later used |
| konnaxion.civic-context | Not selected | No civic deliberation/finalized decision required for a transit reservation or approved stop bulletin; no permission or native civic state write from recipe |

Source D02 is located in Kristal; this is an authoritative-source reference, not an observed W073 native contract. No Kristal Manager registry or diK alignment use is required for fixed synthetic evidence. Actual bulletin/version/access data source and publication owner remain unresolved; do not invent a Kristal read operation, adopt draft Kristal Framework v11, or bypass the owners. All prompt owner evidence file bytes verified; the catalogue is partial and adoption null. DaaT external only, zero active connections in supplied baseline; no IK profile assumed.

Exact pack, overlay and ecosystem pins apply to both independent assembly contexts. Required Orgo handoff remains blocked; no live connection, permission, cross-scope access or native effect. See REVIEW.md, REVISION.json and validation/ for actual results and digest changes.
