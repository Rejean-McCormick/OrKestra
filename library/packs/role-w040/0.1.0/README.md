# R040 · W040 · Judge — The hearing that appears twice

**Candidate design only | role-w040@0.1.0 | fictional scheduling rehearsal.** This is scheduling coordination, not adjudication, legal advice, court procedure, live registry work, publication or a native World. All references, people, rooms, times, notices and receipts in the fixtures are invented demonstration values. Source hashes identify supplied archive bytes, not current facts or authority.

## Functional boundary and roles

The source W040 work problem is to confirm exactly one moved sitting without disturbing other calendar rows, reconcile private notices with the public timetable and verify the stale printable listing is gone. No actual hearing, legal decision or effect is modeled.

| Actor | Verified references | Receives / sees | Owns, proposes, accepts or hands off in the rehearsal |
|---|---|---|---|
| Judge | workflow:W040 exact focal role | Draft affected reference, room hold, versioned schedule, restricted aggregate acknowledgement summary, screen/print result | D01 identifies sitting; D04 confirms specific replacement (not adjudication); hands change to registry and calendar clerks; D07 accepts only matched summary and verified views |
| Calendar clerk | workflow:W040 named collaborator; workflow:W051 Administrative assistant, analogous schedule/agenda coordination, no exact clerk role W ID | Affected public reference, room availability, confirmed replacement, candidate public fields | D02 checks availability and proposes hold; D06 replaces exactly one row, checks screen; M42 removes old print link and repeats search. Accepts judge's confirmed revision, not private recipient details |
| Registry clerk | workflow:W040 named collaborator; workflow:W097 Records officer, analogous restricted version/record control, no exact registry clerk W ID | Restricted recipient list, public entry references, exact change and private replies | D03 identifies recipients and public reference independently of hold; D05 proposes notices and compares replies. Sends only aggregate result to judge; never names or individual replies to calendar clerk or reviewer |
| Independent projection reviewers | Same W040 collaborators with W051/W097 analogies | Own fictional projection row only | Refuse a foreign scope or extra field; check own candidate, no publication grant |

The analogies (W051 “Two agendas for the same Tuesday”, W097 “Two files called final”) do not create a court mandate or certify an actual clerk role. The material collaborators are authentic actor labels within W040, not new role IDs. Different organizations may allocate responsibilities differently under owner review.

## Source-to-local decision coverage

Mapping uses local step IDs, never asserts a native decision was executed. Guards are confirmation requirements in the source exercise, not authorization.

| Source decision | Pattern | Actor | Local step / replay evidence | Source needs | Guard review |
|---|---|---|---|---|---|
| D01 | M04 | Judge | step-01: exact old row H27 and initial calendar digest | — | false; match reference, slot and exactly one original row |
| D02 | M10 | Calendar clerk | step-02: hypothetical Room 4 at 14:00 hold; other room bookings checked | D01 | false; prospective hold and no conflict in fixture |
| D03 | M09 | Registry clerk | step-03: restricted recipient inventory and exact affected entry | D01 | false; list distinct, references tied to original calendar |
| D04 | M35 | Judge | step-04: dated change record with old/new slot and hold digest | D02 | true; exact scoped change and explicit guard review |
| D05 | M47 | Registry clerk | step-05: each notice and acknowledgement tied to exact same revision and notice digest | D03, D04 | false; complete matching replies, no public disclosure |
| D06 | M48 | Calendar clerk | step-06: screen candidate with one changed row, unchanged other rows, scoped three-field request | D03, D04 | true; verify exact version and independent scope |
| D07 | M32 | Judge | step-07: exact revision, private aggregate summary receipt digest, screen and print digests | D05, D06 | true; no closure until both views and receipt summary match |

Source interruption: before D07, M42, Calendar clerk. The printable calendar keeps the morning slot. Remove the stale print link, rebuild the calendar copy and repeat the search. Proof: one matching H27 entry on screen and on paper. The print_before evidence keeps the obsolete active link and v1 printable text; print_after removes that link, creates v2 printable representation and checks exact text/bytes, search and unchanged surrounding rows. D05 private replies and verified D06 **screen** remain intact. D07 is withheld until print and private summary agree. Source station labels name Orgo and Konnaxion; these are design references, not actual interfaces.

## Replay and measurement

**Minutes between confirmation of the revised schedule and verification of a single correct public entry.** Explicit offset-aware fictional timestamps. Interpret verification as the first check in the fixture in which screen and printable copy both match (not merely the first screen check). The interval starts at D04's dated confirmation and ends at the later valid screen/print check. It is undefined if that check has not passed. It does not wait on D07 when only the private receipt branch is incomplete. These are authored fixture timestamps, not measured production speeds.

| Case | Trigger and distinct concern | Before recovery | Recovery and expected final | Elapsed minutes |
|---|---|---|---|---:|
| Original — fiction-court | H27, morning Room 2 to 14:00 Room 4; screen corrected but printable copy remains old | D01–D06 retained; D07 held; metric undefined | Remove v1 print link and rebuild; exact one revised H27 in both views, three private matching acknowledgements; D07 complete | 18 |
| Transfer — fiction-workshop | Fictional community workshop F-W15, 10:00 Studio A to 15:30 Studio C; foreign-context projection requests a recipient name | D01–D05 retained; D06/D07 held; metric undefined | Refuse with no payload; corrected request selects own scope and only reference/time/room; all rows checked; notices unaffected | 12 |
| Correction — fiction-registry | F-Q62, 08:30 Room B to 13:30 Room D; one acknowledgement still cites superseded morning revision | D01–D04 and D06 retained; D05/D07 held; public metric already valid | Retain other replies and both public views; obtain same-recipient acknowledgement tied to exact current notice; retain stale reply in restricted refusal evidence | 9 |
| Projection review — fiction-projection-review | Foreign-scope request with recipient name | Inspect and repeat blocked | Refuse without payload; inspect independently authored F-REVIEW-1 candidate in own scope only | Not a scheduling duration case |

The first scenario reproduces the source graph exactly; variants reuse its graph as local pattern analogies with explicitly different exception owners and triggers. Fixtures provide old and proposed records, unrelated rows, room hold, projected rows, scoped notices/replies, change and summary pins, before/after states, printable text digest and expected statuses. No generic workflow engine or calendar service is introduced.

Run from repository root:

    python library/packs/role-w040/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w040/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w040/0.1.0/assembly.json

The finite checker evaluates fixture evidence and source dependencies, validates independent branches, refuses tested version/scope/field conflicts, checks elapsed minutes, and never makes an external call. It compares the plain-text print representation; no browser, printer, real notice, actual clock measurement or owner runtime is used. Do not use it to validate real records, permissions or legal deadlines.

Native inspection, if separately authorized: supplied kOA-Workflow archive contains kOA-Workflow-Studio.html; docs/roles.md directs opening the saved standalone page, selecting **100 roles**, then W040 to inspect the source route and rehearse the interruption. Owner contract docs/contract.md distinguishes workshop decisions from native tasks; supplied local JSON is not a Studio-native import. Native tooling was not run.

## Model/recipe matrix and scoped reuse

| Model | Recipe | Candidate keys | Use |
|---|---|---|---|
| capability | focused (default lab) | lab | One coherent multi-role work context |
| capability + projection-review | review-context (default lab) | lab, review | Separate projection review model; typed references relation proposes an owner-authorized three-field receipt only |

Both recipes parameterize organization, territory and language. Assembly demonstrates separate fictional contexts, 3 distinct candidate keys, no actual Worlds. Do not create native World per judge, clerk or reviewer. Real use would place scheduling and private notices inside authorized institution's operational boundary with role-specific controls; public timetables and publication approval belong in owner-approved publication context. No direct links between Universes, shared records or inherited identity. Reviewed R036 (public-service notices), R035 (project coordination), R039 (private correspondence version control) or appropriate environment compositions could be considered by the maintainer; no assumption that sibling packs are admitted, compatible or authorized. Example composition is digest-pinned and needs no sibling.

## Privacy projection

| Information | Fixture handling |
|---|---|
| Fictional reference, time, room | Exact closed three-field candidate only; same scope and confirmed version |
| Scope/entry ID/version, room hold and change record | Private work evidence; no public payload |
| Recipient tokens/names, distribution list, notice bodies and individual replies | Restricted registry only; no name/reply in public candidate or judge summary |
| Aggregate expected/acknowledged count, complete flag and receipt digest | Private summary only for judge; digest is local integrity comparison, not custody or authorization |
| Print link history, discrepancy and refusal evidence | Private audit diagnostic; current printable representation contains only allowed fields |
| Different scope or unknown policy | No candidate payload; no actual publish/private read/dispatch |

Initial scope-reuse test explicitly refuses a request targeting another context; corrected review cannot retrieve first context's row. Projection fields demonstrate source boundary, not permission. No actual public data or jurisdictional rules: unavailable real sources remain unavailable, not contradictions.

## Owner bindings

Kontexte existing frame horaires-contradictoires (existing group timetable / workshop schedule theme; index and reusable RoleFrame evidence) is a candidate reference only. No new mission bank.

- kOA-Workflow owns patterns/role source and native rehearsal tooling; Kontexte owns frames.
- Orgo owns operational scheduling/case/task and effects. No supported native schedule, notice or acknowledgement interface qualified for this composition.
- Konfid and app-local owners govern exact scope and access. Branch08 production transport decision unresolved; no real grant.
- Konnaxion civic context is a candidate public calendar design reference (W040 names it). Its owner must approve actual projection/publication; no final civic state write or contract for this exact use inferred.
- Médiathèque may review scoped evidence custody, not knowledge authority, publication or permissions.
- Kristal Manager optional reference names the private pinned federation boundary; no federation read, identity reconciliation, canon copy or binding to actual schedules.

Required handoffs and dependent operations remain blocked. Independent review model requires its own policy/projection review; traceable reference is not a grant. Pinned evidence, source versions, rights/acceptance gaps and local test results in REVIEW.md.
