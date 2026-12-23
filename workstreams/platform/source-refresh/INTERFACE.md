# Source refresh planning and evidence handoff

Local version 0.1.0, P014. Call `run(request, ports)` using the frozen envelopes. This is a portable recipe/metadata operation, not an owner API.

- **register_source**: request and result examples in fixtures; expected output field `source_intent`.
- **diff_snapshot**: request and result examples in fixtures; expected output field `change`.
- **propose_update**: request and result examples in fixtures; expected output field `review_request`.

Injected dependencies: P015, P013, P010. Every operation requires an explicitly injected fictional scope-authority port; no ambient authority. The local port shape is a proposal; actual source-pinned owner dependencies listed in contract.json remain unresolved. The helper routines are namespace-local, not shared runtime dependencies.

Test: `python -m unittest discover -s workstreams/platform/source-refresh/tests -v`.
