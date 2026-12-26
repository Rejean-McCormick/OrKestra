# R065 — Construction labourer: Six boxes short on the third floor

**role-w065@0.1.0 | Revised candidate design only | Fictional materials reconciliation**

Reusable multi-role documentary quantity and destination capability, not an inventory, procurement or scheduling engine or a role-specific native World. Reconcile exact order labels against a physical count, locate outstanding boxes, capture foreperson-owned transfer/schedule agreement, hold disputed entries until sender correction/rescans, record receipt of the exact missing set and distinct recount. No actual stock changes, transfer, substitution or construction procedure is prescribed.

## Roles and authority

| Local role and source | Receives/sees | Owns or proposes in fictional rehearsal | Accepts/hands off to |
|---|---|---|---|
| construction-labourer — exact W065 focal | Assigned room, order quantity/labels, actual count, scoped transfer receipt | Record observed counts/destinations, list missing labels, acknowledge exact received labels, recount and notify; no replacement material or schedule approval | Receiving clerk investigates; foreperson owns schedule; foreperson receives closeout notification |
| receiving-clerk — W065 actor, W076 analogue | Missing labels, dock log, packing list, disputed physical entries | Trace destination, hold both conflicts, obtain sender amendment, verify scoped rescans; does not fabricate new label/acceptance | Sender provides amended packing list; labourer accepts only exact missing set |
| construction-foreperson — W065 actor and exact W062 focal | Quantity, location, proposed transfer, team agreement, revised room slot | Owns fixture transfer agreement and schedule reference; substitution decision remains with actual foreperson/authority (none approved here) | Floor teams acknowledge scoped transfer; receives documented receipt and closeout |

W065 explicitly names all three actors. No standalone exact focal label Receiving clerk exists in the 100-role index; W076 Shipping and receiving clerk is a close, verified shipping/packing-slip analogy, not identity or mandate. W075 warehouse material handler is a related bounded-observation analogy. Sender and two floor teams are material evidence/acceptance ports, not additional upstream decision actors or invented W IDs. Actual sender authority, item identity, eligibility, floor-team permissions and real substitution policy are unresolved.

## Source-to-local coverage

Source kOA-Workflow_Code_snapshot.zip / data/roles/W065.json, catalogue version 1.2.1. Source D IDs belong to this exercise, not actual native Task IDs; local step identifiers are scoped to the scenarios. True guard represents manual confirmation in source rehearsal, not actual owner approval. False guard still requires valid scoped documentary evidence.

| Decision | Pattern | Actor | Local step / evidence | Prerequisites | Guard |
|---|---|---|---|---|---|
| D01 | M17 | Construction labourer | step-01 / dated count of 12, physical IDs, room and order | none | false |
| D02 | M23 | Construction labourer | step-02 / ordered 18 distinct labels and exact missing six | D01 | true |
| D03 | M38 | Receiving clerk | step-03 / six labels in level two dock record | D02 | true |
| D04 | M29 | Construction foreperson | step-04 / transfer owner, both floor agreements, agreed minute, revised room slot | D03 | false |
| D05 | M36 | Construction labourer | step-05 / exact corrected labels at level three, acknowledged receipt | D04 | true |
| D06 | M59 | Construction labourer | step-06 / recount of 18 distinct labels and foreperson notification, same schedule reference | D05 | true |

Original interruption M41 before D05: two boxes carry the same label. The two distinct physical references for the two disputed entries are linked to one conflict, both held out of receipt. The receiving clerk checks the original packing list, obtains a fictional sender correction linking original/revised packing refs, and verifies both rescans. The full arriving set must match the exact missing labels (and distinct physical references) for the same order, item, scope and destination. D01–D04 remain historical findings/transfer agreement; D05–D06 stay blocked before recovery, original count stays 12. A printed label count is not a physical quantity and a delivery slip is not acceptance. No schedule change or substitute follows from recovery.

Source success measure: **Hours between the first count of 12 and receipt of the six outstanding boxes.** Calculate (receipt minute minus first-count minute)/60, not time to recount or schedule acknowledgement. Original outcome: all 18 distinct expected tile labels accounted for at level three, shortage closed in local fixture only, foreperson receives acknowledgement linked to its revised room schedule. The original source states 18/12/6; exact T001–T018 labels, order refs, dates, physical identifiers and durations are added fictional evidence, not actual source records.

Unlike the roadworks examples W061–W064, W065 has no origins asserted in the source; do not attach it to their native workshop or assume shared plan/task data.

## Three fictional scenarios

| Scenario | Context and issue | Before recovery | After recovery | Receipt elapsed hours |
|---|---|---|---|---:|
| original | renovation-a, TILE-18; level three 12/18; six in level two; duplicated T013 across two physical boxes | Original 12 distinct, six outstanding; both disputed held; D05–D06 blocked | Sender correction T013/T014 and both rescans; receipt six exact labels; recount 18 | 3 |
| transfer | campus-b, PANEL-10; east wing six of ten panel cartons; foreign campus scan matches expected label | Six counted; four outstanding; no foreign receipt | Sender corrects record, exact scoped carton rescanned at east wing; recount ten | 4 |
| correction | regional-c, FIXTURE-8; assembly room five of eight ordered cartons; one missing-label carton has wrong item code | Five counted, three outstanding; proposed substitute refused, no schedule override | Sender supplies exact ordered item with distinct replacement physical reference, linked packing-list amendment; recount eight | 5.5 |

These are distinct design analogies of W065, not new native workflows. Each includes initial order/label set, original packing-list mapping of labels to distinct physical refs, dated first count, missing list, dock record, both team acceptances, foreperson-owned transfer and revised slot, conflict and rejected arrival scans, sender correction and corrected rescans/receipt, final recount and foreperson acknowledgement. Missing evidence is not contradictory evidence; either blocks receipt where necessary. A repeated label is not additional stock. A proposed substitute cannot stand in for a missing item. The corrected foreign-order scan verifies correct physical carton, not relabeling the foreign one; rejected wrong-item carton remains history and a matching sender replacement is recorded. No actual stock mutations or physical work instructions.

## Models, recipes and proposed reuse

| Model | Recipe | Context keys/default | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | One multi-role materials discrepancy lab; packing evidence restricted |
| capability | review-context | lab (default), review | Distinct receiving/review compartments; only owner-authorized quantity/destination and schedule-reference receipt proposal |

Both recipes declare organization, territory and language parameters. Assembly reuses same exact pack and overlay in renovation-a (en) and campus-b (fr) scopes. This is locale-parameterized design reuse, not a translated pack. Actual World boundary follows organization, materials ownership, authority and independent lifecycle, not isolated worker roles. Same label across organizations does not establish shared inventory or access.

Potential integration: R062 foreperson handover/room-slot reference, R064 issue documentation, R061/R063 scoped work records only if appropriate to the selected environment, W075/W076 receiving/material handling and E032/E008/E009/E019/E013. These are review proposals, not required pack dependencies; no previous candidate automatically merged. A real receipt might convey quantities and destination in owner scope and reference the foreperson's schedule; receiving or labourer role label never grants changing that schedule. No shared global inventory, native edge, unauthorized substitution, or inferred stock movement.

## Privacy and scope projection

Source boundary: record quantities and destinations; leave substitutions and changes to renovation schedule to foreperson.

| Projection | Data | Boundary |
|---|---|---|
| Restricted receiving/packing file | Original and amended packing refs, label/physical carton IDs, disputed entries, sender role identity, detailed order/item evidence and private note | Only owner-scoped receiving review; real permission/retention unresolved |
| Foreperson quantity/destination fixture | scope, case/order reference, destination, distinct count, outstanding count, shortage status, schedule reference, schedule owner role, substitution_authorized=false | Exact synthetic matching reviewer only; before recovery status remains open and original count retained. The schedule reference is read-only |
| Public / unrelated scope | none | Denied; no publication authority or raw packing metadata disclosure |

The finite fixture checker rejects wrong scope, wrong reader, duplicate labels/physical IDs, invalid sender corrections, incorrect destination, missing rescans, substitute or schedule-owner spoof and premature receipt. The role-minimized projection contains no private sender/physical IDs. It is not actual ACL/authentication, real inventory tracking, pricing/procurement or sign-off. Actual owner policy and accepted contract are unresolved.

## Owner references and contract boundaries

| Owner | Decision |
|---|---|
| kOA-Workflow / koa-workflow.role-rehearsal | Required source reference to verified W/M graph and interruption; existing owner Studio remains native rehearsal tool. |
| Kontexte / kontexte.mission-frames | Optional colis-egare lost-book-parcel frame analogy verified in existing index; not construction logistics procedure or required runtime dependency. |
| Orgo / orgo.operational-work | Required unresolved native handoff for shortage/transfer task evidence and scoped foreperson schedule notification. Orgo Work controls case/task effects under organization policy; exact stock/packing owner and source contracts unresolved. |
| Kor / kor.mobile-projection | Omitted: optional future owner-filtered quantities/destinations display only, no supported adoption for scans/receipt, no direct need in local evidence route. No new mobile app, inbox or implicit grant. |

Actual inventory and sender custody/identity, role choice, schedule authority, supported APIs, authorization and receipts must be separately verified. No duplicate inventory service; no native workflow runtime, navigation or global policy; knowledge and Worlds owners retain their own functions. DaaT external only; no declared active connection in baseline; IK only by exact owner adoption. No effects or owner qualification.

## Reproduction

From repository root in isolated review copy:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/role-w065/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w065/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w065/0.1.0/assembly.json

The checkpoint's opt-in checker is revised for finite synthetic assertions; it is not an owner engine, generic input validator, receipt/signer authentication or actual resource transfer. Review before running; never use real records. In supplied kOA-Workflow owner tooling, authorized reviewers may open kOA-Workflow-Studio.html offline, select 100 roles → W065 → Brief → Rehearse the interruption (or local hash #W065/D05), record fictional M41 evidence and inspect retained earlier checkpoints in History. See owner docs/studio.md and docs/contract.md. No owner Studio session/import or contract qualification executed. REVIEW.md and validation-evidence.json document source/rights evidence, check results, digest differences and admission requirements.
