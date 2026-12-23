# Assembly provenance and exact owner locators

Local version 0.1.0, P015. Call `run(request, ports)` using the frozen envelopes. This is a portable recipe/metadata operation, not an owner API.

- **resolve_ref**: request and result examples in fixtures; expected output field `reference`.
- **verify_digest**: request and result examples in fixtures; expected output field `digest`.
- **trace_origin**: request and result examples in fixtures; expected output field `trace`.

Injected dependencies: none. Every operation requires an explicitly injected fictional scope-authority port; no ambient authority. The local port shape is a proposal; actual source-pinned owner dependencies listed in contract.json remain unresolved. The helper routines are namespace-local, not shared runtime dependencies.

Test: `python -m unittest discover -s workstreams/platform/provenance/tests -v`.
