# P007 — Recipe lifecycle and owner receipt tracking

Local simulation interface, version 0.1.0.

Fixture receipt validity checks exact scope, subject, version, digest, effect, expiration; independent diagnostic owner required in actual native gate.

## Operations

- `prepare_build_intent`: request/result schemas in contract.json; example input `fixtures/request-prepare_build_intent.json` and paired output `fixtures/result-prepare_build_intent.json`.
- `explain_upgrade`: request/result schemas in contract.json; example input `fixtures/request-explain_upgrade.json` and paired output `fixtures/result-explain_upgrade.json`.
- `verify_receipt`: request/result schemas in contract.json; example input `fixtures/request-verify_receipt.json` and paired output `fixtures/result-verify_receipt.json`.

## Proposed fixture dependency ports

- **P006**: Future candidate artifact resolver; no artifact load.
- **P008**: Future identity resolver; policy fixture binds subject.
- **P009**: scoped lifecycle-review request -> scope/subject/operation/allowed/revoked.
- **P021**: exact receipt request except now -> exact echoes, valid/revoked/expires; not cryptographic owner verification.

The frozen workstream envelope is retained, operation payloads are closed at the module boundary, and native owner contracts remain unresolved. The module may import only the frozen reference core; no sibling runtime import. Fixture ports are explicitly injected and do not grant any real permission.

## Owner references

- Konnaxion-Worlds: konnaxion-worlds.world-pack. Owner accepts and assigns WorldRelease; preview never activates.
- Konductor: konductor.agent-run. No run/external effects; owner ABI and qualification required.
- Konnaxion-Capsule-Manager: konnaxion-capsule-manager.capsule-plan. Planning / nonprivileged owner manager, no deployment.
- kOA-Linux-Koali: koa-linux-koali.platform-admission. Platform owner release admission; privileged agent effects only by owner.
- KonnaxionDiag: konnaxiondiag.capsule-qualification. Independent version-scoped diagnostic; not self-qualification.

Run `python -m unittest discover -s workstreams/platform/lifecycle/tests -v` from root.
