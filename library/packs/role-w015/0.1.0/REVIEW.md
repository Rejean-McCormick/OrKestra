# R015 — Review and evidence

Status: **revised candidate design only**. Local schema/semantic validation and domain-fixture checks passed. Owner-qualified interoperability and operational deployment not established. Maintainer must review changed bytes before replacement; do not admit this as the prior immutable 0.1.0.

## Checkpoint audit and explicit decisions

The initial candidate contained the correct W015 source mapping, generic token-based variants, two recipes reusing a single model and three bindings. It did not materially verify unique paper-roll placements, correction after feedback, or concrete anonymous packing diagrams. Its review noted the previous role-only shared Python regression did not pass/run. This revision preserves the original five source decisions, actors, pattern refs, dependencies, guards, exception and measure; introduces concrete synthetic evidence for three distinct cases, a separate anonymous exemplar model, two scoped recipes, and eight bindings. No shared implementation change or earlier track contribution was merged. The additional display-review route is an analogy, not a new W015 native route. Choosing a community seed-card context, count values for fictional replies, a duplicate-roll correction and canonical diagram-shape sorting were local design decisions. Actual source-specific measure is preserved, including a non-successful reply in correction; no real learning result or grade is asserted.

| Pin | Checkpoint | Revised candidate |
|---|---|---|
| pack.json | `9b6af4863dea8aa11c48708827770f7f9f9357460c9bc0fa091b1aaa05e9ed8f` | `6ae26e80a76b805389e6436d5055d1d67ba637d755cbba96bced9ee71ad459b2` |
| bindings.json | `a57df5af5ea7c0edacb98d5f38fcfc7828fbb75e841052bef8af1a8edcaa7190` | `4c43aa2da4b5ed3fe8070c13f2b0e65e3472342a4acd51aafcd66dd0a6b06ff0` |

Checkpoint archive SHA-256: `70ce4adf860dab40f32a01328c13902938a73b18994d4186845bb5e7ff7b7d34`. Verified 1769 checkpoint file members outside reserved path are byte-identical; no unrelated new files (transient Python bytecode excluded from review/archive). Frozen upstream index `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`; ecosystem catalogue `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`. Both unchanged. All exact pins and file-level digest deltas in checkpoint-digests.json.

## Source and rights

W015 source file bytes matched frozen workflow hash `c83b62a7005216640f49cd025c16c3fd3a11ab93601a22be26a9f3c434e2efad`. Pattern source file bytes matched frozen index entries M08, M20, M57, M24 and M37; exact IDs exist. Verified role actor labels and source guard values; native W/M identifiers preserved as references, not recreated. Frame `repas-partage` exists in the Kontexte neutral catalogue; suggested primary context is an analogy only. Source date 2026-12-23 is a supplied capture date, not a live status. Source verification:

- **kOA-Workflow** — `kOA-Workflow_Code_snapshot.zip` SHA-256 `3a890166f25207e3c912606d6dd4ca2f99036948073aa6a0e8bebb953ed687eb`; koa-workflow.role-rehearsal. All 1 catalogue evidence file(s) matched: `docs/roles.md` SHA-256 `d9202a2399cee3ee74df639880ccfba90d6239adf88bff2cb89463c8dce5f1d6`. Adopted contract: null.

- **Kontexte** — `Kontexte_Code_snapshot.zip` SHA-256 `c55ee91b4170f4e769d3f9cdffaac5157dbbc9503d5b8868e1a5c220b06f06b8`; kontexte.mission-frames. All 2 catalogue evidence file(s) matched: `docs/banque-worlds/INDEX_TRAMES_EXISTANTES.md` SHA-256 `71cb9588dabbc226e8e08899d2cd74816e88ddfaa27e11eccc2d430de9966854`; `docs/ekole-orgo/03_FRAME_UNIVERSEL_ROLES_ET_MISSIONS.md` SHA-256 `e0196cccf2d8c219afe11af1208be8a7ce87c8f1c5514d91b11c5e2a87624da9`. Adopted contract: null.

- **Ekole** — `Ekole_Code_snapshot.zip` SHA-256 `9363cb7f76bc5efadb3955a7dc9167f17999c81c8992ccf42bf396fd75a33b20`; ekole.learning-workspace. All 1 catalogue evidence file(s) matched: `docs/ECOSYSTEME.md` SHA-256 `ddabc8aa6489615dce22c132b208a82eb78bfa8633d9b78393712429843863c0`. Adopted contract: null.

- **Akor** — `Akor_Code_snapshot.zip` SHA-256 `e6293ff6b55bd21bf2dfcc71ffb6437357f6aede5193946153903771a921791d`; akor.collaborative-mission. All 1 catalogue evidence file(s) matched: `docs/wiki/Integration-Contracts.md` SHA-256 `fdb60ce7b7ee5767efcb801aa154b72881b330deea02835dfeb75f27f61656ed`. Adopted contract: null.

- **Kompose** — `Kompose_Code_snapshot.zip` SHA-256 `4d1232c96889f3a22ca808bd212859b559a84b7cf1e501e64bac433f662f1e0e`; kompose.educational-rehearsal. All 1 catalogue evidence file(s) matched: `README.md` SHA-256 `27ecbc2e07d54df8b211c6d82df57702c0c643af1ab3968a47f09cea2aa2823b`. Adopted contract: null.

- **Inkuisite** — `Inkuisite_Code_snapshot.zip` SHA-256 `93cbeb64e455dbec341e88da4199ae3fef566acb2b93682294b4f5ecd8f1bc9e`; inkuisite.assessment. All 1 catalogue evidence file(s) matched: `README.md` SHA-256 `98cf4bddf999fbf2640edda5940c4873bb804aa0e8bf35217045cb6336628f55`. Adopted contract: null.

Additional owner instructions/contracts are identified with byte hashes in source-verification.json. Workflow's scope is rehearsal, not authentic evidence or permission; Kontexte models candidate mission/fragment release; Ekole owns learning state and content pack separation; Akor guide explicitly not published HTTP API; Kompose contracts proposed, operational Tandem remains Orgo; Inkuisite owns attempts/feedback and forbids private rubric/answer leakage. No rights grant, supported native interface adoption, real identity, school permission, licensed external content or network connectivity established. Source identifiers/labels/mapping only; authored fictional artifacts; no redistribution license asserted. No external sources, personal data or claims requiring public-source verification. All dossiers fictional/not_applicable.

## Executed tests

| Check | Actual result | Evidence |
|---|---|---|
| python -m orkestra validate | PASS; 143 packs, 143 binding overlays, 401 upstream refs, 55 owners | validation-output.txt |
| python -m unittest discover -s tests -v | PASS; 42 tests | regression-output.txt |
| node --test tests/launchpad.test.js | PASS; 5 tests | launchpad-output.txt |
| python library/packs/role-w015/0.1.0/check_replay.py | PASS; 41 tests, 3 grouping fixtures and 1 projection review | replay-output.txt |
| python -m orkestra preview library/packs/role-w015/0.1.0/composition.json | PASS; exact pack digest, two-model candidate only | preview-result.json |
| python -m orkestra assembly library/packs/role-w015/0.1.0/assembly.json | PASS; three independent local context plans; native handoffs blocked in all | assembly-result.json / assembly-isolation-result.txt |
| python -m orkestra assembly library/packs/role-w015/0.1.0/negative-binding-pin.json | expected FAIL, exit 2; wrong exact overlay digest rejected | negative-binding-result.txt |

Assembly plan fingerprint `f49988edfd357207a1c80d425745940a4be492d54ac9ed3ec9192a9b0fa98783` (local JSON fingerprint, not Kristal or signed receipt).

| Scope | Required unresolved handoffs | Status |
|---|---|---|
| classroom-a | owner-handoff, private-assessment-proposal | blocked |
| classroom-c | display-handoff, owner-handoff, private-assessment-proposal | blocked |
| community-b | owner-handoff, private-assessment-proposal | blocked |

No native contract, permissions, effects, owner approvals, cross-scope data access or imports were obtained. Actual W015 owner tooling documented, not executed; owner plan/session format not inferred or fabricated. Test code is intentionally specific to authored evidence, not a runtime, production access-control implementation, assessment engine or rubric. A local hash establishes byte integrity only, not provenance authentication or truth.

## Remaining gates and limitations

- Owner review: the exact authorized Ekole institution/session/course/activity/content release and learner/teacher identities, allowed views, retention/consent, individual attempt linkage and receipt format; Inkuisite exact adopted assessment/feedback contract (no external grades or credentials); display authorization and receipt with actual audience and privacy risk review.
- No school/curriculum approval: Kontexte primary suggested frame is a design analogy, not a curriculum objective; no external learning record or official assessment. The local teacher observes the fixture, not real children.
- No source-specific proof of student learning in any case. The count is computed only from authored fictional responses. One correction variant reply remains transposed; completion of the local review path does not imply understanding.
- The anonymous projection shows group sizes as a diagram specification rather than a graphical pupil portal; shape sorting removes learner order but does not establish real de-identification. Class display must be reviewed by the owner, especially where small groups could make work identifiable.
- No native authorization/receipt, native executor, owner adapter, deployment or public release. Owner policies decide effects. Cross-context reuse is independently parameterized only. No shared private record, identity federation or cross-Universe edge. DaaT remains external; IK requires exact owner-adopted profile.
- Needs for integration are proposed only: versioned explicit institution/content/attempt/audience identifiers, permission and receipt contract; no schema/catalogue/core changes made. Later qualification gates must resolve owner versions, rights, modes, authorization and verification; don't infer readiness from tests.
