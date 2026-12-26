# R029 — Home support worker: The missed Tuesday visit

**role-w029@0.1.0 · candidate_design_only · fictional administrative visit documentation**

This reusable capability preserves the missed original service record, obtains explicit replacement availability and resident acceptance, hands over only agreed unfinished administrative item identifiers, verifies the current roster assignment and a linked resident-confirmed note, and closes the fictional replacement without rewriting the original missed status. It is not a care, home-entry, emergency-response, clinical, scheduling or actual staffing system. All persons, workers, dates, visit codes, notes and confirmations are fictional. Entry details and household-note placeholders contain no address, access procedure, personal or clinical data.

## Role and authority model

| Role | Verified reference and analogy | Sees / receives | Owns / proposes / accepts in rehearsal |
|---|---|---|---|
| Home support worker (focal) | W029 D01/D04/D06 | Scoped missed report, original code, explicit worker and resident acceptance, agreed item list, current reviewed note and confirmation | Documents missed state, proposes new linked visit and minimum handoff, verifies completion and fictional closure without rewriting history. No real visit, assignment or clinical authority. |
| Roster coordinator | W029 D02 and M31 supporting participant; W058 team supervisor contextual analogy only | Visit code, worker label, arrival window, status, assignment review | Proposes cover, obtains explicit worker acceptance, corrects roster when stale. Real roster lifecycle and permissions stay with owner. |
| Resident | W029 D03 and D05 confirming participant; W001 resident contextual analogy only | Own replacement worker label and window, own agreed items and completion note | Accepts or declines exact worker/window, agrees minimum unfinished items, confirms visit and reviewed items. Role title is not identity or actual access authorization. |
| Replacement worker | W029 D05/M31; W010 community volunteer contextual analogy only | Exact accepted handoff and current roster, agreed item identifiers and assigned private placeholder view only | Accepts exact cover, requests roster refresh if stale, records synthetic visit note and resident confirmation. No authority inferred from an outdated assignment. |

W024 orderly is a verified handoff analogy only, not an actor on W029. The alternative community-center administrative check-in uses analogical volunteer roles; no actual household or clinical work. All participants retain W029 references, with related W analogies explicitly not native mandates.

## Source-to-local coverage

Native source `kOA-Workflow_Code_snapshot.zip/data/roles/W029.json`, SHA-256 `749285f669af3054941107328ee3d75807fd6cbe6da24f15cb12dcad0eafc7c9`. Source places identify owner responsibilities, not APIs. Local steps do not pretend to be native decision IDs.

| Native decision | Pattern | Actor and source station | Local step / original fixture | Guard and prerequisites |
|---|---|---|---|---|
| D01 | M40 | Home support worker; Orgo My visits Tuesday V32 | step-01 / original-missed-record.json | false; none; dated resident report tied to original V32, marked missed |
| D02 | M11 | Roster coordinator; Orgo coverage Wednesday | step-02 / original-offer-current.json | false; D01; explicit worker acceptance and exact new arrival window |
| D03 | M07 | Resident; Kor My visits replacement offer | step-03 / original-resident-acceptance.json | true; D02; exact worker label and agreed window, dated acceptance |
| D04 | M25 | Home support worker; Orgo V32 to replacement V33 | step-04 / original-handoff.json and original-agreed-items.json | false; D03; distinct linked code, accepted list restricted to separately agreed outstanding item IDs |
| D05 | M22 | Replacement worker; Orgo My visits V33 | step-05 / original-visit-review.json, original-visit-note-current.json, original-resident-confirmation-current.json | false; D04; current verified roster, recorded visit time and explicit exact resident confirmation |
| D06 | M59 | Home support worker; Orgo coverage review V32 | step-06 / original-closure.json | true; D05; replacement completed only after verified review, original missed record unchanged |
| Exception before D05 | M31 | Replacement worker; Orgo assignment refresh | original-roster-stale.json → original-roster-refresh.json → original-roster-current.json | Reopen V33 from accepted handoff, request coordinator correction and refresh, match exact agreed new worker. Retain D01–D04, block D05/D06. |

False guard still requires ordinary evidence; true guard is reviewed fictional proof, not actual authorization. W029 source is a linear dependency graph. Prior accepted unaffected proofs are preserved when interruption occurs. Exact W/M and source pins in source-verification.json. Kontexte existing `horaires-contradictoires` frame is optional scheduling analogy only, not a created mission or owner-adopted route.

**Source success measure: Hours from the missed-visit report to a replacement time accepted by the resident.** Measure elapsed hours between report timestamp and explicit resident acceptance timestamp (not offer timestamp, visit time or closure). The fixture clock uses invented Tuesday 2030-08-06 and Wednesday 2030-08-07 UTC timestamps, not real elapsed service metrics.

## Three independent rehearsals

| Scenario / scope | Trigger | Interruption and scoped recovery | Expected synthetic outcome |
|---|---|---|---|
| Original / fiction-home-a / V32 → V33 | Resident reports missed Tuesday visit at 15:00; worker accepts Wednesday window; resident accepts at 18:00. | V33 roster still lists original worker. Retain D01–D04, hold D05/D06. Coordinator corrects exact current assignment after replacement worker requests refresh of same accepted handoff. | **3 hours** to accepted time. V33 documented and resident-confirmed; V32 still missed. |
| Different organizational context / fiction-community-b / C12 → C13 | Community-center administrative document check-in missed at 11:00 Tuesday; first volunteer declines coverage. | D02–D06 blocked until another worker explicitly accepts same replacement window. D01 retained, first refusal recorded; new worker response followed by resident acceptance at 16:00. | **5 hours** to accepted time. C13 reviewed and C12 retained missed. |
| Evidence revision / fiction-home-c / V32 → V33 | Independent fictional scope reuses V32/V33 labels; report 09:00 and replacement accepted 13:00. During accepted Wednesday window initial note shows one item unfinished and resident does not confirm completion. | D05 provisional evidence insufficient/invalid for completion and D06 blocked. D01–D04 retained. Partial note and explicit negative completion confirmation retained; later revised end-of-window note records completed agreed items and resident confirms exact revision. | **4 hours** to accepted time. Closure only on verified current note, original missed status remains. |

The original roster error is contradictory assignment evidence. Alternative explicitly declined coverage is not worker acceptance. Correction distinguishes a partial review from verified completion: D05's provisional evidence cannot satisfy the completion proof and D06 stays blocked until revised note and separate explicit resident confirmation. No fabricated completion, no deletion or rewriting earlier partial note. Each scenario has immutable missed report separate from preexisting scheduled record, accepted replacement response to distinct visit code, resident exact worker/window acceptance, separately approved fictional item IDs, handoff, current roster, visit note and resident confirmation, final review/closure receipt. The correction retains both item states; final synthetic note has later end time within accepted window and refers to prior note. The fixture does not implement or prescribe actual home support activities; the item tokens are nonclinical and intentionally meaningless.

## Local reproducibility

From repository root:

```sh
python library/packs/role-w029/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w029/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w029/0.1.0/assembly.json
```

Replay.json provides initial scheduled record, source guard/dependency mapping, per-step raw SHA-256 fixture references, interruption owner and retained/invalidated/blocked steps, recovery and expected measure. The checker verifies exact scope and pins, dated missed report, explicit worker/resident responses, agreed item list, current roster and refresh, private/roster projection, note within accepted window, separate exact resident confirmation and final linked service record. Rejects wrong scope, stale/declined assignment, invalid or premature acceptance, extra agreed item, roster household note, wrong private worker, incomplete or out-of-window note, incorrect confirmation, attempts to rewrite missed status or claim real effects. No physical visit or actual tasks executed.

Authorized developers may open native source Workflow Studio standalone `kOA-Workflow-Studio.html`, choose **100 roles**, select W029, inspect Brief/Rehearse and M31 interruption. Pinned docs/roles.md documents source tooling; not executed here, no native adapter or owner runtime.

## Recipes and suggested reuse

| Model | Recipe | World model keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Four cooperating roles in one bounded missed-visit documentation context |
| capability | review-context | lab (default), review | Independent instances; typed proposed reference for separately owner-authorized minimum status receipt, not a shared roster or household file |

Both recipes carry organization, territory and language. Composition selects focused; assembly reuses same model in separate fictional home-support and community-center contexts. Real service owner retains actual visit lifecycle and record authority, Orgo owns roster/coverage/operational work, Kor owns owner-filtered resident offer or assigned worker surface, Konfid and local app enforce actual rights. Candidate combinations with reviewed W024 handoff, W058 cover coordination, W010 volunteer or W028 scoped-resident intake remain proposals, not dependencies or assumed admitted sibling packs. No cross-Universe edge or actual status publication; any handoff or receipt requires owner-authorized scope and verifiable receipt.

## Privacy and projections

| Field group | Scoped fictional audience | Public / independent-scope boundary |
|---|---|---|
| Roster view | Named same-scope roster coordinator and explicit fixture permission; only visit_code, assigned worker label, arrival window, status | Empty for foreign scope, wrong principal or absent permission; no resident identity/location, no entry or household details, no item list |
| Agreed unfinished item IDs and note | Accepted replacement and scoped originating review; separately agreed by resident | Never roster fields or shared status |
| Entry details and household notes | Assigned replacement worker's private view only after accepted handoff/current roster verified; opaque withheld placeholders only | Never roster or public; obsolete original worker and coordinator explicitly denied, even in same scope |
| Own worker/window and review confirmation | Resident's own bounded fictional context | No other household/visit records |
| Real address, entry credentials, care history, patient information | Not collected or represented | None |

The roster uses a visit code instead of resident identity. Worker labels are fictional assignment identifiers, not actual names. Private fixture is pinned to exact handoff and current roster, and its projection requires assigned same-scope worker plus fixture permission. A code reused in another scope does not confer access. An injected household/entry field is stripped from the roster projection. Internal evidence pins do not grant dereference rights; the static checker reads intentionally shipped synthetic fixtures for review, not actual data segregation.

## Owner bindings and gaps

- Workflow source and existing Kontexte frame are design references; no replacement Workflow Studio or mission bank.
- Required Orgo coverage/linked replacement and refresh proposal blocks both independent assembly scopes. Exact adopted owner profile, supported mode/version/digest, identity, app-local policy, real visit assignment/acceptance lifecycle, current roster and verified receipts remain unresolved. No direct state write, actual visit, assignment or closure.
- Optional Kor resident/worker-view proposal maps W029 My visits station; owner-filtered identities and access remain unqualified, depends on Orgo. Konfid app-local policy reference, production bridge unresolved, no universal grant.
- No Klinik/Pathos or clinical/patient data, actual entry details, physical service, publication, DaaT or IK assumption, cross-Universe runtime edge.

See REVIEW.md, test-results.json and digest-changes.json.
