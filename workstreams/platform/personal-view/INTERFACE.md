# P012 — PerspectiveSpec and owner-surface routing

Local simulation interface, version 0.1.0.

Grouping and return-point references remain per context; no native destination or draft content is loaded. Missing/denied context disappears before rendering.

## Operations

- `build_view`: request/result schemas in contract.json; example input `fixtures/request-build_view.json` and paired output `fixtures/result-build_view.json`.
- `filter_context`: request/result schemas in contract.json; example input `fixtures/request-filter_context.json` and paired output `fixtures/result-filter_context.json`.
- `explain_why_visible`: request/result schemas in contract.json; example input `fixtures/request-explain_why_visible.json` and paired output `fixtures/result-explain_why_visible.json`.

## Proposed fixture dependency ports

- **P008**: Future identity resolution.
- **P009**: Scoped read-view -> visible_ids; no denial metadata.
- **P011**: Future reference-watch intent input.
- **P010**: Future publication reference projection.
- **P019**: Future owner-profile qualification.
- **P020**: Future scope-preserving localization.

The frozen workstream envelope is retained, operation payloads are closed at the module boundary, and native owner contracts remain unresolved. The module may import only the frozen reference core; no sibling runtime import. Fixture ports are explicitly injected and do not grant any real permission.

## Owner references

- Konnaxion: konnaxion.civic-context. No finalized civic decision or native state write.
- kOA-Wormhole: koa-wormhole.context-navigation. Offline demo; owner resolver rechecks permissions and return point.
- Koali-Spaces: koali-spaces.host-surfaces. Host owns admitted routes/Space lifecycle; no duplicate shell.
- Kor: kor.mobile-projection. Owner-filtered projection; no cross-tenant inbox.
- Konfid: konfid.policy-binding. No universal app grants; app-local policy authoritative.

Run `python -m unittest discover -s workstreams/platform/personal-view/tests -v` from root.
