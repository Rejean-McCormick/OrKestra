# E038 — Healthcare and community care coordination

Candidate, fictional, nonclinical. No actual person, appointment, clinical observation, medication, diagnosis, treatment, authorization or deployment. This is a design-time work base, not an owner runtime or clinical system.

## Work boundaries and reusable composition

| Model | Owner-local authority | Roles (workflow references; not mandates) | Scenario and dossier seeds |
|---|---|---|---|
| access-and-reception | Scheduling desk and referring office each own their local source; participant chooses consent/channel | W026 reception, W007 participant, W022 referring physician | Exact booking correction, callback responsibility |
| team-handoff | Outgoing desk accountable until designated incoming desk accepts; roster owner separate | W021 nurse (outgoing/incoming instances), W025 administrator, W023 specialist, W022 referring physician | Corrected routing cover, accepted handoff, refusal/exception |
| accessibility-and-interpreter | Route desk owns logistical facts; participant chooses format, independent language reviewer checks derived message | W030 interpreter/reviewer instances, W028 scope liaison, W024 orderly, W007 participant | Stale directions, independent review and readback |
| community-support | Local liaison, host/participant and assigned support worker retain distinct responsibilities; pharmacy owner controls reminder metadata | W003 caregiver, W029 home-support worker, W027 pharmacist, W007 participant, W028 liaison | Missed visit replacement, consent, reminder correction |

The lean starter uses reception and team handoff (default reception), appropriate for a small practice. The full recipe uses all four with explicit depends_on, references and coordinates edges inside one hypothetical institution. A rural practice can choose lean plus a separately organized community partner; do not add a native edge to the partner Universe. An authorized versioned publication reference, separately reviewed recipient, local identity, scope and permission would be needed. Organization, territory, language are parameters, not memberships or authority. A bilingual variant selects an owner-supported language and accessible format after review; never treat translations as grants. No sibling packs are installed or required.

## Source mapping

The frozen Workflow Codex roles W003, W007 and W021–W030 are design sources. Every local step lists a real pattern ID and the exact corresponding workflow decision in role-pattern-matrix.json. The source actor may be a supporting actor rather than the local focal role (for example W028/D02 resident consent or W030/D05 language reviewer). These are explicitly analogies; separate instances or accountable human owner assignments must be reviewed. No role mandate or native mapping is asserted. The twelve R candidates appear in the consolidation ledger as received, not admitted. Reuse after I001 only.

The observed ksm-hospital-ops World (logistics, language, rescheduling) and ksm-health-continuity World (continuity, not clinical reasoning in this pack) are candidate inspirations. W021 composition input shows outgoing ownership retained until acceptance of exact version. Kontexte frame index includes maquette-accessible and accueil-nouveaux; the universal RoleFrame/Mission frame separates identity, actions, resources, collaboration and permission. Those are educational analogies; a care-specific native mission ID and authority remain unverified. Do not recreate a frame bank, World release, shell or application.

## Least privilege and provisional contracts

| Capability | Selected model(s) | Boundary |
|---|---|---|
| koa-workflow.role-rehearsal | all | Required design reference; no Workflow Studio clone |
| kontexte.mission-frames | all | Optional frame reference; not deployed |
| konfid.policy-binding | all | Required unresolved scoped policy handoff; separate app-local enforcement |
| orgo.operational-work | reception, team, community | Required unresolved Work/Case/Task proposal; no direct writes or assignment |
| keyflow.parameter-forms | reception, accessibility | Optional unresolved form preview only |
| mediatheque.evidence-custody | team | Optional unresolved synthetic template custody only; never private patient/case records |

Klinik and Pathos are reviewed but deliberately not bound: their private, nonclinical engineering/reference boundaries are irrelevant to logistical coordination. No clinical API, diagnosis, knowledge graph or patient information. Exact evidence locators and catalogued digests in source-verification.json and bindings.json. Reference vs handoff_proposal, required/optional and explicit local binding dependencies are differentiated.

Potential *future* local-owner receipt: issuing owner and authenticated instance/Universe/World, exact object/reference revision and digest, scoped operation, intended receiver, separate policy/consent decision, accepted/refused status, correlation and expiry; verify via the owner. Never interpret a role, ID, delivery or consent as an authorization or receipt. Denials expose no object title, existence, counts or content. No real endpoint, adopted profile, credentials or grant.

## Rehearsal: changed appointment/referral

Entry BOOK-A/r1/Slot A and unrelated BOOK-B. Reception verifies exact identity/site, participant confirms revised slot and named recipient/fields, prepares r2. Incoming desk matches exact scope and r2; outgoing desk remains accountable until named receiver accepts. Accessibility derives Slot B / ROOM-B from reviewed r2, suppresses old cache, separate review and readback. Community liaison separately obtains permitted fields and designated local worker acceptance for VIS-A/r2, leaving r1 missed and duplicate reminder isolated. Outputs are four candidate receipt expectations, not actual receipts. Exit: proposed slot B and all four independent simulated acceptances; no service-delivery claim. Each stage gets its own permission and source, never inherited. Independent institution Beta receives no Alpha data. See rehearsal.json and rehearsal-results.json for concrete input and expected output.

For manual replay, process each case independently with the following fictional rules:
1. Scope, active consent, designated recipient, exact field allowlist and simulated local policy must match; otherwise return only unavailable plus the two false effect/grant flags.
2. Compare current, source, request, consent and acceptance revisions. Recompute SHA-256 over sorted compact JSON of the fixture source. Compare source/expected/acceptance digest, current receiver, accepted status and pending correction. Any mismatch returns hold, no payload.
3. If all gates match return candidate_accepted and only allowed projection fields; both flags remain false. This is a local illustrative decision table, not an owner policy enforcement point.
4. A correction retains prior version and requires fresh consent, digest and acceptance. On withdrawal suppress metadata, not merely values. Independent records never change. The support visit remains accepted, not performed. Review notes and actual clinic details stay with source owners.

The eighteen fixture checks were evaluated using a temporary offline harness outside the zip, not a native workflow executor. The JSON fixtures, exact outputs and above decision table permit manual repetition; no executable code is included in the pack. The end-to-end sequence is a linked documentary rehearsal, not executed integrated owner operations.

## Reproduction
From repository root:
    python -m orkestra preview library/packs/env-care-service-network/0.1.0/composition-request.json
    python -m orkestra assembly library/packs/env-care-service-network/0.1.0/assembly-request.json
    python -m orkestra assembly library/packs/env-care-service-network/0.1.0/assembly-reversed.json
    python -m orkestra assembly library/packs/env-care-service-network/0.1.0/assembly-bad-pin.json
    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
The last assembly request is deliberately invalid (digest rejection expected). The full two-context plan remains blocked for required unresolved owner bindings and explicitly lists optional paths. No cross-scope reads or native effects. Set PYTHONUTF8=1 on Windows before tests.

## Sources, freshness and rights

All six dossier seeds are fictional. No public programme, legal consent rule, schedule or clinical fact is asserted. Owner snapshots are dated 2026-12-23, archival/ref-only, not proof of current behaviour, rights or qualification. No upstream material redistributed. Locally confirm responsible institutions, authorized contacts, access/revocation, exact identifier/version and receipt formats, data minimization, retention, accessible format adequacy and publication rights with each owner. Unavailable evidence is not a contradiction. 
