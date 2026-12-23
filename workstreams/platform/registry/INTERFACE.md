# P001 — Recipe registry and immutable admission

Local simulation interface, version 0.1.0.

Registry admits only validated byte-pins through trusted compare-and-set store; no filesystem path accepted. The local store fixture is not C0 or a WorldRelease registry.

## Operations

- `admit_candidate`: request/result schemas in contract.json; example input `fixtures/request-admit_candidate.json` and paired output `fixtures/result-admit_candidate.json`.
- `resolve_revision`: request/result schemas in contract.json; example input `fixtures/request-resolve_revision.json` and paired output `fixtures/result-resolve_revision.json`.
- `list_revisions`: request/result schemas in contract.json; example input `fixtures/request-list_revisions.json` and paired output `fixtures/result-list_revisions.json`.

## Proposed fixture dependency ports

- **P015**: Atomic local store: action atomic-admit, resolve_revision or list_revisions, record; response fixture_only/state/record or records. Admission must compare-and-set at pack/version.

The frozen workstream envelope is retained, operation payloads are closed at the module boundary, and native owner contracts remain unresolved. The module may import only the frozen reference core; no sibling runtime import. Fixture ports are explicitly injected and do not grant any real permission.

## Owner references

- Konnaxion-Universe-Worlds-Manager: konnaxion-universe-worlds-manager.world-review. Owner local preview/load; no automatic loader.
- Kristal-Manager: kristal-manager.federation-registry. Private pinned federation; no canon copy; comparison is candidate.
- kOA-Digital-Ecosystem: koa-digital-ecosystem.owner-contract-map. C0 authority registry, not active deployment catalog.

Run `python -m unittest discover -s workstreams/platform/registry/tests -v` from root.
