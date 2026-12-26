# R066 — Carpenter: The alcove that lost four centimetres

**role-w066@0.1.0 — candidate_design_only.** A reusable, multi-role documentary rehearsal of a room measurement discrepancy, designer-only revision, active drawing reference replacement, and shop receipt. Nothing here specifies how to build, size, install or approve an actual bench. The dimensions are fictional record metadata, not design guidance or verified physical measurements.

## Capability, actors and authority

The carpenter sees an issued order's drawing reference and a conflicting survey, receives verified survey and issued-revision references, owns the local discrepancy query and inventory proposal, proposes a hold and requests correction/design review, and proposes replacing active copies only after issue. The carpenter never approves or issues a drawing. The shop coordinator accepts the exact received reference and records prior-copy withdrawal, not permission to manufacture.

| Role (local ID) | Verified W reference and scope | Receives/owns/proposes; acceptance boundary |
|---|---|---|
| Carpenter (carpenter) | W066 focal exact | Order and survey references; query, copy inventory, link-opening evidence. Requests survey correction and designer review; shop receives issued packet. No approval, physical work or design mandate. |
| Survey coordinator (survey-coordinator) | W066 exact authored actor; W070 document coordinator is a related analogy, not an exact focal-role match | Room register, dated signed survey reference, filing confirmation. Reviews identifiers, units and date; survey office alone supplies corrected source. Designer receives verified reference. No design authority. |
| Project designer (project-designer) | W066 exact authored actor; W070 Architect and W063 Civil engineer are related analogies only | Verified survey plus complete copy inventory; designated designer alone issues the fictional revised reference with approval and replacement list. A real owner must verify designation, sign-off, exact file and release policy. |
| Shop coordinator (shop-coordinator) | W066 exact authored actor; W093 Cabinetmaker (day shift lead and drawing clerk in its route) is related, not an exact focal role | Receives issued packet and opened-link evidence. Records receipt and previous copy withdrawal; neither changes the design nor approves fabrication. |

All four decision actors appear in W066; none of the collaborating labels is an exact standalone focal W role. Closest analogies are named above; they are not grants or native role equivalences. W066 has empty origins: do not infer a native task mapping to an original workshop. The survey office and designating project owner are external fictional confirmation ports, not extra native role IDs. Teams, actual designer designation, survey custody and shop permission must be independently verified.

## Source-to-local coverage

Source file: kOA-Workflow_Code_snapshot.zip/data/roles/W066.json; exact SHA-256 07a698a15dc74eeccfc2116000d1e72ef718e674605ba065636dfa5231063a6d. Local IDs are not upstream decisions. Source guards are authoring confirmation flags, not real authorization. All local proof is fictional; even guard=false requires appropriate evidence. `replay.json` identifies exact source places and prereqs.

| Decision | Pattern | Actor | Local step / replay evidence | Source guard; prerequisites |
|---|---|---|---|---|
| D01 | M40 | Carpenter | step-01: open query naming both widths and B6; hold shop handoff | true; none |
| D02 | M38 | Survey coordinator | step-02: dated survey check with room/floor/units and signed-register reference; corrected check if invalidated | true; D01 |
| D03 | M09 | Carpenter | step-03: unique active order and shop-packet inventory, old reference | false; D01 |
| D04 | M16 | Project designer | step-04: exact issued metadata, designation, approval, current survey, inventory revision and complete replacement IDs | true; D02 + D03 |
| D05 | M15 | Carpenter | step-05: updated order and packet link set plus open checks; old record retained inactive | true; D04 |
| D06 | M26 | Shop coordinator | step-06: dated exact receipt and full earlier packet withdrawal | true; D05 |

Original M04 exception before D04: survey filed under the next room. Survey coordinator checks room code and floor against signed register; survey office corrects the filing and attaches confirmation to query. Proof: survey and order refer to the same reading room. The provisional D02 check is invalidated; D01 and D03 remain complete, while D02/D04–D06 are held. A corrected survey version, explicit confirmation and renewed D02 review are required before the designated designer issues. No automatic reassignment or invented owner acceptance.

**Original success measure:** Number of bench orders still opening the 180 cm drawing after the revision takes effect.

## Rehearsal matrix

All settings, record dates, widths, roles, references, receipts, designations and approvals below are fabricated documentary examples (not actual source facts). Original values are based on the source exercise. Distinct order IDs are counted, not packet counts; prior-to-issue metric is unavailable, not zero. After issue becomes effective, count orders from the synthetic openings of the old reference; after link replacement compare every order and packet opening, with receipt required for the final checkpoint.

| Scenario | Documentary trigger / interruption | Before issue retained / held | After issue → after rebind stale orders | Final evidence |
|---|---|---|---|---|
| original: B6 library reading room, 2 orders/2 packets | 180 cm issued, 176 cm survey; misfiled next-room entry (M04) | D01,D03 / D02,D04–D06 | 2 → 0 | corrected filing, survey office confirmation, exact designer revision/replacement, two packet acknowledgements/withdrawals |
| transfer: ST12 campus archive shop, 3 orders/3 packets | 120 cm issued, 116 cm survey; satellite offline packet and order were absent from inventory | D01,D02 / D03,D04–D06 | 3 → 0 | shop coordinator confirms missing order/packet; carpenter revises inventory, designer issues only against complete list; all three packet openings and withdrawals |
| correction: CB4 community workshop, 1 order/2 packets | 150 cm issued, 148 cm survey; first survey withdrawn, carpenter-proposed draft refused by designer | D01,D03 / D02,D04–D06 | 1 → 0 | refusal retained, replacement survey and query-linked confirmation, separately designated issue; both shop copies received/withdrawn |

Variants are adaptations of the W066 decision graph only, not newly verified native workflows. Transfer focuses on incomplete copy discovery (M09 branch), while correction tests a withdrawn survey and designer refusal. The factual dimension of an actual alcove, structural adequacy, design tolerances, source authenticity and physical availability are not inferred. No fabrication/release clearance even when receipt and the zero-stale-order objective are satisfied.

### Inspect the finite evidence

1. Open `replay.json`, compare `decision_mapping`, `source_exception`, and each scenario's initial record, steps and expected states. Scope, unique references and time ordering are explicit.
2. Compare `interruption.invalidated_ref` with the affected check; review `retained` for independent branch evidence. No approval while affected check remains invalid.
3. For original, verify survey office confirmation links query and survey revisions, corrected filing matches signed room register and renewed survey check. For transfer, trace missing offline copy to its distinct order; for correction, verify the refused draft never becomes the issue reference.
4. Verify only designated designer issues against current survey review and complete inventory. The issue's effective minute precedes rebind. Inspect effective_opening_observation with every active order opening at that point, not before issuance.
5. Compare complete order/packet sets and all open checks against exact new reference. Check scope, same room/item and effective timing. Inspect dated shop receipt, old packet withdrawal and retained inactive history. Neither zero stale orders nor receipt is a work authorization.
6. Run local `check_replay.py`; negative cases exercise missing correction, wrong room, missing offline packet, premature issue, unauthorized design issue, stale opening, incomplete receipt, cross-scope/wrong-recipient/private-field projection and draft refusal. Test counter includes failed guard assertions from expected-negative cases; it is not the count of independent unit tests.

## Privacy and isolation

All actual records require separate owner authorization. Fictional review projection is allowlisted for a single in-scope shop-review recipient; no anonymous public access. Source boundary: **Record the discrepancy and request approval. Only the designated designer can issue a revised drawing.**

| Private source/case fields | Proposed minimum scoped recipient projection |
|---|---|
| Full room identifier, floor, survey files and signature references, width and units, register and corrections, design approval and designation refs, exact order/packet IDs and links, rejected draft, historical copy, commercial details if any | scope, fictional case ref, review state, aggregate stale-order count, production-release=false |
| Source evidence required by designated designer or shop | Owner-filtered exact referenced evidence as separately permitted; not exposed by review projection |
| Other scopes | Denied, including identically named labels; no automatic identity/rights inheritance |

The synthetic check rejects cross-scope or wrong-recipient access and additional private fields. The assembly reuses this model in independent library and campus contexts with English/French language parameters; no translation or live accessibility validation is claimed. The local checker is an allowlist demonstration for finite fixtures, not an ACL engine. Public distribution is not proposed.

## Model and recipe matrix

| Model | Recipe | Candidate World keys | Composition boundary |
|---|---|---|---|
| capability | focused | lab (default) | One bounded multi-role documentary lab, with all four decision actors. |
| capability | review-context | lab (default), review | Fuller review context with typed references relation to an owner-authorized receipt only; independent scope, no shared private state or native edge. |

Both recipes parameterize organization, territory, language and use only this pack's reusable model. In an actual project, the design/document context retains surveys and authoritative issued drawings, separate operational case scope retains order/task references, separate shop context acknowledges authorized packet receipt. Real boundaries depend on owners and organization permissions. No automatic native World per carpenter.

Candidate reuse: W070 architecture room-code reconciliation (design set and separate reviewer), W063 approved revision scope, W064 document discrepancy/inspection and W093 cabinetmaking shop handoff. These exact source workflows are related by analogy, not pack dependencies or mandates. Example: compose an owner-reviewed library renovation project from W066 documentary reference lab, W070 design-set review and W093 shop handoff; all cross-pack selections are proposals, no shared records or actual read/write grants. Integration selects vetted candidates later.

## Ecosystem owner references

| Capability | Binding decision |
|---|---|
| koa-workflow.role-rehearsal | Required source reference: verified W/M graph; Workflow Studio owns rehearsal tooling. |
| kontexte.mission-frames | Optional reference to existing `carte-incomplete` (incomplete map/plan) frame from pinned INDEX_TRAMES_EXISTANTES.md. Analogy only; no owner construction adoption or replacement mission bank. |
| orgo.operational-work | Required unresolved handoff proposal; Orgo owns case/task and actual effects. Exact supported scoped workflow, imported references, source authorization and receipts unresolved. |
| kristal-manager.federation-registry | Optional reference to pinned revision inventory/observation (R9) because D02 and D04 name Kristal. Manager does not own project survey correction, issue/approval or document semantics. No federation data read or native registry connection. |
| kompose.educational-rehearsal | Omitted: future teaching capsule possible, but no direct need for this local evidence route; Kompose's educational simulation is not operational Orgo authority. |
| Médiathèque / diK / Kristal document owners | Consider separately for actual authoritative file custody or scoped resolution; source capture does not establish a project drawing/survey store, issuance or qualified reader. No assumed connection or new duplicate canon. |

Source capture is design evidence, not adopted owner contract or rights. Workflow references and optional analogies do not grant access. Owner version, exact supported mode, project source custody and identity, policy, permissions, revocation, actual survey correction, designated issue, actual link replacement and shop receipt must be separately verified. DaaT external only, no declared active connections; IK only by exact owner adoption.

## Reproduction

From repository root in isolated review copy:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/role-w066/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w066/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w066/0.1.0/assembly.json

The opt-in checker performs finite documentary assertions only; it is not a native workflow or construction engine, signature verifier, link crawler or permission system. Owner tool path: in the supplied kOA-Workflow 1.2.1 snapshot, authorized reviewers may open standalone kOA-Workflow-Studio.html offline, select 100 roles → W066 → Brief → Rehearse the interruption (or source hash #W066/D04), inspect M04 recovery and History; see docs/studio.md, docs/contract.md. No owner Studio execution/import, real document lookup or native contract tests performed. REVIEW.md and validation-evidence.json record actual local checks, exact hashes, rights limits and immutable admission decision.
