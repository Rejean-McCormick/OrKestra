# P009 — Policy prerequisite and disclosure preflight

Local simulation interface, version 0.1.0.

Fresh exact scoped allow receipts, flat whitelisted values only, no denied-field metadata. TTL compared against explicit synthetic test clock.

## Operations

- `authorize_read`: request/result schemas in contract.json; example input `fixtures/request-authorize_read.json` and paired output `fixtures/result-authorize_read.json`.
- `authorize_action_intent`: request/result schemas in contract.json; example input `fixtures/request-authorize_action_intent.json` and paired output `fixtures/result-authorize_action_intent.json`.
- `redact_projection`: request/result schemas in contract.json; example input `fixtures/request-redact_projection.json` and paired output `fixtures/result-redact_projection.json`.

## Proposed fixture dependency ports

- **P008**: Future identity mapping; no identity trusted from request alone.
- **P015**: exact scoped subject operation resource version -> matching receipt, expires, allowed_fields; revoked false.

The frozen workstream envelope is retained, operation payloads are closed at the module boundary, and native owner contracts remain unresolved. The module may import only the frozen reference core; no sibling runtime import. Fixture ports are explicitly injected and do not grant any real permission.

## Owner references

- Konnaxion: konnaxion.civic-context. No finalized civic decision or native state write.
- Orgo: orgo.operational-work. Orgo owns case/task/effect; no direct state write.
- Koali-Spaces: koali-spaces.host-surfaces. Host owns admitted routes/Space lifecycle; no duplicate shell.
- Kor: kor.mobile-projection. Owner-filtered projection; no cross-tenant inbox.
- Konfid: konfid.policy-binding. No universal app grants; app-local policy authoritative.

Run `python -m unittest discover -s workstreams/platform/access-policy/tests -v` from root.
