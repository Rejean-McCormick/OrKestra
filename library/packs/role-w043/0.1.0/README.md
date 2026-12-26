# R043 — Cashier: The notebook with two prices

**role-w043@0.1.0 · revised candidate design only**

A reusable composition laboratory for a single checkout-line price question, physical shelf/edition evidence, designated reviewer decision, two independent correction evidence branches, and a final fresh test scan. It does not implement a point-of-sale, pricing policy or price-file engine, payment service, or native application. All businesses, barcodes, amounts, times, review designations, image observations and receipts are fictional. Amounts are integer CAD minor units in the fixture (not advice about prices, consumer rights, or real payments). Image IDs represent synthetic observation/transcription records, not actual captured photographs.

## Actors, responsibilities and scope

| Actor | Verified W reference / relationship | Sees/receives | Proposes or owns in the exercise | Accepting boundary |
|---|---|---|---|---|
| Cashier | W043 focal role, D01/D04/D06 | Private paused line, original scan, designated reviewer decision, price-file change reference, fresh test scan | Captures barcode/edition and question timestamp; applies one approved correction in fixture; verifies receipt/test match | Shift lead decides price; authorized actual POS/payment owner accepts any sale or correction |
| Floor associate | W043 D02/M04 actor; W044 Shelf stocker is a physical shelf/location analogy | Exact barcode, edition, page count, label amount/offer dates; no payment details | Inspects label and supplies replacement evidence; never approves price or modifies checkout | Designated reviewer accepts only correctly scoped, current evidence |
| Shift lead | W043 D03/D05 actor; W058 Team supervisor is a scoped supervisory analogy, not a price-review mandate | Both amounts, verified item and label, explicit local reviewer designation | Refuses unsupported evidence; records price decision; records corresponding item-specific file-change evidence | Store owner defines designated reviewer and authoritative pricing file/POS service; no role title confers real rights |
| Customer (external participant, not a modeled operator) | W043 trigger, no invented W ID | Private displayed revised receipt line | Raises original question and sees revised line | Actual protected payment details remain with original checkout owner |

W044 and W058 role files match the retained index. They are supporting analogies rather than exact role or mandate matches. The shopper is an event participant, not a fabricated native permission-bearing role.

## Source-to-local decision coverage

| Decision | Pattern | Actor | Local step / evidence | Source guard review | Needs |
|---|---|---|---|---|---|
| D01 | M40 | Cashier | step-01: paused one-line query, barcode/edition/quantity, original amount and question time | false: still requires scoped evidence | — |
| D02 | M38 | Floor associate | step-02: dated matching label observation, barcode/edition/pages and offer dates | true: fictional physical review; wrong edition/expired label withheld | D01 |
| D03 | M35 | Shift lead | step-03: explicit fictional designation, both amounts, decision ID, exact barcode and label version | true: only designated reviewer in scope; not actual authorization | D02 |
| D04 | M42 | Cashier | step-04: exactly one corrected line, shown to customer, unrelated line unchanged | false: requires approved scoped decision | D03 |
| D05 | M22 | Shift lead | step-05: exact-item price-file revision/change entry bound to same decision | false: independent of D04; owner effect unresolved | D03 |
| D06 | M54 | Cashier | step-06: fresh non-sale test scan after both corrected receipt and file change; same amount/revision | true: closure blocked until both match | D04, D05 |

Source exception before D03 (M04, Floor associate): two editions share the cover. Source recovery: replace the mismatched image and submit the matching label for review. Proof is a photo of the correct edition and its label; the fixture represents that proof with a dated synthetic photo observation record, observed barcode, edition, pages, shelf amount and offer dates. A missing image is unavailable evidence, not a contradiction. A wrong edition or expired label is a contradiction, not an approval. Preserve D01, the rejected image history, and unrelated receipt line. D02 may have been attempted but is **not admissibly complete** until the replacement evidence matches; D03–D06 are blocked before recovery.

D04 and D05 are independent descendants of D03. The cashier correction must not be repeated if the file branch is delayed; similarly the file-change evidence is retained if the checkout branch is delayed. D06 requires both, not just a claimed update order. A failed/mismatching scan does not close the query.

The exact source-native decision IDs, patterns, actors, stations, prerequisites, guard flags and interruption remain in replay.json. The local IDs/mappings are not native decision IDs.

## Concrete rehearsal cases

All example dates are fictional September 2031, UTC; amounts are CAD minor units.

| Scenario | Question / mismatch and correction | Outcome and timing |
|---|---|---|
| original — Cedar Stationery | Striped notebook 128-page edition scans 699; wrong 80-page edition image shows 449. Correct 128-page label shows 549. Designated reviewer approves 549. | Question 10:00; 10:07 corrected line; 10:08 file version 2 recorded; 10:09 fresh scan matches. 9 minutes. |
| transfer — Foundry Museum Association | Volunteer shop's English 64-page exhibition guide scans 1200; wrong bilingual 96-page guide and expired event label show 800. Current English label shows 900. Designated shop reviewer approves 900. | Question 11:00; 11:09 file change first; 11:11 corrected receipt; 11:12 fresh scan matches. 12 minutes. |
| correction — Campus Supply Cooperative | 160-page grid notebook scans 1299; wrong 96-page/expired label shows 799. Reviewer refuses first evidence; correct replacement shows 899. | Question 14:00; 14:11 corrected receipt; 14:12 stale file read still 1299, not successful; 14:17 updated file evidence; 14:18 fresh scan matches 899. 18 minutes. |

Source measure: **Minutes from the customer’s question to a successful test scan.** The three durations are calculated from fictional evidence timestamps (including exception and independent branches); not operational analytics. One item receives one approved correction. Price-file change is exact-item and revision-bound, not an instruction to change all similar products, settle funds, or override a law. The example decision values are fictional store reviewer inputs, not a universal rule that a retailer must use either label.

To rehearse: inspect initial empty state, D01 private line and question, withdrawn D02 observation (revision 1) plus refusal, current replacement revision 2, explicit designation and decision. Compare pre-recovery blocked status and final expected results. Withhold D04 or D05 to observe that the other branch retains its completed evidence and D06 blocks. In the correction case compare stale scan against fresh scan. The checker also rejects wrong barcode/pages/edition/offer validity, unqualified reviewer or wrong scope, duplicate line/file correction, altered unrelated line, and stale/mismatching test evidence. Image observations are plainly synthetic; no native photo evidence or actual price/write/authorization is asserted.

Native inspection, if authorized: the pinned kOA-Workflow README and docs/contract.md identify standalone kOA-Workflow-Studio.html and role plan/session. Open the supplied owner HTML locally, choose 100 roles and find W043 (documented hash navigation such as #W043/D03), inspect the Brief and rehearse the M04 interruption. No native Studio exercise, owner service, or effect was executed. This pack's checker validates fixed fiction, not a general workflow engine or actual policy/receipt evaluator.

## Model and recipe matrix

| Recipe | Model(s), default | Boundary |
|---|---|---|
| focused | capability (lab, default) | Full private checkout question and scoped cross-role evidence; no native effects. |
| review-context | capability (lab, default) + price-review (price-review) | Fuller design: checkout private line plus separate physical shelf/reviewer/price-file model with an exact-item evidence/reference proposal. No private payment data crosses. |

The price-review model adapts D02/M38, D03/M35 and D05/M22 with M04 recovery. It tests the correction fixture's review/file subset, not a duplicated checkout workflow. An actual organization may use one World for a store's work or maintain independently governed checkout and price-data contexts. World/Universe boundaries depend on data ownership and lifecycle, not one model per role. If contexts are separate Universes, the relationship remains candidate external reference only; never instantiate a native WorldRelation across Universes.

Both recipes declare organization/territory/language parameters. composition.json demonstrates the focused store recipe. assembly.json independently selects focused and the fuller museum shop recipe with exact pack/overlay pins. Proposed reviewed reuse: R044 shelf verification, R058 shift supervision, R042 item/edition matching and R045 scoped customer inquiry. R041/R042 are not imported or merged. No sibling dependency or inherited permissions.

## Privacy projection

| Category | Candidate shelf projection | Private or controlled owner |
|---|---|---|
| Barcode, product, edition, pages, shelf amount, currency, offer dates, observation time/revision/image ID | Allowlisted only in reviewed matching fictional observation, exact organization/floor scope and image revision | Floor/reviewer; no actual public release |
| Payment details, receipt line/case IDs, unrelated receipt lines, full tender/customer information | Never projected | Private checkout owner |
| Designation ID, reviewer ID, decision/receipt correction IDs, price-file change records | Not present in shelf report; minimum necessary exact-item decision/change references only via future owner-defined handoff | Designated reviewer, checkout/price-file owners |
| Missing, wrong scope/revision, unreviewed, expired or wrong-edition observation | Empty candidate projection; no denied item metadata | Owner controls actual denial, expiry and revocation |

No public fields are authorized for actual publication in this candidate. Shelf labels might be public at an actual shop under owner rules; the mock observation is not an authorization for wider access. Payment detail is represented only by a fictional private marker; no actual card number, transaction or credential. The fixture allowlist suppresses injected private fields. Actual current evidence and scope are resolved by an owner port, not by a caller's role name or version string.

## Capability bindings and gaps

- Required design reference to koa-workflow.role-rehearsal for source route and price-review analogue; Workflow retains its design/rehearsal.
- Optional reference to kontexte.mission-frames: verified existing stock-et-commande frame is an insufficient-stock/offer context analogy, not a prerequisite to price approval or a new mission bank.
- Required unresolved Orgo operational work handoff for the private checkout question and separate required handoff for price-review/file evidence when fuller recipe selected. Orgo owns Case/Task state and operational coordination, not inherently retail pricing or payment authority. No direct state write, invented POS interface or receipt contract.
- In fuller recipe required **design reference** to konfid.policy-binding for local reviewer designation boundary, not grant. The captured BRANCH08_POLICY_BRIDGE.md explicitly records SPEC_DECISION_REQUIRED: incompatible raw envelopes, transport/authority/expiry mapping unresolved. Actual IdP and local app policy/PEP enforce effect. No global grant, policy engine, guessed endpoint or cross-tenant permission.
- KeyFlow form preview is optional future design discussion only, omitted because the source-specific evidence schema requires no new form-engine coupling. Other catalogue capabilities are not selected merely because available in the capture.

Every binding selects an exact indexed evidence locator; source adoption remains null. Actual designation scope, barcode/file authority, price-decision operations, POS correction idempotency, read-after-write test and receipt verification need owner-approved contracts and independent validation. No live effect or native adapter.

## Reproduce from repository root

```sh
python -m orkestra validate
python -m unittest discover -s tests -v
node --test tests/launchpad.test.js
python library/packs/role-w043/0.1.0/check_replay.py
python library/packs/role-w043/0.1.0/check_assembly.py
python -m orkestra preview library/packs/role-w043/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w043/0.1.0/assembly.json
python workstreams/integration/role-admission/verify_roles.py PATH_TO_EXPANDED_SMARTDUMP.zip
```

See REVIEW.md and digest-changes.json for actual test evidence, source pins, changed bytes and remaining admission requirements.
