# Native identity alignment proposal routing

Local version 0.1.0, P016. Call `run(request, ports)` using the frozen envelopes. This is a portable recipe/metadata operation, not an owner API.

- **propose_alignment**: request and result examples in fixtures; expected output field `proposal`.
- **review_mapping**: request and result examples in fixtures; expected output field `state`.
- **resolve_subject**: request and result examples in fixtures; expected output field `subject`.

Injected dependencies: P015, P013, P009. Every operation requires an explicitly injected fictional scope-authority port; no ambient authority. The local port shape is a proposal; actual source-pinned owner dependencies listed in contract.json remain unresolved. The helper routines are namespace-local, not shared runtime dependencies.

Test: `python -m unittest discover -s workstreams/platform/semantic-alignment/tests -v`.
