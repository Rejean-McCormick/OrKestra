# Locale selection and owner-language projections

Local version 0.1.0, P024. Call `run(request, ports)` using the frozen envelopes. This is a portable recipe/metadata operation, not an owner API.

- **register_translation**: request and result examples in fixtures; expected output field `translation`.
- **resolve_locale**: request and result examples in fixtures; expected output field `coverage`.
- **diff_translation**: request and result examples in fixtures; expected output field `changed`.

Injected dependencies: P015, P009. Every operation requires an explicitly injected fictional scope-authority port; no ambient authority. The local port shape is a proposal; actual source-pinned owner dependencies listed in contract.json remain unresolved. The helper routines are namespace-local, not shared runtime dependencies.

Test: `python -m unittest discover -s workstreams/platform/localization/tests -v`.
