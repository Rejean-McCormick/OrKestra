# P015 — Revised candidate review

Status: **implemented and tested locally; pending maintainer admission and I003 review.** Native owner adoption, authorization and deployment remain unresolved. No runtime owner calls, writes, signature validation, custody, publication, private audit exposure or qualification were performed.

## Checkpoint audit and decisions

The checkpoint implementation resolved a catalogue reference but never computed the archive or member hash in that operation; the generic trace's integrity-only flag did not distinguish declaration from byte verification; most nested schemas were permissive and the local tests had only two test methods. The revision narrows module.py to the three owned operations, adds strict schemas, conditional verified archive-member mode with an exact injected local port, exact binary/UTF-8 hashing, deterministic iterative scoped ancestry and negative tests. It retains the original reference-only operation and fixture authority contract. No shared namespace was edited. All evidence generated here is candidate-only.

Both frozen source pins matched actual bytes:
- upstream: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`
- ecosystem: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`
- Expanded SmartDump raw archive SHA-256: `d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526`

All five owner archives and all eight selected catalogue evidence files were verified by the new module against their actual supplied archive bytes. Availability remains snapshot-reference-only and adopted_contract is null for each. Owner AGENTS.md instructions and additional documentary contract pointers were consulted; no owner contract capable of admitting OrKestra P015 was established.

| Owner capability | Archive SHA-256 | Exact member locators / SHA-256 |
|---|---|---|
| koa-digital-ecosystem.owner-contract-map | `35e363c542117e3196bebf2c624b2d6c5d9452d73820cd260b66041ed707eae5` | `docs/2-Technical-Reference/10-system/authority-map.md` — `8524b0a3e418dd22c1facbefe6c2f8f4d32a7d675723fd159c070bd7cc3103a8`; `docs/inventory/GRAPH_REGISTRY.md` — `42de6a36d88fb740b9396853a40f3504acda2a65445ba9bc51c8e182ab20dc00`; `docs/inventory/repositories.json` — `8e1d959d77195a3961add978765bb7bdba9e9736d501b63eab2daa2840634f07` |
| mediatheque.evidence-custody | `0699a16a3a55023af540f4bfe2b8f0638ffc9380e6844777b1079485cae1fc1d` | `README.md` — `985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990` |
| kristal-framework.semantic-contract | `4a1e90073405ff489e13874f7645b8cdd83262adb449851dddb8dc6305d9fe46` | `docs/08_AUTHORITY_PROVENANCE_AND_TRUST.md` — `3f39a7a8ad68b1a8ddc80060255d8e4f9f6fc13fe9b36c25e545b006aeaa10ce`; `contracts/v11-compatibility-lock.json` — `32acab1d998b75c591e3f047494ed053b408c7f29d2de3dc2e2a3ee12e02a1fe` |
| interaction-kernel.adopted-profile | `f022e56e813a9ee4f830a0757eac945d05bc042857a90d27894d72e2162b6887` | `README.md` — `3612e79962888bc04aadf8be51d42b6e497bf6bbe5abe8b4f543c924ba6680fe` |
| koa-audit.private-audit | `1de66683b91b1e12ba63297634ce3e0c9ef7016ea08dfb4adb2a7fa54d08e024` | `README.md` — `6b1dbeb8bb1d3a7b5bb160a09a36e4361e48ea3140909f25417b950603de5a99` |

### Additional owner contract context (not adopted P015 interfaces)

- C0 `docs/inventory/CONTRACT_REGISTRY_A11.md` (`2863d60ac6b954fedb10f7fcd4bb3fc30c07d2b06ae42636d2eb5d3c65493c8e`) and `docs/2-Technical-Reference/40-integration/contract-map.md` (`2688b098cac5188f26bf2907aa7a06c084aba553061d6cbbbe78fe7b15ccb0b5`): discovery only, owner contract authority and exact adoption remain distinct.
- Médiathèque `contracts/kristal-ik-1.1/README.md` (`0ffe15f74a4b2c8016520392bc62e6f076453925b03648d285be07570511106a`): existing pinned IK 1.1/Kristal 6 export boundary applies to its own exports, not P015 and not local filesystem exposure.
- Kristal v11 compatibility lock identifies `11.0.0-draft.1`, not an adopted OrKestra protocol.
- IK `contracts/contract-catalog.a11.json` (`34842328c61b78762592e0bbcfade0c0bebaa64b22f1c4d9c767391cb087bcc5`) and `contracts/locks/konnaxion-orgo-adopted-v1.lock.json` (`cc391cfc5494f043fdde4fcf5c309d3df9d8ad0c6d6589ba713fd7cbe41027db`): the latter concerns Konnaxion–Orgo only, not an OrKestra grant or deployment.
- kOA-Audit `docs/CONTRACTS.md` (`c0999f5c27fb8e479e5c8146f77dd25e52d67afa4236d7a80a8cd6093c66044d`): offline observations and historical records are not authorization or release contracts.

No right to redistribute documentary bytes is asserted; they are not included in the branch ZIP. Actual snapshot evidence was used privately for exact byte identity verification only. No real personal records were added.

## Executed validation

| Check | Result |
|---|---|
| P015 unit/adversarial tests, with ORK_P015_SMARTDUMP pointing to supplied expanded archive | PASS — 14 tests, including 5 pinned archives and 8 exact member evaluations, no skips |
| Frozen envelope command for each fixture request/result combination | PASS — 12 pairs |
| Shared catalogue validation | PASS — 143 packs and binding overlays; 401 upstream refs, 55 ecosystem entries |
| Shared Python regression | PASS — 42 tests |
| Node launchpad regression | PASS — 5 tests |

Coverage includes wrong scope/version/payload digest, malformed request, explicit policy denial versus authorized missing, equal denied result regardless of existence, missing port, tampered catalogue/expected digest/archive/member, malformed base64, exact binary and Unicode bytes, conflicting/duplicate/oversized/unsafe selected member, DAG cycles, duplicate IDs, foreign/missing ancestors (identical blocked response), deeply bounded graph, stable ordering and all five evidence kinds. No claim of exhaustive security testing or native conformance.

## Integration decisions and unresolved issues

- Preserve existing version identifier as the reserved unadmitted draft; old module/contract bytes and reviewed manifest are not replaced automatically. I003 must review this candidate and update admission pins deliberately. New required trace result evidence_level field must be reviewed by downstream consumers.
- The current I003 static import allowlist excludes base64, io and zipfile. They are needed for bounded local archive verification; propose narrow workstream-specific review of these standard-library imports. No shared guard changes were made. Full I003 review is not rerun here because that would require shared staging/admission decisions. The existing manifest will reject changed module/contract hashes until reviewed.
- Owner-native references beyond catalogue capture-date locators remain unresolved. Actual grant resolution, scoped disclosure policy, source custody, reader/semantic identity validation, signature/JCS profiles, release receipts and independent audit remain owner-authorized future contracts. No actual native connector supplied.
- The graph is declared provenance, not byte verification or a proof of actual ancestry. Only the reachable authorized ancestry is traversed; disconnected evidence is not certified. The entire payload is scoped by the injected fixture-authority port; production policy and resource limits need independent review.
- Missing vs denied is deliberately separated only when the policy has authorized the reference lookup; foreign/missing ancestry shares the same safe unavailable outcome.

## Byte changes relative to master checkpoint

The following changed/new artifact digests are raw SHA-256. REVIEW.md itself is not self-hashed. The branch ZIP preserves the reserved path and all files are candidates pending review.

| File | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| `INTERFACE.md` | `24b5b5d50758f66b582aed313d6c81d4c00944d749a0adbecd41a313222a1011` | `22ff0f129d431f59ee573368dbe6bb4895902a8483ddef4d26d7b31907f716c9` |
| `contract.json` | `2364ea478c2bf72b0730cc11c6284dda523a216a5a8adbc8b818a05adf30e80e` | `252315b936c7d3d7cc89344188b026bbdf24c45109c09434ed36295402ebf01a` |
| `fixtures/request-resolve_ref-archive.json` | `new` | `78c932350d5c663f7059b30b822fbe80da93ddb408e02d3086c78af4fafe2c69` |
| `fixtures/request-resolve_ref-denied.json` | `new` | `d8e9471715f1bb966ab216059c0dcdfcfc6c69ec7203ccf532cbd4911653ad2a` |
| `fixtures/request-resolve_ref-missing.json` | `new` | `1b22683f59d9779fc69f15a3a0c683b2dfe6f1868ac8ac44f90dbd197c84a7c3` |
| `fixtures/request-trace_origin-foreign.json` | `new` | `3d8e85a78d54a070e2a1ef90680fcf5b297963778976ffef0e90710cec30cc62` |
| `fixtures/request-verify_digest-tampered.json` | `new` | `f82db26e3e5602518c6ba84ce1b8833e8c63783c123c601cd367b929af33313f` |
| `fixtures/result-resolve_ref-archive-blocked.json` | `new` | `699403ca24141b76db5ac479cf8a9919585510cc663ffc9a3dccb9a367f57758` |
| `fixtures/result-resolve_ref-archive.json` | `new` | `401f7143d7b076abcb0c2744c7c4bc0f0d3fef17b15d967080787ff538908d39` |
| `fixtures/result-resolve_ref-denied.json` | `new` | `dfc9ffaf7a0de005acb93ee825705d51fa105ddd33c05c01bebe48a4c346889f` |
| `fixtures/result-resolve_ref-missing.json` | `new` | `9d04c944e02727ab055c699ec034c4372eecd717fddb665473cb05dcc5c0a553` |
| `fixtures/result-trace_origin-foreign.json` | `new` | `1d1bda4e8fabee36f8d463d13882f6fb4f1dc2aa57772755c26f424ec9815f41` |
| `fixtures/result-trace_origin.json` | `e253a560c30eb06783e56f119d20b7737c613360a539dd1f3a1a12834ebf8e56` | `fab79c3e8082aab2bf8c63d19b3b497f857667826ca7abf3149fc6e7131b4360` |
| `fixtures/result-verify_digest-tampered.json` | `new` | `2f218e324e324d478a8548c846abacdeedb518bcbc06838ee54f6a5fa3cabd3d` |
| `module.py` | `b92a48504efd768c3e4b00ec3b0737f96fa3bbcbf9b50fd147266d62973648b6` | `b60e7bd790eeef007759280b0fddae42f1f8eede4f1d315c8fc4c38e7c285204` |
| `tests/test_module.py` | `8cbed56693c664446c635cc416678bd1a5348d4d8ca32d82275dddc448ce2fff` | `fa6569963590ffbea2f4759537f4b95d352c89432da8d332759edff093110ce7` |
