# R036 — Public service counter clerk

**Candidate design only · fictional simulation · version 0.1.0.**

“A receipt for two of three attachments” is a bounded, multi-actor service-intake capability. Give the group credit for two items, preserve original dates and revisions, correlate the third item to the same return reference, and queue a complete file without promising a booking. One receipt family is updated; earlier receipts and refused submissions are not erased. This is not a native World, submission service, workflow engine or room-booking authority.

## Models and recipes

| Model | Scope and roles | Scenarios | Dossiers | Recipes |
|---|---|---|---|---|
| `capability` | Private counter, intended group and constrained booking review; counter clerk, group representative, booking clerk | original, transfer, correction | intake, readability, visit-log, transfer, refusal | focused, review-context |
| `receipt-projection` | Only a minimized public queue candidate and separately scoped intended-group receipt review; clerk, group representative | projection-review | queue-projection | review-context |

The focused recipe has one multi-role `lab` model. The fuller recipe has `lab` and `review`, where review depends on a candidate reference; the proposed publication relation is restricted to ticket/status, not private data or actual release. Both default to lab and carry organization, territory and language parameters. At deployment these boundaries would be owner-local organizational contexts, with separate private desk, booking review, group-facing receipt and public status; not a World per role or a cross-Universe grant.

## Role responsibility

| Actor | Receives / sees | Owns or proposes in fixture | Acceptance and limits | W refs |
|---|---|---|---|---|
| Public service counter clerk | Scoped request, date list, submitted sketch, private contact, review tracking reference | Intake checklist, partial and updated receipt, correction request, matched attachment set | Group acknowledges receipt; booking clerk alone accepts review queue; no booking promise or publication authority | W036 focal role |
| Group representative | Own receipt, return instruction and own revised receipt/review status | Returns missing item, clarifies destination, acknowledges receipt | Clerk verifies correlation/readability; no access to other group or queue internals | W036 collaborator; W089 Community activity leader is an analogy for coordinating participants, not exact role authority |
| Booking clerk | Completed scoped checklist and necessary review information, not contact details by default | Candidate queue admission, tracking reference, undecided booking | Separate owner decides real queue admission/booking; clerk does not issue civic approval | W036 collaborator; W087 Librarian booking planning is an analogy, not an exact mandate |

No exact separate focal workflow role named Group representative or Booking clerk appears in the captured 100 roles. The analogies are review references, not extra roles activated by translation. Individual receipt and queue acceptance require explicit owner-local privileges.

## Verified decision coverage

Source `kOA-Workflow_Code_snapshot.zip / data/roles/W036.json`, SHA-256 `9ed5d6e99ad6c16df4ebac39f3d9838be86434a7bf0ec3a3bf448bf94341dcae`. Native decisions D01–D06 map to local fixture step IDs, not native executable IDs. The original and both distinct variants retain the source route, with variant actions as analogies. Kontexte frame `message-fragmente` exists in the pinned index and frame catalogue; candidate analogy only.

| Native decision | Pattern | Actor | Local step / prerequisites | Source guard and review |
|---|---|---|---|---|
| D01 | M09 | Counter clerk | step-01 / none | false; two distinct dated items, three-slot checklist |
| D02 | M26 | Counter clerk | step-02 / step-01 | false; first partial receipt, missing sketch and return reference |
| D03 | M25 | Group representative | step-03 / step-02 | false; return submission acknowledgment, not proof of readability or admission |
| D04 | M23 | Counter clerk | step-04 / step-03 | true; exact ticket/reference, three distinct readable item identities and digests; first two unchanged |
| D05 | M26 | Booking clerk | step-05 / step-04 | false; complete-file review queue tracking, no booking decision |
| D06 | M53 | Counter clerk | step-06 / step-05 | true; exact intended group, same receipt family, revised version, all three slots and review acknowledgment |

Original interruption **before D04, M32**, public service counter clerk: sketch arrives as a blank thumbnail. Request a readable replacement through B18 and retain the original submission date. Source asks for room outline and seat labels to be legible. Local representation is a small expressly fictional textual sketch (outline and labels), with empty initial content and replacement content, digest, revision, original submission time and later replacement time. The checker verifies these fields, not real image readability. D01–D03 remain completed on interruption; D04–D06 remain blocked. Authority is not implied by source guard or proof.

## Three cases and the measurement

| Scenario | Trigger and interruption | Recovery / result | Repeat visits caused by unclear first receipt |
|---|---|---|---|
| original — Fictional Briar Borough B18, 2031-02-03/04 | Request and dates received; missing sketch sent next day; blank thumbnail before D04 | Refuse unreadable version, preserve original submission date, accept readable second version through B18, retain original two entries, revised receipt v2 and queue only | 0: planned remote submission and replacement are not repeat counter visits |
| transfer — Fictional Cedar Cooperative CO17, 2031-03-10/11 | Workshop space request and session dates; missing layout; ambiguous destination on first receipt causes group to return before D03 | Clarify destination on same receipt family v2 and same return ref, retain initial two items and first receipt; group submits layout and receives complete receipt v3; no space reservation | 1: one fictional repeat counter visit attributed to first-receipt instructions |
| correction — Fictional Quarry Library L27, 2031-04-15/16 | Two valid items, third sketch addressed to unrelated ticket and return ref before D04 | Refuse metadata-only attempt without reading another case; request fresh correct submission, reject duplicates, retain two valid originals and refusal history; revised receipt v2 | 0: unrelated repeat question about opening hours is not caused by the first receipt |
| projection-review | Excess contact and return-ref fields in public queue draft; wrong intended recipient | Reject draft and unrelated/stale receipt request; review exactly two public fields and own private receipt separately | No new visit measurement |

**Source success measure: Count repeat visits caused by unclear instructions on the first receipt.** Count distinct visit IDs for the same case scope where kind is repeat-counter-visit and cause is unclear-first-receipt-instructions, linked to the original receipt revision/digest, after its issue and within the fictional observation window. Online submissions, initial visits, planned returns and unrelated visits are excluded. Duplicate identical visit IDs count once; conflicting or incomplete observation records invalidate the local measure. Metric is undefined while the fixture has not reached the reviewed final evidence. The results 0 / 1 / 0 are fixture results only, not actual service performance. Each case's private visit log and original receipt are retained to support attribution.

## Inspect and replay

From the repository root:

```sh
python library/packs/role-w036/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w036/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w036/0.1.0/assembly.json
```

Inspect replay.json decision_mapping, initial checklist, evidence, interruption and recovery, expected blocked and after-recovery states. For original, open two entries, issue partial receipt v1, record blank third attachment as received only, hold matching/queue/receipt, compare readable replacement (new revision, same attachment ID, return reference and first-submitted date), then review the completed checklist, candidate queue and intended-group acknowledgement. The other cases test ambiguous instructions and wrong correlation; unrelated data is never admitted. All payloads, dates, channels, return refs, tracking IDs, contacts and groups are fabricated and unconnected. A missing item is unavailable evidence; an unreadable or wrong-ticket item is not proof of the intended missing item's content.

Source place references use Orgo and Kor names; not actual endpoints or permissions. If qualified, inspect the captured owner's `kOA-Workflow-Studio.html`: 100 roles → W036 → Brief and rehearsal route → interruption before D04 (R1). Compare source-native IDs, guard and evidence with the mapping. This native tool was not run and no adapter, native executor or real submission channel exists here. The local checker is only the assignment-specific deterministic fixture check, never a transport, workflow engine, identity manager or owner policy.

## Privacy and publication boundaries

| Projection | Included in local fixture | Explicitly excluded |
|---|---|---|
| Public queue candidate | exactly ticket_number and status | contact, group label, attachment contents/digests, return ref, receipt reference, tracking number, review/visit details and acknowledgement |
| Private intended group receipt | exact own scope, ticket, receipt family, revision and digest; received slots, missing slot, return instructions, review state and tracking number | other case or recipient's data; counter-only contact and private logs |
| Private desk | scoped checklist, contact stub, receipt revisions, submitted/refused version history and visit records | unrestricted public release or other organization access |

Public release, actual read, booking, queue write and delivery all remain false. A match to a fixture audience/recipient is a necessary local comparison, not authorization. No credentials or real identifying data, and no real legal or booking eligibility advice.

## Binding plan and reuse

`composition.json` previews focused at exact pack bytes. `assembly.json` reuses the same pack in independent Fictional Briar Borough and Fictional Cedar Cooperative scopes, first focused and second review-context, with exact pack, overlay and ecosystem pins. Distinct candidate world keys and no cross-scope access; required owner handoffs blocked. 
- Workflow and Kontexte are required design references only. 
- Orgo owns intake/case/task and queue effects. Konnaxion owns civic decisions and proposed public queue surface; admission to review does not imply decision, room availability or publication.
- Kor provides owner-filtered projection, not a cross-tenant inbox or identity/receipt engine; private receipt depends on owner contract. Konfid supports policy binding subject to each app's authoritative local policy; no universal grants.
- KeyFlow optional form-preview reference; no direct form generation or submission. Missing contract adoption means no native handoff or interoperability qualification. DaaT, IK, Worlds activation and routes not invoked.

Possible reuse: R034 access-aware meeting room planning, R035 discrepancy reconciliation and a future civic counter/service lifecycle environment. Only reviewed pack references; no dependency, sibling import, live link or automatic handoff. Real receipt and queue publication require exact owner-adopted interfaces, authorized purpose, rights, scoped identity and actual receipts. See REVIEW.md for provenance and tests.
