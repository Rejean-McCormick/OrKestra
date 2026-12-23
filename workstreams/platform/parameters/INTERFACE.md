# P005 — Parameter bindings and KeyFlow forms

Local simulation interface, version 0.1.0.

Only local recipe values, immutable field IDs, no field submission; sensitive values neither accepted nor emitted.

## Operations

- `resolve_parameters`: request/result schemas in contract.json; example input `fixtures/request-resolve_parameters.json` and paired output `fixtures/result-resolve_parameters.json`.
- `check_required`: request/result schemas in contract.json; example input `fixtures/request-check_required.json` and paired output `fixtures/result-check_required.json`.
- `validate_overlay`: request/result schemas in contract.json; example input `fixtures/request-validate_overlay.json` and paired output `fixtures/result-validate_overlay.json`.

## Proposed fixture dependency ports

- **P001**: Version,digest -> exact echoed field contract with fields [{id,kind,required,sensitive,default}].
- **P024**: Optional future presentation-field mapping; locale never changes field identity.

The frozen workstream envelope is retained, operation payloads are closed at the module boundary, and native owner contracts remain unresolved. The module may import only the frozen reference core; no sibling runtime import. Fixture ports are explicitly injected and do not grant any real permission.

## Owner references

- Kontexte: kontexte.mission-frames. Reference existing frames; no replacement mission bank.
- Koali-Spaces: koali-spaces.host-surfaces. Host owns admitted routes/Space lifecycle; no duplicate shell.
- KeyFlow: keyflow.parameter-forms. Local form preview; no independent form engine or implicit grants.

Run `python -m unittest discover -s workstreams/platform/parameters/tests -v` from root.
