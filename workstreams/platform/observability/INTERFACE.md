# Assembly observability and qualification evidence

Local version 0.1.0, P022. Call `run(request, ports)` using the frozen envelopes. This is a portable recipe/metadata operation, not an owner API.

- **append_audit**: request and result examples in fixtures; expected output field `event`.
- **derive_health**: request and result examples in fixtures; expected output field `evidence_status`.
- **report_validation**: request and result examples in fixtures; expected output field `events`.

Injected dependencies: P015, P009. Every operation requires an explicitly injected fictional scope-authority port; no ambient authority. The local port shape is a proposal; actual source-pinned owner dependencies listed in contract.json remain unresolved. The helper routines are namespace-local, not shared runtime dependencies.

Test: `python -m unittest discover -s workstreams/platform/observability/tests -v`.
