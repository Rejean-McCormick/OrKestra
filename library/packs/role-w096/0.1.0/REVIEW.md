# R096 review — 2026-12-23

**Status: revised locally implemented and tested synthetic candidate. Not an admitted immutable revision, owner qualification, publication or deployment.**

## Source and rights verification

- Expanded SmartDump SHA-256 `d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526` matches catalogue source pin. Both frozen indices verified untouched: upstream `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`; ecosystem `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`.
- W096 kOA-Workflow_Code_snapshot.zip / data/roles/W096.json exact SHA-256 `2071cdd7d1f586ca4fcd59ea773984f96c845c6ab3ef72b6eec3c3ee08e1230f`, upstream snapshot version 1.2.1. Verified all six D/M IDs, actors, dependency edges, source guards, M04 interruption/recovery/proof, source privacy and measure. data/patterns.json byte hash `af27348ad470befa2ff4dd4e3936b1bb890ea7d630b3be86078d460bdfe49334` verified. Closest collaborator source analogies verified: W076 shipping and receiving clerk `dbc2e942fa0fdab4b8ff7f1ffde82dc36ad4f5ae848e9f086662a0bbec08b92f`; W074 transport dispatcher `7bb541eca28d9a748f10d8058dae648951238bc369df4624c0e35c43c7276fca`; W008 public transit rider with named Service planner actor `d137bdcb68550ae3690be2aa495ac85934fe56e22cd1d5df0f3510ca80a54d9c`. No separate exact authored W role for the three material collaborators; analogies do not confer role equivalence or permission.
- Verified all six referenced owner archive digests and all eight indexed evidence file byte pins:
- koa-workflow.role-rehearsal: archive SHA-256 `3a890166f25207e3c912606d6dd4ca2f99036948073aa6a0e8bebb953ed687eb`, adopted_contract=null;
  - docs/roles.md: `d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6`
- kontexte.mission-frames: archive SHA-256 `c55ee91b4170f4e769d3f9cdffaac5157dbbc9503d5b8868e1a5c220b06f06b8`, adopted_contract=null;
  - docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md: `71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854`
  - docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md: `e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9`
- katalyse.research-return: archive SHA-256 `29e9b24b3dc23350a8fda7f6ee191695e5971ab1c6782422048b4e744f646b38`, adopted_contract=null;
  - README.md: `7b700aadb5272e4606faafdadd00976236c9c6e479cf6add775d7a5d5be6175a`
- kristal-manager.federation-registry: archive SHA-256 `0f09a1a0a49ab9411551d4d9917ed565fc19facd85249c139d03851ad6baac6d`, adopted_contract=null;
  - docs/FEDERATION_CURRENT_R9.md: `f3363ff691271fbaf2bfb96756359fe976af46cc439ad2e0ac2753ef04371636`
  - docs/SEMANTIC_RECONCILIATION_V515.md: `c4f9fefb12fce6636f3f010f263f76558d2705f0553ac4dd54082e27ff3117f0`
- skope.source-discovery: archive SHA-256 `8d4946effa176bb00a09ab0615ced817b988b80704ce06acf99ee898569e3563`, adopted_contract=null;
  - README.md: `93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d`
- mediatheque.evidence-custody: archive SHA-256 `0699a16a3a55023af540f4bfe2b8f0638ffc9380e6844777b1079485cae1fc1d`, adopted_contract=null;
  - README.md: `985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990`

Additional owner evidence consulted in the supplied snapshots:

- Workflow docs/contract.md SHA-256 `58346703a6a81f974dad0799c3a46bcf9e4e104a324951d238206573ec823e79` documents exercise contract 1.1, not adopted OrKestra integration. Standalone Studio available in source, not run. Kontexte index names journal-exploration; source frame guidance distinguishes role grammar from server grants. No adopted native mapping.
- Katalyse source README identifies 0.3.0; docs/foundations/KNOWLEDGE_RETURN_LOOP.md SHA-256 `e88121b387c54eab1d2a53fd28743ca557eae1583662b252c19de51c4a4bbabb` retains Keen Konnect canonical authority. docs/implementation/V02_WORKBENCH.md SHA-256 `2e4382f28901b24e7056f7baf0a2aa1874605d2f68f4109a6314acf92681b7be` describes v2.0 target and typed working-copy interface, authorized subject/version checks, linked result not evidence admission. No adopted owner-native mode, profile, grant, job or receipt for W096.
- Médiathèque source authority docs/25_source_authority.md SHA-256 `806b21649a36811b1b4bda53566869c41e595b2a1bf81d5ac7596fdbcf52fedc` states durable source/snapshot and physical representation authority distinct from epistemic content. docs/26_encyk_source_handoff_v2.md SHA-256 `a5f647efffc778adda5b8ed208822922512082f90e9afb4c949bd0cebac9681b` describes local-only candidate evidence handoff 2.0.0, not deployed or adopted for OrKestra. Optional custody proposal only; no source UUID, locator or acceptance receipt issued. Source integrity does not prove counts or disclosure rights.
- Skope source EncyK handoff documentation (actual path: encyk/00_system/contracts/source-evidence-handoff/2.0.0/README.md) SHA-256 `b72674001eefe7a27731745de2514bd8a8aec8ccb297d37922a7a3d5ba8d62bd`; encyk/00_system/contracts/skope-pull/1.0.0/README.md SHA-256 `1b3f8deca4677340b17a02190595cb89b21f645a91c7ecfc8e606db138a58876` describes scoped pull-only source bridge, not authority for source claims. No acquisition needed or requested for fictional logs.
- Kristal Manager R9 defines private sealed registry contract koa.manager.current-federation/1; semantic reconciliation V5.15 explicitly preserves source and selection uncertainty. This arithmetic lab requires neither semantic identity reconciliation nor private federation. No second canon or registry is created.
- Consulted available snapshot owner instructions for these boundaries. Catalogue records all adopted_contract=null. No private data, live source or external factual source used. Source version and byte integrity are not current deployment/rights/qualification. No upstream code copied or redistribution right asserted; pointers and authored synthetic data only.

## Digest changes relative to checkpoint

| File | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| pack.json | e95834994f704d398223becee52ee2f25a0873276bade1a7c046819c4078ba96 | 85de234d0d7fb76446f4f83f65ea8336297f296bb6c2b742ca3575f61573e575 |
| bindings.json | eba9e7a25d8e39c4af737259a1efc06fbfaa7b862a2b56ebde881472ffd9bc1f | cb7a2036f2de3d189114407a4c4db7bed96d486032a254318d80f86b677ccd4e |
| check_replay.py | 9b74d58d650d14c2a337f27fb6af51d74e5f75b85d7b1cf6a9dd72fb3e5d1a43 | 99392f9884827048141d2c0cc3a3794848136c38a26824a2f9d55788dc7e672f |

Replaced abstract tokens with actual fictional data normalization, dated dispatch evidence, two-log row-level reconciliation and independent planner reconstruction. Added 4 concrete dossiers, verified collaborator role analogies and mobility facet; preserved exact source graph, privacy and success measure. Kept original totals, meaningful independent organization and disputed count revision variant. Explicitly retain held rows and all historical relief rows after correction, with exact revision links. Optional Médiathèque custody is material for permitted immutable source evidence, not required for local arithmetic. No gratuitous acquisition or federation. No shared namespace/schema/core/index edits; earlier candidates not applied.

## Actual executed checks

- `python library/packs/role-w096/0.1.0/check_replay.py`: PASS, 148 local verification groups across three scenarios. Three initial replays retain D01–D03, block D04–D06. Valid date/run/row/version-bound M04 recovery leads to all six complete only after unresolved counts are corrected and independent D06 agrees. Original 195 reported minus 20 excluded = 175 boardings, 7 active source rows, untraceable 1→0. Museum 125 minus 32 = 93, 8 rows, 1→0. Correction initially 157 reported, 3 held rows; after slip still 2 conflicting R4 rows totaling 42 reported. Revised active 155 minus 20 = 135, 7 active source rows, 3→0. Historical relief revision's three rows preserved and explicitly superseded. All totals labeled boardings, not individuals.
- Tests reject missing/wrong-scope/wrong-date/wrong-run/wrong-revision/unrelated/duplicate slip, missing and wrong takeover evidence/time, zero-count ambiguity, absent source guard, cross-scope log, mismatched planner count or source pin, changed raw count, duplicate raw ID, rider identity field, boolean count, missing/explanation-corrupted lineage, unreviewed correction and wrong disclosure permit. Independent branches survive a denied peer guard. No partial result projection.
- All `--scenario`, `--before`, `--trace`, `--planner` runs for original, transfer and correction: PASS. Planner method traverses dispatch plan from exact active source evidence without using analyst grouped results or expected fixture values; shares normalization validators but separately performs accumulation and trace comparison.
- Read-only `python workstreams/integration/role-admission/verify_roles.py SMARTDUMP`: PASS 100 source maps inspected, R096 exact six decisions and three scenario records confirmed; not execution of sibling implementation.
- `python -m orkestra validate`: PASS (143 packs/143 overlays; 401 upstream references; 55 ecosystem owners).
- `python -m unittest discover -s tests -v`: PASS (42).
- `node --test tests/launchpad.test.js`: PASS (5).
- `python -m orkestra preview library/packs/role-w096/0.1.0/composition.json`: PASS, exact revised pin and two local model contexts.
- `python -m orkestra assembly library/packs/role-w096/0.1.0/assembly.json`: PASS, fingerprint `a985b20713f005a04856ef9a758361a83c7b2071f4f1d091ce114b3c66a3ec29`. Both scopes required owner-handoff blocked, optional evidence-custody-proposal unresolved, owner_approval=false, native_importable=false, native_effect=false, cross_scope_data_access=false. Tampered bindings digest: rejected, exit 2.
- All 1,769 unrelated checkpoint files verified byte-identical against original ZIP.

## Known limitations and integration proposal

Only synthetic scoped aggregate data and simple one-count-per-assigned-run exercise. This is not a production transit data pipeline, owner log store, operational task system, truth engine, multi-day scheduling system, universal deduplicator, canonical correction ledger, access-control engine or ridership estimator. No real signed source rows, humans, rider identities, approvals, credentials, native return/custody, deployment or publication. Local source hashes identify fixture bytes but do not authenticate actual owners. The independent planner shares normalization proof validators; a separate human reviewer and real independently governed sources are still needed to qualify actual use. The source measure addresses traceability of the active source rows, not missing unrecorded real trips, missing source coverage, human performance or factual accuracy. Historical revision lineage is preserved separately; all conditional holds prevent projection. A real aggregate disclosure still requires agency/research owner permissions and review. Native owner contracts, precise adopted profiles, actual policy, source rights and verified receipts remain unresolved.

I001's archive inspector currently recognizes a single reviewed replay checker digest plus restrictive imports. This candidate uses datetime, hashlib and sys in addition to json/pathlib to verify dates, pin evidence and provide independent replay CLI. Maintainer must inspect exact new digest/source/import policy before admitting or running this branch via I001. Gate not rerun or bypassed. Changed bytes require explicit immutable revision decision or new version; earlier contributions not automatically integrated.
