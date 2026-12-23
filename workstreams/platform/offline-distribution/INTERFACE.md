# Offline recipe distribution and cache safety

Local version 0.1.0, P023. Call `run(request, ports)` using the frozen envelopes. This is a portable recipe/metadata operation, not an owner API.

- **build_export_plan**: request and result examples in fixtures; expected output field `manifest`.
- **validate_bundle**: request and result examples in fixtures; expected output field `manifest_digest`.
- **invalidate_cache**: request and result examples in fixtures; expected output field `invalidated`.

Injected dependencies: P001, P015, P009, P010. Every operation requires an explicitly injected fictional scope-authority port; no ambient authority. The local port shape is a proposal; actual source-pinned owner dependencies listed in contract.json remain unresolved. The helper routines are namespace-local, not shared runtime dependencies.

Test: `python -m unittest discover -s workstreams/platform/offline-distribution/tests -v`.
