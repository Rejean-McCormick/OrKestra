# R068 — Plumber: The part on the quote has changed

**role-w068@0.1.0 — candidate_design_only.** A bounded multi-role documentary rehearsal of a changed part reference, revised quote, exact customer consent, supplier confirmation and return-appointment gate. No actual purchases, quotations, selection, repair or technical acceptance. All amounts are invented fictional credits, not advice or actual currency. Part identifiers are opaque fictional aliases, not real products or technical specifications.

## Capability and roles

| Local role | Verified W references and caveats | Scope and handoff |
|---|---|---|
| Plumber (plumber) | W068 focal exact | Receives original customer-approved Q1, slip, qualified team's corrected reference and scoped supplier confirmation. Owns discrepancy documentation, Q2 comparison/draft and proposed return slot; sends exact revision and timing for customer choice; proposes booking only after valid current confirmation, customer reads back. No part selection, repair, purchase or customer approval. |
| Parts coordinator (parts-coordinator) | W068 exact authored actor; W076 Shipping and receiving clerk and W060 Procurement officer are analogies | Receives qualified service team reference and supplier evidence, verifies exact item/quantity/earliest availability and revised confirmation; sends verified documentary result. No part selection or procurement grant. |
| Customer (customer) | W068 exact authored actor; W005 Homeowner and W050 Small business owner are analogies | Receives exact Q2 line, total, timing/terms and appointment proposal; chooses accept/refuse/withdraw against exact revision, confirms one return appointment and quote number. No technical approval inferred from acceptance. |

No exact standalone focal W roles for parts coordinator or customer; verified source actors and related analogies are not role equivalences or permissions. W068 origins empty. Qualified service team and supplier are explicit fictional external evidence ports, not invented native W IDs. Actual service team owns corrected reference and any repair decision. Supplier owns real availability, customer owns their choices, application/organization owners own actual tasks, purchases and booking authority.

## Source mapping

Source kOA-Workflow_Code_snapshot.zip/data/roles/W068.json SHA-256 e84e093bc802fa0995b4cbbfb05ca7fa8603b25509dcf1487d56e50258a736ee. Native decision IDs are source references only, not actual upstream task IDs. Source guards are confirmation flags, not grants; false still requires documentary evidence.

| Decision | Pattern | Actor | Local step / evidence | Source guard; prerequisites |
|---|---|---|---|---|
| D01 | M40 | Plumber | step-01: V8 discrepancy linking Q1 and slip with two refs and hold | true; none |
| D02 | M38 | Parts coordinator | step-02: qualified-team opaque corrected reference, exact supplier quantity and availability date review; replacement if superseded | true; D01 |
| D03 | M18 | Plumber | step-03: Q2 line comparison, totals, date and canonical fixture digest; revised version if timing/charge changes | false; D02 |
| D04 | M07 | Customer | step-04: dated acceptance of exact Q2 and new window/revision as needed | true; D03 |
| D05 | M10 | Plumber | step-05: one booked return after current quote/availability and timing agreement; exact part, Q2 link and date | false; D04 |
| D06 | M37 | Customer | step-06: exact quote number/revision and appointment date readback | true; D05 |

Exact source places/prerequisites/guard values in replay.json decision_mapping, including D04/D06 Kor and Orgo source stations. Original M43 interruption before D05: supplier moves delivery date. Plumber compares date with Q2 terms; sends revised timing for fresh agreement and keeps slot unbooked until customer replies. Proof: customer decision on changed window. Original quantity and corrected part remain the qualified team's reviewed information; timing-specific D02/D03/D04 invalidated, D01 retained and prior commercial lines/choice retained as history, not active permission. No inferred approval. Even when source Q2 commercial lines unchanged, issue distinct local Q2 revision with corrected date and exact fresh acceptance. That is a conservative local design decision, not a new upstream contract.

**Original success measure:** Number of return appointments booked before both the revised quote and part availability are confirmed.

## Rehearsal matrix

Fictional epoch 2026-12-01; day n is n days after that date. Event ticks are explicit ordering within one fictional review day, not real times. Return day must be strictly after confirmed availability day. Exact date strings accompany the final quote and booking. Fictitious amounts are computed as quantity × unit amount, sum of lines; no real invoice or payment.

| Scenario | Initial documentary conflict | Interruption/recovery before D05 | Confirmed availability → return date | Result |
|---|---|---|---|---|
| original V8 household | Q1 part A versus slip B; 1 unit; Q2 revised line | supplier date moves day 2 to 5; prior acceptance/timing inactive; new availability, unchanged commercial lines, fresh Q2 date agreement | 2026-12-06 → 2026-12-07 | one booked; 0 early |
| transfer CM12 campus facilities | 3 units; Q1 differs from slip; institution-specific scoped quote | supplier changes confirmed quantity from 3 to 1; hold until new full-quantity confirmation day 6; fresh timing agreement | 2026-12-07 → 2026-12-08 | one booked; 0 early |
| correction CO4 cooperative | 2 units; customer accepted Q2 but finds unrelated charge | customer withdraws acceptance and refuses charge; D02 remains valid; revised Q2 removes disputed charge, fresh consent to exact bytes and window | 2026-12-05 → 2026-12-06 | one booked; 0 early |

The transfer/correction scenarios rehearse the same concern but are not additional verified native workflows. Compare prior and replacement records, not merely scenario names. No technical fitness, repair decision, availability in real life or real customer authority asserted.

## Inspect or replay

1. Open replay.json and compare decision_mapping and source_exception with the pinned W068 source. Review initial Q1 acceptance, slip, discrepancy and qualified service-team port. D02 verifies supplier reference, exact quantity, date and source ordering, not technical suitability.
2. D03 contains Q2, with one part line and fictional administrative line; correction deliberately includes an unrelated charge that will be refused. Comparison records exact revisions, changed line IDs, old/new totals, earliest day and digest. D04 customer accepts exact Q2 bytes.
3. Interruption before D05 withdraws stale timing/availability (original, campus) or customer acceptance (cooperative). Examine retained/affected steps: D01 independent; in correction D02 also remains valid. Old quote and approval history are not silently overwritten. Availability withdrawal/partial evidence is contradiction, whereas missing confirmation is evidence unavailable.
4. Require replacement supplier confirmation, full-quantity parts review if affected, Q2 revision, explicit unbooked window offer and fresh customer agreement. A proposed window is not a return booking. Quote revision preserves other commercial lines in date-only change; correction removes only unrelated charge. Exact accepted quote and verified availability are required before D05. D06 readback confirms exact Q2 number/revision and date, not technical acceptance.
5. Check booking ledger, including distinct creation events. Metric counts distinct premature booked appointment IDs even if later cancelled; a mere offer is excluded. The checker audits quote and availability validity at booking tick, using the source-state snapshots (before interruption, held, after fresh agreement). Before booking, zero early bookings does not imply completed visit. Counterfactual tests inject an early creation and later cancellation in each case and require count one plus rejection. Positive fixtures have one correctly gated booking, zero early appointments.
6. Run finite checker, review output and rejected mutations (stale quote, wrong part, early booking, short quantity, changed total, withdrawn consent, missing readback, privacy violations). No real data, side effects or authority.

## Privacy and scopes

Source boundary: **The exercise covers the quote and appointment. Leave part selection and any repair decisions to the qualified service team.**

| Private owner record | Proposed minimum scoped review projection |
|---|---|
| Customer alias/identity/contact, quote line values and total, exact revisions and digests, supplier slip/confirmation/availability, opaque part identifiers, agreement/refusal, appointment date | scope, fictional case reference, return-confirmed fixture state, premature booking count, repair_authorized=false |
| Other supplier/client records, other context and actual technical details | no access or projection; no real commercial or private data included |

Customer-specific exact quote/appointment links require separate owner-filtered delivery under actual policy. No public price disclosure, shared quote store, inter-context data, grant or purchase. Local allowlist check is not generalized policy/ACL enforcement.

## Model and recipe matrix

| Model | Recipe | Candidate World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Minimal three-actor quote/appointment lab. |
| capability | review-context | lab (default), review | Fuller independently scoped review with typed references relation to approved minimum appointment receipt only; no shared private records. |

Both recipes contain only local model and organization, territory, language parameters. Assembly reuses across separate fictional household and campus scopes (en/fr parameters, no content translation). Real World boundaries: customer case/quote acceptance and appointment records in scoped operational context, supplier inventory and source custody with owners, technical reference with qualified service team. No native World per plumber. Related candidate packs W065 materials discrepancy (exact label/count), W067 authorized visit coordination, W005 quote comparison, W076 receipt, W060 procurement review, W050 supplier correspondence; these are proposals, not native dependencies. A proposed multi-role building-maintenance environment may combine W068 return gate, W067 visit receipt and W065 materials coordination only after review; separate permissions and owner handoffs.

## Owner binding decisions

| Capability | Decision |
|---|---|
| koa-workflow.role-rehearsal | Required reference to verified W/M route; owner Studio remains native rehearsal tooling. |
| kontexte.mission-frames | Optional stock-et-commande existing insufficient-stock frame; contextual analogy only, no adopted procurement rule. |
| orgo.operational-work | Required unresolved operational handoff for discrepancy, scoped quote choice, current availability and return booking/readback. Orgo controls actual case/task/effect; qualified team, supplier, customer and real organization retain authority. No state write. |
| kor.mobile-projection | Optional reference because D04 and D06 name Kor My quotes/My visits; candidate owner-filtered customer-specific quote and visit projections only. No cross-customer inbox/grant. |
| keyflow.parameter-forms | Omitted: owner-local form preview might help later, but finite fixture does not require new form engine. No adopted quote schema or grant. |

No supported native contract, source authorization, part selection or payment permission established by catalogue. Actual part/stock/quote owners, customer identity and current consent, supported interfaces, policy, actual booking and receipts must be separately verified. DaaT external only; zero declared active connections; IK only with exact owner adoption.

## Reproduction

From repository root in isolated review copy:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/role-w068/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w068/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w068/0.1.0/assembly.json

Finite read-only documentary assertions not actual procurement, quote engine, native workflow, signature/authenticity checker, scheduler, repair/selection guide or ACL. Authorized reviewers may open the supplied kOA-Workflow 1.2.1 standalone kOA-Workflow-Studio.html offline, select 100 roles → W068 → Brief → Rehearse the interruption and view History (docs/studio.md and docs/contract.md); no native session/import executed or contract qualification. REVIEW.md and validation-evidence.json include exact source/digest/test evidence, rights limits and unresolved contracts.
