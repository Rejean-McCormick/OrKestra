# Workflow and mission-frame rehearsal adapter

Local version 0.1.0, P019. Call `run(request, ports)` using the frozen envelopes. This is a portable recipe/metadata operation, not an owner API.

- **resolve_workflow**: request and result examples in fixtures; expected output field `workflow_ref`.
- **compile_rehearsal**: request and result examples in fixtures; expected output field `rehearsal`.
- **replay_fixture**: request and result examples in fixtures; expected output field `remaining`.

Injected dependencies: P001, P015, P003. Every operation requires an explicitly injected fictional scope-authority port; no ambient authority. The local port shape is a proposal; actual source-pinned owner dependencies listed in contract.json remain unresolved. The helper routines are namespace-local, not shared runtime dependencies.

Test: `python -m unittest discover -s workstreams/platform/workflow-bridge/tests -v`.
