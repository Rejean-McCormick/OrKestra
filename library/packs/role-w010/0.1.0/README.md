# R010 — Community volunteer: The unfinished cuff at noon

Candidate design only. Reusable multi-actor volunteer handoff capability for independent work and collection boundaries. All participants, tables, claim numbers, acceptance records, service credits and time intervals are fictional. No actual worker assignment, patron collection, repair instruction, credential, real-world custody or operation is performed.

## Roles and responsibility

| Actor | Verified W references | Sees/receives, supplies/proposes, confirms and hands off |
|---|---|---|
| Community volunteer | W010 focal | Own shift, individual work and relevant claim-numbered tray. Requests second-hour relief and labels unfinished/ready items; confirms actual outgoing time and interim desk custody. Receives reviewed service record and confirms own actual hour worked. Does not approve the next volunteer's attendance or issue a credential. |
| Shift coordinator | W010 exact collaborator; W087 Librarian and W058 Team supervisor analogies | Receives coverage request and accepted availability; records initial assignment and changes, names interim desk cover, obtains explicit revised acceptance and reconciles claim-stub evidence. Proposes continued/paused work and reviews handoff; actual operator owns authority. |
| Relief volunteer | W010 exact collaborator | Sees current table assignment, claim list and scoped desk receipt; checks each item, asks for claim-number clarification only when needed, accepts revised takeover. No grant to unrelated patron or volunteer information. |
| Staffed desk steward | W010 material M29 interim-cover participant; W052 Office receptionist analogy | Receives scoped named cover and tray from outgoing volunteer, records desk receipt, keeps collection covered and new repairs paused; matches tray and hands it to explicitly accepted relief. Does not assume ownership of items or certify their repair. |

W087 is a library mending scheduling analogy, W058 a shift-handoff analogy and W052 a receipt/authorized alternate handoff analogy, not equivalent roles or independent native mandates. W010 names the three main actors, and M29 names interim staffed-desk coverage; the desk-steward ID is a local role. No exact separate W focal role is asserted for shift coordinator, relief or desk steward. W009 portfolio/witness evidence and W089 community activity are candidate reuse only.

## Source-to-local coverage

Source W010: kOA-Workflow_Code_snapshot.zip / data/roles/W010.json, SHA-256 `0e90cf02a17da715dbcb9da075a97e4678f7a3d719ee09017646dbfee2648532`. Source IDs are references, not local operation identifiers.

| Native decision / pattern | Actor | Local step / proof | Prerequisites | Source guard and review |
|---|---|---|---|---|
| D01 / M01 | Community volunteer | step-01: table B9 coverage request noon–one | None | false; exact scoped interval |
| D02 / M11 | Shift coordinator | step-02: accepted initial assignment, with separate relief acknowledgement | D01 | true; acceptance, named relief and interval |
| D03 / M22 | Community volunteer | step-03: one open repair and two ready, three distinct claim numbers | D01 | false; independent current tray list |
| D04 / M27 | Relief volunteer | step-04: matched claim numbers and actual revised takeover, after both desk custody records | D02, D03 | true; current tray, named desk cover, explicit revised relief acceptance |
| D05 / M23 | Community volunteer | step-05: actual worked first hour confirmed and measured outcome | D04 | true; compare departure, interim custody and revised handoff, no unworked time credited |

Original M29 exception before D04, Shift coordinator: The relief volunteer misses the bus. Action: Arrange desk coverage for collection until the relief volunteer arrives. Recovery: Pause new repairs and move the labelled tray to the staffed desk for a recorded handoff. Proof: Named cover and a revised takeover time. Local fixture retains the original noon plan; outgoing confirms transfer to desk at noon and relief subsequently matches with desk steward rather than requiring the outgoing volunteer to wait. D01–D03 remain complete; D04/D05 block until revised relief and recorded custody. D02 and D03 are independent. Native Kor, Orgo and EkoH place references are narrative source metadata, not verified endpoints.

**Source success measure:** Count unattended minutes at the table and items the relief volunteer has to identify by asking a patron.

Interpretation for this exercise: measure physical table staffing over the originally scheduled second-hour interval. Time explicitly paused at the staffed desk still counts as unattended *table* time; distinguish it from unattended tray/custody time (additional metric). Count distinct claim numbers requiring a patron query, not number of questions. Time values are integer minutes since midnight on a single fictional day. Compute actual credit from first-hour work start/end, check custody handoff at that end, never extend it to the delayed relief arrival. No outcome asserted from an incomplete branch; no actual labor or formal credential verification.

## Scenario matrix

| Context | Trigger and items | Scoped interruption and recovery | Expected unattended table / items requiring patron inquiry |
|---|---|---|---|
| original / fiction-library-b9 | 11:00–12:00 mending, B9; pinned cuff B9-101, ready bags B9-102/103 | Bus missed; named desk cover 12:00–12:12; both recorded custody handoffs, relief explicitly accepts at 12:12; resume table. | 12 min / 0 |
| transfer / fiction-theatre-c7 | 15:00–16:00 costume-return table C7; unfinished strap, prop cover and costume bag ready | Shuttle late; desk covers 16:00–16:05; two claim-number clarification questions about C7-203 resolve one item, then explicit takeover. | 5 min / 1 |
| correction / fiction-community-a4 | 09:00–10:00 community repair table A4; unfinished pouch and two ready items | Initial relief withdraws; stale desk copy repeats A4-302, so preserve original list and reconcile from scoped claim stubs, issue revised tray, accept different relief at 10:20. | 20 min / 0 |

In each example the tray is continuously attended (0 unattended tray minutes) and only the actual 60-minute first hour is credited. Transfer and correction are pattern analogies rather than verified new native workflows. All claim identities, service credit and cover are fictional. Missing acceptance makes evidence unavailable; duplicate/stale claim number or withdrawn assignment contradicts current handoff. Neither allows silent transfer. No actual repair advice or patron inquiry/contact.

## Local artifacts and replay

`replay.json` records the source mapping, initial state, initial acceptance, independent tray, named interim desk cover and separate acceptance, outgoing confirmation and desk receipt, current claim stubs and corrected tray, revised assignment and relief acceptance, desk-to-relief receipt, timeline, patron-query events and service record. Three `board-*.json` files hold actual minimized historical pause-board snapshots with exact byte pins. They display claim numbers, open/ready status, resume hint, collection location, and planned/revised handoff time, never patron contact or leaving reason. They are reviewable fixtures, not live boards. The correction's stale list is retained only in the private lab evidence; current board contains the corrected three distinct claim numbers.

From repository root:

```sh
python library/packs/role-w010/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w010/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w010/0.1.0/assembly.json
```

The checker verifies scope, actor, source guard, explicit acceptance, temporal continuity, custody, pause, claim-stub reconciliation, current relief assignment, exact board bytes and recomputed measure. Fixed fictional tests, not native policy enforcement or workflow engine. For source-native inspection, authorized developers may use supplied kOA-Workflow standalone Workflow Studio, select 100 roles, W010, Brief and Rehearse the interruption. Do not import local fixture JSON as a native format. No native exercise or owner qualification run.

## Model and recipe matrix

| Model | Recipe | Context keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-role shift and custody handoff in one scope |
| capability | review-context | lab (default), review | Independent review context may reference a future owner-authorized minimal handoff receipt only |

Explicit organization/territory/language parameters. Preview pins pack bytes; assembly pins binding overlay and reuses capability in library and theatre scopes without cross-context data reads. Real Worlds should separate personal volunteer's service/availability, operator's shift and private claim ledger, and scoped collection/repair desk. Owner may propose a minimal receipt to an authorized service-record context, not publish credit, patron records or private reason. Candidate reuse: W087 library scheduling, W058 team shift, W052 receipt and W009 applicant's personal contribution (requires separate permission and verified service record), W089 community activities. No sibling dependency, global shared record, cross-Universe edge or inherited grant.

## Privacy projection

**Source boundary:** Use claim numbers on the table list. Keep the reason for leaving and patron contact details off the volunteer board.

| Fields | Permitted fixture audience |
|---|---|
| Private leaving reason, patron contacts, actual identity binding, source claim stubs, named cover and custody evidence, individual query events | Scoped operator/participant as needed; not board/public |
| Claim numbers, item status, non-identifying resume hint, table, collection location, planned/revised handoff | Matching scoped volunteer-board audience; historical snapshot only after complete takeover verification |
| Actual credited minutes, fictional service-record type | Outgoing volunteer only via separate projection after D05 |
| Public | None |

Explicit local fixture markers are not native authentication or authorization. Wrong scope, shift, audience, marker or incomplete replay yields empty projection. Actual claim numbers can be identifying when joined; operational owner must review minimization, access and release. No private contact retained in projected files.

## Owner references and remaining authority

- Required Workflow reference (W/M IDs); Kontexte optional references to existing `tuteurs-temporaires` (temporary help) and `reparer-pour-un-autre` (repair workshop) as analogies, not native mission or deployment.
- Required Orgo operational handoff proposal for shift/desk task coordination, pauses, receipt and service-record review. Source W010 names Orgo places. Orgo owns operational work and its permissions; this does not establish an owner contract for volunteer credits or patron data. Source EkoH service-record and Kor shift references are narrative only.
- Konnaxion omitted: no civic decision or public board necessary; Akor omitted: not a collaborative learning mission and no adoption contract. Akor source design guide explicitly does not authorize operational tasks from simulations. No gratuitous coupling.
- Actual volunteer eligibility, staffed desk confirmation, item custody, personally identifying claim linkage, credential authority, owner versioned operation, permission and receipt contract all unresolved. No real assignment, credential, permission, publication, deployment or native effect.

See REVIEW.md and validation-evidence.json.
