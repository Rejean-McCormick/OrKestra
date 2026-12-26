# R071 reviewer record — revised candidate

Date: 2026-12-23. Status: local fictional rehearsal and repository validation passed; maintainer admission, domain/rights review and native qualification remain unresolved.

## Checkpoint audit and changes

The original checkpoint already had valid W071 mapping, three scenarios, two recipes, owner overlay and a generic evidence-token replay checker. Gaps: no populated load bookings or timestamps, no correct elapsed-minute computation, no real fixture representation of a stale sheet or dated receiving receipt, variants mostly renamed, no explicit booking isolation and no selected Kor capability despite source mobile-copy recovery. This revision provides concrete independent booking/trip states, D02 and D04 latency, revision/digest comparisons, stated scheduled-stop and stationary conditions, retained notes, exact readback and dated fictional receipt; one variant preserves an unrelated load and another rejects a stale same-dock appointment. It adds scope-specific projections and a read-only reproducible source/assembly audit. Kor is an optional native handoff proposal depending on Orgo; Kontexte is optional reference. No unrelated namespace or shared file is changed. R059's revised candidate was not merged; a fresh checkpoint extraction was used.

| File | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| pack.json | `f574645f79d014ca169159eef05c9e716a6994d6ef2279a31e1b3c801a2b5ff8` | `38facd3f9c5b3ffac82fc867a8ff8107e6e2b64bb2afa6caf48c3f18048c3a6f` |
| bindings.json | `19acac3c69ca3616cae7458b6f95414dd629d195d867f53123f326911b823188` | `209a8c53e78710758fa3e98c65e54d87d95e03813ce20711bc81e378eb7cc6f4` |

The changed bytes are a different candidate under the reserved version. Require maintainer review and maintain both identities; if the previous bytes were admitted, issue a reviewed successor instead of overwriting an immutable version. `REVISION.json` records all file changes, including exact checkpoint and candidate member hashes.

## Source verification and rights

- Actual `kOA-Workflow_Code_snapshot.zip/data/roles/W071.json` SHA-256 `687b77130425f0de9871a7ca23423e3ba7e0fece940200d2f676b8317f21d4da` matched the frozen source entry. All six IDs, patterns, exact actors, prerequisite routes, place references and source guards compared to source; M45 exception, recovery, proof, success measure and privacy boundary compared directly. W074 is an exact focal-role title but separate workflow, W076 shipping/receiving clerk a closest receipt analogy; W072/W075 reuse proposals only.
- Frozen upstream SHA-256 `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`; ecosystem SHA-256 `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`. Both unchanged.
- `validation/evidence-audit.json` records actual archive/member digest evidence for all referenced W/M records, five candidate owners and all their pinned evidence entries. Verified Kontexte's exact existing frame ID `parcours-livraison`. Captured owner instructions/readmes reviewed, including Orgo authority over operational Work, Kor's owner-filtered surface and stale-action boundaries, KeyFlow local-only preview and no inferred authorization, and Workflow/Kontexte reference/mission limits.
- Captured owner adoption is null for all cited capabilities. The supplied capture is partial; current deployed interfaces, exact bilateral contracts, grants and supported operations are unverified. Source identity is not authority, facts, rights, or signature verification.
- Source references and adapted decision labels are for the supplied private design exercise; no upstream license grant or right of redistribution asserted, no source file mirrored. All newly supplied carriers, loads, dock IDs, notes, appointments and receipts are fictional. Four dossier records are fictional/not_applicable. No public-source candidate or private actual data used, no actual movement/access instructions included.

## Observed validation results

| Executed command or check | Result |
|---|---|
| python tools/verify_upstream.py SMARTDUMP.zip | PASS: 401 entries / 196 unique member files; no mismatch |
| python tools/verify_ecosystem.py SMARTDUMP.zip | PASS: 55 components / 62 evidence files; no mismatch |
| python -m orkestra validate | PASS: 143 packs and 143 overlays |
| python -m unittest discover -s tests -v | PASS: 42 tests |
| node --test tests/launchpad.test.js | PASS: 5 tests |
| python library/packs/role-w071/0.1.0/check_replay.py | PASS: 211 fictional assertion/check groups across three scenarios and negative cases |
| python library/packs/role-w071/0.1.0/check_evidence.py SMARTDUMP.zip | PASS: graph and owner evidence mapped; wrong pack pin, overlay pin and duplicate scope rejected |
| python -m orkestra preview library/packs/role-w071/0.1.0/composition.json | PASS: simulation only, native_importable=false |
| python -m orkestra assembly library/packs/role-w071/0.1.0/assembly.json | PASS: fiction-a and fiction-b blocked on owner-handoff; optional mobile-projection unresolved; no grant, effect or cross-scope data access |

Assembly fingerprint: `7b403ca4ac2b908d5da03dcd82aed4e8a0ed942303c40189201b7ef2a9815fa1` (local deterministic plan fingerprint; not an owner receipt). All tests ran against a fresh consolidated checkpoint containing revised R071 only. The original role-only intermediate failure note is superseded by actual successful full baseline tests on this revision. Logs and CLI outputs are included under `validation/`; computed scenario results are in `replay-result.json`.

## Interpretation and remaining acceptance gaps

- The source measure's local endpoint is D04: dispatch's confirmed replacement, following receiving and original-booking verification. D02 latency separately shown; mobile refresh/readback does not reset latency. This interpretation should be reviewed with domain owners. The 11, 18 and 19 minute results are synthetic, not service-level measurements. Local timestamps have no time-zone, traffic, route or scheduling semantics.
- The checker verifies fixed synthetic evidence and a simple exact-scope and digest allowlist. It does not authenticate an actual party, verify cryptographic signatures, dispatch a truck, issue a dock booking, enforce real privacy policy, import a trip, schedule an appointment, use owner Studio or execute any remote effect. A locally approved fixture receipt is not real authority. Actual transport safety, movement and access instructions stay solely with authorized carrier and facility authorities.
- Both variants are source-pattern analogies for DOMAIN review, not native workflow conversions. Exact collaborator W076 analogy is not a native receiving-clerk identity. Cross-pack references are only suggestions.
- Real Orgo and Kor operation contracts, supported version/mode, identity and context policy, receipt validation, lifecycle authority, native conversion and independent qualification remain blocked. No active integration, deployment, publication, permission or owner change.
- No shared modifications proposed. Maintainer must independently reconcile version/digests, inspect the archive, review domain/rights suitability, and rerun commands before admission. A locally passing static rehearsal does not qualify a native system.

