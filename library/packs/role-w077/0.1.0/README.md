# W077 — Yesterday’s acknowledgement

R077 | role-w077@0.1.0 | candidate_design_only | English | entirely fictional

## Capability and collaborators

The mechanic can retain a useful historical clue without letting it answer a question about a different visit. This reusable laboratory reviews fictional record identity and prepares a documentation-only customer update. It establishes no cause, diagnosis, repair method, safety clearance, procurement, payment, operational action or message delivery.

| Local role | Verified source actor | Sees, receives, proposes, accepts or hands off |
|---|---|---|
| automotive-mechanic | W077 focal role, D01/D02/D04/D06 and M04 interruption | Sees current request and observation O1, keeps prior O2 as history, receives original packet and exact source receipt from adviser, proposes scoped review, records cause unknown and saves fictional documentation update after independent review. Does not decide repair or purchase or send a message. |
| service-adviser | W077 exact D03 actor, M04 recovery collaborator | Collects original dated records and preserves visit/request IDs; provides source receipt for exact O3 correlation, withdraws and corrects wrong-visit receipt when necessary. Does not rewrite the observation or make a technical finding. |
| review-mechanic | W077 exact D05 actor | Independently verifies exact review version and session match; identifies unavailable appendix; confirms record correlation only, not diagnosis, safety, repair or purchase approval. |

All three exact actor labels occur in W077; no standalone W ID is invented for either supporting actor. The source is design evidence only; actual separation of individuals, accounts, mandates, rights and acknowledgements requires owner qualification. W080 independent quality review, W078 apprentice record review, W074 transport coordination are proposed adjacent reuse references, not imported dependencies or mandates.

## Native source-to-local coverage

Source: `kOA-Workflow_Code_snapshot.zip / data/roles/W077.json`, SHA-256 `a6842f98b9098a0cde3b5ebad25517f6ed2e6f2b1e718ee8f183e552a5601e6c`. The decision mapping in replay.json preserves exact source actors, places, patterns, needs and guards. Local steps are not native decision IDs.

| Native decision | Pattern | Native actor | Local step / evidence in scenarios[*].evidence | Source guard / prerequisites |
|---|---|---|---|---|
| D01 | M04 | Automotive mechanic | step-01: D27 Model-A request R8, report time, exact visit and S8 O1 | false; none; exact source relation checked |
| D02 | M38 | Automotive mechanic | step-02: original O2 date and request R7, S7 retained as history only | true; D01 |
| D03 | M09 | Service adviser | step-03: current-date packet with original O1/O3/O4 timestamps and request numbers; O3 unassigned | false; D01 |
| D04 | M23 | Automotive mechanic | step-04: exact adviser receipt links O3 to same R8/session/visit as O1, O2 history, other same-date O4 separate, cause unknown | true; D02, D03 |
| D05 | M33 | Review mechanic | step-05: distinct fictional reviewer checks exact review digest, names unavailable appendix | true; D04 |
| D06 | M52 | Automotive mechanic | step-06: saved fictional reply links verified review, reports documentation gap, noon callback, no message send | true; D05 |

Guard flags are preserved as local fixture checks, not real authorization. D02 and D03 are independent after D01; a missing/rejected historical classification does not erase the adviser packet, and missing adviser records do not erase correctly classified history. Neither alone can unblock D04.

Original interruption before D04, M04, Automotive mechanic: two visits share the same date. Request the source receipt from the adviser; O3 remains unassigned unless exact scope/vehicle file/model/session/visit/request and original source digests all match. Preserve original O3 without assigning a new native ID or rewriting its null raw session/visit fields. The receipt is a separately linked piece of evidence. Recovery proof: one exact visit links original O1 request and O3 acknowledgement. The second same-date visit remains independent.

## Three populated fictional scenarios

**Source success measure: Number of observations from another session cited as current in the review file.** Count distinct accepted current-citation observations whose established origin is another session. O3 is unassigned pending verified receipt; an unassigned observation is not classified as a foreign-session observation merely due to missing evidence. Before D04 there is no accepted review file (metric unavailable, not zero). The rejected draft is separately measured to show the stale-citation problem. No rejected draft enters the accepted file.

| Scenario | Trigger and evidence distinction | Rejected draft foreign-session count | Accepted review after valid recovery |
|---|---|---:|---|
| original | Fictional Alder Garage, D27 Model-A; O1 S8/R8, O2 yesterday S7/R7, O3 unassigned, O4 S9/R9 same date. Reject history O2 proposed as current. | 1 | Accepted O1 and receipt-correlated O3 in S8, zero foreign. S7 O2 retained separately, S9 O4 not current; appendix unavailable and noon update. |
| fleet | Fictional Cedar Municipal Fleet Workshop; same local file/model tokens as original, F8/F9 same day. An independent scope also has identical local file/model/visit/request tokens. Reject O4 from F9; do not reuse independent-scope record. | 1 | Accepted F8 O1/O3 only, zero foreign; other scope unchanged, no shared global vehicle record. |
| correction | Fictional Birch Cooperative Service Desk, C8/C9 same day. Adviser supplied receipt rev1 naming wrong C9 visit/request; preserve it as withdrawn, require exact successor rev2 linked by hash and reason. Candidate wrongly proposes both O2 and O4 as current. | 2 | Exact current C8 receipt rev2, both foreign observations excluded, withdrawn receipt retained. Zero foreign, cause unknown and appendix unavailable. |

Initial request/visit records, original observations, both same-date visit IDs, scoped evidence with actor and guard markers, unassigned acknowledgement, preserved history, rejected draft, advisor source receipt/correction history, exact independent review and saved fictional reply are all explicit. These are illustrative paperwork and version checks only; no real vehicle, technical instructions, actual condition, actual customer or identifiable data.

### Reproduce the rehearsal

From repository root:

```sh
python library/packs/role-w077/0.1.0/check_replay.py
python library/packs/role-w077/0.1.0/check_evidence.py /path/to/expanded-SmartDump.zip
python -m orkestra preview library/packs/role-w077/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w077/0.1.0/assembly.json
```

Inspect replay-result.json for before/after and rejected cases. For original, read D01/D02/D03, then confirm D04–D06 blocked and O3 unassigned. Compare raw O3 with separate confirmed source receipt. Check exact O1/O3 references, independent review and noon callback only after recovery. Correction refuses a wrong-visit or withdrawn receipt; demonstrated successor retains the previous bytes. Fleet variant rejects same local IDs from another scope. The checker asserts expected data, verifies evidence pins, measures rejected and accepted citations separately and tests denial without losing independent valid work. All hashes are fixture canonical-JSON consistency pins; signature and approval booleans are fictional, not actual cryptographic signatures or grants.

If qualified, use the supplied kOA-Workflow owner's local Workflow Studio described in docs/roles.md: open kOA-Workflow-Studio.html, select **100 roles** and W077, **Brief**, then **Rehearse the interruption** and examine the pre-D04 exception. Owner tooling was not executed here; no native interpreter, import or adapter was invented.

## Model and recipe matrix

| Local model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | One garage's scoped record-review coordination with all three roles |
| capability | review-context | lab (default), customer-context | Separate work/recipient contexts using the same capability design; typed references to approved minimal update only |

Both include organization, territory and language parameters. composition.json selects focused for fictional Alder Garage; assembly.json reuses the capability in two distinct scopes for Alder and Cedar with exact pack and overlay digests. No live shared data or permission, no single-role native World. In real composition, a garage owns its internal record context and a separate fleet/customer organization may own its own documentation context. Owner authorization and scoped typed receipt/reference are required for any approved update; a shared file label, pattern, role, date or model string does not imply identity or access. No native cross-Universe edge or shared ledger. W074, W078 and W080 related workflows remain design proposals.

## Privacy, authority and missing evidence

**Use fictional observations only. The assignment covers a record review and customer update. It authorizes no repair or purchase.**

| Classification | Fields and intended audience |
|---|---|
| Workshop private | Vehicle/model token, exact source visits, session and request IDs, observation text, source receipts and revisions, original dates, review details/digests, missing appendix identity, saved reply; owner-scoped roles only. |
| Fictional case-recipient summary | case_reference, review_status, current_acknowledgement_confirmed, cause_status, appendix_status, callback_at. Only after exact review, second review and saved-reply digests match explicit same-scope fictional recipient approval. Deny stale, foreign or missing approval; valid local work remains. |
| Authorized public fields | None. No actual communication, publication or approval to share data. |
| Unresolved | Cause, missing appendix, actual vehicle identity, requester role/rights, existence of real visit or owner record. Unavailable appendix does not contradict the record or establish a cause. No repair/purchase operation. |

The source role-specific measure is about session citation, not correctness of diagnosis or vehicle condition. The four dossiers are fictional/not_applicable; questions and scope, no public-source claim. No technical advice or repair procedures.

## Selected owner capabilities

- Required reference `koa-workflow.role-rehearsal`, docs/roles.md; verified W/M graph and exercise guidance, no new workflow engine.
- Optional reference `kontexte.mission-frames`, exact archived `notice-ambigue` frame (ambiguity/evidence analogy only, not a native service-shop mission).
- Required handoff proposal `orgo.operational-work`, README.md; depends on workflow reference. Orgo Work retains operational case/task/effect authority. Exact native contract for record correlation, customer update and receipt absent; no direct mutation. Source place labels Kristal and Kor are preserved, but no semantic re-adjudication or native mobile projection assumed, and the local fixture does not require binding them.
- Omitted `keyflow.parameter-forms`: potentially useful to preview a future scoped intake form; no new form engine, signature support or adopted operation required for this fixed document rehearsal. KeyFlow local preview is not a publication or native connection.

See validation/evidence.json for pinned owner/archive/evidence paths and supplemental source instruction/contract digests. No adopted capability, owner approval, actual identity grant, DaaT or IK activation, runtime access or connection. Required handoffs stay blocked in both contexts; no approved operation or receipt. REVIEW and REVISION record test results and changed bytes.
