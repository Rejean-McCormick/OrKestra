# P002 — Recipe discovery and owner resolver hints

Local simulation interface, version 0.1.0.

Index uses fresh fixture visibility before ranking; candidate owner hints never navigate.

## Operations

- `build_index`: request/result schemas in contract.json; example input `fixtures/request-build_index.json` and paired output `fixtures/result-build_index.json`.
- `query_models`: request/result schemas in contract.json; example input `fixtures/request-query_models.json` and paired output `fixtures/result-query_models.json`.
- `explain_match`: request/result schemas in contract.json; example input `fixtures/request-explain_match.json` and paired output `fixtures/result-explain_match.json`.

## Proposed fixture dependency ports

- **P001**: read-index scoped fixture with visible_ids; P024 is optional exact reference hint.
- **P024**: id,scope,version,digest -> exact echoes, available.

The frozen workstream envelope is retained, operation payloads are closed at the module boundary, and native owner contracts remain unresolved. The module may import only the frozen reference core; no sibling runtime import. Fixture ports are explicitly injected and do not grant any real permission.

## Owner references

- Konnaxion-Universe-Worlds-Manager: konnaxion-universe-worlds-manager.world-review. Owner local preview/load; no automatic loader.
- kOA-Wormhole: koa-wormhole.context-navigation. Offline demo; owner resolver rechecks permissions and return point.
- Koali-Spaces: koali-spaces.host-surfaces. Host owns admitted routes/Space lifecycle; no duplicate shell.
- Kristal-Manager: kristal-manager.federation-registry. Private pinned federation; no canon copy; comparison is candidate.
- kOA-Digital-Ecosystem: koa-digital-ecosystem.owner-contract-map. C0 authority registry, not active deployment catalog.

Run `python -m unittest discover -s workstreams/platform/discovery/tests -v` from root.
