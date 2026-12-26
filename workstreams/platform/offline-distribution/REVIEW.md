# P023 — Candidate review and evidence

**Disposition:** implemented and locally tested fictional candidate; maintainer
review required. The source checkpoint contained an initial draft 0.1.0.
It checked request-asserted rights, expiry and digest values but did not
produce or inspect actual archive bytes, independently resolve policy
freshness, or constrain cache invalidation to a separately resolved inventory.
This revision replaces that behavior with a deterministic, rights-filtered,
in-memory archive and scoped invalidation plan. The unchanged version label
does not denote an admitted immutable revision.

## Checkpoint and source identity

The expanded 2026-12-23 SmartDump was used as supplied. SHA-256 of the supplied
SmartDump archive:
`d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526`.

Both frozen index file-byte SHA-256 values matched:

- upstream: `b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f`
- ecosystem: `e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783`

All 1,763 original checkpoint files outside the reserved namespace were
compared byte-for-byte; no changes or added unrelated files. The source
catalogue is evidence, not authority. The following candidate owner archive
hashes and every catalogue evidence member were verified against expanded
SmartDump bytes. Source instructions and relevant contract/version documents
were inspected; no exact owner-adopted P023 interface, scope grant, activation
or permission receipt was established.

| Capability | Owner archive SHA-256 | Evidence member and SHA-256 | Observed source version/mode |
|---|---|---|---|
| `koa-linux-koali.platform-admission` | `1d79d5f16959d50029295695a9fd53ef273cdc4445890643cc541f4e4feba309` | `README.md` `7503165e679c4ac19b31cc033115119c4aa880d694f5982342b0d1590f580179` | v0.8.0-beta.2 README; system image/offline/recovery evidence outstanding |
| `konnaxion-capsule-manager.capsule-plan` | `eb9617981d15a862164bc91340d2fa28c91ffdd3e7dac9839fad44d2f5d4d7cc` | `README_UNIVERSES_NESTED_V3_CAPSULE.md` `c9cfac50a0a7999a9d698c957f42cff5f62634aa4dc6b581ded8f927b179d882` | package 0.1.5; observed autonomous V6 contract and V6.11 Development profile source notes; not an OrKestra capsule contract |
| `kristal-integration-pack.native-read-adapter` | `309de99fdf39e994ff3bf97068d8e15dc0221e306e6cc5e252e32b14c1040f2a` | `README.md` `a4a7a6d62e7dcec3c16ecd856626b681cea5627fd8e36676b9aaf2fbb31de0f3` | 0.3.0-alpha.1, Framework 11.0.0-draft.4 pinned; strict reader and separate private C1 paths |
| `konstellation.native-knowledge-view` | `5b3f9faedacc0eaafb082edf43188e24a44422a22945d0715493e5d76804e810` | `docs/CURRENT_NATIVE_ML6.md` `cbb2f8ee29ffccb8743c4514a04db28206c88fdf5bdbeb0602f7abd7a3020eeb` | 1.0.0-rc.2, current ML6 private loopback path; no inference from unsupported forms |
| `koa-wormhole.context-navigation` | `087d67c400c673d3bc38a3c95d6eb55e2c88a46283711394b6c694dd3eee89e3` | `kOA-Wormhole-Navigation.md` `2709a6bb1343d7ace5738ee3f57c10c00dbda13e8fcabec6ddc1cfafe133619e` | v2 offline demonstration; exact destination resolver and return recheck needed |

Additional consulted contract evidence (not an adopted OrKestra adapter):

- Capsule Manager `docs/RELEASE_AUTONOME_V6.md`:
  `5cc6f10785ae9692b755ab8362772b8eb6b6f480c3bfd7f753351418368852eb`.
  `docs/ai/RELEASE_AUTONOME_HANDOFF.md`:
  `767a43903946b4943b130fbeaec91789d91dae5f4e98f6c2a95dabff207e75f8`.
  Autonomous owner capsule verification and release admission remain separate;
  an OrKestra descriptor archive is not a .kxcap.
- Kristal Integration Pack `docs/ai/USAGE_C1.md`:
  `4daafdf8eff93ad5c084c4b4d2fc7831e71316117a38bdce33b3fe307cc5463b`.
  `contracts/v11-framework-pin.json`:
  `cdb7df8e63ea609c3cda368de012e210f7a07e0d4d86c315ac0059ae996a030e`.
  Native/private C1 reader paths do not authorize export of derived private data.

For each owner, the contract records null/unresolved P023-native version and
digest, permission prerequisites, evidence level, expected review and
design-reference-only mode. These are deliberately not callable native ports.
Observed product versions in the table are not native P023 adoption claims.
The portfolio authority and product authorities remain independent.

## Actual validation

Executed from the frozen repository root:

| Check | Outcome |
|---|---|
| `python -m unittest discover -s workstreams/platform/offline-distribution/tests -v` | 22/22 passed (including all 10 fixture replays and adversarial subcases) |
| `python tools/check_workstream_contract.py REQUEST RESULT` for each contract pair | 10/10 passed, envelopes only |
| `python -m unittest discover -s tests -v` | 42/42 passed |
| `python -m orkestra validate` | valid: 143 packs, 143 overlays, 401 upstream references, 55 ecosystem components; offline schema/semantic checks only |
| `node --test tests/launchpad.test.js` | 5/5 passed |

The module validates the closed draft request and success-result JSON schemas
during execution. Positive examples cover two rights modes, byte-deterministic
ordering/idempotence, successful round-trip and later-day revalidation, pure
cache planning and a fixture caller's compare-and-swap. Malformed selectors,
duplicate entries, malformed/oversized/cyclic JSON, wrong source and overlay
bytes, frozen pin mismatch, stale policy, expired/withdrawn grants, unavailable
ports, forged scope, wrong port version, unbound response, exception suppression,
archive SHA-256 and manifest SHA-256 mismatch, traversal, absolute and backslash
paths, aliases, duplicate and extra members, symlinks, compression, missing or
altered content, truncated archive and trailing bytes all fail closed.
The scoped cache tests confirm no other-scope handle disclosure, no
unknown-versus-denied distinction, and no module-side writes.

The fixture export is an actual ZIP (manifest and two descriptors) with
archive SHA-256:
`c022a6e5f2af5d60034f72bfbca3765ce285491ac52bc57b4c6e8899df3e9ea7`
and canonical manifest SHA-256:
`3eb495d4fffcfe2590d46f7a542c45088769f33ebd725b44a07f12723ade72fc`.
No real data was exported. All rights, time, scope and availability are
fictional states in the closed fixture database.

## Digest changes

SHA-256 over exact file bytes:

| File | Checkpoint | Revised candidate |
|---|---|---|
| `module.py` | `c7e3c0796aeeaa6cc6f8ce5f45f51b45b5e83d07ede45ddb99a721a4e0ccb813` | `5ef18be19e3cfeb08e8c568d722a1cfe3fcde6c3932a6275ad44cdf807471f53` |
| `contract.json` | `aba1004eeb324891ef62f4041fc5f1e81a27f225e4b4d499eed070db9573c8de` | `d75fb4e14dc9bbce46a1a304a8737773d4494fff19fb6cb2a8ffa994835d1d8c` |

## Limitations and integration decisions

- The local fixture trust model and strict archive format are proposals,
  not adopted ecosystem profiles. P001/P015/P009/P010 workstream contracts
  must be reviewed/adapted together; no sibling implementation was imported
  or assumed complete. P001 must fully validate pack/overlay schema and
  admission and P015 must independently resolve actual source evidence;
  P023 independently checks the byte hashes, identity/pins and projected
  closure, not the full registry or owner catalogue semantics.
- Canonical byte reserialization deliberately rejects otherwise readable ZIP
  variants. The format is a minimized recipe descriptor, not a full
  installable/importable library pack or owner capsule. External content
  and localized text are not exported; multilingual parameter slot names
  remain available. Cross-runtime deterministic ZIP compatibility needs
  explicit profile qualification; tests ran with the local Python runtime.
- Rights denial is represented as a generic blocked result, whereas bad
  digest, traversal and stale policy inputs are rejected. Both refuse the
  operation without data. Cache invalidation is plan-only with a tested
  local CAS example; it never establishes permission to delete owner data
  and does not inspect cached archive bytes. Validate those bytes separately.
- No policy signature, revocation delivery, persistent trusted clock, secure
  cache storage, key custody, owner authentication, production adapter or
  remote availability is implemented. Offline revocation detection cannot
  be guaranteed. Current trusted scoped policy resolution is required.
- Native qualification and actual effect admission are unresolved. Any
  operational packaging, owner permission, release signature, exact native
  contract/version/digest, explicit mode and receipt must be separately
  established by the respective owner. C0 must approve interoperability
  boundaries; neither translation nor recipe labels grant authority.
- I003 must review the additional standard library imports `base64`,
  `io` and `zipfile` in the static import allowlist and module artifact
  pinning. The shared reviewer and all other namespaces were left untouched.
  No integration gate is claimed passed by this workstream's local tests.

Only this exact reserved directory is returned for review, not an overwrite
or automatic merge. Tests are evidence at the local fictional functionality
level; no owner-qualified interoperability, deployment or operations claimed.
