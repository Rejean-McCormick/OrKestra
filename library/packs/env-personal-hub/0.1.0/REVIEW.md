# E001 — revised candidate review

Review date: 2026-12-23. Candidate design only; local regression tested; maintainer admission and owner qualification unresolved.

## Source and rights

Six source workflow files and their native decisions, patterns, actors, needs, guards and exception verified directly:
- W001 (Resident): `ab1142b0b4228b34cfff44d8bb85aac74af0c832cdd5c84859c434c8d7af74c4`; native graph and exception verified, local mapping analogy only.
- W009 (Job seeker): `328d47f37ae995b0ccad3adca768a8cb55938efdeec2b4d4c44e1bad02ebff91`; native graph and exception verified, local mapping analogy only.
- W014 (Adult learner): `067563335ca7d9743ae85f7603dcc033b3270209d83398b410c0f27eede56a98`; native graph and exception verified, local mapping analogy only.
- W083 (Reader and witness): `09334b7491a69daf9d9f709c683953de939ad3759600232f9f1d24c013d47ac0`; native graph and exception verified, local mapping analogy only.
- W087 (Librarian): `87f5e994fdd2705ab061d862a29eaf51c8cec39a3ad3d3b1b3202d008b563675`; native graph and exception verified, local mapping analogy only.
- W096 (Data analyst): `2071cdd7d1f586ca4fcd59ea773984f96c845c6ab3ef72b6eec3c3ee08e1230f`; native graph and exception verified, local mapping analogy only.

Three source World references:
- world:koali-scenario-mosaic/ksm-credentials, source version 0.5.0: Konnaxion-Worlds_Code_snapshot.zip / universes/koali-scenario-mosaic/worlds/ksm-credentials/world.yaml — `28e94269ddada8a932a648fa7eeff19dd37d9f2551f2c338a17358e1903766c2`; synthetic candidate source inspiration only.
- world:koali-scenario-mosaic/ksm-jeremie, source version 0.5.0: Konnaxion-Worlds_Code_snapshot.zip / universes/koali-scenario-mosaic/worlds/ksm-jeremie/world.yaml — `27944fa0d4c26ffc33820269938f393df4e216bc8d6d1c3393a8aba8791fff3f`; synthetic candidate source inspiration only.
- world:koali-scenario-mosaic/ksm-math-atlas, source version 0.5.0: Konnaxion-Worlds_Code_snapshot.zip / universes/koali-scenario-mosaic/worlds/ksm-math-atlas/world.yaml — `db8a0c8e391e13c13e3cae85ecf534a08c8ec18e8937d302a554f32586f17810`; synthetic candidate source inspiration only.

- Frozen upstream index: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`; ecosystem catalogue: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`. Both unchanged.
- Full source verification: 401 refs (196 unique files), 55 components (62 evidence files), zero mismatches. Byte identity does not prove current status, source truth, rights, signature or native adoption.
- All plans, notices, affiliations, projects, rights, source-head markers, evidence and accepts fictional; no actual personal data, institutional membership, grade, credential, identity, legal claim, publication or third-party redistribution rights asserted.

Exact catalogue evidence considered (archive/selected bytes matched, adopted_contract null):

- konnaxion.civic-context: Konnaxion_Code_snapshot.zip / README.md — `a0638151b1ae8073e6ebccc16b0edad2e3eeb94b1255e961b4d62587423b966a`.
- konnaxion-worlds.world-pack: Konnaxion-Worlds_Code_snapshot.zip / README_UNIVERSES_NESTED_V3.md — `ae97f50281234ea948e09a82aa70a7eec76b084acadc90b309d7d1a8bea2a945`.
- orgo.operational-work: Orgo_Code_snapshot.zip / README.md — `43b5050baa59d0a1068a43843bfa0e7e5065eded22b2158d142739ab37cc80cc`.
- koa-workflow.role-rehearsal: kOA-Workflow_Code_snapshot.zip / docs/roles.md — `d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6`.
- kontexte.mission-frames: Kontexte_Code_snapshot.zip / docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md — `71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854`.
- kontexte.mission-frames: Kontexte_Code_snapshot.zip / docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md — `e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9`.
- koa-wormhole.context-navigation: kOA-Wormhole_Code_snapshot.zip / kOA-Wormhole-Navigation.md — `2709a6bb1343d7ace5738ee3f57c10c00dbda13e8fcabec6ddc1cfafe133619e`.
- koali-spaces.host-surfaces: Koali-Spaces_Code_snapshot.zip / docs/02-architecture/01-authority-boundaries.md — `ade0566733687e63a328adbad539ee94c8daae73d894d3fdbb0ed8ecfff125cb`.
- koali-spaces.host-surfaces: Koali-Spaces_Code_snapshot.zip / contracts/koa/route-contribution.schema.json — `1a7df65aee752f9f9bc486bdc4c70b2d3ceb3fd8a5c9fbe5747ee15a797d1471`.
- kor.mobile-projection: Kor_Code_snapshot.zip / README.md — `e9f5d638665360c81a18385f550b9a5806588f1a2736f906fde351c92323761f`.
- skope.source-discovery: Skope_Code_snapshot.zip / README.md — `93cda79cda277b98fd5ba1bf075b91f914bcbd5a370113e8edad565d2a7b605d`.
- mediatheque.evidence-custody: Mediatheque_Code_snapshot.zip / README.md — `985c98fae169eb68d6788958501435ade478cebb2b2645298bd79c8fc72a8990`.
- konstellation.native-knowledge-view: Konstellation_Code_snapshot.zip / docs/CURRENT_NATIVE_ML6.md — `cbb2f8ee29ffccb8743c4514a04db28206c88fdf5bdbeb0602f7abd7a3020eeb`.
- konfid.policy-binding: Konfid_Code_snapshot.zip / docs/BRANCH08_POLICY_BRIDGE.md — `c1d599a6fa5874a5b205e61b88618c422abe859e5ce9d4e8439c35647d636825`.
- ekole.learning-workspace: Ekole_Code_snapshot.zip / docs/ECOSYSTEME.md — `ddabc8aa6489615dce22c132b208a82eb78bfa8633d9b78393712429843863c0`.
- lattik.knowledge-navigation: LattiK_Code_snapshot.zip / README.md — `ba6a29aa24f75cb1445c20df2f424f288fdd893f10ab1bdaf121797b513a012d`.

Relevant owner instructions and catalogue evidence consulted across the supplied captures. Workflow rehearsal and Kontexte frame references are not owner effects. Orgo maintains operational state, Ekole learning state, Konnaxion civic context, issuer actual publication, Mediatheque custody, Konstellation supported native ML6 view only. Kor/Spaces/Wormhole/LattiK have distinct surface/resolver/lifecycle roles, none used as data owners or grants. Konfid bridge status SPEC_DECISION_REQUIRED; exact owner transport mismatch precludes inferred ALLOW. Optional Skope discovery and World installation not required for fixed direct source refs.

## Audit changes

- Replaced repeated generic scenarios with four distinct five-checkpoint DAGs and six scoped dossiers; each has concrete fixture evidence, mapped W/M analogies, independent branches, explicit holds/recovery and local acceptance. Added self-recorded unverified affiliation and private project records.
- Mandatory end-to-end public notice r1/r2/r3 correction/withdrawal with explicit current-head fixture and SHA-pinned source chain, rights and issuer checks. Independent bulletin retained, dependent reminder held on withdrawal/staleness; private course plan and project persist. No source fallback after known newer head.
- Explicit scope/target/type/revision/consent/digest-pinned local candidate receipts connect knowledge to planning, learning to planning and learning to portfolio. Course title/rough notebook and affiliation never sent to municipality; municipality view has no personal input. Foreign nested model scope and forged/missing/wrong receipt fail closed. Learning restores stale page and recounts 10 versus 8 edges; portfolio omits disputed joint project claim and retains one consented sample.
- Replaced recipe chain that referenced private learning from knowledge with purpose-limited consumer-to-source references. Full and lean separate scopes. Orgo replaces Kor as required operational handoff; Ekole required for learning, Konnaxion public context required for knowledge (actual issuer not inferred), Orgo for portfolio review, optional surface/custody/view/navigation proposals distinct. All remain unresolved.
- Pack: checkpoint `5851e8f03b84f00069a44807cc9dc31e0e5bd35b54bee39ea70d6d146054e920` → revised `f4b571cf668a99edd190ecdd1bd764add4e2914aec2fd15f17919786779d57fd`.
- Binding: checkpoint `a9273f9689c328f17e17eb30782cfadeb26c89789f7ba4742ee20721edb1b72d` → revised `4e5a12a9c32d4dea941e7b943ce25c8dff67d55911f71ef4e8731bcd2554ffa0`. Same reserved version is a revised competing candidate, not admitted immutable replacement. Original digests recorded in checkpoint-digests.json; full/lean composition and assembly pins updated.
- All 1769 original checkpoint files outside E001 byte-identical during branch testing. Earlier revised role labs not merged; use frozen W/M source and explicit fixture ports only.

## Executed validation

| Check | Result |
|---|---|
| python tools/verify_upstream.py SMARTDUMP | PASS 401 refs |
| python tools/verify_ecosystem.py SMARTDUMP | PASS 55 owners / 62 evidence files |
| python -m orkestra validate | PASS 143 packs / 143 overlays |
| python -m unittest discover -s tests -v | PASS 42 methods |
| node --test tests/launchpad.test.js | PASS 5 tests |
| python library/packs/env-personal-hub/0.1.0/check_replay.py | PASS 10 methods with positive/negative subcases |
| check_replay.py --report | PASS exact three-phase result and independent lean case |
| python -m orkestra preview .../composition-request.json | PASS full candidate preview |
| python -m orkestra preview .../composition-lean.json | PASS lean candidate preview |
| python -m orkestra assembly .../assembly-request.json | PASS blocked required and unresolved optional paths in both independent scopes |
| altered assembly overlay digest | Correctly rejected, exit 2 |

Assembly digest: `9a605ee31d5bbbc50c551b3f764fd94215b89e3ead37db9b6f310d8f0c951f14`. Required unresolved full: contribution-portfolio-owner, knowledge-follow-up-owner, learning-journal-owner, personal-planning-owner. Optional unresolved full: contribution-portfolio-link, knowledge-follow-up-custody, knowledge-follow-up-view, personal-planning-mobile. Lean: learning-journal-owner, personal-planning-owner required; personal-planning-mobile optional. No permission granted, native import/effect or cross-scope reads. See validation.json.

## Limitations and remaining review

- Fixed fixture and local source-head port, not real publication feed, revocation synchronizer, credential, affiliation system, calendar, ML6 reader, knowledge engine or permission resolver. Canonical local JSON SHA pins are not authenticated issuer commitments; a missing newer head may prevent detecting withdrawal offline in real use. No production validity or rights inferred.
- Scope and consent markers merely local test inputs; no identity authentication, policy qualification, signature, real data redaction, institutional consent, application-owner publication or operation. A real public record may itself contain sensitive fields; owner data review needed. No real institutional source, hosted shell, current notice or course service.
- First extraction hit transient disk pressure; discarded incomplete scratch extraction, retry succeeded; all checks executed.
- I001/I003 maintainer reconciliation and owner qualification required. No shared index/schema/core modifications or automatic earlier branch admission.
