# P004 — Deterministic assembly planner and conflict solver

Local simulation interface, version 0.1.0.

Delegates to exact frozen assembly rather than duplicate. Independent scope per context; baseline supports one selected recipe per context, so same-scope multi-recipe overlay reconciliation remains open.

## Operations

- `compose`: request/result schemas in contract.json; example input `fixtures/request-compose.json` and paired output `fixtures/result-compose.json`.
- `explain_conflict`: request/result schemas in contract.json; example input `fixtures/request-explain_conflict.json` and paired output `fixtures/result-explain_conflict.json`.
- `diff_preview`: request/result schemas in contract.json; example input `fixtures/request-diff_preview.json` and paired output `fixtures/result-diff_preview.json`.

## Proposed fixture dependency ports

- **P001**: Baseline pinned catalogue is the local equivalent, adapter not integrated.
- **P003**: Baseline graph validation used; adapter not integrated.
- **P005**: Baseline composition parameters used; overlay adapter not integrated.

The frozen workstream envelope is retained, operation payloads are closed at the module boundary, and native owner contracts remain unresolved. The module may import only the frozen reference core; no sibling runtime import. Fixture ports are explicitly injected and do not grant any real permission.

## Owner references

- Konnaxion-Worlds: konnaxion-worlds.world-pack. Owner accepts and assigns WorldRelease; preview never activates.
- Orgo-Worlds: orgo-worlds.operational-simulation. Fixture only; not real task/IdP authority.
- kOA-Workflow: koa-workflow.role-rehearsal. Native decision/pattern IDs; do not recreate Workflow Studio.
- Kontexte: kontexte.mission-frames. Reference existing frames; no replacement mission bank.

Run `python -m unittest discover -s workstreams/platform/composer/tests -v` from root.
