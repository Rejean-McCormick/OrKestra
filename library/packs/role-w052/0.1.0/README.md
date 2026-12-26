# R052 — Office receptionist: A visitor without a host

**role-w052@0.1.0 | Revised candidate design only | Fictional offline proof rehearsal**

## Capability and accountability

A front desk privately matches a booked exhibition delivery, finds a permitted alternate if the host is absent, reads back the presented inventory, holds ambiguous or mismatched items, and rehearses delivery of a minimal receipt and a separate internal custody reference. The reception, custody and host responsibilities belong to a coherent working context, not a native World per role. OrKestra composes this design and evidence; it does not run a calendar, collection inventory, policy engine, notification service or workflow runtime.

| Actor | Sees / receives | Owns or proposes in rehearsal | Handoff / recipient |
|---|---|---|---|
| Office receptionist | Private appointment, expected exhibition and count, permitted alternate acceptance and visitor-confirmed inventory; later the accepted custody result | Checks appointment privately, requests alternate, recounts with visitor, proposes visitor receipt and private host notice; does not sign collection custody | Verified list to collections assistant; minimal copy to visitor; internal reference to expected host |
| Collections assistant | Scoped appointment and presented list, discrepancies, alternate evidence and corrected inventory | Explicit fictional acceptance of matching packages; holds mismatched items, documents return and a separate agreed appointment; signs fictional custody proof | Dated custody record to receptionist and private collection context |
| Visitor | Their own appointment and presented packages; receipt and any separately agreed appointment | Confirms count, receives returned package, confirms any corrected attribution or separate appointment | Confirmation to receptionist/assistant; receives minimal receipt only |
| Curator | Expected host; internal reference and matching accepted items via reviewed scoped resolution | No D01–D05 decision assigned to curator; recipient locates accepted prints through the collection owner; host absence does not grant replacement authority | Receives internal reference, not visitor-public copy |

W052 directly names the receptionist and collections assistant decision actors, and describes visitor and curator contributions/recipients. Only office receptionist is the focal lead W052 role. No exact lead-role workflow for collections assistant or curator appears among the 100 lead roles. W076 (Shipping and receiving clerk; checked item counts and receipt, D05/M23 and D06/M53) is a receiving analogy; W072 (Delivery courier; documented custody and signed dated receipt, D06/M53 receiver) is a visitor/delivery analogy, not a claim all visitors are couriers. W097 (Records officer; restricted records and approved reader view) is an analogy for curator custody/reference visibility, not a curator mandate. All three are independently verified source references; the exact collection context must be reviewed. No new native W IDs or permissions have been invented. The original host, visitor and alternate IDs in the fixture are explicitly fictitious.

## Source-to-local mapping

W052 source: `kOA-Workflow_Code_snapshot.zip/data/roles/W052.json`, SHA-256 `f78e5d3fa66f57ecee2de1136c10963906ead197b37a4e0f64aa9f92ed6a82d8`. Decision IDs and station descriptions below are source references, not native task IDs or API names.

| Source decision | Pattern | Actor | Local step / structured proof | Source guard | Prerequisites |
|---|---|---|---|---|---|
| D01 | M04 | Office receptionist | step-01: exact visit, appointment, delivery/exhibition and private match | true: reviewed fictional match | none |
| D02 | M11 | Office receptionist | step-02: named designated alternate explicitly accepts, permission fixture scope/window | false; accepted evidence still required | D01 |
| D03 | M37 | Office receptionist | step-03: visitor-confirmed presented inventory/count, version and time | false | D02 |
| D04 | M36 | Collections assistant | step-04: corrected package list, signed fictional dated custody receipt, reference, reviewed receiver | true: exact accepted items, revision and valid alternate evidence | D03 |
| D05 | M53 | Office receptionist | step-05: minimal visitor copy issued, internal notice, reviewed host resolution | true: explicit matching recipient and receipt proof | D04 |
| R1 before D04 | M02 | Collections assistant | interruption.recovery_evidence: corrected list, returned-item acknowledgment and separate appointment in original | reviewed recovery before receipt | D03 |

The original interruption is a package labeled for another exhibition; return it to the visitor and agree on a separate appointment. The original decision graph is linear, with no independent sibling step invented. D01–D03 remain historical completed proofs while D04/D05 are held; the correction additionally revokes the original alternate's authority and requires new explicit evidence before custody. Historical D02 completion is not current permission.

**Original success measure: Minutes the visitor waits for an authorized person to receive the prints.** Compute the fixture's D04 receipt minute minus arrival minute, only once the exact fictional permission, corrected custody record and guard pass. Before receipt the final measure is unavailable, not zero. The fixture also records elapsed time at the hold. D05 copy/notice time is not substituted for the receiving time.

## Three fictional rehearsals

All dates (2040), minutes since midnight, identifiers, packages, and permission/acceptance records are synthetic. No real delivery or contact information is used.

| Scenario | Trigger and recovery | Scope | At hold / completed wait | Accepted / returned |
|---|---|---|---|---|
| original | Gallery visitor arrives at 09:00 with three prints; two match and one is for another exhibition. At 09:08 hold, return mismatched ID with visitor acknowledgment and separate agreed appointment; permitted assistant receives two at 09:13. | fiction-a | 8 min elapsed / 13 min | 2 / 1 |
| transfer | Municipal archive donation: arrives at 10:00 with two wrapped reproductions; second label is unreadable, not proven wrong. At 10:07 hold, obtain exact donor reference, confirm attribution privately and correct the list with visitor; receives both at 10:12. | fiction-b | 7 min elapsed / 12 min | 2 / 0 |
| correction | University print collection: arrives at 13:00, both prints match; first alternate accepted but permission is withdrawn at 13:07. Preserve appointment and inventory; explicitly reviewed new backup designation/acceptance at 13:12 before custody at 13:15. | fiction-c | 7 min elapsed / 15 min | 2 / 0 |

Variant 1 tests unavailable attribution, not contradiction or wrong destination; variant 2 tests revoked alternate evidence, not item mismatch. Each uses W052's route as a local analogy, no newly asserted native workflow. Raw records show full inventory partitioning, corrected version, return acknowledgement or review proof, date/time, receiver, signed synthetic receipt and internal custody reference. No real signature or authorization is represented. The visitor gets a receipt only when D05 passes; an unresolved D04 prevents a false handover; an unresolved D05 withholds the copy even if the fictional receiving measure is known.

## Reproduce and inspect

From the repository root:
```sh
python library/packs/role-w052/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w052/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w052/0.1.0/assembly.json
```

Each `replay.json` scenario contains independent initial state, 5 proof envelopes, the interruption and expected outcomes. `check_fixture(f)` verifies the held case; `check_fixture(f, recovered=True)` verifies the revised evidence. It never runs a native workflow or performs a handover. Negative subtests prevent wrong appointment/visit/scope/actor/version, invalid permission, duplicate/missing packages, unagreed return appointment, unverified donor attribution, withdrawn or silently replaced alternate, unsigned or out-of-window receipt, private field injection, revoked/wrong recipient and incorrect custody notice.

Owner-native rehearsal, if authorized: captured `kOA-Workflow/docs/contract.md` and `docs/studio.md` describe the standalone `kOA-Workflow-Studio.html`. Open it offline in an approved owner workspace, select **100 roles**, find W052, inspect **Brief**, rehearse normal route, then **Rehearse the interruption** (R1 before D04), and use **History** to inspect retained checkpoints. Our fictional records are not native session imports; native tooling was inspected in source documentation, not executed.

## Recipe and reuse boundaries

| Model | Recipe | Candidate world keys | Boundaries |
|---|---|---|---|
| capability | focused | lab (default) | Coherent front-desk/collections/host work context with minimal visitor projection |
| capability | review-context | lab (default), review | When distinct lifecycle/authorization warrants independent receipt review, reference owner-authorized receipt only, never replicate custody or private roster data |

Both use organization, territory and language parameters. The assembly fixture reuses exact design bytes in unrelated fiction-a and fiction-b organizations, with distinct scope and world keys. No cross-Universe data edge, shared account or inherited authority. The second model instance is design reuse only, not an instruction to copy active records. For a deployed environment first consult the collection and front-desk application owners; choose an actual additional World only if independent authority/lifecycle needs one. A future reviewed environment may combine this role with R076 receiving, R072 delivery, R097 records access, or R051 administrative assistant (appointment/coordination analogy only). These are prospective library references, not imported packs, native dependencies or evidence of prior admission.

## Receipt privacy and authorization boundaries

| Private work-context fields | Visitor-specific approved candidate |
|---|---|
| Appointment match/contact info; host identity, staff schedule, absence reason and alternate permissions | Opaque receipt ID, fictional date and receipt minute |
| Internal package references, mismatched exhibit details, separate appointment record, storage location and custody reference | Number of packages received and returned, received status |
| Internal custody record, recipient identity and curator-resolution evidence | None; internal notice only, scoped to original host and exact custody reference |

The source mandates private appointment confirmation and forbids staff schedules, absence reasons and storage locations on visitor copy. Candidate receipt is an exact allowlist; no raw records are returned from validation. A visitor-specific reviewed unrevoked fictional recipient fixture is **not** a real grant. The host-reference resolution fixture must match exact accepted IDs and scoped recipient; only its success indicator is returned, not the reference itself. No public release is authorized. Actual authentication, source policy, publication rights, revocation, access expiry, record custody and safe retention remain with their owners. The fixture checker cannot protect raw files from someone already authorized to read the repository; never use real personal data here.

## Owner selection and design references

- **kOA-Workflow** `koa-workflow.role-rehearsal`: required design reference to W052/W076/W072/W097 and defined M patterns; no duplicate Studio.
- **Kontexte** `kontexte.mission-frames`: optional existing neutral frame `colis-egare` (misplaced parcel) from the pinned index; design analogy, not the same mission or an adopted runtime.
- **Orgo** `orgo.operational-work`: required handoff proposal; owner governs Cases, Tasks, business authorization and effects. Source station descriptions do not prove adopted appointment, host directory, custody, receipt or message endpoints. Native operation, profile/mode, policy, receipt and independent qualification are unresolved.
- **Konfid** `konfid.policy-binding`: optional documentary reference because alternate authority/revocation and recipient scope matter. The pinned Branch 08 document reports incompatible raw policy envelopes and a production transport decision required. No policy bridge called, no identity inferred, no app-local enforcement bypassed, no universal grant. This is not a dependency for the local proof or an adopted contract.
- KeyFlow local preview could support future reviewed form design, but no reusable form contract or form engine is needed to test a single handover; not selected, no publication.

All binds are design references/proposals only. No DaaT or IK connection assumed. Both required owner handoffs remain unresolved at assembly; no grant or native effect. See REVIEW.md and changes.json for exact evidence, validation and immutable-version handoff.
