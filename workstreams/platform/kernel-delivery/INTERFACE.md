# Adopted IK profile selection and external interop preflight

Local version 0.1.0, P021. Call `run(request, ports)` using the frozen envelopes. This is a portable recipe/metadata operation, not an owner API.

- **prepare_envelope**: request and result examples in fixtures; expected output field `candidate_envelope`.
- **verify_receipt**: request and result examples in fixtures; expected output field `state`.
- **retry_intent**: request and result examples in fixtures; expected output field `retry_allowed`.

Injected dependencies: P015, P008, P009. Every operation requires an explicitly injected fictional scope-authority port; no ambient authority. The local port shape is a proposal; actual source-pinned owner dependencies listed in contract.json remain unresolved. The helper routines are namespace-local, not shared runtime dependencies.

Test: `python -m unittest discover -s workstreams/platform/kernel-delivery/tests -v`.
