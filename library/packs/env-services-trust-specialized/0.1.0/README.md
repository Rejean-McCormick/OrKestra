# E040 — Justice, finance, insurance and property services

A reusable fictional design for documentation, request intake, evidence review, appointment coordination and version continuity. No legal, financial, insurance, real-estate, regulatory or judicial advice/decision; no real private record, person, mandate, institution or client appointment.

## Independent authority and model map

Role IDs are source analogies for local functions, not credentials or professional mandates. A bank, insurer, court, accounting firm, law office and property service each retain independent application instances, memberships and authorities. In fictional service office A, role analogies are adopted only as documentary review functions; they do not model actual cross-profession participation. Never import a bank, court, accounting or insurer client file into another provider. Court C is independently composed and has no edge to A or B. A real adoption must explicitly choose which local roles and scope apply; all owner rights unresolved.

| Model | Proposed local responsibilities / workflow analogies | Owner-local data never shared | Scoped dossier IDs and evidence |
|---|---|---|---|
| professional-intake | W098 intake and W100 scope reviewer; local task analogy only | request, contact preferences, identifiers or terms | work-record; INT-r2 |
| evidence-and-review | W039 document isolation/completeness, W099 source/revision review; no legal or claims decision | private documents, drafts, evidence and notes | work-record; EVD-r2 |
| client-coordination | W100 proposal and withdrawal, W098 separate recipient review and acknowledgment checks | appointment identity, address, contact and private calendar | work-record; VIS-r2 |
| record-continuity | W053 reconciliation, W054 second review of opaque version receipts; no accounting assessment | owner history, financial/legal records and audit details | work-record, exception-review; REC-r2 |
| judicial-record-review | W039 confined document submission and W040 documentary review analogy in independent court C | independent judicial records and local authority | independent-record; JC-r2 |

All six dossiers are fictional/not_applicable. Titles and questions in pack.json correspond to scope and distinct lifecycle checkpoint. A custody receipt demonstrates proposed document identity/integrity, not admissibility, content truth, permission, ownership, eligibility, professional advice or outcome.

## Recipes and variant

- lean-starter: provider intake + evidence review, default professional-intake. Documentary request and correction reference only; no visit or judicial role.
- full-environment: four service-office models, default professional-intake. Document review references exact intake; visit coordination references minimal evidence prerequisite and local intake scope; continuity references both independent statuses. No actual appointment or publication. Typed references/coordinates are local design topology, not native edges.
- independent-judicial-review: separate one-model fictional court context, default judicial-record-review, no relations. It is never selected by either service-office recipe.
- Variant: fictional provider B selects lean starter with independent scope/membership, own policies and French locale parameter. Locale does not imply translation authority or cross-scope identity. Assembly covers A/full, B/lean, C/judicial, each pinned independently.
- Potential Kontexte reuse: `message-fragmente` (incomplete message), `messagers-en-mouvement` (handoff acknowledgment), `horaires-contradictoires` (schedule conflict); educational frames only, no operating mission bank or real appointment semantics. Existing source World references below are inspirations, not dependencies.

## Mandatory fictional rehearsal — private document superseded and visit rescheduled

Entry: fictional service-office A, opaque CASE-A, intended fictional client A, private document d1 and visit v1 Day A. No actual document content, client IDs, contact, address or amount. A source owner issues a correction notice: d2 supersedes d1; visit v2 Day B is proposed, v1 withdrawn. Separate document/visit versions, custody and policy decisions remain independent.

| Checkpoint | Evidence / prerequisites | Exact candidate outcome |
|---|---|---|
| INT-r2 | source owner correction notice and local scope, independently reviewed intake | minimal routing receipt; no record content |
| EVD-r2 | d2 exact scope, object identity, version/digest and parent d1; custody and independent documentary review | only opaque review-confirmation revision 2 for intended authorized reader; d1 link remains unavailable |
| VIS-r2 | current EVD prerequisite reviewed by owner; separate visit policy, v2 exact reference and recipient exact-v2 acknowledgment | Day B confirmation only after separate receipt; v1 withdrawn; no booking effect |
| REC-r2 | independent review of d2/v2 identities, lifecycle and permission | current recipient confirmations only; old history owner-local; no metadata for denied items |
| JC-r2 | separate illustrative JC-1 to JC-2 in court C | independent candidate documentary review or hold, unrelated to service scopes |

The eligible reader sees two confirmation records (reviewed document v2 and acknowledged visit v2 Day B), not a private dossier or public client record. If document visibility is denied while owner prerequisite review is complete and visit independently authorized, only Day B is visible. If custody/review is absent, neither document confirmation nor dependent visit confirmation is produced. Missing or stale visit acknowledgment leaves the document confirmation independently reviewable. Superseded d1/v1 links never resolve to current objects, even when successors are held; no denied title, count, existence hint or client facts. A later correction d3/v3 Day C requires independent exact-version reviews and explicit newly acknowledged visit; d2/v2 are then withdrawn from reader projections. The independent court is never visible to service subject A. Zero effects or public/private source disclosure. The reference/receipt checks are local fixture design, not actual authorization service.

In a real application owner-specific withdrawal, cache invalidation, expiry, history retention, new grants and receipt correlation must be qualified separately. Role labels cannot grant access. Preserve permitted local history, do not erase records or auto-restore stale links. No native release, notification, schedule creation, legal review, transaction, claim or insurance result.

## Role and pattern mapping
Native source IDs are consulted as analogies. Local scenario DAGs use M01 capture, M03 scope, M41 isolation, M38 source verification, M10 capacity proposal, M07 consent, M26 acknowledgement, M23 matching and M33 second review as applicable; the exact local pattern IDs appear in pack.json. These are fresh local design scenarios, not verbatim native workflow runs.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| professional-intake | W098 — Bank customer adviser | data/roles/W098.json | D01:M01, D02:M04, D03:M07, D04:M19, D05:M32, D06:M26 | analogy only |
| professional-intake | W100 — Real estate broker | data/roles/W100.json | D01:M39, D02:M17, D03:M18, D04:M07, D05:M49, D06:M37 | analogy only |
| evidence-and-review | W039 — Lawyer | data/roles/W039.json | D01:M41, D02:M38, D03:M09, D04:M30, D05:M07, D06:M35, D07:M53 | analogy only |
| evidence-and-review | W099 — Insurance claims adjuster | data/roles/W099.json | D01:M40, D02:M38, D03:M52, D04:M42, D05:M32, D06:M53 | analogy only |
| record-continuity | W053 — Bookkeeper | data/roles/W053.json | D01:M04, D02:M17, D03:M38, D04:M23, D05:M33, D06:M41 | analogy only |
| record-continuity | W054 — Accountant | data/roles/W054.json | D01:M16, D02:M38, D03:M17, D04:M23, D05:M56, D06:M33 | analogy only |
| judicial-record-review | W040 — Judge | data/roles/W040.json | D01:M04, D02:M10, D03:M09, D04:M35, D05:M47, D06:M48, D07:M32 | analogy only |
| client-coordination | W098 — Bank customer adviser | data/roles/W098.json | D01:M01, D02:M04, D03:M07, D04:M19, D05:M32, D06:M26 | analogy only |

| client-coordination | W100 — Real estate broker | data/roles/W100.json | D01:M39, D02:M17, D03:M18, D04:M07, D05:M49, D06:M37 | analogy only |
| judicial-record-review | W039 — Lawyer | data/roles/W039.json | D01:M41, D02:M38, D03:M09, D04:M30, D05:M07, D06:M35, D07:M53 | analogy only |

World/dossier references: world:konvergence-koali/desjardins, world:levis/levis-affaires-juridiques-greffe, world:levis/levis-approvisionnement-immobilier. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R039, R040, R053, R054, R098, R099, R100 may be considered after I001, never assumed now.

## Model-to-capability matrix

| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| professional-intake | professional-intake-patterns | required | reference | koa-workflow.role-rehearsal |
| professional-intake | professional-intake-frames | optional | reference | kontexte.mission-frames |
| professional-intake | professional-intake-owner | required | handoff_proposal | keyflow.parameter-forms |
| professional-intake | professional-intake-optional | optional | handoff_proposal | orgo.operational-work |
| evidence-and-review | evidence-and-review-patterns | required | reference | koa-workflow.role-rehearsal |
| evidence-and-review | evidence-and-review-frames | optional | reference | kontexte.mission-frames |
| evidence-and-review | evidence-and-review-owner | required | handoff_proposal | mediatheque.evidence-custody |
| client-coordination | client-coordination-patterns | required | reference | koa-workflow.role-rehearsal |
| client-coordination | client-coordination-frames | optional | reference | kontexte.mission-frames |
| client-coordination | client-coordination-owner | required | handoff_proposal | orgo.operational-work |
| record-continuity | record-continuity-patterns | required | reference | koa-workflow.role-rehearsal |
| record-continuity | record-continuity-frames | optional | reference | kontexte.mission-frames |
| record-continuity | record-continuity-owner | optional | handoff_proposal | mediatheque.evidence-custody |
| professional-intake | professional-intake-policy | required | handoff_proposal | konfid.policy-binding |
| evidence-and-review | evidence-and-review-discovery | optional | handoff_proposal | skope.source-discovery |
| record-continuity | record-continuity-policy | required | handoff_proposal | konfid.policy-binding |
| judicial-record-review | judicial-record-review-patterns | required | reference | koa-workflow.role-rehearsal |
| judicial-record-review | judicial-record-review-frames | optional | reference | kontexte.mission-frames |
| judicial-record-review | judicial-record-review-custody | required | handoff_proposal | mediatheque.evidence-custody |
| judicial-record-review | judicial-record-review-policy | required | handoff_proposal | konfid.policy-binding |

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| mediatheque.evidence-custody | Mediatheque_Code_snapshot.zip / README.md | 985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990 | Accepted source/snapshot custody and receipts; not knowledge authority. |
| skope.source-discovery | Skope_Code_snapshot.zip / README.md | 93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d | Source acquisition candidates only; no unsanctioned scans. |

## Provenance, rights and native owner gaps

The local form proposal references KeyFlow 0.1.0 README's declarative form preview and experimental implementation status; it cannot collect real applications, operate an independent form engine or grant any right. Konfid branch 08 notes `SPEC_DECISION_REQUIRED`, incompatible observed Konfid and kOA native policy envelopes, and no production transport adoption. Do not invent an adapter or convert fixture decisions into real grants. Orgo owns organization-scoped cases/tasks/authorization, not calendar/regulated decisions and no direct state mutation. Mediatheque maintains source custody within each distinct instance, not documentary truth; Skope optional source discovery requires separate authorization and no automatic scanning. Exact evidence locators, capability IDs and raw hashes above are design references only. No network or native connection.

A proposed future receipt needs exact owner instance, Universe/World/release, publication/object identity and version/digest, actor and recipient, tenant, action, purpose, separate owner-local policy and review decision, expiry, revocation, correlation, idempotency and rejection semantics. Fail closed if unsupported; no retry or assumption of unknown effects. Cross-Universe reads could only use a separate future authorized publication reference. No native links, central identity registry, shared business state, implicit grants or canonical publication. No private history, identifying data, document title/content, client names, financial values, legal evidence, addresses or contact details should appear in a denied projection.

Actual professional titles/mandates, identity, case classification, appointment policy, client consent, legal and financial rules, source retention, jurisdiction, rights, exact owner contract and current factual status require local owner confirmation. No public-source candidates selected (optional in E040): all examples are deliberately symbolic/fictional. Source-byte hashes verify identity only, no license grant. No owner content copied. Do not derive operational advice from archival references.

## Reproduce

From repository root run `python -m orkestra validate`, `python -m unittest discover -s tests -v`, `node --test tests/launchpad.test.js`; verify both index sources with the expanded SmartDump using the root README's tools. PATH below is this reserved directory.

- `python -m orkestra preview PATH/composition-request.json`.
- `python -m orkestra assembly PATH/assembly-request.json` and assembly-reversed.json; outputs identical, independent A/B/C scopes remain blocked, required vs optional paths explicit.
- `python -m orkestra view PATH/view-current.json`: current v2/d2 confirmations; view-stale.json and view-successor-held.json: empty; view-denied.json: empty; view-wrong-subject.json: empty; view-visit-only.json: independent v2 visit confirmation; view-corrected.json: v3/d3 only. These are existing offline fixture semantics, not production access checks.
- Review rehearsal.json and rehearsal-results.json: 23 full-input documentary assertions evaluated with a temporary local data checker using ordered documented rules, compact sorted-key UTF-8 fixture digest and exact current references. The checker is not a delivered runtime. No native owner workflow replay occurred.

