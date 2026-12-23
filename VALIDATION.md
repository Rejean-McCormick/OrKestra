# Expanded 170-mission campaign — local validation

Scope: expanded campaign repository delivered on 2026-12-23, retaining the v0.1 offline executable reference core with two illustrative packs. Python 3.12.16, jsonschema 4.26.0, Node 24.24.0. No native imports, live permission checks, service connections, external changes, deployments or real policy judgments.

| Check | Result |
|---|---|
| python -m orkestra validate | PASS: two starter packs, 401 references |
| python tools/verify_upstream.py OWNER_SMARTDUMP | PASS: 401 reference entries / 196 unique source-file byte hashes match |
| python -m unittest discover -s tests -q | PASS: 31 local tests; source/preview, read/compare, schema checks, exact prompt and role coverage, dependency graph, envelope restrictions |
| node --test tests/launchpad.test.js | PASS: 4 DOM/clipboard-double tests; 170 embedded prompt texts, task/lane/collection/state filters, copy color state, reset and fallback |
| python tools/check_workstream_contract.py examples/workstream-request.json examples/workstream-result.json | PASS: request/result envelope correlation, fixture only |
| Campaign manifest | PASS: 170 unique assignments/paths, 100 role labs for exactly 100 W IDs, 40 environments, 24 platform modules, six dependent integrations; platform dependencies acyclic |
| Real browser rendering and operating-system clipboard | NOT RUN: Chromium launcher lacks browser binary in this environment; JavaScript behavior tested with a DOM/clipboard double only. Download and open HTML locally; use manual copy fallback when native clipboard is unavailable. |

The campaign is a plan to implement the real system, not 170 completed tasks. The 164 R/E/P branches can begin independently using one frozen baseline, with mock/injected ports for future dependencies. I001–I006 require real returned artifacts and owner approvals. No external platform component or native compiler is falsely represented as implemented or qualified. Source-byte verification is not a verification of facts, licenses, deployment status or source signatures. Current civic research requires dated authoritative evidence and review. Source archive not repackaged.

Run from repository root using the documented dependencies. Do not approve a workstream from a valid envelope alone: review its code and actual tests in staging, and negotiate current owner-native contracts separately before connecting services.
