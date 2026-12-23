# I002 — Environment assembly and cross-scope library review

**Status: locally reviewed candidate gate; native/domain qualification blocked.**

Prerequisites: I001's 100-record admission manifest with status reviewed_candidate_gate_local_only plus E001–E040. The I001 coverage and admission manifest pins are in staged-artifact-manifest.json; each candidate role reference resolves to immutable I001-reviewed pack and binding digests. The source-index and ecosystem-catalogue bytes remain unchanged.

## Admission and explicit decisions

- A clean extraction of the supplied baseline received 100 I001-reviewed R ZIPs and 40 E ZIPs. Archive member paths, namespace, absence of symlinks/traversal, CRC, member SHA-256 against workspace copies, R archive/member SHA-256 against the I001 manifest, E handoff hashes, JSON parse and UTF-8 were checked before staging. No E executable files were accepted. R check_replay.py files had already been reviewed by I001; this gate did not execute them. Archive inspection metadata is in archive-inspection.json.
- Forty E packs retain their reserved version 0.1.0 and all sidecar pins. No pack was rewritten during integration. The 162 models/scenarios, 202 fictional dossiers and 80 lean/rich recipe configurations were locally validated. Every model has two or more explicit roles, local pattern DAG and sidecar. Required owner handoffs are blocked; optional gaps remain distinguishable.
- Overlaps are reconciled as candidate **identity references**, not merged role identities or native dependency imports. candidate-role-reuse-index.json records 346 explicit model/role/workflow to immutable R pack revisions. Shared roles or models do not imply shared scope, membership, permissions, owner equivalence, or same semantic frame. Local recipes preserve their own role model, unlike one World per person.
- Scope and versions, not matching titles, determine possible future reuse. No introduced external owner authority or cross-Universe native edge. Kontexte exact reusable frame applicability, source rights and real local mandates require reviewer/owner decisions; no alleged source endorsement or current institutional fact.
- E022 archived-versus-current civic evidence has a specific unresolved primary-source research gap. No dated current candidate source added without evidence; it remains fictional/archival. E scenario fixtures specify model-local expected decisions, exceptions, proof, receipts and visibility, but not executed owner runtime transitions. They are not evidence of an adopted owner integration.

## Validation actually executed

Clean stage contains 143 total packs (3 historical starters + 100 R + 40 E), 143 binding overlays, 401 upstream refs, 55 ecosystem components.

| Check | Actual result |
|---|---|
| python -m orkestra validate | PASS, 143 packs and sidecars |
| python -m unittest discover -s tests -v, original clean baseline tests on staged packs | 41/42, stale fixed-count expectation (143 vs 3) |
| Same command after maintainer's reviewed starter-count test patch | PASS, 42/42 |
| node --test tests/launchpad.test.js | PASS, 5/5 |
| review_gate.py against the checked stage | PASS, 40 composition previews, 80 lean/full scoped assembly contexts, two reverse-order deterministic batches |
| Four-context municipal E013 + personal E001 + education E036 + enterprise E030 slice | PASS, independent world-key namespaces and all relation endpoints within their own context |
| Altered pack/binding pin, duplicate scope, injected grant, native mode | Rejected as expected |
| Supplied I002 cross-context design-view fixture | PASS, only explicitly granted current fictional municipal and education items; withheld and denied metadata omitted, explicit deny wins, withdrawn versions omitted, stale grant to prior revision does not expose successor, projection deterministic under reordering |

Plain logs and complete gate test output are included. The stale starter-count test decision is documented centrally in docs/adr/0001-campaign-test-count.md: retain required starter identities and assert overlay coverage of all admitted packs instead of hardcoding 3; no runtime/schema change. Reverting that test-only patch reproduces the original stale-count failure but does not alter assembly behavior.

Reproduce from consolidated repository root:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python workstreams/integration/environment-assembly/review_gate.py

The last command regenerates gate test results and candidate references from the exact reviewed pack/source pins in the current repository. This verifies only the design-time planner and local fixture projection. Archive-inspection.json records prior archive staging evidence; the original archives are unnecessary to rerun planner checks.

## Next gate

I004 and I005 can rely on tested local fixture planning and scoped denial boundaries only. Owner-native compilation, role/mission frame matching to exact adopted source objects, local access policies, external environment effects, publication, live data retrieval, diagnosis, real rights/licensing and lifecycle/deployment qualification all remain unresolved. No actual owner approval, external effect, permission or production readiness is asserted.
