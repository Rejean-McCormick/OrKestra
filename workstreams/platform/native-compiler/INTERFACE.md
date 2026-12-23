# P006 — Owner-native candidate packaging

Local simulation interface, version 0.1.0.

Nested v3 owner requires universe.yaml and per-world world.yaml and scenario layout; this generator emits OrKestra mapping proposal only. Actual native schema validation and serialization remain unresolved pending exact adopted owner contract.

## Operations

- `compile_candidate`: request/result schemas in contract.json; example input `fixtures/request-compile_candidate.json` and paired output `fixtures/result-compile_candidate.json`.
- `native_preflight_report`: request/result schemas in contract.json; example input `fixtures/request-native_preflight_report.json` and paired output `fixtures/result-native_preflight_report.json`.

## Proposed fixture dependency ports

- **P004**: scope/plan_digest -> exact echo and worlds list.
- **P015**: version,digest -> exact echo and fixture-candidate profile; never adopted.
- **P019**: Future profile admission check; no native contract accepted.

The frozen workstream envelope is retained, operation payloads are closed at the module boundary, and native owner contracts remain unresolved. The module may import only the frozen reference core; no sibling runtime import. Fixture ports are explicitly injected and do not grant any real permission.

## Owner references

- Konnaxion-Worlds: konnaxion-worlds.world-pack. Owner accepts and assigns WorldRelease; preview never activates.
- Konnaxion-Universe-Worlds-Manager: konnaxion-universe-worlds-manager.world-review. Owner local preview/load; no automatic loader.
- Orgo-Worlds: orgo-worlds.operational-simulation. Fixture only; not real task/IdP authority.
- Interaction-Kernel: interaction-kernel.adopted-profile. Exact adopted bilateral profile and TCK; no universal bus.
- Konnaxion-Capsule-Manager: konnaxion-capsule-manager.capsule-plan. Planning / nonprivileged owner manager, no deployment.

Run `python -m unittest discover -s workstreams/platform/native-compiler/tests -v` from root.
