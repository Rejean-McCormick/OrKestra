# R025 — Hospital administrator: The afternoon clinic moves upstairs

**role-w025@0.1.0 · candidate_design_only · fictional administrative coordination**

This reusable capability checks room and return-seat commitments against a complete list of booking codes before individual notices are eligible, and checks exact-plan replies before closing. It is not a clinical scheduling, transport, room-reservation, communication or workflow engine. All bookings, time windows, room labels, seat tokens, pickup points, contact tokens and replies are fabricated. No actual appointments, identity, contact addresses, treatment, medical information, room safety assessment or transport advice appear.

## Roles and authority

| Role | Source and analogy | Sees / receives | Owns / proposes / accepts in rehearsal |
|---|---|---|---|
| Hospital administrator (focal) | W025 D01/D04/D06 | Scoped codes, revised timing, room/ride commitments, minimized reply records; no contact data | Proposes timing sheet, validates complete match and reconciles replies before mock closure. Room scheduler and transport coordinator accept own commitments; booking desk handles notices. No actual allocation/closure authority. |
| Room scheduler | W025 D02 and M04; W085 event coordinator is a venue-change analogy only | Codes, slot windows, room capacity, alias and door evidence | Proposes room reservation; after floor desk evidence, issues corrected reservation. Administrator reviews it. |
| Transport coordinator | W025 D03; W074 transport dispatcher is a contextual analogy only | Booking code and time window, own return-run roster | Proposes run-specific seat and pickup-window commitments, confirms/withdraws only scoped evidence. Administrator reviews; no personal contacts or clinical information. |
| Booking clerk | W025 D05; W026 medical receptionist contextual analogy only | Own desk contact tokens and exact matched plan | Records individual mock notices and replies, returns minimized exact-plan confirmation records to administrator. No actual message. |
| Floor desk | W025 recovery participant; W052 office receptionist contextual analogy, no separate actor decision or exact mandate | Temporary label, permanent door and floor, scoped room request | Supplies fictional verified cross-reference, room scheduler accepts. No building map or physical accessibility qualification. |
| Affected booked person | W025 D05 reply participant; W007 patient contextual analogy only | Own individual notice, not other bookings or roster | Returns own fictional confirmation naming exact notice plan. No real identity, role-derived permission or clinical approval. |

The last two are explicit supporting participants, not invented native source decisions. All six roles have verified workflow references; analogies are not verified native role IDs or authority. In the community-center case these roles map analogically to program administrator, room lead, shuttle coordinator, registration desk, floor desk and participant.

## Source-to-local coverage

Native source `kOA-Workflow_Code_snapshot.zip/data/roles/W025.json` SHA-256 `100cbb4fee16c2a0c16b760d3cd3337434c10841c90681bfb79b4aa7560f8eae`. Source station labels are source context only; local step IDs are not native decisions.

| Decision | Pattern | Actor and station | Local step / original fixture | Guard / prerequisites |
|---|---|---|---|---|
| D01 | M12 | Hospital administrator; HospitalOps C6 delays | step-01 / original-timing.json | false; no prerequisite; six codes and windows, regular van departure |
| D02 | M10 | Room scheduler; HospitalOps room calendar | step-02 / original-room-current.json | false; D01; capacity, reservation window, definitive room and floor |
| D03 | M10 | Transport coordinator; Orgo return roster | step-03 / original-rides-current.json | false; D01; independent from D02; each code has confirmed seat and pickup window |
| D04 | M30 | Hospital administrator; HospitalOps C6 revised schedule | step-04 / original-plan-current.json | true; D02 + D03; exact one-to-one match, capacity and time checks, no missing code |
| D05 | M47 | Booking clerk; HospitalOps private notices | step-05 / original-notice-replies.json, original-desk-private-notices.json | false; D04; six individual fictional notices and exact-plan replies, contact-free summary |
| D06 | M59 | Hospital administrator; Orgo clinic moves review | step-06 / original-closure.json | true; D05; six exact confirmations and no unmatched booking |
| Exception before D04 | M04 | Room scheduler; HospitalOps room U2 building-map station | original-room-unverified.json → original-door-cross-reference.json → original-room-current.json | Temporary alias not confirmed. Floor desk verifies alias/permanent door and floor; corrected reservation replaces unverified evidence. Retain D01 and D03, hold D04–D06. |

False source guard means the fixture still requires normal proof; true means explicit guard-review proof, never live permission. W025 source D02 and D03 are independent branches. Exact W/M hashes and selected owner evidence are in source-verification.json. Kontexte existing `salle-a-configurer` frame is an optional room-configuration analogy, not a new mission or adopted mapping.

**Source success measure: Count bookings still missing either a room or a ride when the revised notices go out.** Measure the union of unmatched codes immediately before mock notices, not the count of individual missing fields. If nonzero, dispatch is blocked; prior missing counts are diagnostic, not the source metric.

## Rehearsal comparison

| Scope | Trigger / distinct failure | Blocked and retained | Synthetic result |
|---|---|---|---|
| Original, fiction-clinic-a, C6 | Six changed booking windows, last regular van at 17:00; alias TEMP-UPSTAIRS has no verified door mapping | D02 is not verified, so D04–D06 blocked. Retain D01 and D03, all seat commitments; verify floor desk U2 and corrected reservation. Six codes without verified room prior to recovery. | 6 room slots and seats, including one later seat; **0 missing at dispatch**, 6 exact-plan confirmations. |
| Different context, fiction-community-b, A6 | Six community-workshop registration windows; initial shuttle evidence omits sixth code | D03–D06 blocked; retain D01/D02 and five accepted ride rows. Obtain sixth independent later seat. One missing ride before recovery. | 6 matched room/ride entries; **0 missing at dispatch**, 6 replies. |
| Evidence revision, fiction-clinic-c, C6 | Separate fictional clinic reuses C6 display codes; after initial plan match the sixth later seat is withdrawn before notices | D05/D06 blocked and D03/D04 invalidated. Retain D01/D02 and five unchanged commitments. Separate withdrawal pin names prior seat and plan; replace the withdrawn seat with distinct later run, rematch and reject stale plan. One unmatched booking during interruption. | 6 matched entries on revised exact plan; **0 missing at dispatch**, 6 replies. |

Concrete timing values are simulated minutes from midnight. In the original, first slot 14:45–15:05, sixth slot 16:50–17:10, regular run at minute 1020 and later run at 1070; first five seats are allocated on regular run with valid non-overlap pickup windows, sixth on later run. Room capacity is six bookings total, one concurrent slot, within its reserved window. The later run and times are fictional and not recommendations. No actual travel or clinical safety assumptions. Each code maps to exactly one room slot and unique run/seat; pickup cannot precede slot end or exceed run departure or return deadline. Duplicate seats, insufficient room/seat capacity, wrong room/door, withdrawn proof, overlap, missing booking or stale pin prevents eligibility.

The original alias is a missing cross-reference, not contradictory door evidence; community case lacks one commitment, while revision case explicitly contradicts a previously confirmed seat. The third retains a complete prior plan as historical evidence, then records separately pinned withdrawal and replacement, preserves five byte-equivalent ride rows, and creates a revised match before the fictional booking clerk may record notices. Each individual private notice carries its own token, code, exact room/slot and pickup window/point; each reply names exact plan and code. Administrator compares only minimized contact-free reply records.

## Local inspection and reproduction

From repository root:
```sh
python library/packs/role-w025/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w025/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w025/0.1.0/assembly.json
```

Replay.json maps source decisions, initial codes/state, scoped exact artifact references, interruption, retained/invalidated/blocked decisions, recovery and expected measurement. Fixtures are authored JSON evidence, not clinical records. The checker verifies raw hashes, scope and closed artifact fields; independently checks the two branches, exact match, seat and room capacity, timing, pre-dispatch union and private individual notice/reply evidence; rejects bad references, scope, data projection and stale plans. The checker is a static local evidence inspector, not a competitor to owner booking engines or messaging. It reads all synthetic files for engineering review only. Results report no native effects.

Authorized developers can inspect the supplied native Workflow Studio `kOA-Workflow-Studio.html`, choose **100 roles**, select W025, inspect Brief/Rehearse and M04 interruption. Pinned docs/roles.md describes the source tooling. Studio not executed here; no native import adapter or actual native route execution claimed.

## Model, recipes and reuse

| Model | Recipe | World model keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Complete six-participant administrative documentation lab |
| capability | review-context | lab (default), review | Independent instances, typed candidate reference for separately authorized minimum status receipt, not shared bookings/contact or transport records |

Both recipes accept organization, territory and language. The composition fixture chooses the focused lab; assembly reuses the model in separately scoped fictional clinic and community contexts. Real boundaries: room calendar owner owns actual reservation and capacity; booking desk owner owns individual contacts, notices and booking data; Orgo owns operational return roster and review state; transportation owner controls actual rides. HospitalOps is a source station label, not an independently established catalogue interface. No mapping to Klinik or Pathos asserted. Candidate compositions with W007 return-shuttle, W026 booking-identity, W074 dispatch and W085 venue-change packs remain proposals only; no sibling admission assumed. Any future publication or handoff must be separately owner-authorized and receipt-verified. No actual publication or cross-Universe connection.

## Privacy and projection

| Information | Scoped private audience | Transport / public output |
|---|---|---|
| Booking code and return time window (end and latest return) | Administrative timing and own transport request | Exactly code and time_window to same-scope, named transport-coordinator with explicit fixture permission; no public or other-scope data |
| Slot start, room, door alias, floor, room capacity, match plan | Administrative room/booking review | No transport projection; no public data |
| Run, seat, departure and pickup point/window | Transport owns its own synthetic commitments; admin uses commitments to match; individual gets own pickup notice | Not private contact fields; no public or foreign scope projection |
| Individual contact token and delivery/response detail | Booking-desk-only synthetic fixtures (each booked person receives own notice in fiction) | Never transport or admin output; administrator receives code, delivered flag, reply status, exact plan pin only |
| Cross-reference and plan/receipt raw-byte pins, internal scoped principal tokens | Engineering review/private owner references | Not a grant or public record; private batch pin in minimized receipt is integrity metadata, not access authorization |

The transport projection function allowlists two row fields, refuses foreign scope, wrong principal and absent fixture permission, strips any injected contact or room fields. The transport request envelope has internal evidence pins for integrity, not a runtime dereference grant. The checker refuses foreign scope with reused C6 labels. All projected data remain synthetic, no actual permission or security deployment. No patient identity or actual contact data collected. The local test file set is not a real data segregation mechanism.

## Owner bindings and unresolved gaps

- Workflow and Kontexte references preserve existing graph and frame. Konfid app-local policy reference does not create universal grants; production bridge remains unresolved.
- Orgo required handoff proposal for scoped return roster and review receipt is blocked by unadopted contract. Exact owner interfaces, version/digest, supported mode, app-local authorization, receipt verification and effect policy must be established. Actual HospitalOps room and booking/notice owners remain unresolved. No direct state write or operational scheduling.
- Mediatheque catalogue evidence reviewed; shared evidence custody is not required for this private synthetic plan, and no custody/publication authority asserted or binding added. Klinik and Pathos are not dependencies. No clinical data, DaaT connections, IK adoption or real owner release.

See REVIEW.md and test-results.json for recorded outcomes, digest differences and limitations.
