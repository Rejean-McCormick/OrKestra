# E007 — Municipal resident services

Fictional municipal counter work base for request intake, service eligibility review, accessibility and public notices. Four independently scoped work/data boundaries; no application runtime or municipal authority.

## Model and dossier map

| Model | Roles | Dossiers | Work boundary |
|---|---|---|---|
| request-intake | Public service counter clerk (W036), Resident (W001) | request-ack, route-hold, historical-intake-feedback | One acknowledged r1 and one corrected r2; exactly one minimal r2 routing proposal to queue A, no contact details in the proposal. |
| service-eligibility-review | Public service counter clerk (W036), Customer service representative (W045) | criteria-review | One accepted or held route at exact r2 with a scoped criteria review; no real service decision or release of eligibility details. |
| resident-accessibility | Public transit rider (W008), IT support technician (W095) | accessible-route, historical-accessibility | One tested candidate plain-language/accessibility route and one acknowledgement of understanding; no inference about disability, eligibility or transport access. |
| public-notices | Public service counter clerk (W036), Records officer (W097) | response-review, historical-notice | At most one candidate public response for queue-A general service topic; no request ID, contact, attachments, eligibility or access preference. No publication. |

## Recipes and organization boundaries

- Lean starter: intake + eligibility review, default intake; reviewed route reference is required for review planning. No permission implied.
- Full environment: adds accessible response and public notice boundaries, default intake. Accessibility coordination uses only general information reference; public notice references a reviewed general topic and requires separate publication-owner acceptance.
- Variant: fictional municipality Alpha uses full composition for distinct counter, service desk, accessibility desk and communications group; independent municipality Beta selects lean recipe, language fr, with its own instance, membership, criteria, routing and policy. Language preference is not translation or authority.
- OrKestra owns only recipe and evidence design. Counter/case owner maintains contact and attachments; competent service owner maintains criteria and decisions; IT handles candidate format only; records officer reviews record integrity/privacy, not publication authority. Konnaxion owns its civic state, Orgo its cases where adopted, Kor owner-filtered presentation. Cross-Universe read requires a future separately authorized immutable publication reference, never a native edge.

## End-to-end fictional rehearsal

Entry: service-information request r1 is privately acknowledged. Resident supplies corrected district and evidence of three rather than two attachments. Clerk links r2 to r1, matches exact version and proposes a minimal route to queue A. Receiver explicitly acknowledges the r2 reference; if rejected, route held. Contact details, attachments, private acknowledgement, eligibility notes and preferred accessibility channel remain with their respective owners. The fixture does not create actual data access.

Eligibility desk: verify fictional c2 source and distinguish missing evidence from contradiction. Owner decision unresolved; only a review-ready candidate. Accessibility desk: candidate plain-language/offline equivalent a2, exact source parity and rider feedback; do not infer disability. Public-notice desk: exact accepted route revision, current criteria and accessible draft, reviewed scope, separate publication policy and separate acceptance. Corrected or withdrawn prior public draft remains historical only.

Exit: one accepted candidate route of category service-information with scope and revision; at most one minimal general-response-draft projection with scope, revision, topic, status. On route hold, no handoff or public data. On public hold, no public payload, count, identifier or metadata. Private feedback is routed to the case owner; no publication or actual effect.

Evidence checkpoints: private acknowledgement r1; correction r2 and three attachment references; destination acceptance; criteria check with explicit hold reason; accessibility parity and feedback; records review; proposed separate publication approval. An eventual receipt must pin owner/instance, scope, source version/digest, operation, correlation, independent policy and receipt status. No native contract proven.

Decision table: route iff both scopes are queue A, source/current revision equal r2 or r3, three attachments confirmed, acknowledgement, reviewed correction, current fixture allow and recipient acceptance. Public draft iff route accepted, current criteria and complete evidence, current accessibility source, same approved scope, current fixture allow and independent acceptance, no private fields requested. Any failing gate suppresses affected output. This is a scratch-only fictional evaluator, not a real policy or workflow engine. See rehearsal.json and rehearsal-results.json.

## Role and pattern mapping

Native decision IDs below are reference analogies only; actual local pattern choices are explicit per step in pack.json. No native role mandate inferred.

| Model | Source role | Source locator | Observed native decision/pattern IDs | Mapping |
|---|---|---|---|---|
| request-intake | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| request-intake | W001 — Resident | data/roles/W001.json | D01:M40, D02:M17, D03:M22, D04:M42, D05:M48, D06:M54 | analogy only |
| service-eligibility-review | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| service-eligibility-review | W045 — Customer service representative | data/roles/W045.json | D01:M04, D02:M11, D03:M38, D04:M23, D05:M25, D06:M52 | analogy only |
| resident-accessibility | W008 — Public transit rider | data/roles/W008.json | D01:M40, D02:M10, D03:M17, D04:M26, D05:M23 | analogy only |
| resident-accessibility | W095 — IT support technician | data/roles/W095.json | D01:M02, D02:M25, D03:M26, D04:M50, D05:M54, D06:M59 | analogy only |
| public-notices | W036 — Public service counter clerk | data/roles/W036.json | D01:M09, D02:M26, D03:M25, D04:M23, D05:M26, D06:M53 | analogy only |
| public-notices | W097 — Records officer | data/roles/W097.json | D01:M09, D02:M38, D03:M14, D04:M58, D05:M49, D06:M32 | analogy only |

World/dossier references: world:levis/levis-communications-citoyens, world:levis/levis-direction-generale. Kontexte frames and source Worlds are candidate reuse, not installed dependencies. Role labs R001, R008, R036, R045, R095, R097 may be considered after I001, never assumed now.

Kontexte universal RoleFrame and existing message-fragmente frame are candidate analogy for correction of incomplete communication; no verified native municipal mission mapping. Lévis World references are archival inspirations, not installed or approved. R001/R008/R036/R045/R095/R097 may be reused after I001 only.

## Model-to-capability binding matrix

| Model | Binding | Need | Mode | Capability |
|---|---|---|---|---|
| request-intake | request-intake-patterns | required | reference | koa-workflow.role-rehearsal |
| request-intake | request-intake-frames | optional | reference | kontexte.mission-frames |
| request-intake | request-intake-owner | required | handoff_proposal | keyflow.parameter-forms |
| request-intake | request-intake-optional | optional | handoff_proposal | konnaxion.civic-context |
| service-eligibility-review | service-eligibility-review-patterns | required | reference | koa-workflow.role-rehearsal |
| service-eligibility-review | service-eligibility-review-frames | optional | reference | kontexte.mission-frames |
| service-eligibility-review | service-eligibility-review-owner | required | handoff_proposal | orgo.operational-work |
| resident-accessibility | resident-accessibility-patterns | required | reference | koa-workflow.role-rehearsal |
| resident-accessibility | resident-accessibility-frames | optional | reference | kontexte.mission-frames |
| resident-accessibility | resident-accessibility-owner | optional | handoff_proposal | kor.mobile-projection |
| public-notices | public-notices-patterns | required | reference | koa-workflow.role-rehearsal |
| public-notices | public-notices-frames | optional | reference | kontexte.mission-frames |
| public-notices | public-notices-owner | required | handoff_proposal | kor.mobile-projection |
| request-intake | request-intake-policy | required | handoff_proposal | konfid.policy-binding |
| service-eligibility-review | service-eligibility-review-policy | required | handoff_proposal | konfid.policy-binding |
| public-notices | public-notices-policy | required | handoff_proposal | konfid.policy-binding |
| request-intake | request-intake-case | required | handoff_proposal | orgo.operational-work |
| public-notices | public-notices-civic | optional | handoff_proposal | konnaxion.civic-context |

| Capability | Evidence pointer | SHA-256 | Boundary |
|---|---|---|---|
| koa-workflow.role-rehearsal | kOA-Workflow_Code_snapshot.zip / docs/roles.md | d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6 | Native decision/pattern IDs; do not recreate Workflow Studio. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md | 71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854 | Reference existing frames; no replacement mission bank. |
| kontexte.mission-frames | Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md | e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9 | Reference existing frames; no replacement mission bank. |
| konnaxion.civic-context | Konnaxion_Code_snapshot.zip / README.md | a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a | No finalized civic decision or native state write. |
| keyflow.parameter-forms | KeyFlow_Code_snapshot.zip / README.md | 0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe | Local form preview; no independent form engine or implicit grants. |
| orgo.operational-work | Orgo_Code_snapshot.zip / README.md | 43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc | Orgo owns case/task/effect; no direct state write. |
| kor.mobile-projection | Kor_Code_snapshot.zip / README.md | e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f | Owner-filtered projection; no cross-tenant inbox. |
| konfid.policy-binding | Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md | c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825 | No universal app grants; app-local policy authoritative. |

KeyFlow specifies form structure and identifiers, not case authority; Orgo owns operational task/case effects; Konnaxion retains civic decisions; Konfid bridge transport is unresolved, local app policy authoritative; Kor is filtered projection, not publication authority. Workflow and Kontexte reference design patterns only. All handoffs are proposals; required blocked, optional unresolved; no native endpoints or adopted profiles.

## Public-source review and freshness

Four historical public-source candidates on official Lévis domain verified by opening municipal PDFs; dates/periods and specific scope recorded in source-review.json. Exact publication/effective dates are not established and remain null, not inferred from filename. Reference-only, no copied text, measurements or reuse license. No historical contact details, policy, service criteria or dates used as current instructions. For an actual jurisdiction, request current service directory and routing authority, eligibility criteria, privacy/retention and accessible channels, current publication/correction rules, document versions and rights. Distinguish historical context, missing evidence, owner approval and actual status.

## Reproduce from repository root

    python -m orkestra validate
    python -m orkestra preview library/packs/env-municipal-resident-services/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-municipal-resident-services/0.1.0/assembly-request.json
    python -m orkestra assembly library/packs/env-municipal-resident-services/0.1.0/assembly-reversed.json

See REVIEW.md and validation.json for actual check evidence.
