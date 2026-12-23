# P010 — Owner publication reference lineage

Local simulation interface, version 0.1.0.

Immutable scoped version pointers; trusted fixture store must verify predecessor graph and atomically invalidate projection. No content custody or publisher.

## Operations

- `register_reference`: request/result schemas in contract.json; example input `fixtures/request-register_reference.json` and paired output `fixtures/result-register_reference.json`.
- `get_revision`: request/result schemas in contract.json; example input `fixtures/request-get_revision.json` and paired output `fixtures/result-get_revision.json`.
- `revoke_projection`: request/result schemas in contract.json; example input `fixtures/request-revoke_projection.json` and paired output `fixtures/result-revoke_projection.json`.

## Proposed fixture dependency ports

- **P009**: Exact scoped ref/version/digest policy receipt.
- **P015**: action,record -> exact record, state, lineage_valid, revoked. Store enforces immutable revision and scoped revocation; candidate-only.

The frozen workstream envelope is retained, operation payloads are closed at the module boundary, and native owner contracts remain unresolved. The module may import only the frozen reference core; no sibling runtime import. Fixture ports are explicitly injected and do not grant any real permission.

## Owner references

- Konnaxion: konnaxion.civic-context. No finalized civic decision or native state write.
- Kristal-Authoring-Kit: kristal-authoring-kit.authoring-candidate. Draft/local authoring only; owner qualification and publication independent.
- Kristal-Manager: kristal-manager.federation-registry. Private pinned federation; no canon copy; comparison is candidate.
- Mediatheque: mediatheque.evidence-custody. Accepted source/snapshot custody and receipts; not knowledge authority.
- Spek: spek.editorial-recipes. Editorial templates and review; not epistemic arbitration.

Run `python -m unittest discover -s workstreams/platform/publications/tests -v` from root.
