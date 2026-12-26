# E035 — Digital technology and knowledge infrastructure

**Review candidate 0.1.0.** A functional, offline, four-model composition foundation for a fictional technical services organization. The model, local recipe references, scoped rehearsal and evidence ledger may be adapted; these are not installed Worlds or actual owner operations. OrKestra owns only composition plans and evidence.

## Models, roles, ownership and dossiers

| Model | Responsible roles / work ownership | Inputs and expected scoped output | Dossier seeds |
|---|---|---|---|
| service-desk | IT support technician (W095), team supervisor (W058); service desk owns the one ticket and shift coverage | Original sample symptom, exact queue identity, accepted handoff; redacted same-ticket reference | ticket-continuity |
| software-projects | Software developer (W094), project manager (W059); project owner owns saved build and review decisions | Exact build and approved review criteria, separate accepted evidence reference, affected review reopened and explicitly re-reviewed | release-review |
| data-evidence-stewardship | Data analyst (W096), records officer (W097); evidence custodian owns originals and finding dispositions | Restricted source rows, exact lineage and duplicate recount, withdrawal and correction candidates, no raw log export | source-log, finding-history |
| service-operations | IT support technician (W095), team supervisor (W058), software developer (W094); operations owns instance checklist and service plans | Exact service scope, independent continuity observation, scoped planning acknowledgement, owner release admission still blocked | service-continuity, exception-review |

Six fictional dossier seeds include scope, source workflow/pattern questions and no fabricated real data. Archive evidence and decisions remain in their own work context. Actual evidence owners, task assignment authority, membership, cloud tenant/service identity, project owner, release criteria, source schema/issuer/freshness, policy, retention, and receipts require owner confirmation. Team supervision, development, support and review titles do not grant privileges. This lab's fixed synthetic identities are not default production memberships. The service desk and operations may belong to distinct departments; custody may be independently restricted even inside one organization.

## Source-to-local role/pattern coverage

Source-native W/M IDs are verified; local IDs are new design analogies, not upstream executable decisions. Guarded source steps retain their conceptual acceptance boundaries, with local proof and exception documented in pack.json.

| Role/workflow | Selected native decisions and patterns | Local steps / adaptation |
|---|---|---|
| W095 IT support technician, The help ticket changed desks | D01/M02 (classify; service desk agent), D02/M25 (transfer; service desk agent), D03/M26 (accept; technician), D05/M54 (outcome), D06/M59 (close), exception M04 (same display label) | service-desk classify, transfer, accept; operations inventory and handoff. Source actor allocations are analogies: local supervisor receives shift handoff, not claimed to be source service desk agent or technician. |
| W058 Team supervisor, One absence before the parcel rush | D01/M17 (coverage), D06/M27 (takeover; incoming supervisor) | service-desk capacity and handover; service-operations continuity check. Incoming-supervisor exact W identity unresolved; use local named role by fixture review only. No absence reason travels. |
| W094 Software developer, The filter that forgot page two | D01/M31 (resume), D02/M08 (criteria; product lead), D04/M42 (correct), D05/M32 (reviewer), D06/M58 (preserve) | software pin-build, criteria, independent-test, resubmit; local project manager's criteria/second review is a functional analogy, not native product lead/reviewer authority. |
| W059 Project manager, A week lost on the gallery wall | D01/M04 (identify dependencies), D04/M29 (coordinate), D05/M07 (confirm), D06/M48 (current plan) | software review dependency and explicit acknowledgement, no publishing; analogous use of independent review acceptance, M33 second-review pattern verified separately. |
| W096 Data analyst, The bus run counted twice | D01/M03 (scope), D02/M38 (source; depot clerk), D03/M22 (document; relief dispatcher), D04/M23 (match), D05/M21 (count), D06/M36 (accept; planner) | evidence scope, recount, correct; diagnostic events not boardings, actual unique event count 2 of 3 rows; no claim of native workflow conversion. |
| W097 Records officer, Two files called final | D01/M09 (assemble), D03/M14 (visibility; archive administrator), D04/M58 (preserve), exception M51 (old link withdrawn by archive administrator) | evidence custody, privacy, withdraw; local records officer's synthetic withdrawal/custody role requires separate custodian mandate. No native grant or publication. |

Additional patterns M39 (hold), M33 (second review), M13 (prerequisites) and M42 (correct/resubmit) are verified in the same frozen pattern registry. The three inspiration references are preserved: kristal-farms is a simulation/research portfolio, not a supplier contract; konvergence-koali/tech-development is an advisory technical workshop; levis/levis-ti-transformation is a municipal seed/projection baseline, not an actual service directory. They motivate service coordination and review boundaries, not copying an entire Universe. Kontexte's notice-ambigue is an existing frame (analogy for intake ambiguity); no verified exact frame adoption or translation authority. Role labs R058/R059/R094/R095/R096/R097 are reuse candidates only after I001 and exact maintainer-reviewed pins, not imports or required installed dependencies.

## Recipes and adaptation

| Recipe | Models and default | Scope-local relations |
|---|---|---|
| lean-starter | service-desk (default) + software-projects | Software refers to a proposed exact ticket receipt, not underlying record access. Evidence and operations unselected: no external finding may be treated as qualified. |
| full-environment | all four; service-desk default | Software refers to desk and evidence disposition; operations refers to software status. Typed references only, with separate owner authorization for any actual publication/transfer. |

Parameters organization, territory, language select an independent local plan. Assembly A is the fictional full organization, B an unrelated smaller support/software organization (French locale request only, no translation of IDs/data). B can adapt the same two models without inheriting A's queue, service instance, records, provider membership, data or receipts. No native cross-Universe edge. If a real cross-Universe recipient needs data, the owner must publish a separately authorized versioned projection and independently resolve its permissions; no direct source access.

## Scenario checkpoints

| Scenario | Entry, exception and scope-specific recovery | Exit and measurable result |
|---|---|---|
| ticket-handoff | Classify original sample, independently record coverage, propose transfer. Same display label in B is wrong queue; match exact queue, scope and ticket revision. | One original F-TICKET-1, one accepted fictional destination, zero requester repetitions; no support note or credentials in handoff. |
| release-review | Pin B7 and criteria; independent documentation test closed. Finding r1 withdrawal invalidates its dependent review; cached r1 rejected; separate r3 proof and review required. | Exactly one reopened release-review, documentation test unchanged. Only actual new fixture acceptance closes the affected review against new revision. |
| evidence-correction | Three synthetic rows repeat F-EVENT-A; independently retain immutable raw source and test visibility. Wrong source scope/version or pin blocks. | Count two distinct events, one duplicate; retain r1/r2/r3; issue redacted withdrawal and then reviewed correction. |
| continuity-hold | Identify instance, independent continuity checklist, scoped proposed reference. B has same service ID but wrong scope; deny it. | Independent continuity check stays closed, exact planning receipt accepted only within A, platform activation remains blocked. |

Run from root after maintainer inspection of the Python checker:

    python library/packs/env-enterprise-digital/0.1.0/check_replay.py
    python -m orkestra preview library/packs/env-enterprise-digital/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-enterprise-digital/0.1.0/assembly-request.json

The checker executes bounded in-memory fictional operations with Python 3.11+ standard library; no owner adapter, store, execution or production policy. It tests a real duplicate recount, hash pins and an exact review dependency. The state initially has F-FINDING-1 r1 accepted at 3 events, with release-review referencing its exact hash and documentation/continuity tests independent. Original raw log hashes and build pin are retained. Owner-local fictional withdrawal r2 does **not** change a recipient's review until its exact receipt is independently accepted; then release-review alone reopens. Replaying that receipt changes nothing. r3 correction based on exact verified rows remains a candidate; even that does not close the review before a separate recipient re-review. At r3 final disposition, all three reviews are closed; independent rows and other context have not changed.

## Privacy and receipt contract proposal

Owner-local restricted raw logs, private diagnostic text, tenant IDs, ticket notes, source pins, and unreviewed originals never appear in the candidate handoff. A permitted fictional route has exact source/target work models, scope, reference, version, target ID, projection digest and simulation flags. Redacted finding disposition includes scoped ID, status, count where present, build digest and prior **redacted finding** hash (not raw log hash). A ticket reference carries only fixture symptom and ID/version/scope; real deployments must separately minimize even symptoms. Service reference is status-only, never platform authorization. Wrong scope, label instead of fixed fixture identity, denied permission, stale revision, wrong target/instance, injected private field or modified digest receives the same generic denial as unavailable, never a private title, count, raw log or existence hint. Rejected state transition attempts do not mutate the original. Native permission granted and native effect are always false; a simulated accepted receipt is not an owner's acceptance.

Future integration requires exact adopted owner operation/version/digest, source/recipient instance and data scope, bilateral approval, owner-local authorization, source evidence freshness, expected receipt verification and correlation, and unknown-effect/expiry/idempotency policy. No receipt here is a real owner contract. Orgo owns actual task assignment; Workflow owns actual rehearsal design; Konfid and each app authorize. Native platform admission, actual audit observations and agent run lifecycle remain respective owner responsibilities. No independent execution or universal bus.

## Model-to-capability matrix

| Model | Capability | Need / mode | Local dependencies |
|---|---|---|---|
| service-desk | koa-workflow.role-rehearsal | required / reference | none |
| service-desk | konfid.policy-binding | required / reference | none |
| software-projects | koa-workflow.role-rehearsal | required / reference | none |
| software-projects | konfid.policy-binding | required / reference | none |
| data-evidence-stewardship | koa-workflow.role-rehearsal | required / reference | none |
| data-evidence-stewardship | konfid.policy-binding | required / reference | none |
| service-operations | koa-workflow.role-rehearsal | required / reference | none |
| service-operations | konfid.policy-binding | required / reference | none |
| service-desk | kontexte.mission-frames | optional / reference | service-desk-patterns |
| service-desk | konductor.agent-run | optional / handoff_proposal | service-desk-patterns, service-desk-policy |
| software-projects | konductor.agent-run | optional / handoff_proposal | software-projects-patterns, software-projects-policy |
| data-evidence-stewardship | koa-audit.private-audit | required / handoff_proposal | data-evidence-stewardship-patterns, data-evidence-stewardship-policy |
| data-evidence-stewardship | katalyse.research-return | optional / handoff_proposal | data-evidence-stewardship-patterns, data-evidence-stewardship-policy |
| service-operations | koa-linux-koali.platform-admission | required / handoff_proposal | service-operations-patterns, service-operations-policy |
| service-operations | konductor.agent-run | optional / handoff_proposal | service-operations-patterns, service-operations-policy |
| service-desk | konfid.policy-binding | required / handoff_proposal | service-desk-patterns, service-desk-policy |

Required ticket permission handoff is blocked in both contexts; the full context also requires native private-audit and platform-admission review. Optional agent and authorized research handoff proposals remain unavailable; neither is needed to run this offline rehearsal. No Konductor run is required for manual support. Interaction Kernel omitted because no exact bilateral adoption/TCK qualification for this exchange; no universal bus. kOA-Graph omitted because public architecture projection cannot confer runtime owner authority or expose private audit findings. All native owner contracts unresolved. See REVIEW.md for source pins and observed evidence.
