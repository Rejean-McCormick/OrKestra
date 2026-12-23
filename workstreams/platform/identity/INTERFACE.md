# P008 — Scoped identity binding resolution

Local simulation interface, version 0.1.0.

Trusted fixture mapping only; no enumeration of denied affiliations and no authentication or grant.

## Operations

- `resolve_context`: request/result schemas in contract.json; example input `fixtures/request-resolve_context.json` and paired output `fixtures/result-resolve_context.json`.
- `list_affiliations`: request/result schemas in contract.json; example input `fixtures/request-list_affiliations.json` and paired output `fixtures/result-list_affiliations.json`.
- `explain_role`: request/result schemas in contract.json; example input `fixtures/request-explain_role.json` and paired output `fixtures/result-explain_role.json`.

## Proposed fixture dependency ports

- **P015**: scope,subject,operation=identity-reference,version -> scoped allowed/revoked, exact version, ambiguous false, mappings (scope,role,native_role,visible).

The frozen workstream envelope is retained, operation payloads are closed at the module boundary, and native owner contracts remain unresolved. The module may import only the frozen reference core; no sibling runtime import. Fixture ports are explicitly injected and do not grant any real permission.

## Owner references

- Konnaxion: konnaxion.civic-context. No finalized civic decision or native state write.
- Orgo: orgo.operational-work. Orgo owns case/task/effect; no direct state write.
- Koali-Spaces: koali-spaces.host-surfaces. Host owns admitted routes/Space lifecycle; no duplicate shell.
- Konfid: konfid.policy-binding. No universal app grants; app-local policy authoritative.

Run `python -m unittest discover -s workstreams/platform/identity/tests -v` from root.
