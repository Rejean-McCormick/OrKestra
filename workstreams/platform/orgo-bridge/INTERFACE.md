# Orgo operational handoff proposals

Local version 0.1.0, P020. Call `run(request, ports)` using the frozen envelopes. This is a portable recipe/metadata operation, not an owner API.

- **prepare_handoff**: request and result examples in fixtures; expected output field `intent_key`.
- **track_receipt**: request and result examples in fixtures; expected output field `state`.
- **link_task**: request and result examples in fixtures; expected output field `task_ref`.

Injected dependencies: P008, P009, P019, P021. Every operation requires an explicitly injected fictional scope-authority port; no ambient authority. The local port shape is a proposal; actual source-pinned owner dependencies listed in contract.json remain unresolved. The helper routines are namespace-local, not shared runtime dependencies.

Test: `python -m unittest discover -s workstreams/platform/orgo-bridge/tests -v`.
