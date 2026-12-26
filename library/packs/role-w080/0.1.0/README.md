# W080 — One scratch on table 17

Assignment R080 | role-w080@0.1.0 | Revised candidate design only

## Capability and actors

A quality inspector can isolate a single defective tag without forcing unrelated conforming items to await its correction. This is a bounded reusable work model, not a native World, inspection engine or delivery authority. All orders, timestamps, signatures, image diagrams, finish findings, participants and releases are fictional. No repair instructions, physical tests, packing actions or shipments occur.

| Actor | Verified reference | Sees, receives, proposes or approves in rehearsal; handoff |
|---|---|---|
| Quality inspector | W080 D01/D02/D04/D05; W076 D04, W079 D06 analogous reuse | Receives accepted sample and passing register, records defect and hold, proposes earlier packing-only release; obtains repair request, checks current tag/corner/angle and fictional in-person finish, proposes separate dated release. Shipping clerk consumes tag-only receipt. Real authority requires owner authorization. |
| Shop lead | W080 D03 and exception | Receives precise held tag and private defect evidence; supplies repair documentation and retains/resubmits comparison image. Cannot approve inspector release. |
| Shipping clerk | W080 D06; W076 shipping and receiving clerk analogous | Receives only scoped tag-release receipts and reconciles all tags. Does not see private inspection images or approve delivery. |
| Receiving institution coordinator | W076 D03 Library coordinator (analogy, not W080 decision actor) | Supplies sample-only acceptance; final acceptance remains institution's separate responsibility. W080 names the library, not a formal role ID. Actual mandate and sample/final-acceptance contract remain unverified. |

## Verified source mapping

W080 member data/roles/W080.json, SHA-256 48af67a2d9262a8fd317d59fcc448f51dc6d0e5e2ba10dd560d683e440b1a978. Native IDs below are mappings, not local or native executable IDs. The two branches share D01; D02 does not depend on D03–D05.

| Source | Pattern | Actor | Local step / fixture proof | Guard review | Prerequisites |
|---|---|---|---|---|---|
| D01 | M41 | Quality inspector | step-01 original diagram digest, exactly one held/excluded tag | true: scoped hold | none |
| D02 | M35 | Quality inspector | step-02 sample and passing register digest, dated packing-only release | true: exact independent eligible set | D01 |
| D03 | M42 | Shop lead | step-03 repair record and initial comparison request | false: still requires submission evidence, not photo acceptance | D01 |
| D04 | M32 | Quality inspector | step-04 current request chain, matching pair and fictional in-person finish finding | true: reject opposite corner, stale plan, absent finding | D03 |
| D05 | M35 | Quality inspector | step-05 dated packing-only release of held tag, both inspections linked | true: separate scope and plan | D04 |
| D06 | M23 | Shipping clerk | step-06 releases reconcile once per tag | true: one complete delivery, final acceptance pending | D02, D05 |

Source exception before D04: M42, Shop lead; second photo shows opposite corner. Request replacement from original angle, retain earlier upload and resubmit pair. Local comparison diagrams make the mismatch explicit; request history is digest-linked, not overwritten. The checker validates declared image metadata and exact bytes, not optical image recognition or a real finish. Reinspection includes a distinct fictional in-person finding referencing the approved matte ash sample (or exhibit's fictional finish reference). D03 is a submitted request, not a successful comparison. D01, D02 and D03 remain completed before recovery; D04–D06 remain blocked.

## Fictional rehearsal matrix

| Case | Context / trigger | Expected result / measured fixture time |
|---|---|---|
| original | One library order B24-FICT, sample table 01 accepted, 22 further tables pass, scratch on tag 17. Wrong comparison corner. | Tags 01–16 and 18–24 get earlier packing release in 5 min; tag 17 remains held until current comparison and finish finding; then 24 reconciled. |
| transfer | Separate exhibition cooperative EXHIBIT-12-FICT, plinth 01 sample, 10 passes, defect on tag 06, finish sample C. | 11 tags released in 3 min, then separate tag 06; 12 reconciled. No shared sample, data, actor identity or scope. |
| correction | Separate B24-REV-FICT, same type of order, current plan B; first photo pair opposite corner, second revision correct angle but old plan A. | 23 earlier tags released in 4 min; both revisions retained but neither unblocks D04. Third request links current same-spot pair, then separate release and reconciliation. |

Source success measure: **Minutes the 23 cleared tables spend waiting for packing authorization after the defect is recorded.** Computed as simulated clock difference from D01 recorded_at to D02 signed_at (group elapsed minutes, not multiplied by 23 or extended until D05). Transfer uses the analogous 11-tag measure. All timestamps are artificial and establish no operational performance. Packing authorization never changes the one-complete-delivery obligation, and institutional final acceptance remains pending even after D06.

Run the following from repository root after extracting only this candidate into a review copy:

    python -B library/packs/role-w080/0.1.0/check_replay.py
    python -B library/packs/role-w080/0.1.0/check_evidence.py /path/to/expanded/SmartDump.zip
    python -m orkestra preview library/packs/role-w080/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w080/0.1.0/assembly.json

Read the three scenario states and negative cases in replay-result.json. The checker is standard-library only, validates fixed fictional fixtures, and never writes operational state. Illustration PNGs are generated fictional geometric diagrams, not inspection photographs. For native source inspection, qualified authorized reviewers can use the supplied kOA-Workflow standalone Workflow Studio, 100 roles, W080, Brief and Rehearse (docs/roles.md); rehearse the interruption. This native tool was not executed here. No local native executor or adapter is implemented.

## Privacy and authority boundary

| Projection | Fields permitted in fixture | Forbidden or unresolved |
|---|---|---|
| Private inspection scope | order/plan, sample, standards, tag, diagram bytes/digests/angle/corner, repair record, request history, finish finding, release approvals | No cross-context exposure or use of unrelated records. |
| Fictional shipping audience | order_id, release_id, explicitly cleared tags, packing-only status for each valid release; exact scoped fixture receipt digest and grant required | No image history, repair details, finish finding, permissions, identity, private context or release of held tag. |
| Public | None | No publication, public inspection, or final acceptance claim. |
| Receiving institution | Separately owner-authorized delivery/acceptance receipt would be required | D06 does not issue final acceptance, shipment, delivery, or any native effect. |

Projection denial does not erase local evidence; stale receipt suppresses just that receipt; wrong-scope reuse suppresses all projections. These are fixture tests, not identity or access-control infrastructure. Private source unavailable is not contradiction; opposite corner or stale plan contradicts the claimed match. The real order, customer, consent, access, signature, criteria and final acceptance are unresolved.

## Models and recipes

| Model | Recipe | World keys | Reuse boundary |
|---|---|---|---|
| capability | focused | lab (default) | one bounded multi-actor fixture; define organization, territory, language |
| capability | review-context | lab (default), review | separate context using same local model; typed references relation proposes receipt only, not data access |

composition.json is a local focused example, assembly.json reuses this exact pack and overlay in two distinct scopes with organization/territory/language parameters. Both native handoffs remain blocked; no shared data, grant or import. A real manufacturing inspection/service World, shipping fulfillment World and receiving institution World each retain their own scope and authority, composed at reviewable contract/receipt boundaries. Candidate reuse: R075/W075 material handling (separate damage scope), R076/W076 shipping and receiving (packing slip reconciliation), R079/W079 production operator (separate label approval); W076 is also an analogy for the library coordinator. These are source references only; sibling artifacts not merged, assumed admitted or required.

## Owner capabilities and jurisdiction

- Required reference: koa-workflow.role-rehearsal, docs/roles.md; exact W080/M refs and source graph audited. No replacement Workflow Studio.
- Optional reference: kontexte.mission-frames, docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md, existing journal-exploration frame: analogy for sequential observations and review notes only, not a verified inspection mission or owner adoption.
- Required unresolved handoff: orgo.operational-work, README.md; Orgo owns case/task, release/effect and scope contracts. No state write. Requires exact owner-approved mode, version/profile, scope/authorization, valid receipt and qualification. No owner adoption in catalogue.
- Optional unresolved handoff: mediatheque.evidence-custody, README.md; owner-managed content instance and version/integrity receipts could preserve photo revisions. Custody does not establish semantic correctness, finish approval, rights or publication. No supported/adopted instance contract or permissions for this request.
- Orgo-Worlds operational simulation: inspected as candidate, not bound because fixed local evidence fixtures suffice; not actual task, identity or IdP authority. No other native connection, IK profile, DaaT, cross-Universe edge or grant requested.

Source and owner archive digests, supplemental instruction/contract members, and exact assembly negatives are in validation/source-audit.json. See REVIEW.md and REVISION.json for tests, limitations and maintainer review requirements.
