# Contextual divergence and owner review case view

Local version 0.1.0, P017. Call `run(request, ports)` using the frozen envelopes. This is a portable recipe/metadata operation, not an owner API.

- **compare**: request and result examples in fixtures; expected output field `relation`.
- **classify_relation**: request and result examples in fixtures; expected output field `relation`.
- **prepare_review**: request and result examples in fixtures; expected output field `candidate_case`.

Injected dependencies: P016, P015, P009. Every operation requires an explicitly injected fictional scope-authority port; no ambient authority. The local port shape is a proposal; actual source-pinned owner dependencies listed in contract.json remain unresolved. The helper routines are namespace-local, not shared runtime dependencies.

Test: `python -m unittest discover -s workstreams/platform/reconciliation/tests -v`.
