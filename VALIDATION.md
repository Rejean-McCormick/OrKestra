# Ecosystem edition 0.3.0 — local validation

Date: 2026-12-23. Python 3.12.16, jsonschema 4.26.0, Node 24.24.0. All validation is offline; no remote connectors, live permissions, native imports, publication, provider charges, activation or operational effects. The expanded capture is PARTIAL.

| Check | Result |
|---|---|
| python -m orkestra validate | PASS: 3 starter packs, 401 retained refs, 55 ecosystem component records and 3 binding overlays |
| python tools/verify_upstream.py EXPANDED_SMARTDUMP.zip | PASS: 401 refs / 196 unique source-file byte hashes, zero mismatches |
| python tools/verify_ecosystem.py EXPANDED_SMARTDUMP.zip | PASS: outer capture and 55 code snapshot archive hashes; 62 exact evidence member byte hashes, zero mismatches |
| python -m orkestra index / ecosystem | PASS: local read-only catalogue and ecosystem metadata |
| python -m orkestra preview examples/composition.json | PASS: retained local 1.0 preview |
| python -m orkestra assembly examples/assembly-municipal-personal.json | PASS: two isolated scopes; municipal 9 bindings (2 required, 2 optional unresolved); personal 5 (1 required unresolved). Both correctly blocked for native handoff. |
| python -m orkestra assembly examples/assembly-education.json | PASS: school 9 bindings (1 required, 2 optional unresolved); correctly blocked for native handoff |
| python -m orkestra view / compare (supplied fixtures) | PASS: retained fixture algorithms, not live authorization/semantic adjudication |
| python -m unittest discover -s tests -q | PASS: 42 tests (31 retained and 11 ecosystem source/assembly/binding/prompt tests), including pin mismatch, duplicate scopes, unauthorized extra fields, unsupported owner refs, DAG rejection and deterministic planning |
| node --test tests/launchpad.test.js | PASS: 5 headless DOM/clipboard-double tests covering 170 matching prompt texts, copy success/green, fallback, reset, search/lane/collection/status and 55-owner filter |
| python tools/check_workstream_contract.py examples/workstream-request.json examples/workstream-result.json | PASS: fixture envelope correlation; no execution of contributor module |
| Manifest | 170 unique task IDs and namespaces: 100 role labs, 40 environment recipes, 24 platform assignments, 6 integration gates. Every capability appears in at least one assignment. All prompts pin both source indexes. |
| Real browser and OS clipboard | NOT RUN: event logic tested with DOM/clipboard double, not browser rendering or native clipboard. Open the standalone file locally; browser-denied copy offers selected text for manual Ctrl/Cmd+C. |

The 164 independent R/E/P branches are ready to receive the same baseline with mocked ports, not completed implementations. Integration gates require actual returned artifacts and owner approval. The existing library has three sample packs, not 140 built contributions. No owner service contract adoption, access, status or deployment is claimed from source pin validation. The extended assembly code plans by independent scope and preserves unresolved handoff blockers. Native portability, capability coverage, semantic comparison, scale, UI and authorization still require owner-specific review and qualification.

All external application source material remains in the owner's supplied SmartDump, not bundled here.
