# E030 — Manufacturing enterprise, FakePlant-inspired

Candidate design only; all records and identifiers are fictional. This is administrative/documentary rehearsal, never machinery operation, technical safety clearance, actual assignment, contractual commitment, payroll or shipment. No native execution or authorization.

## Reusable work boundaries
| Model | Separate owner responsibility | Role workflow analogies | Dossier/scenario |
|---|---|---|---|
| production-operations | Production owns sample/batch observations; warehouse owns inventory isolation; quality owns disposition | W079 operator, W075 warehouse, W056 HR (minimal coverage category), W058 supervisor, W080 quality | Batch isolation / review-task acknowledgement |
| maintenance-coordination | Maintenance owns request/evidence; designated reviewer accepts review task, not equipment clearance | W077 mechanic (documentary analogy), W078 apprentice, W076 shipping, W058 supervisor | Exact request and stale acknowledgement |
| quality-review | Independent quality disposition, not project timeline or shipment owner | W080 inspector, W059 project manager, W076 shipping, W079 operator | Batch disposition and correction/refusal |
| sales-and-administration | Sales owns provisional commitment, procurement comparison, shipping exact acknowledgement | W050 small business owner, W060 procurement, W076 shipping, W080 quality | Separate shipment commitments |
| people-and-coverage | Supervisor coverage offer, incoming relief acceptance; HR and payroll retain their source records | W055 payroll, W058 supervisor, W056 HR, W079 operator | Coverage decision/acceptance |

The lean recipe binds production, quality and shipping/administration; default production; quality depends on production evidence and shipment proposal depends on quality disposition. Full recipe adds maintenance request references and coverage coordination. A small workshop can choose lean and use an independent maintenance contractor; any cross-Universe communication would require separately authorized versioned publication references, never a native edge. Organization, territory, language are parameters, not memberships; a multilingual variant needs owner-reviewed labels, never translation-based authority. Two assembly contexts (Alpha full and Beta lean) remain separate, no shared records.

## Source-native inspirations and role mapping

The version 1.0.1 FakePlant Universe is synthetic, a derived projection. Its 1.0.0 fp-electromecanique-informatique and fp-direction-management-hr Worlds are documentary candidates, not active production or HR authority. Their archived authorized-summary relation intentions inspire scoped references, not automatic reads. We do not copy the legacy six Worlds or migrate the data. The two read-only World locators and universe locator are pinned in source-verification.json. Workflow Codex W050, W055, W056, W058, W059, W060, W075–W080 are exact references. The role-pattern matrix maps all 29 local steps to exact upstream decisions and pattern IDs. Some source actors are supporting roles (e.g. W058/D03 relief sorter, W079/D04 content editor); the local mappings are design analogies only. Separate incoming/outgoing and independent reviewer instances must be owner-assigned. Candidate R contributions are ledger evidence only, not an imported pack or permission.

Kontexte index includes mecanisme-en-panne, colis-egare and tuteurs-temporaires, reusable educational analogies for documentary exception/coverage design, not a manufacturing native frame or operational safety process. The RoleFrame and mission-frame source separates collaboration, ambiguity and role responsibilities from permissions. Exact actual industry frame/adopted contract gaps require owner review.

## Capability and least privilege matrix
| Binding capability | Models | Need/mode and limitation |
|---|---|---|
| koa-workflow.role-rehearsal | all five | Required reference, exact role and pattern design |
| kontexte.mission-frames | all five | Optional reference, no replacement mission bank |
| orgo-worlds.operational-simulation | all five | Optional reference, synthetic only, no identity or operational authority |
| konfid.policy-binding | all five | Required unresolved handoff proposal, app-local enforcement |
| orgo.operational-work | all five | Required unresolved handoff proposal dependent on policy; Orgo owns Case/Task/effect |
| keyflow.parameter-forms | quality and people | Optional unresolved handoff proposal, local fictional preview only |
| levelupdiag-orgo.orgo-qualification | maintenance | Optional independent evidence reference only, not test or qualification |

Bindings contain exact catalogue IDs, paths, need/mode and local dependencies. Owner references establish no runtime connectivity. Proposal for a future receipt: issuing owner and instance/Universe/World, exact scoped work or source ref/version/digest, recipient and separate actor mandate, policy decision with expiry, acceptance/refusal, correlation and independent evidence; owner verification required. No real endpoint, token, grant, adopted profile or publication. Scope before filtering, suppress denied metadata. Private raw quality/technical evidence remains with assigned reviewers, personnel/payroll and procurement data in independent owner scopes. Data sharing is not implied by topology, role labels or acceptance.

## Mandatory rehearsal

Entry: separate BATCH-A/r1 failed and BATCH-B/r1 accepted, with separate SHIP-A and SHIP-B. SHIFT-A/r1 still assigned to outgoing-A; alternate relief-B is offered r2. MT-A has a stale request acknowledgement.

1. Production records exact A sample failure; warehouse isolates A, leaves B untouched. Quality review-task acceptance is not disposition.
2. Maintenance keeps MT-A on documentary hold until exact current review-task acknowledgement; cannot release quality.
3. Independent quality reviewer retains failing Q-A/r1 and accepted Q-B/r1. A successor A/r2 needs matching source and new independent quality acceptance.
4. Shipping checks both scopes separately: mandatory result SHIP-A held, SHIP-B candidate-ready with exact Q-B/r1 and matching shipping acknowledgement. Sales cannot override. A hold is not a factory-wide stop and B is not implicitly approved by A.
5. Incoming relief supervisor instance must explicitly accept exact SHIFT-A/r2, receiver and work reference under separate fixture policy before a reassignment proposal may be considered. If refused/stale/denied, outgoing remains accountable, no actual reassignment. Coverage does not clear quality.
Exit: one affected shipment held, one unaffected candidate shipment, one accepted alternate proposal, zero native effects; no dispatch or actual assignment. See rehearsal.json and rehearsal-results.json. All receipts fictional expectations, no actual owner calls. Independent Beta has no access.

### Replaying test vectors
Run each case independently. For each shipment, check policy, institution, named shipping receiver; denial/unknown yields unavailable with no metadata. Then compare batch-to-shipment pairing, exact current source/request/review/ack revisions, recomputed sorted compact JSON source SHA-256, pin and review/ack digests, qualified fixture reviewer and receiver, accepted source/review/ack states and no pending correction. Mismatch means held with no projection; pass gives shipment/batch/revision only. Evaluate each shipment independently. Correction preserves the r1 failing record and requires current re-review and acknowledgement for r2. For coverage check fixture policy/scope, exact offer digest and revisions, accepted named relief receiver different from outgoing and current assignment match. Otherwise hold (outgoing remains accountable) or unavailable without metadata. On accept, produce only a proposed receiving shift and explicitly leave actual assignment unchanged. No current assignment mutation, clinical, industrial or personnel effects.

Fixture cases were evaluated with a temporary local decision-table harness outside the delivered directory. Data inputs, exact outputs and manual evaluation rules are included; no executable payloads in the pack. Complete end-to-end checkpoint sequence is documentary; native owner execution is not tested.

## Source review and local adaptation

No public-source assertions: six original fictional dossier seeds, no actual regulations, safety procedures or business values. Snapshot date 2026-12-23; digest confirms source bytes, not permission, rights or current truth. Reference only, no underlying source files copied. Actual operating policies, product criteria, batch/shipment keys, reviewer mandate, employee privacy/consent, shift and payroll contracts, authority, local safety requirements, source freshness and redistribution rights must be independently confirmed. Unknown evidence is not proof of failure or pass.

## Reproduction
    python -m orkestra preview library/packs/env-enterprise-factory/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-enterprise-factory/0.1.0/assembly-request.json
    python -m orkestra assembly library/packs/env-enterprise-factory/0.1.0/assembly-reversed.json
    python -m orkestra assembly library/packs/env-enterprise-factory/0.1.0/assembly-bad-pin.json
    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
Bad pin deliberately rejected. Windows: set PYTHONUTF8=1. Both independent contexts block required handoffs and list optional unavailable paths. No native effect.
