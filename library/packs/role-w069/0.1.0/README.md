# R069 — Building superintendent: The elevator notice and the library booking

**role-w069@0.1.0 — candidate_design_only.** Reusable multi-role documentary rehearsal of private access request linkage, verified outage overlap, exclusive room reservation, current recorded access evidence, minimal notice preview and individual replies. No actual access certification, physical inspection guidance, elevator repair, publication or owner effects. All settings, calendar times, rooms, evidence and participants are explicitly fictional.

## Capability and collaborators

| Local role | Verified W references and review caveat | Receives, owns, proposes and handoff |
|---|---|---|
| Building superintendent (building-superintendent) | W069 focal exact | Receives restricted requests, original booking, verified outage, candidate reservation and facility recorded route. Owns documentary discrepancy/coordination record; proposes and checks exact alternate room and overlap, prepares minimal notice, sends distinct private updates and records replies. Does not certify actual accessibility, publish without owner permission, grant access or change outages. |
| Building manager (building-manager) | W069 exact authored actor; W018 School principal route includes facilities coordinator, W034 Municipal councillor route includes access coordinator; analogies only | Owns fixture outage/calendar verification, conflict handling and evidence review. Obtains actual facility calendar/reservation owner decision. Does not infer a private tenant mandate or unilateral eviction of unrelated event. |
| Club organizer (club-organizer) | W069 exact authored actor; W085 Event coordinator and W087 Librarian related appointment/room analogies | Receives required original meeting interval/size and candidate available rooms, proposes hold or corrected booking, confirms the exact final room and unchanged meeting interval/size. Does not approve accessibility or another event's cancellation. |
| Tenant (tenant) | W004 Tenant exact focal role label; W069 participating tenant described in trigger/outcome, not a decision actor | Submits own private request and receives only own update. Acknowledges exact revised room/booking. No other tenant's record or actual account grant. |

W069 has three source decision actors and empty origins; tenant is supporting material role, not a new W069 decision ID. Building manager and club organizer are not exact standalone focal W labels; verified actors and related W analogies are not equivalences or grants. Facility calendar, other booking organizer and facility access reviewer are explicit fictional external evidence ports. Actual facility owner, access reviewer, affected organizer, tenant and application owner each retain authority.

## Source-to-local coverage

Source kOA-Workflow_Code_snapshot.zip / data/roles/W069.json, SHA-256 e14605a837040c4f8cdeb14ee6292d63cbe8cc79c18070614df3f242a2a6e7cc. Local IDs not actual upstream tasks. Source guard flags are confirmations, not permission; guard=false still needs fixture evidence. Exact source stations in replay.json decision_mapping.

| Decision | Pattern | Actor | Local step / evidence | Guard; prerequisites |
|---|---|---|---|---|
| D01 | M01 | Building superintendent | step-01: separately restricted requests linked to exact original meeting | false; none |
| D02 | M38 | Building manager | step-02: confirmed affected floor, outage and meeting overlap | true; D01 |
| D03 | M10 | Club organizer | step-03: candidate ground-floor room hold for same time/size; revised exclusive reservation | false; D01 |
| D04 | M13 | Building superintendent | step-04: confirmed booking, calendar review, organizer acceptance, current recorded step-free route through full overlap | true; D02 + D03 |
| D05 | M48 | Building superintendent | step-05: Konnaxion building notice candidate preview and tenant-view comparison, two allowed fields only | true; D04 |
| D06 | M47 | Building superintendent | step-06: each private update and acknowledged reply matching exact room/reservation; private coordinator receipt | true; D05 |

Original M44 exception before D04: room calendar shows another event. Building manager checks exclusive use. Resolve conflict with organizer or book another suitable room and repeat access check. Required proof: confirmed reservation with no overlap. Invalidate D03 and dependent D04–D06 only, retain D01 and independent D02; previous hold inactive. No automatic eviction, publication or acceptance.

**Original success measure:** Minutes from the first access request to confirmation of an accessible meeting location.

## Rehearsal matrix

All date/time values are fictional, minutes after midnight on stated fixture dates, half-open intervals. Access record covers the *entire overlap* of confirmed outage and original meeting; revised room reservation must cover entire original meeting with original group size. Recorded route evidence is not an actual accessibility assessment.

| Scenario | Trigger / interruption | Recovery | Fixture metric | Private replies |
|---|---|---|---:|---:|
| original BC17 library book club (12 people) | upstairs meeting 600–690, outage 630–720; G2 held, another event appears | other organizer explicitly releases its fictional conflicting booking; withdraw prior hold and confirm exclusive G2, same slot/group; current route proof | 31 min | 2 |
| transfer CL22 campus learning circle (18 people) | meeting 810–870, outage 780–855; C1 already has another event | preserve unrelated reservation, withdraw C1 hold and book C3 for same whole meeting/group; exact C3 access review | 43 min | 3 |
| correction CH09 housing cooperative (9 people) | meeting 1020–1080, outage 1000–1100; H1 recorded route withdrawn | coordinator rejects stale candidate, withdraw H1 hold, confirm H4 and fresh room-specific access review | 52 min | 2 |

All scenarios retain independent outage and private intake evidence; D03 and downstream blocked during interruption. No preview or replies claimed before D04. Metric is D04 confirmation minute minus earliest restricted request minute (not notice or final reply time); while held, duration to confirmation unavailable, not zero. Transfer and correction are distinct W069 design analogies, not verified native workflows. No real factual assertion of accessibility.

## Inspect and replay

1. Read replay.json source graph, source exception, tenant_records and initial booking/outage. The owner fixture confirms affected floor, whole event time and overlap. Inspect D01 and D02 separately from D03; same duration and group size required for replacement.
2. At interruption before D04, inspect invalidated hold, independent retained D01/D02 and blocked downstream. Original requires other organizer's explicit fictional release. Transfer requires other event stay confirmed in its room and chooses different room. Correction requires withdrawn route record and organizer refusal of H1, with a different proposed room.
3. Verify corrected exclusive reservation, original meeting size/time, no conflicting active booking for final room, separate club confirmation and recorded step-free route for exact reservation covering overlap. D04 cannot claim physical certification. Missing access evidence is unknown; withdrawn evidence and a calendar overlap are contradictions to use of that record.
4. D05 is only a fictional candidate preview and comparison against tenant view. Exact payload is location plus outage_period (date, start_minute, end_minute); no event, tenant, aggregate request/reply count, identity, reason or route reference. Digest is canonical local JSON fixture comparison only, not actual publication or signer's proof.
5. D06 creates one private update and reply per request with distinct tenant/private scope and exact booking room, meeting interval and reservation reference. Compare receipt's exact reply set; missing reply cannot be marked complete. Private review of one's own record only, coordinator receipt internal to same case under hypothetical permission. There is no real message delivery or tenant data.
6. Run finite checker. Negative cases cover public leakage (including nested tenant-view fields), foreign outage, room capacity, shifted time, nonexclusive reservation, too-short or wrong-room route, premature notice, missing/cross-tenant acknowledgement, stale update, erased branch, actual certification claim, unauthorized private lookup, missing voluntary release, erased competing reservation and reused withdrawn route.

## Privacy projection and rights isolation

Source boundary: **Publish the location and outage period only. Keep individual requests and replies in private tenant records.**

| Data | Visibility in fictional rehearsal |
|---|---|
| Exact final room name; outage period date/start/end | Only two allowed notice fields, owner-reviewed preview, no actual publication |
| Each tenant request, alias, private scope, access need, update, exact reservation and individual reply | Separate restricted tenant record; own recipient only; authorized coordinator linkage is a fixture assumption, not a grant |
| Event identity, size, other reservation, route review, internal metric, request/reply counts and coordinator receipts | Private authorized work evidence only; not part of notice |
| Other building/tenant context | Denied by scoped fixture functions; no case access inferred by role label |

No personal reason, disability detail, credential, real site information or public recipient identities recorded. Finite checker validates exact payload equality and cross-tenant/cross-context lookup rejection for synthetic records. It is not a generalized ACL, authentication, privacy scanner or authorization service. Owner must review actual field policy, destination and recipient consent before any effect.

## Model and recipes

| Model | Recipe | Candidate World keys | Scope |
|---|---|---|---|
| capability | focused | lab (default) | Minimal bounded four-role context with documentary collaboration. |
| capability | review-context | lab (default), review | Fuller context with separately scoped owner-authorized notice receipt reference only; typed references relation, no private records or runtime edge. |

Recipes use only this local model and organization, territory and language parameters. Assembly reuses under distinct library/campus scopes (en/fr parameters; no translated content). Real World boundaries: facility calendar/outage and bookings with respective owners; private resident request/reply store with tenant/case policy; building notice context separately authorized and contains minimal projection only. A model is not a deployed World.

Candidate combinations: W018 room reassignment with private accommodations, W034 step-free venue choice, W085 room/event confirmation, W087 library appointments, W067 service-room coordination and W004 private tenant request. These are verified source analogies or proposed companion packs, not native dependencies or assumed contributed implementations. Example reviewed environment could use W069 building coordination plus W087 library booking and W067 service-visit receipt, each with separately qualified owner scope.

## Ecosystem owner binding decisions

| Capability | Candidate binding and limit |
|---|---|
| koa-workflow.role-rehearsal | Required verified W/M source reference; owner Studio remains native rehearsal tool. |
| kontexte.mission-frames | Optional salle-a-configurer existing room-preparation frame analogy (pinned frame index); not an adopted facility procedure. |
| orgo.operational-work | Required unresolved owner handoff for D01–D04 and D06 (private case/task, room/outage evidence, individual replies). Orgo owns actual case/task/effects; facility and tenant owners retain actual decisions and permissions. |
| konnaxion.civic-context | Required unresolved D05 notice handoff because source names building notices station. Exact two-field candidate projection after validated owner scope; no civic decision, actual publication or state write. Depends on Orgo handoff and W reference. |
| keyflow.parameter-forms | Omitted: future declarative request form preview optional, but no requirement for a form engine or real grants. |

No adopted owner contract or actual room/calendar/route/tenant access established. Missing exact facility source, actual issuer/reviewer identity, scoped booking and reply contracts, current authorization, notice acceptance/publication contract and receipts require owner review. No duplicate booking system, civic authority, workflow runtime or shared private store. DaaT external only, zero declared active connections; IK only with exact owner adoption.

## Reproduction

From repository root in isolated review copy:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/role-w069/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w069/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w069/0.1.0/assembly.json

Checker is finite and read-only, not a calendar engine, accessibility assessment, authentic receipt verification, permission system or native workflow executor. In supplied kOA-Workflow 1.2.1, authorized reviewers may open kOA-Workflow-Studio.html offline, select 100 roles → W069 → Brief → Rehearse the interruption; inspect M44 and History (docs/studio.md, docs/contract.md). No native session, import, owner tests or deployment performed. REVIEW.md and validation-evidence.json record actual digests, tests, source evidence and unresolved admission.
