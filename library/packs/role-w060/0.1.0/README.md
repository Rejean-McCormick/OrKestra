# W060 — A late question about carton sizes

Assignment R060 | role-w060@0.1.0 | Revised candidate design only; maintainer review required.

## Capability and authority boundary

A reusable multi-role coordination boundary for preserving separate original supplier submissions and the panel's first comparison, linking late material to one original line, chair-directed field-level treatment, transparent unit conversion, independent panel review and exact receipt of linked versions. This rehearsal ends at panel review. No procurement advice, tender evaluation ranking, award, purchase, payment, real policy decision, public publication or native operation is supplied. All suppliers, submission data, organizations, dates, directions, quantities and receipts are fictional.

| Actor | W reference and caveat | Sees / receives | Owns or proposes locally | Accepts / handoff |
|---|---|---|---|---|
| Procurement officer | W060 exact focal actor | Separate authorized submissions, original sheet, late note and chair direction, reviewed comparison | Preserves version history, links exact line, proposes traceable quantities/explicit unknowns and checked packet; never decides late-material admissibility | Chair records direction; reviewer reconstructs quantities; panel receipt |
| Panel chair | W060 exact authored D03/M35 actor | Original line, dated late note and its precise scope | Fictional written direction permitting/excluding exact fields, refusing where warranted; no award | Officer applies only permitted fields; reviewer verifies exact treatment |
| Panel reviewer | W060 exact authored D05/M33 actor | Authorized original and revised versions, note and direction, source refs | Independently reconstructs each carton value or checks explicit unknown; acknowledges panel packet | Officer receives scoped comparison acknowledgement, not award |
| Supplier | W060 trigger and D01/D02 explicitly identify suppliers as source contributors; not a separate native decision actor or invented W role | Own submission and own clarification; no other supplier data | Provides separate original line and dated note/revision; does not authorize later use | Officer records source and chair governs permitted use |

All material decision actors occur directly in W060. Source related origin pilote-meubles / D04, D07, D17 is only upstream contextual metadata, not a new World or grant. Supplier participation is documented in W060 but does not confer an independent native workflow or panel permissions. Role labels, source place, file digest and receipt are not actual authority.

## Source-to-local coverage

Source kOA-Workflow_Code_snapshot.zip / data/roles/W060.json, SHA-256 3c8ada6fb111c202781969a6603d2aa6befcdd6cacb7b0f218f3ff9fd720b763. Source decision/pattern IDs are documentary mappings to local IDs; no new native object masquerades as D01–D06.

| Source | Pattern | Actor | Local step / replay evidence | Guard review and prerequisites |
|---|---|---|---|---|
| D01 | M16 | Procurement officer | step-01: exact original submission pins, original sheet and timestamp | false; none; original bytes/field values retained separately |
| D02 | M38 | Procurement officer | step-02: linked late-note hash, original line and arrival | true; D01; same scope, supplier, item and source version, arrival after panel-first sheet |
| D03 | M35 | Panel chair | step-03: written fictional direction, note hash, allowed/excluded fields, date | true; D02; chair alone, no implied approval |
| D04 | M06 | Procurement officer | step-04: preliminary sheet with intact independent rows and held unit-mismatch row | false; D03; unresolved/held row not eligible for panel review or release without recovery |
| D05 | M33 | Panel reviewer | step-05: independently recreated quantities or explicit unknowns, source and exact sheet/direction hashes | true; D04; M32 recovery required |
| D06 | M25 | Procurement officer | step-06: restricted linked packet and panel acknowledgement | true; D05; receipt of review only, exact original and checked versions |

Original M32 interruption before D05: A supplier uses packs inside cartons. Rebuild carton quantity from both recorded factors or mark it unresolved and return the row for review. Proof: source for both factors or explicit unknown. D04's deliberately held, not-sent value demonstrates the per-pack/carton mismatch; it is never accepted as a valid carton quantity. Recover only affected row; original sheet/submissions, note and chair direction remain pinned, other independently traceable rows byte-for-byte unchanged between held and corrected versions. Correction variant preserves superseded late note and refuses revised note, not a second native M32 operation. Reviewer explicitly checks missing factors rather than approving a fictitious value.

**Source success measure: Number of comparison rows the panel cannot trace to an accepted source.** Operational definition in this fictional pack: count each row whose carton quantity cannot be fully reconstructed from accepted source field(s), including rows explicitly marked unresolved (traceable partial evidence is not a traceable quantity). Unknown before independent review and panel receipt; null does not mean zero. A row with complete source refs and correct arithmetic is traceable within the fixture only; quantity availability does not establish supplier quality, real truth or decision authority.

## Scenarios, measurement and variants

Units are integer items per carton; original folders, alternative archival sleeves. Exact positive integer factor values carry source document, line, field and source SHA-256. Direct items/carton accepted if unambiguous; nested items/pack × packs/carton requires both fields, same original supplier and item, with any late supplement allowed explicitly by chair. No substitution from another supplier, imputation, zero for missing, price, ranking or contract award.

| Scenario | Trigger and distinct exception | Recovery / comparison values (A, B, C) | Untraceable rows |
|---|---|---|---|
| original / fiction-a | Library folders; late note clarifies missing packs/carton and held row mistakes 12 folders/pack for folders/carton | A: original 12 × chair-permitted late 5 = 60; B: original direct 48; C: original 10 × 4 = 40; reviewer checks all | 0 |
| transfer / fiction-b | Museum archive sleeves; late note tries also replacing original pack size; separate supplier has only inner-pack count | A: original 8 × permitted late 6 = 48, exclude note's 99 items/pack; B: explicit unknown, original 20 items/pack without packs/carton; C: 12 × 3 = 36 | 1 |
| correction / fiction-c | Learning center; supplier supersedes earlier late note (7 packs/carton), revised 4 packs/carton provenance unverified; chair refuses late material | A: original 15 items/pack, packs/carton unknown, both late versions excluded; B: original 50; C: original 8 × 5 = 40; receipt records unresolved row | 1 |

Each fictional panel receives both linked sheets and exact reviewed late-material treatment, not an award. All three scenarios keep supplier submissions distinct. Actual source refusal/eligibility, policy, deadlines and applicability are owner/chair decisions outside the fixture. Explicit unknown does not contradict original data; rejected note remains recorded without being a usable factor.

## Replay and scope checks

From repository root:

    python library/packs/role-w060/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w060/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w060/0.1.0/assembly.json

Inspect replay.json decision_mapping, source_exception, per-case initial, separate submissions, late_note, concrete per-step evidence, held draft, interruption/revised_sheet, expected_before/expected_after. All evidence envelopes include explicit fiction flag, context, case, actor. D01 original sheet version 1, D04 held version 2, recovered version 3 all linked by fingerprints; held wrong unit field remains historical, never released. Scope-specific review checks original supplier line, arrival chronology, exact chair scope and direction, both unit factors or missing, unchanged unaffected rows, then independently recomputes expected values against accepted field sources. Before recovery D01–D04 retained; D05 and D06 blocked; measure unavailable. After recovery reviewer must reproduce all three rows, including unknowns, and D06 requires exact packet hash and reviewer acknowledgement on behalf of restricted panel. Fixture proof fingerprints are deterministic JSON hashes of actual supplied fictional content, not signatures, native custody receipts or live approvals. Version history is immutable within comparison checks, not an implemented storage engine.

Authorized owner inspection only: kOA-Workflow docs/studio.md (English edition 1.2) specifies opening kOA-Workflow-Studio.html in recent desktop browser offline, selecting 100 roles and searching W060, opening Brief/Open then Rehearse the interruption for R1 before D05. Review source evidence and History with fictional data. Native owner workflow replay/conversion has not been performed or qualified in this branch; local checker is a narrow evidence verifier, not a native executor, new Workflow Studio or document custody service.

## Privacy / output projection

| Record | Supplier | Officer / chair / reviewer | Outside panel / public |
|---|---|---|---|
| Original supplier version and line | Own only | Separately scoped originals, authorized panel only | Never |
| Late notes / superseded versions | Own note only | Restricted version/timestamp and line linkage | Never |
| Written direction and comparison | No competing submissions or panel deliberation | Exact scoped direction, reviewed rows and partial-source unknowns | Never |
| Panel receipt and internal source hashes | No implied read grant | Panel-only packet, original and revised versions and note/direction/reader scope | Never |
| Purchase, award, publication | None | None; ends at review | None |

Supplier readers list includes own source participant and the three named fictional panel actors, never competing suppliers. Original supplier scope separate from panel workspace and other suppliers. Packet contains digest references to restricted versions, not a public comparison or cross-context access. No publishable fields authorized in this example; actual source access, export and disclosure require owner policy, retention, provenance and rights. No claim that fixture validation enforces production permissions.

## Models / recipe matrix

| Model | Recipe | Candidate keys and explicit default | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-role source comparison and panel review with separate supplier scopes |
| capability | review-context | lab (default), review | Reuse same model in independently scoped work boundaries; typed references edge limited to separately authorized review receipt |

Parameters: organization, territory and language. Example composition.json uses exact pack bytes for fictional library panel. assembly.json pins same blueprint and sidecar for two independent scopes fiction-a and fiction-b; no inherited permissions/records. Real World(s) should correspond to separate procurement organization, restricted source custody, and authorized panel work, not one World for one role or supplier. Candidate reuse with W053 Bookkeeper or W054 Accountant only for independently authorized later reference to an owner-approved receipt, never award or payment implied; W051 administrative assistant for authorized panel packet logistics. No sibling pack dependency, shared private record, cross-Universe access or merged contribution.

## Owner references

- kOA-Workflow koa-workflow.role-rehearsal: required documentary native source reference preserving W/M mapping; no owner-native executor/converter.
- Kontexte kontexte.mission-frames: optional stock-et-commande (Le stock insuffisant / Les 24 invitations manquantes) quantity and supply-planning analogy only; no actual procurement mission or policy.
- Orgo orgo.operational-work: required handoff proposal for scoped case, panel tasks, review and receipt; Orgo owns case/task/effect. Exact accepted source/late material interface, permission, version, actual panel receipt and authorized mode unresolved; assembly blocks both contexts.
- Médiathèque mediatheque.evidence-custody: optional handoff proposal for accepted source, snapshot/representation/version integrity and receipt reference (owner README engine 0.5.1). Each content instance owns private data and permissions. Custody does not establish chair acceptance, semantic authority or release rights. Captured PS7 target specification and pinned Kristal/IK 1.1 export schemas are not adopted R060 interfaces; no source import, copying or receipt asserted.
- DaaT daat.external-interop: inspected, explicitly excluded. Deployment declaration dated 2026-12-12 states zero active connections; no external bridge required for fictional offline panel review, no internal bus or speculative provider mapping. IK only if owners adopt an exact profile; none asserted here.
- Other owners not required. No native World, global grants, knowledge authority or publication engine.

See REVIEW.md for byte verification and actual test results; changes.json for checkpoint vs candidate file digests. Maintainer review required, not admitted immutable version.
