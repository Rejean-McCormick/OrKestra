# R024 — Orderly: The paused escort to the interview room

**role-w024@0.1.0 · candidate_design_only · fictional administrative handoff rehearsal**

This capability documents continuity of an existing request across a destination change and shift handoff. It verifies the last confirmed stop, receiving-room confirmation, independent cover acceptance, exact handoff link, duplicate reconciliation and arrival acknowledgment. It neither moves anyone nor constitutes transport, patient care, clinical advice, building-navigation instruction, a task engine or native hospital software. All buildings, rooms, actors, times and receipts are fictional. The local checker inspects static JSON evidence; it creates no actual case, shift, trip or receipt.

## Roles and authority

| Role | Exact source and analogy | Sees / receives | Owns / proposes / accepts in the rehearsal |
|---|---|---|---|
| Orderly (outgoing focal role) | W024 focal; D01, D04 | Scoped original trip reference, last confirmed stop, current clerk confirmation and cover acceptance | Documents pause, proposes continuation context, compares independent branch proofs and records mock incoming acceptance; incoming orderly accepts exact handoff. Does not authorize real movement or assign staff. |
| Receiving clerk | W024 D02, D06; W036 public service counter clerk and W052 office receptionist are contextual analogies, not separate exact native clerk IDs | Original trip reference, own destination, arrival contact and confirmation/continuation | Supplies current destination confirmation and dated arrival acknowledgment against original; outgoing orderly and incoming orderly consume appropriate proofs. No patient record or universal directory access. |
| Shift coordinator | W024 D03 and exception M41; W058 team supervisor is contextual analogy only | Scoped open request, last stop, incoming acceptance and duplicate review evidence | Proposes cover, records explicit accepted assignment, reconciles duplicate and restores original handoff reference. No reassignment by role label or task mutation. |
| Incoming orderly | W024 D05 and D04 accepting participant, same occupation as focal role but distinct principal/shift | Original trip, exact accepted handoff, last stop, current room, scope-specific contact | Accepts cover/handoff explicitly, proposes continuation on original request, asks receiving clerk to acknowledge exact arrival. No automatic grant inherited from outgoing orderly. |

W085 event coordinator is a verified contextual analogy for a venue change; it is not an actor on the W024 native route. In the community center variant the role labels are an explicit mapping analogy to outgoing/incoming welcome volunteers, receiving desk clerk and shift lead, not clinical staffing. No distinct native W ID or mandate was invented for a collaborator.

## Source-to-local coverage

Source `kOA-Workflow_Code_snapshot.zip/data/roles/W024.json`, SHA-256 `3edf156c4a0a953fcf0f855d8367ab9de93a6f8aaa8077db57e2b555edd13ba4`. Source station strings identify native workshop places, not an implemented API or a claim that HospitalOps is an independently catalogued owner. The source decision IDs are mapping notes only.

| Native decision | Pattern | Actor and source station | Local step / original fixture | Guard and explicit needs |
|---|---|---|---|---|
| D01 | M39 | Orderly; HospitalOps trip E19 pause | step-01 / original-pause.json | false; no dependency; original request and last stop |
| D02 | M26 | Receiving clerk; HospitalOps interview desk | step-02 / original-destination-r1.json | true; D01; scoped current room and arrival contact |
| D03 | M11 | Shift coordinator; Orgo escort roster | step-03 / original-cover-accepted.json | false; D01, independent of D02; explicit accepted cover for same trip/stop |
| D04 | M27 | Orderly; Orgo shift handoff | step-04 / original-handoff-current.json | true; D02 **and** D03; exact current destination and accepted cover; explicit incoming acceptance |
| D05 | M31 | Incoming orderly; HospitalOps paused trips | step-05 / original-continuation.json | false; D04; original trip, restored receipt, last stop and arrival request |
| D06 | M53 | Receiving clerk; HospitalOps room G6 arrival | step-06 / original-arrival.json | true; D05; dated exact arrival receipt and one completed trip |
| Exception before D05 | M41 | Shift coordinator; Orgo duplicate review | original-duplicate-open.json → original-duplicate-recovery.json | Compare references; link extra to E19, keep duplicate history, remove it from active list, reopen original exact handoff receipt and restore link. Retain D01–D04; block D05/D06 until reconciled. |

False source guard is not permission to skip evidence. True guard requires scoped proof in this fixture, not native authorization. Both branches converge at D04; interruption of one branch does not invalidate unrelated verified evidence. All W/M refs and evidence hashes are recorded in source-verification.json. Kontexte's existing `itineraire-sur` frame is a candidate documentation-continuity analogy only; no real navigation or route safety assertion.

**Source measure: Count duplicate escort requests created when a destination changes during a shift handoff.** Count creation history, not merely duplicate rows left active. Archiving a duplicate does not subtract it from that measure.

## Independent rehearsal cases

| Case and scope | Trigger | Interruption / retained work | Expected local result |
|---|---|---|---|
| Original / fiction-hospital-a | Fictional interview desk moves to G6; E19 pauses at atrium at shift end | D05 interrupted by extra E19-EXTRA row; retain D01–D04. Review both references and restore exact receipt; history records the extra creation and removal. | E19 alone acknowledged at G6. **1 duplicate created, 0 active duplicates, 1 completed trip.** |
| Alternate organizational context / fiction-community-b | Community-center welcome interview desk moves to Workshop desk B; first volunteer declines C42 cover | D03 cannot complete until a different incoming volunteer explicitly accepts same original request/stop. D01 and D02 retained; D03–D06 held. | C42 acknowledged at Workshop desk B. **0 duplicates created, 0 active duplicates, 1 completed trip.** |
| Evidence revision / fiction-hospital-c | Unrelated scope reuses E19 display label; J2 destination confirmation is withdrawn after D03 cover acceptance | A separately pinned withdrawal invalidates D02 revision 1, rejects stale D04, preserves D01 and D03. Obtain J4 revision 2, verify both prerequisites and new handoff. D04–D06 stay blocked until D02 revised. | E19 acknowledged at J4 in its own scope. **0 duplicates created, 0 active duplicates, 1 completed trip.** |

Different organizational context changes the administrative actors and tests refusal and replacement, not only labels. The correction variant demonstrates actual revision: old confirmation, distinct withdrawal linked to both old and replacement confirmation, stale proposed handoff after withdrawal, current confirmation, unchanged accepted-cover bytes and new verified handoff. A declined or unavailable cover is not acceptance; a withdrawn room is contrary evidence, not merely missing evidence.

Each fixture has a meaningful initial original request, pause evidence, independent confirmations, acceptance, handoff, continuation, arrival and exact byte pins. The original has an additional duplicate-open snapshot with two rows, review/restore receipt with one row and immutable creation history. The board is a current shift-list view including completed original, not a source of authoritative state. Creation count is derived from resolved unique original/duplicate request references; active duplicate count and completed count are derived separately from final rows. All timestamps and locations are fabricated. No operational performance or physical movement claimed.

## Local verification and owner tooling

From repository root:

```sh
python library/packs/role-w024/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w024/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w024/0.1.0/assembly.json
```

Inspect replay.json for exact mapping, initial state, per-step scoped evidence file pins, interruption owner, retained/invalidated/blocked decisions, recovery artifacts, creation history and expected final state. Open the corresponding fixtures before and after the interruption. The checker enforces decision prerequisites, verifies each pinned artifact, independently checks D02 and D03, verifies duplicate recovery before continuation, counts historical duplicate creations, and projects the fictional board only after validation. It refuses invalid reference, scope, accepted cover, stale room revision, missing handoff branch, wrong original, wrong contact, duplicate remaining active, hidden history, wrong arrival, forged receipt timing or unauthorized state. It is an evidence inspector, not a native executor.

For native-source review, authorized developers can open the supplied Workflow Studio standalone HTML (`kOA-Workflow-Studio.html`), choose **100 roles**, select W024, then inspect Brief/Rehearse and the M41 exception. The pinned docs/roles.md describes this tooling. Studio was not executed; the pack contains no native adapter or imported route.

## Recipes and reuse

| Model | Recipe | Model keys | Context boundary |
|---|---|---|---|
| capability | focused | lab (default) | Four collaborating roles in one bounded administrative handoff rehearsal |
| capability | review-context | lab (default), review | Independent instances; typed candidate references relation for a separately owner-authorized minimal status receipt only; no private data sharing |

Both recipes accept organization, territory and language. Composition selects focused. Assembly reuses the same model with separate scopes and parameters for the fictional hospital and community organization. Real World design would retain the distinct hospital/organization request and receiving boundaries, Orgo operational cases/roster and their owner-managed decisions, and Kor owner-filtered projection if admitted. HospitalOps is a W024 source station label; no separately pinned HospitalOps runtime interface or mapping to Klinik was established. Native hospital document/transport ownership and interoperability remain unresolved. No clinical system is involved. Candidate combinations with reviewed W026 identity-safe administrative booking, W058 shift-cover model, W085 venue-change model or W074 transport-dispatch model remain proposals only; no sibling contribution assumed complete. A candidate status reference is not a publication authorization or actual receipt.

## Privacy projection

| Field group | Scoped private audience | Board / public boundary |
|---|---|---|
| Original trip ref, current confirmed location, status | Scoped fictional operations participants | Exactly trip_ref, location, status to explicitly authorized same-scope fixture viewer; **no public projection** |
| Staff/arrival contact tokens, cover acceptance, principals, shift handoff pins | Named participants needed for the fictional review | Never board fields |
| Original history, duplicate link, rejected or withdrawn evidence, time and hash pins, review decisions | Scoped authorized review only; no shared histories | Never board fields |
| Patient identity, reason for escort, health information, credentials | Not collected or represented | None |

Board projection is an allowlist and returns nothing for any foreign scope or absent fixture permission. The unrelated original and correction cases deliberately reuse E19; the checker refuses the other scope's artifact even when the display reference matches. Fixture permission is a test flag, not a native grant or deployed identity model. All fixture files are intentionally accessible to reviewers as synthetic engineering material.

## Owner boundaries

- Workflow and Kontexte: source graph/reference and existing frame; no replacement Studio or mission bank.
- Orgo (required proposal): native roster, original task/case correlation, cover/handoff and reconciliation require confirmed interface, exact adopted version/digest, scoped policy, accepted decision and receipt. No direct write, task mutation or runtime. Required proposal blocks both assembly contexts.
- Konfid (required reference): app-local decisions remain authoritative; its production bridge is SPEC_DECISION_REQUIRED in the pinned snapshot. No universal grants.
- Kor (optional proposal): owner-filtered projection of only three allowed fields, no cross-tenant inbox or actual navigation/mobile surface; blocked dependency on Orgo and unresolved owner contract. No code for a new board runtime is provided.
- No Klinik or Pathos dependency, clinical content, external paid generation, owner modification, cross-Universe runtime edge, DaaT or IK assumption. No owner-admitted operational profile was established.

See REVIEW.md and test-results.json for observed tests, limitations and digest changes.
