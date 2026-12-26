# R052 — Review of revised local candidate

**Decision:** Submit namespace for maintainer, domain and rights review; no automatic immutable admission. The reserved candidate version remains 0.1.0 solely for isolated review. Changed bytes must not replace previously admitted immutable bytes or their pins without a maintainer decision (new immutable version if already admitted).

## Audit and implementation

The checkpoint already mapped five source decisions and the M02 exception. It checked generic evidence tokens, but did not validate the actual appointment, alternate acceptance/expiry, package identity, returned-package appointment, receiving time, visitor receipt fields or private curator resolution. This revision retains stable model, recipe, scenario and original role IDs, expands visitor and curator recipient roles based on W052 and verified analogies, and replaces generic tokens with scoped scenario-specific records and a read-only W052 proof checker. Three separate scenarios demonstrate the original wrong-exhibition return, unclear destination corrected by a donor reference, and withdrawn alternate with explicit owner-designated backup acceptance. The second and third are local analogies, not native W workflows. The minimal receipt and internal notification are segregated. Kontexte reference is optional; the optional Konfid reference explains authority scope but is not an implementation or required operational coupling.

## Source evidence and rights

Frozen upstream index SHA-256 `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`; ecosystem catalogue SHA-256 `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`. Both exactly match.

- W052 `data/roles/W052.json`: `f78e5d3fa66f57ecee2de1136c10963906ead197b37a4e0f64aa9f92ed6a82d8`. Independently compared all five decisions, patterns, actors, source station references, guards, prerequisites, exception (M02 before D04), measure and privacy boundary; all six pattern IDs verified in `data/patterns.json`.
- W076 `data/roles/W076.json`: `dbc2e942fa0fdab4b8ff7f1ffde82dc36ad4f5ae848e9f086662a0bbec08b92f`; receiving clerk item counts and receipts, analogy only.
- W072 `data/roles/W072.json`: `e6e5e75014356435e8710272445bd982ebf0cc3cea0a96c93c71f6185924978f`; courier documented custody, analogy only.
- W097 `data/roles/W097.json`: `656b88c04b6b85d3f4d62eec3e2daf3736a847b7c39b916a78dc77155a9ae768`; restricted record/receipt visibility analogy, not curator role identity.
- All 401 retained upstream refs and all 55 ecosystem components/62 evidence file bytes independently verified, no mismatches. Owner docs/contract review reused previously verified common baseline where identical; no source archive code executed.
- kOA-Workflow `docs/roles.md` SHA-256 `d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6`; `docs/contract.md` `58346703a6a81f974dad0799c3a46bcf9e4e104a324951d238206573ec823e79`; `docs/studio.md` `04e105abd74bb77899026af7306b614677bbbe8054da04d9f09af4dd4afd105a`. Exercise references do not establish identity, authority, or native operational state.
- Kontexte `docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md` `71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854`, verified existing `colis-egare`; `docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md` `e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9`. Frame analogy, no operational adoption.
- Orgo `README.md` `43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc`; owner Work boundary/contract `docs/Technical-Reference/CONTRACTS.md` `67299c88cf0a93f7b276e3397635e1c19d6838692b995f32d8df94c3a73e664c`; `docs/Technical-Reference/v3/3-Orgo v3 - Task Case and Workflow Contract.md` `07b9e69fd6c1d2d96afa0e17a0d9ee91d031d7f8fc4b9e82031864cc681778ed`. No adopted appointment, custody, receipt or message bridge demonstrated.
- KeyFlow `README.md` `0d1442e3e0de42a36d7951e96424be25d7ee1bb3f48844f807ba7bd529c806fe`, local 0.1.0 form preview and implementation limitations; not selected.
- Konfid `docs/BRANCH08_POLICY_BRIDGE.md` `c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825`: verified raw Konfid HTTP versus typed kOA policy envelope mismatch and SPEC_DECISION_REQUIRED transport decision, short-TTL/receipt boundary. Owner instructions and README state IdP authentication, policy decision, owner enforcement and review are separate; no universal app grant. No production transport, signed policy response, bridge/TTL test or owner authorization asserted here; the fixture validity window is invented simulation data, not Konfid TTL.
- All five relevant catalogue owner archives and every selected member digest verified. Each availability remains snapshot_reference_only with adopted_contract null. Source hashes establish bytes, not rights or operational availability.

Sources are reference-only for the supplied private design exercise; no redistribution/third-party rights established. No external public fact, real delivery, actual visitor/staff details or other personal records. All dossiers fictional/not_applicable; no source record with unsupported rights. No real signatures, appointment, authorization, custody handoff or notification.

## Tests actually executed (2026-12-23)

Python 3.12.16, jsonschema 4.26.0, Node v24.24.0. The repository was freshly extracted from the consolidated checkpoint. R051 was not merged; all unrelated namespace members remain untouched.

| Check | Result |
|---|---|
| python -m orkestra validate | PASS: 143 packs, 143 overlays, 401 refs, 55 components |
| python -m unittest discover -s tests -v | PASS: 42 tests |
| node --test tests/launchpad.test.js | PASS: 5 tests |
| python library/packs/role-w052/0.1.0/check_replay.py | PASS: 6 unittest methods, covering 3 scenarios, scoped envelope, semantic, variant-specific and privacy subtests |
| python -m orkestra preview library/packs/role-w052/0.1.0/composition.json | PASS: exact revision design preview; native_importable=false |
| python -m orkestra assembly library/packs/role-w052/0.1.0/assembly.json | PASS: two independent contexts with required owner-handoff unresolved; blocked both; native_effect=false, native_importable=false, cross_scope_data_access=false |
| Corrupted binding digest in in-memory assembly request | PASS: rejected with missing pack/binding overlay or digest mismatch |
| python tools/verify_upstream.py SMARTDUMP.zip | PASS: 401 references, 196 unique files, no mismatches |
| python tools/verify_ecosystem.py SMARTDUMP.zip | PASS: 55 components, 62 evidence files, no mismatches |
| Namespace isolation against original checkpoint ZIP | PASS: all 1769 unrelated members byte-identical |

Assembly fingerprint `657f8724fcab1c040b3258a5c7a039fbe36c3cf158e672d00a65f0465a7d4d12`.

Local replay: original 13 minutes (2 accepted, 1 returned, separately agreed appointment); transfer 12 minutes (2 accepted after confirmed label, 0 returned); correction 15 minutes (2 accepted by specifically designated backup, 0 returned). Held D04/D05 have unknown final wait, not zero; proofs D01–D03 remain recorded. The checker rejects mismatched scope/appointment/visit/actor/revision, unreviewed private match, missing or invalid alternate permission, wrong counts and duplicate or missing package IDs, unsigned/out-of-window custody, unagreed return appointment, unverified donor reference, unreviewed backup or withdrawn authority, wrong recipient or revoked visitor/curator, private field injection, wrong custody notice and incomplete host resolution. Tests review fixture consistency; the checker never grants permission, contacts a recipient, mutates state, signs legally, or executes a real handoff.

## Limitations and maintainer decision

- Native Workflow Studio documentation was inspected; no actual owner-native rehearsal/import or service connection run.
- Fixture time/identity/policy evidence is self-contained and does not authenticate real identities, signatures, rights, physical custody, source evidence or completeness. The recipient projection does not secure raw fixtures; never insert real data. Actual dates/times, item identification/physical checks, authorization, revocation, storage, notification receipts and retention belong to owners. No operational deployment.
- Exact Orgo or relevant collection-owner interface, adoption, action scope, supported mode, permission/expiry, receipt verification and independent qualification are missing. Konfid production transport must be resolved by its owners if used at all. Local app authority remains necessary; no adoption or integration inferred. The source station names are not API contracts.
- Review analogical role references, transfer and withdrawal scenario semantics, receipt fields and source rights before admission. No shared schema change proposed. Cross-track reuse is proposed only.
- All prior and revised namespace member hashes in changes.json; original version remains the checkpoint, not silently overwritten. No native qualification/production claim.
