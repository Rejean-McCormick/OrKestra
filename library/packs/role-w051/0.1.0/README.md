# R051 — Administrative assistant: Two agendas for the same Tuesday

**role-w051@0.1.0 | Revised candidate design only | Fictional offline proof rehearsal**

## Purpose and accountability

Use a committee secretariat's existing event identifier to reconcile competing agenda revisions, reserve the new room, seek review of the exact running order, and verify that existing attendee invitations no longer point to Tuesday. This is one reusable multi-role design, not a new native World, calendar, identity/grant service or workflow engine.

| Actor | Sees / receives | Owns or proposes in this exercise | Handoff / recipient |
|---|---|---|---|
| Administrative assistant (focal W051) | Original event, approved baseline, attributable drafts, room receipt and dated acceptance | Proposes merged draft and update to original event; checks attendee view | Draft to chair; booking request to coordinator; approved invitation candidate to attendee channel |
| Room coordinator | Meeting identifier and requested window; no chair notes | Fictional reservation/release receipt with Thursday room and interval | Room receipt to assistant and chair |
| Committee chair | Competing drafts, running order, room receipt, private review notes | Fictional hold/refusal, revised slot agreement and acceptance of exact revised agenda | Dated approval evidence to assistant; private notes remain in committee workspace |
| Invited attendee (recipient perspective, not a modeled decision actor) | Scoped approved agenda, new date and room only | No editing/approval authority; receives invitation candidate and may identify stale link | Assistant checks preview on attendee's behalf; actual membership/policy belongs to owner |

W051 directly names all three decision actors, but only the administrative assistant is the lead W051 role. No exact lead-role W ID was found for Room coordinator or Committee chair in the 100-role source. W085 (Event coordinator, D02/M10 room booking and D05/M47 notice update) is a verified analogous reference for venue coordination, not an equivalence or a mandate. The chair's mapping remains W051's explicit D04 and M34 interruption; a generalized chair-role identity requires review. No source role, recipient label or fixture authorizes access.

## Source-to-local coverage

Exact W051 source: `kOA-Workflow_Code_snapshot.zip/data/roles/W051.json`, SHA-256 `23194fa1dff458f57bc828305d725778b14bf69cbe6ac13fbe55afdb9d5f98dd`. Native decision IDs below are reference mappings, not local or live task identifiers.

| Source | Pattern | Actor | Local step / evidence in replay.json | Guard review | Prerequisites |
|---|---|---|---|---|---|
| D01 | M04 | Administrative assistant | step-01: original event and approved baseline | false; evidence required | none |
| D02 | M10 | Room coordinator | step-02: exact event, Thursday booking, room/window and Tuesday release | false | D01 |
| D03 | M30 | Administrative assistant | step-03: one merged draft with both attributable source additions | false | D01 |
| D04 | M35 | Committee chair | step-04: dated approval of exact recovered revision and room receipt | true: explicit review, slot and revision checks | D02, D03 |
| D05 | M47 | Administrative assistant | step-05: same event, approved agenda projection, complete link inventory | false | D04 |
| D06 | M54 | Administrative assistant | step-06: observed attendee view and active links | true: reviewed fictional attendee fixture | D05 |
| R1 before D04 | M34 | Committee chair | interruption.recovery_evidence: previous/revised agenda, distinct agreed slots and return for review | fictional recovery, separate approval | D02, D03 |

D02 and D03 are independent after D01. The source interruption is a speaker/vote overlap; move the vote to an agreed open slot then return the revised order for chair review. Before recovery D01–D03 remain complete, D04–D06 remain blocked. Source locations (e.g. Orgo calendar) are documentary station descriptions, not verified endpoints.

**Original success measure:** Count of active invitations or links still pointing to Tuesday after the update. The checker counts the known fixture inventory (one record per invitation/link, not people), including active records only. A missing record is not silently interpreted as retired. No external link is fetched, nor does this prove completeness of a real channel inventory.

## Three concrete fictional rehearsals

Times in replay.json are minutes since midnight, within the fixture's local Thursday booking; no actual event exists. All evidence is synthetic and the scopes are independent.

| Scenario | Concrete issue and recovery | Scope | Stale records before → after |
|---|---|---|---|
| original | Facilities committee: guest 09:30–09:50 and storage vote 09:35–09:45 overlap; keep guest, move vote to 10:00–10:10 in Room Cedar; chair reviews v4 | fiction-a | 3 → 0 |
| transfer | Volunteer arts association: remote guest 18:30–18:50 has fixed availability; shift the rehearsal budget ballot from 18:35–18:45 to 19:00–19:10 without changing guest window, in Studio Birch | fiction-b | 2 → 0 |
| correction | Neighborhood association: chair refuses an otherwise non-overlapping draft because guest confirmation was withdrawn. Retain room and vote 14:40–14:50, replace guest confirmation with 15:00–15:20 in Room Juniper and obtain review of v4 | fiction-c | 4 → 0 |

Each variant preserves the source pattern route as an analogy, not a separately verified native W workflow. In each, prior approved baseline, two draft IDs, link IDs and receipt scope are explicit. No real authority is gained. The correction variant tests revision withdrawal, not merely the same overlap with new names. Private correction history is retained and not projected.

### Local replay and what to inspect

From repository root:
```sh
python library/packs/role-w051/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w051/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w051/0.1.0/assembly.json
```

Read each scenario's initial records and proof payloads; `check_fixture(f)` reports the held route; `check_fixture(f, recovered=True)` checks recovery and subsequent exact proofs without mutating anything. Results include an attendee projection only after D06. The checker is specific to reviewing W051's fixed fixture, not a general executor. Negative tests reject wrong scope, actor, revision, revoked or unrelated reader, rejected approval, booking not released, invalid time slot, lost item/link, changed event identity, stale link, and injected private data. Malformed evidence is held rather than accepted.

Owner-native rehearsal, if separately authorized: the snapshot's `docs/contract.md` and `docs/studio.md` document the standalone `kOA-Workflow-Studio.html`. Open it offline in an approved source workspace, select **100 roles**, locate W051, inspect **Brief**, rehearse the ordinary route, and select **Rehearse the interruption** to inspect R1 before D04 and independent surviving work via **History**. This pack's fixtures are not a native session format; no Studio execution or import was performed.

## Model/recipe matrix and context reuse

| Model | Recipe | Local candidate worlds | Appropriate boundary |
|---|---|---|---|
| capability | focused | lab (default) | Single committee work boundary including all three actors, with attendee-safe projection |
| capability | review-context | lab (default), review | Independent review if a distinct organization or access/lifecycle boundary really warrants it; typed references relation to authorized publication receipt only |

Both carry organization/territory/language parameters. The assembly fixture instantiates identical design bytes in fiction-a and fiction-b with independently named worlds. The second recipe must not duplicate real private committee data or imply that a second deployment is necessary. The replay fixture explicitly rejects substitution of evidence across those contexts. In a real deployment choose actual committee workspace and calendar/booking/agenda owners first; an external review context may consume only an owner-authorized reference/receipt. W085/event coordination, R085's reserved pack, and an institutional administration environment are potential reuse proposals; no sibling pack dependency/import or shared records are asserted.

## Privacy projection and owner acceptance

| Private committee fields | Scoped attendee candidate fields |
|---|---|
| Source draft identifiers, draft comments, contributor history, chair notes, refused revisions, guest contact, replacement confirmation | Original event ID, Thursday, confirmed room, exact approved agenda ID, item ID/title/start/end |
| Room booking evidence and approval details | Only the reviewed room/time and approved agenda elements |
| Internal link inventory, receipt history and role identities | Existing invitation channel may resolve to approved projection; no other channel/evidence leakage |

Allowlist applies recursively. A fictional attendee check must match scope, audience, review state and non-revocation; it is not an ACL or publication grant. No projection is returned after blocked D06. The checker cannot establish authorization or protect raw fixture files from a reader who already has them. All records are fictional; store no real private records here. Production access, refresh/revocation, retention, publication and receipt verification must be provided by actual owner policy. Disclosure to the general public is not authorized.

## Selected owner references

- **kOA-Workflow** `koa-workflow.role-rehearsal`: required design reference to W051, W085 and M patterns; no second Studio.
- **Kontexte** `kontexte.mission-frames`: optional design analogy to existing neutral frame `horaires-contradictoires` (group calendar), not the same mission, not a native deployed frame. A chair-role approval is not a Kontexte faculty or grant.
- **Orgo** `orgo.operational-work`: required handoff proposal for owner review. Orgo owns canonical Cases/Tasks/effects and business authorization; no claim that named calendar, booking, invitation, or agenda operations exist as an adopted interface. No write or API call.
- KeyFlow is not required for a local proof rehearsal; if an owner accepts exact parameter-form contract it could support intake later, not institutional approval.
- Médiathèque is not required: the workflow's operational revisions remain in owner custody. Optional future accepted documentary evidence could use separately scoped custody receipts, not truth/permission authority.

No DaaT or IK connection is assumed. `bindings.json` pins exact pack and catalogue bytes; design references resolve but Orgo handoff remains blocked in both independent assembly scopes. Owner-specific operation/schema version, actual supported mode, authenticated scope, policy, receipt, idempotency and independently qualified integration are unresolved. See REVIEW.md for evidence and digests.
