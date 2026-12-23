# P011 — Personal selection and permitted reference watches

Local simulation interface, version 0.1.0.

Watch preferences are local design intents, no rights conveyed and no cross-Universe push. Source/current access checked first, withdrawn revisions skipped.

## Operations

- `follow_topic`: request/result schemas in contract.json; example input `fixtures/request-follow_topic.json` and paired output `fixtures/result-follow_topic.json`.
- `resolve_follow`: request/result schemas in contract.json; example input `fixtures/request-resolve_follow.json` and paired output `fixtures/result-resolve_follow.json`.
- `propose_delivery`: request/result schemas in contract.json; example input `fixtures/request-propose_delivery.json` and paired output `fixtures/result-propose_delivery.json`.

## Proposed fixture dependency ports

- **P008**: Future identity mapping.
- **P009**: read-watch exact scoped topic authorization fixture.
- **P010**: scope/topic -> same scope/topic, revisions [{scope,topic,version,digest,visible,withdrawn}].
- **P021**: save-intent -> exact intent echo.

The frozen workstream envelope is retained, operation payloads are closed at the module boundary, and native owner contracts remain unresolved. The module may import only the frozen reference core; no sibling runtime import. Fixture ports are explicitly injected and do not grant any real permission.

## Owner references

- Konnaxion: konnaxion.civic-context. No finalized civic decision or native state write.
- kOA-Wormhole: koa-wormhole.context-navigation. Offline demo; owner resolver rechecks permissions and return point.
- Kor: kor.mobile-projection. Owner-filtered projection; no cross-tenant inbox.
- Interaction-Kernel: interaction-kernel.adopted-profile. Exact adopted bilateral profile and TCK; no universal bus.
- Konfid: konfid.policy-binding. No universal app grants; app-local policy authoritative.

Run `python -m unittest discover -s workstreams/platform/subscriptions/tests -v` from root.
