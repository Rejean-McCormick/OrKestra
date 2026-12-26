# P001 — Revised candidate review

Status: **implemented and tested locally; maintainer admission and I003 review pending.** Local candidate registration is not owner-qualified interoperability, publication, activation or deployment.

## Audit of the master checkpoint

The original registry validated pack/binding shape but incorrectly treated P015 as its compare-and-set store, lacked a scope policy, did not require exact digest lookup, and delegated real atomicity to a test stub. Listing had permissive nested rows and could expose metadata from an unscoped response. The new implementation separates P015 provenance from P001 state ownership, requires exact initial and lookup digest pins, checks immutable source index bytes, implements caller-injected process-local atomic CAS with two exact content blobs and deterministic local validation receipt, enforces explicit scope and list-version disclosure, and validates closed result shapes. No unrelated baseline bytes were changed (original archive members outside this namespace compared byte-for-byte after tests). The original checkpoint was freshly extracted for this branch; the earlier P015 revision was not imported, overlaid, or executed.

## Frozen source evidence

- Upstream index SHA-256: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`.
- Ecosystem catalogue SHA-256: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`.
- Expanded SmartDump SHA-256: `d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526`.

All three owner archives and six selected member files were verified from their supplied bytes during the module tests; no native owner has an adopted P001 contract in the catalogue. Consulted owner instructions and relevant documentary owner contracts. Source verification demonstrates byte identity, never ownership or authorization.

| Owner capability | Source archive SHA-256 | Exact pinned member locators and SHA-256 |
|---|---|---|
| konnaxion-universe-worlds-manager.world-review | `c3ef6c50a65b5ad60ba6e114fe0009552d5a70960ce8cc480520c45fb37616d5` | `README_NESTED_MANAGER_V3.md` — `caff4e05dfa67b0d242c6fb535d4f8f15743e2a97a97bb3699534dee9056909a` |
| kristal-manager.federation-registry | `0f09a1a0a49ab9411551d4d9917ed565fc19facd85249c139d03851ad6baac6d` | `docs/FEDERATION_CURRENT_R9.md` — `f3363ff691271fbaf2bfb96756359fe976af46cc439ad2e0ac2753ef04371636`; `docs/SEMANTIC_RECONCILIATION_V515.md` — `c4f9fefb12fce6636f3f010f263f76558d2705f0553ac4dd54082e27ff3117f0` |
| koa-digital-ecosystem.owner-contract-map | `35e363c542117e3196bebf2c624b2d6c5d9452d73820cd260b66041ed707eae5` | `docs/2-Technical-Reference/10-system/authority-map.md` — `8524b0a3e418dd22c1facbefe6c2f8f4d32a7d675723fd159c070bd7cc3103a8`; `docs/inventory/GRAPH_REGISTRY.md` — `42de6a36d88fb740b9396853a40f3504acda2a65445ba9bc51c8e182ab20dc00`; `docs/inventory/repositories.json` — `8e1d959d77195a3961add978765bb7bdba9e9736d501b63eab2daa2840634f07` |

Documentary context (not P001-native contracts):
- C0 `docs/inventory/CONTRACT_REGISTRY_A11.md` (`2863d60ac6b954fedb10f7fcd4bb3fc30c07d2b06ae42636d2eb5d3c65493c8e`) identifies registry discovery versus owner-specific adoption and independent qualification. The architectural owner map is not an active deployment list.
- Worlds Manager README documents nested v3 YAML and owner-local explicitly confirmed Load Universe. The captured interface references Konnaxion Worlds v0.3.7 but does not provide an adopted OrKestra admission interface.
- Kristal Manager R9 records `koa.manager.current-federation/1` for its own candidate sealed private registry; the pinned R9 document is the observation, not a P001 contract digest. `docs/GITHUB_FEDERATION_MANAGER.md` (`02c5ef743a7e8e624e8ada124474b1a6ebed5f1dc8e053aa49d87a01cc4a7ab2`) preserves private routing, canonical ownership and non-promotion.

Rights: source bytes were read locally for exact verification. No archive, private route, actual records, credentials or native contract authority are redistributed. The supplied fixture reuses the fictional starter-personal pack and its binding proposal; no live domain state. All scope authorities are explicit test doubles.

## Executed checks

| Test | Outcome |
|---|---|
| P001 unit/adversarial/concurrent tests with supplied SmartDump via ORK_P001_SMARTDUMP | PASS — 21 methods; 3 exact owner archives and 6 exact member files, no skips |
| Frozen workstream-contract checker for each request/result fixture | PASS — 12 pairs |
| Shared catalogue validation | PASS — 143 packs and 143 overlays, 401 upstream references, 55 ecosystem components |
| Shared Python regression | PASS — 42 tests |
| Node launchpad regression | PASS — 5 tests |
| Original checkpoint files outside workstreams/platform/registry/ | PASS — no original bytes changed |

Tests establish exact-byte idempotency; both pack and sidecar competing digests reject; missing/blank/null overlay and missing/null overlay pin block; duplicate/nonstandard JSON, unsafe IDs, wrong version, wrong schema, cycle, malformed operation and size limits reject; unknown capability or locator and frozen index pin mismatch block; denial/revocation or forged acknowledgement blocks without metadata; denied existing and absent lookups are equal; scoped version allowlist hides other revisions; exact resolution validates returned bytes, metadata, digest and receipt; fake P015 mismatches block; store corruption and forged metadata block; capacity rejection leaves no row/blobs; eight concurrent identical admissions create one row and two immutable blobs with seven idempotent outcomes; two concurrent competing submissions produce one success and one conflict with no orphaned blobs. Numeric version ordering and scope partition exercised. No native_effect true result or owner_admitted/deployed promotion.

## Decisions/limitations for I003 and later gates

- Revised P001 request and result shape changes are intentionally incompatible with legacy unscoped callers. Integration must update callers and explicit admission pins after review; do not replace the old digest silently. P015 dependency now uses the prior P015 candidate's verify_digest and resolve_ref envelope shapes. P001 tests use an explicitly injected provenance double, not actual cross-module wiring or approval of that candidate. The prior P015 change remains independent.
- The new registry-store port owns caller-local CAS; P015 never receives store operations. The store is implemented in P001, process-local, bounded, locked copy-on-write with no crash persistence, durable multi-process transaction, or real database. A production store and transaction policy must be independently reviewed; policy check and CAS are separate in this fixture model. No native permission granted. A store error after its own commit is an unknown local outcome; exact payload replay is idempotent.
- I003 currently uses a narrow module-import allowlist which does not include threading. RLock is required for tested atomic concurrent writes; propose a narrowly reviewed allowance, no shared patch included. Original reviewed-module manifest rejects the changed code and contract until deliberate review. Full I003 gate not executed by this branch.
- Within each registry scope, immutable key is exact scope+pack ID+version. Distinct candidate library scopes intentionally isolate even matching pack IDs; central maintainer must reconcile candidate version conflicts before global catalogue admission. No native owner or global C0 registry state copied.
- Local receipt fingerprint is deterministic and correlated with metadata pins, not a signature, not an authorization, not a factual/editorial endorsement and not independent qualification. Real owner contracts, exact native version/profile evidence, ACLs, source license review and owner qualification are still unresolved and owned externally. Native handoff remains blocked. Scope policy port must later be backed by a reviewed authorization system; no live grant or session supplied.
- The P015 catalogue-reference mode used during candidate admission validates documentary pointers only; source archive byte verification performed separately by the supplied-source test is not equivalent to native interoperability. No source network request made.

## Byte changes relative to the master checkpoint

Values are raw SHA-256. REVIEW.md is excluded from its own checksum table. Original reserved 0.1.0 is a draft candidate identity; changed bytes require reviewed admission, not silent replacement.

| File | Checkpoint digest | Revised digest |
|---|---|---|
| `INTERFACE.md` | `c8b370e3bf41308a5e3fce24bd39bad0662871e5e0772f3fdf10caabed20d15a` | `14bb6306d106542ce9ae5f9f9985b55fa39d11b5df88479a7684d1eb7716034b` |
| `contract.json` | `b0f0e10e9c3179138122f28858e3dadd96fc6ffbf324637af7076e21fac87ccc` | `a58b6a0c71ee304a391d7187f7d1669b91ea79318e76e9ffe9b01b7c31d48c85` |
| `fixtures/request-admit_candidate.json` | `216d9d675ce6c3c9cf5a0ae4ca08a784c96337cc754a2d477c8e3b213249fde5` | `1c6427623c47c4732cddb7d93508edc41e972b927054a208d784aec8770ba1bb` |
| `fixtures/request-blocked.json` | `a3a7e6ea420744ac2fd24160a0dddab9e73bf56855ead7cbd01a4e177fb1b7d5` | `eaf5c9ae20700c3ece23fc3374cc987f71980ba29f05f9e3c0dd38939e647a1f` |
| `fixtures/request-conflict.json` | `new` | `a6e20bd104623c178629d61d25bae1821bf5ebff95dc49c54f5f4dc424ea1e38` |
| `fixtures/request-denied.json` | `new` | `d95dfc82b62819cfcd1722f41ecf926c5dc5d88f1d56eb57e29dbe62f9291022` |
| `fixtures/request-idempotent.json` | `new` | `b22cb0925e4b90e3f84ed62502ff91ef5da9c7e60383044b3d2cd6023d74668b` |
| `fixtures/request-list-hidden.json` | `new` | `dee37e7258b10601b702d8d208a8a0ce888ee1321b6374d3f86a9575c55b3e5c` |
| `fixtures/request-list_revisions.json` | `059cb6c0f616fac16be4e351d47cac17d735ced968f14df923c4af764d3381f8` | `9131c645cfe6b01b1e3578575368222f00c1259f761440d16ed29138d0ee88dd` |
| `fixtures/request-malformed.json` | `9bca96ea06a886d34ae5c6406f4255e0857e7deeeea91b59b520a9a7f8132611` | `ba9f4e491d2088d5e7a5c3f54fb5447aaee8638bb585f5e826c6e3e10541a21e` |
| `fixtures/request-missing-sidecar.json` | `new` | `1d001080ea4135c8909809b8b53b67cb844182e39df5498890cc0fd4ef2ee144` |
| `fixtures/request-resolve_revision.json` | `757a0081452561df6f8bc84894176f8f89ab3d4d08d238a89fbc09815ef95a88` | `49aa17d0788cfb84791beadb9a636e0cfd62adb7f81692d6bca2f884a76b1eae` |
| `fixtures/request-unknown-owner.json` | `new` | `f0f1af2671a429bd6bede2338623a50aeaacbbe7d5b510e9642a7f7688a98f3b` |
| `fixtures/request-wrong-version.json` | `new` | `61958bfc73d86cfee68414ce0fe5ac984637bdf884391007cff323ce43765d76` |
| `fixtures/result-admit_candidate.json` | `edfe3c56f33bccb3c8efa769afbc174fbbd487df23b3fff4c215846da5c4a339` | `8cbf78c0bb289b8cacc0ddd988097d0a05436f46709c409c184cfb532429551b` |
| `fixtures/result-blocked.json` | `151c6c74b6d9d4eaa9fe0a90e64185d84a2e9f5908ad99e1f0099212b2465eb0` | `3d5f49b4e3762f2313bc45673c00f400c5791a0b09f23306314a9eee832d1988` |
| `fixtures/result-conflict.json` | `new` | `0bab05ca5f21a06a8cd1b40c5ab648cbc90f8a1a226fe7cc34385f29ecbfd240` |
| `fixtures/result-denied.json` | `new` | `840030f2d7576903165673d6514aecda800d0b2b316d08e2cd2df8135d934065` |
| `fixtures/result-idempotent.json` | `new` | `f16694136bfe3d90286c6d368667050764bea878e7637dc04081729df55f553c` |
| `fixtures/result-list-hidden.json` | `new` | `49c6d9d44d3c87875d03758084ffc4768596ef385b6ef80ea46c1a6a7bd2b011` |
| `fixtures/result-list_revisions.json` | `6dcba89097dba722b90587b8bda7991bff8487901cfb093ca5e6237e08936efd` | `4255277be8702f5e1fd42a4c8f586a183aa42a73952b3f230184146313ebc128` |
| `fixtures/result-malformed.json` | `e1a90ad02ef156c321ba5c6d401822258b631ef282d09f6f44967ea49877a256` | `2771cfe874ed6b873de633bc0b8b22ea61464037562b1017db36befd6fec8db1` |
| `fixtures/result-missing-sidecar.json` | `new` | `386862d66551fd66d0df59b9892b1550ed6cba029e3a26fc0bdc4f2ed5a35920` |
| `fixtures/result-resolve_revision.json` | `2339e13a67987c458b317f875aed6f4930b02a579c152c96b359ffa13750d3c0` | `dc33c5b55618ae1628b77792ecf4dacdccaf3544320d4e011f977378c5e99c7b` |
| `fixtures/result-unknown-owner.json` | `new` | `fe5fac5ba699ba542675605531c894bd01c91eab0abd6051455532969ecdfc94` |
| `fixtures/result-wrong-version.json` | `new` | `f3d62b5595ea71cfa42ffff4912831064b6b007fa4ce2b6c4752ab81aa915615` |
| `module.py` | `7734025a82a6a209c3829e8eece229184c042cbb76f34a4fb3402604dd1d928f` | `20feb60bfd7798704731e1fdd518331c523605fb786e3b19bb0cd78cdc658038` |
| `tests/test_module.py` | `0c7124d4dbb6ca6620d8f5065266d23b33dfac5aecf2351d59843dabe16eabb3` | `268c5688db2966a79db488d60c9d5731ab5574d269c3e53c5e18136a6d51f08a` |
