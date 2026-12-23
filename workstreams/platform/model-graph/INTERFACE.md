# P003 — Typed recipe dependency and compatibility graph

Local simulation interface, version 0.1.0.

Design graph validates concrete version/digest on edges; given graph only, no implicit identity, no owner graph read. I003 can inject P001/P015 to resolve admitted nodes.

## Operations

- `resolve_graph`: request/result schemas in contract.json; example input `fixtures/request-resolve_graph.json` and paired output `fixtures/result-resolve_graph.json`.
- `check_compatibility`: request/result schemas in contract.json; example input `fixtures/request-check_compatibility.json` and paired output `fixtures/result-check_compatibility.json`.
- `impact_preview`: request/result schemas in contract.json; example input `fixtures/request-impact_preview.json` and paired output `fixtures/result-impact_preview.json`.

## Proposed fixture dependency ports

- **P001**: Future trusted admitted-node resolution; not used in self-contained graph preview.
- **P015**: Future pinned-node review port; not called in local graph calculations.

The frozen workstream envelope is retained, operation payloads are closed at the module boundary, and native owner contracts remain unresolved. The module may import only the frozen reference core; no sibling runtime import. Fixture ports are explicitly injected and do not grant any real permission.

## Owner references

- Kristal-Framework: kristal-framework.semantic-contract. v11 is draft; use exact adopted profile; no truth mutation.
- Konstellation: konstellation.native-knowledge-view. Private native ML6 reader; do not infer graph from unsupported artifacts.
- kOA-Digital-Ecosystem: koa-digital-ecosystem.owner-contract-map. C0 authority registry, not active deployment catalog.
- kOA-Graph: koa-graph.architecture-view. Read-only public C0 projection not runtime registry.

Run `python -m unittest discover -s workstreams/platform/model-graph/tests -v` from root.
