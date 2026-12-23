# Recipe fork and pinned-reference update

Local version 0.1.0, P018. Call `run(request, ports)` using the frozen envelopes. This is a portable recipe/metadata operation, not an owner API.

- **create_fork_plan**: request and result examples in fixtures; expected output field `fork`.
- **diff_upstream**: request and result examples in fixtures; expected output field `conflicts`.
- **propose_merge**: request and result examples in fixtures; expected output field `conflicts`.

Injected dependencies: P001, P015, P017. Every operation requires an explicitly injected fictional scope-authority port; no ambient authority. The local port shape is a proposal; actual source-pinned owner dependencies listed in contract.json remain unresolved. The helper routines are namespace-local, not shared runtime dependencies.

Test: `python -m unittest discover -s workstreams/platform/fork-sync/tests -v`.
