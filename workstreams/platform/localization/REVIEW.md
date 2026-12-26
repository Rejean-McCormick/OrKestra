# P024 — Review candidate, not admitted

## Findings and changes

The checkpoint and latest provided snapshot contained byte-identical P024 directories. The initial module contained generic, unused functions from unrelated domains and only checked record digest syntax. It returned the input translation unchanged, accepted a full-payload policy echo from only one port, did not enforce source revision or content integrity, silently filtered other scopes, omitted explicit resolved locale, had no revision conflict/replay handling, and had two broad test methods.

The revised module is confined to recipe-label operations. It uses exact local content fingerprints, scope and recipe source pins; revision/predecessor checks; pure compare-and-swap proposals; explicit exact/fallback/missing outcomes; exact owner-reference evidence pins; and scoped proof echoes on each required fixture port. It rejects ambiguous identities and unsupported projections, denies cross-scope records without exposing their content, and refuses all native effect modes. The owner projection reference does not claim translation fidelity, live availability, or an adopted native interface.

## Source verification and rights

- Original checkpoint archive SHA-256: 70ce4adf860dab40f32a01328c13902938a73b18994d4186845bb5e7ff7b7d34.
- Expanded SmartDump SHA-256: d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526 (equals frozen catalogue source hash).
- Frozen upstream SHA-256: b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f.
- Frozen ecosystem SHA-256: e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783.
- Read-only upstream source verifier: 401 references, 196 unique source files, zero mismatches.
- Read-only ecosystem source verifier: 55 components, 62 evidence files, zero mismatches.
- Seven P024 selected owner archive digests and catalogue evidence members independently checked. Native source locators/digests and additional observed document pins are retained in contract.json. No specific P024 owner-adopted API version/digest was established; null is deliberate.
- All data in the example payloads and tests are fictional. Actual owner evidence is only referred to; no native source text, graph, dictionary, private data or licensed corpus copied. Hash matches are byte identity only.

## Actual validation

Run against a clean extraction of the original checkpoint with only the reserved namespace edited (Python 3.12.16, Node v24.24.0). No consolidated overlay merged.

| Check | Result |
|---|---|
| python -m orkestra validate | PASS; 143 packs, 143 binding overlays, 401 upstream references, 55 components |
| python -m unittest discover -s tests -v | PASS; 42/42 |
| node --test tests/launchpad.test.js | PASS; 5/5 |
| python -m unittest discover -s workstreams/platform/localization/tests -v | PASS; 20/20 |
| python tools/check_workstream_contract.py for each request/result pair | PASS; 17/17 envelope pairs |
| python tools/verify_upstream.py and python tools/verify_ecosystem.py with expanded SmartDump | PASS; zero mismatches |

The module tests include exact/explicit fallback/missing locale, registration/revision/idempotent replay, diff, malformed envelope and closed payload, missing dependencies, wrong scope/version/payload/source/qualification proof, wrong projection evidence, missing/denied projection, tampering, stale revision, ambiguity, unsupported RuntimeSet operation, input bounds and adapter failure. They do not establish real permission or semantic equivalence.

## Open gates and decisions

- Deliberately limited locale grammar; no full BCP 47, script negotiation or language guessing.
- Compare-and-swap is a pure stateless proposal; concurrent persistence, retention and revocation need a reviewed caller store and policy resolver.
- Recipe and owner-object source digests are fixture-proven only; local label record digest is actually recomputed. No native cryptographic owner signature or real content/availability verification.
- Native language realization and semantic fidelity are outside scope. No runtime release, canonical update, native translation, index or corpus rebuild is attempted.
- The revised local operation and port schemas differ from the checkpoint; I003 must review compatibility and assign an appropriate immutable version before admission. Shared envelopes and files stay identical. The owner catalogue provides design IDs only; a separately reviewed profile with exact scope, mode, version, digest, owner-controlled permissions, freshness, expected receipt and independent qualification is required before real effects.
- P009/P015 are explicit fixture ports; no claims of sibling completion or actual interface interoperability. Full cross-workstream regression and native qualification are central integration gates.
- Module and changed-file hashes relative to original checkpoint are in checkpoint-digests.json. This draft is a review replacement candidate, not an admitted immutable version.
