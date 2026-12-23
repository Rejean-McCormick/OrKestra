# Dossier reference and review planning

Local version 0.1.0, P013. Call `run(request, ports)` using the frozen envelopes. This is a portable recipe/metadata operation, not an owner API.

- **create_candidate**: request and result examples in fixtures; expected output field `candidate`.
- **revise_dossier**: request and result examples in fixtures; expected output field `revision`.
- **link_subject**: request and result examples in fixtures; expected output field `link_proposal`.
- **timeline**: request and result examples in fixtures; expected output field `timeline`.

Injected dependencies: P015, P010, P003. Every operation requires an explicitly injected fictional scope-authority port; no ambient authority. The local port shape is a proposal; actual source-pinned owner dependencies listed in contract.json remain unresolved. The helper routines are namespace-local, not shared runtime dependencies.

Test: `python -m unittest discover -s workstreams/platform/dossiers/tests -v`.
