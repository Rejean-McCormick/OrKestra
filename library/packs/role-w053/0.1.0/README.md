# R053 — Bookkeeper: One carton, two invoice copies

**role-w053@0.1.0 | Revised candidate design only | Fictional offline proof rehearsal**

## Capability and role accountability

Identify whether two submissions relate to one physical delivery, distinguish copy representation from changed invoice content, and propose a scoped duplicate-review queue outcome only after independent review. Preserve both originals, submission routes and the receiving reference. A material revision is not a duplicate merely because supplier, invoice number, order line and quantity match. This is a multi-role composition design and evidence rehearsal, not a new invoice, accounting, payment, workflow, identity or document custody engine.

| Actor | Sees / receives | Responsibility in exercise | Handoff / acceptance |
|---|---|---|---|
| Bookkeeper | Private invoice copies, attributable submission refs, receiving proof, issuer clarification, reviewer finding | Compares identity/order fields, traces sources, matches both files to receiving, asks issuer about revision, proposes linking copy only after independent finding | Evidence to review lead; proposes a queue-only linked copy or separate fresh-review requests; no payment/accounting action |
| Receiving clerk | Scoped order line, supplier and receiving log; no unrelated financial records | Finds one signed sample receipt, verifies carton count and explicitly checks for another delivery | Receiving proof to bookkeeper; does not approve duplicate |
| Review lead | Both representations, exact source/receiving evidence and issuer explanation | Performs independent comparison, selects retained queue item only if content is unchanged and exact evidence supports it | Reviewed fictional finding to bookkeeper; no invoice approval for payment |
| Supplier document issuer | Their own submitted files and revision question | Written sample explanation of mark/content changes or scoped alias; no internal queue access | Exact issuer/explanation reference for review lead; cannot decide internal duplicate disposition |

W053 expressly identifies bookkeeper, receiving clerk and review lead decision actors, and the issuer as exception contributor. Bookkeeper is the only exact lead W053 role among these four; receiving clerk and review lead are source actors, not additional verified lead-role IDs. W076 (Shipping and receiving clerk, checked package/source counts, D05/M23) is an analogy for receiving. W060 (Procurement officer, D02/M38 supplier clarification and D05/M33 independent panel reviewer) is an analogy for issuer clarification and independent evidence review; not an identity match or a procurement mandate. All source references are verified, not inferred permissions.

## Source-to-local decision mapping

W053 source file `kOA-Workflow_Code_snapshot.zip/data/roles/W053.json`: SHA-256 `de5c06388f27253f4d3dd8c1db84152b40b85547edbcb80bd3f4b190399d7f0d`. Source IDs and station strings are documentary mappings; none is an implemented Orgo API or native task ID.

| Source | Pattern | Actor | Local step / evidence | Source guard | Prerequisites |
|---|---|---|---|---|---|
| D01 | M04 | Bookkeeper | step-01: two immutable fixture refs and content fingerprints, exact supplier, invoice/order identity | false; proof required | none |
| D02 | M17 | Receiving clerk | step-02: one matched signed receiving record, checked log for second delivery | true: reviewed sample receipt | D01 |
| D03 | M38 | Bookkeeper | step-03: separate email and portal records each tied to exact file fingerprint | false; attributable proof required | D01 |
| D04 | M23 | Bookkeeper | step-04: both files tied to signed receipt by supplier, order line and quantity; not duplicate finding | true: reviewed exact match | D02, D03 |
| D05 | M33 | Review lead | step-05: independent reviewed finding tied to exact issuer explanation, source fingerprints, receipt, retained/linked IDs | true: independent review; changed-content branch remains held | D04 |
| D06 | M41 | Bookkeeper | step-06: expected queue snapshot with one retained item and one linked original, unchanged other rows and accounting/payment evidence | true: checked queue-only linkage | D05 |
| R1 before D05 | M28 | Bookkeeper | interruption.recovery_evidence: exact issuer explanation of marked version; separate fresh reviews if changed | separate review before any duplicate finding | D04 |

D02 and D03 are independent after D01. A failure on either branch retains the other completed branch. The original interruption is a revision mark; ask the issuer if it changed the invoice contents. If changed, keep versions distinct and send them for fresh review before any duplicate finding. D01–D04 remain complete through interruption when their evidence is unchanged. Recovery is not itself independent duplicate approval.

**Source success measure: Number of review items left for the same invoice and receiving reference.** The local checker counts pending rows keyed by scope, supplier ID, invoice number and receipt ID, ignoring an unrelated active review row and the non-active linked copy. It returns an unavailable count if the exact identity/receipt match has not been proved. It does not count outstanding payments, accounts or invoice validity.

## Three concrete fictional rehearsals

All sample supplier IDs, receipts, document records, stated totals and source references are fictional. `stated_total_fixture_units` is an arbitrary integer for comparing document fields, not a currency, price, accounting recommendation or payment instruction. The local file fingerprints are deterministic SHA-256 of structured synthetic document representations, not signatures or actual uploaded invoice bytes.

| Scenario | Trigger / evidence and recovery | Scope | Pending target items before → after |
|---|---|---|---|
| original | Bindery receives one carton of book cloth. Email copy and supplier portal export share invoice/order/quantity/content; portal marked r2. Issuer's written explanation confirms export annotation only. Independent review selects portal file and links email copy; both originals and single receipt remain. | fiction-a | 2 → 1 |
| transfer | Community library repair workshop receives a carton of repair fabric. Emailed scan uses the declared cooperative desk alias and portal export uses registered supplier label. Exact scoped alias fixture plus written issuer explanation and unchanged business fields support one receipt and independent duplicate review. No name-only matching. | fiction-b | 2 → 1 |
| correction | Arts teaching studio receives one carton. Same supplier, invoice/order and quantity but r2 changes the fictional stated total from 4200 to 4600 fixture units. Issuer explicitly identifies the changed field. Create two distinct fresh-review proposals, each referencing exact version and receipt. No duplicate finding, no copy suppression, no invoice selection. | fiction-c | 2 → 2 |

The last case deliberately does not satisfy the unchanged-copy duplicate outcome: D05/D06 remain blocked, disposition fresh-review-required, two pending independent-review proposals. The proposed reviews are not completed decisions or native queue actions. This is the safe resolution of the interruption, not a failed attempt to force the count to one. The original and transfer cases require six completed local proof checkpoints. All three retain exact original representation fingerprints and both submission references. A scoped unrelated row is retained unchanged. The version comparison checks all declared synthetic content fields; it is not a general invoice schema, OCR or financial validation.

## Reproduce and inspect

From the repository root:
```sh
python library/packs/role-w053/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w053/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w053/0.1.0/assembly.json
```

Each replay scenario has initial state, structured proof envelopes, interruption/recovery evidence and expected held and resolved status. `check_fixture(f)` returns held revision path; `check_fixture(f, recovered=True)` verifies the exact issuer explanation against actual fixture content and subsequent proof or safe fresh-review disposition. The checker is a read-only verifier of this fixed source route, not a general workflow executor. It does not modify the fixture or actual queue. Negative tests challenge receipt multiplicity, mismatched aliases and refs, scope/version/actor, independent branch retention, issuer mismatch, changed version suppression, self-review, deleted source/copy, wrong linked item, unrelated queue edits, modified payments/accounting and revoked reviewer.

Authorized owner-native inspection: captured `kOA-Workflow/docs/contract.md` and `docs/studio.md` document standalone `kOA-Workflow-Studio.html`. Open in authorized offline owner workspace, choose **100 roles**, W053, **Brief**, ordinary rehearsal and **Rehearse the interruption** for R1 before D05; inspect independent branch evidence and **History**. These source documents were inspected previously at the same pins; no native exercise was executed or imported, and this JSON is not a native session.

## Model and recipe matrix; reuse

| Model | Recipe | Local candidate world keys | Appropriate boundary |
|---|---|---|---|
| capability | focused | lab (default) | One bookkeeping/receiving/review work context with isolated responsibility and private evidence |
| capability | review-context | lab (default), review | Independent review if an actual access/lifecycle boundary warrants it; typed references relation to owner-authorized review receipt only |

Both recipes require organization, territory and language. Assembly reuses the exact same design bytes in distinct fiction-a and fiction-b contexts with independently qualified world keys. No native cross-Universe edge, ledger duplication, private source access or grants inherited. A separate real World is only appropriate if owner authority/lifecycle needs it; do not deploy one per role. W076 receiving, W060 procurement clarification, W054 accountant's independent reconciliation and W097 versioned records are possible future library reuse proposals after maintainer review (not required sibling packages, runtime imports or completed interoperability). Bookkeeping source records and the actual receiving ledger remain with the owner; review may receive a scoped authorized receipt, not the private invoice files.

## Privacy and no financial effect

| Private source/working evidence | Candidate local summary only |
|---|---|
| Supplier identities/aliases/contact, invoice number/line/total, original document representations/digests, submission refs | Count of active review items for the fixture's exact target, status |
| Signed fixture receiving ref, reviewer identity/authorization, issuer explanation, retained/linked queue IDs | Fresh-review proposal count in correction; completed/blocked local proof indicators |
| Payments and accounting entries | No changes, no projection, no payment/promotion operation |

All records are fictional. The checker output contains only local proof identifiers/count/status and no raw documents, amount, supplier data, payment or accounting entries. In the duplicate branch the reviewed reader fixture must be exact, reviewed and unrevoked before the linked-copy candidate passes; that is not an actual access grant. The changed branch does not create a verified publication or queue receipt. Both payment and accounting snapshots are compared unchanged and the function mutates neither input nor owner state. Do not infer financial advice, approval, accounting truth, permissions, or completeness from the rehearsal. No actual private data may be inserted. Authorized publication, identity, retention, exact receipt and revocation are owner responsibilities.

## Owner references and adoption limits

- **kOA-Workflow** `koa-workflow.role-rehearsal`: required design reference for W053 and verified W076/W060 analogies, M source patterns and native decisions; no replacement Studio.
- **Kontexte** `kontexte.mission-frames`: optional existing `budget-marche` frame (market budget) as a broad fictional sample context analogy, not the same mission or native deployment; not an operational dependency.
- **Orgo** `orgo.operational-work`: required unresolved handoff proposal for queue/receiving coordination. Owner governs Tasks/Cases/business authorization and effects. Source's invoice inbox/receiving/duplicate-review station names do not establish adopted interfaces. Exact operation, schema/version, supported mode, policy, receipt and owner qualification missing. No finance or payment handoff.
- **Médiathèque** `mediatheque.evidence-custody`: optional design reference for accepted immutable document representations and integrity provenance, not native receipt or truth authority. Existing owner custody/instance access preserved; no call or actual acceptance inferred.
- KeyFlow local form preview not selected: no form engine or reusable parameter contract needed for this proof; optional future form design needs explicit owner review.

No adopted DaaT/IK connection assumed. Both independent assembly contexts are correctly blocked on the required Orgo handoff; optional references do not confer authority. See REVIEW.md and changes.json.
