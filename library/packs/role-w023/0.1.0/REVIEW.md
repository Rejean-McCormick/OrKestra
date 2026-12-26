# R023 candidate review

## Disposition
Revised local design candidate for role-w023@0.1.0, not admitted immutable bytes. The checkpoint's generic decision/proof descriptions were retained as source references but replaced with scoped concrete fixtures and a focused static evidence checker. No earlier contribution was merged. Maintainer review is required before replacement.

## Sources and rights
- W023 source member, exact SHA-256 f623c42a0708eb478477e9f297b8c7314c940b18f2fd3923e8b3f93b0f871b83, five decisions, six M refs including M32; independently inspected native graph and source guards.
- Both frozen indices match the supplied pins; 401/401 upstream entries (196 unique files); 55/55 ecosystem components and 62/62 selected evidence files verified from the expanded SmartDump. Seven relevant owners consulted, including Orgo for source D02; all selected catalogue evidence entries matched, no adopted contracts. See source-verification.json for exact refs, locators and hashes.
- Source records are design references, not authority or permission to redistribute owner material. No external source records, public facts or reuse of actual clinical/report data; no owner snapshot files are packaged. The pack's fictional example text and artifacts are newly authored. Any future expansion must review source rights, access and applicability with owners; byte verification proves neither rights nor clinical truth.

## Tests executed
| Check | Actual result |
|---|---|
| python -m orkestra validate | PASS; 143 packs, 143 overlays, 401 refs, 55 components |
| python -m unittest discover -s tests -v | PASS; 42/42 |
| node --test tests/launchpad.test.js | PASS; 5/5 |
| python tools/verify_upstream.py SMARTDUMP | PASS; 401 refs, 196 unique files, no mismatches |
| python tools/verify_ecosystem.py SMARTDUMP | PASS; 55 owners, 62 evidence files, no mismatches |
| python library/packs/role-w023/0.1.0/check_replay.py | PASS; 3 positive scenarios, 63 deliberate negative checks rejected; elapsed 13, 19, 26 simulated minutes |
| python -m orkestra preview library/packs/role-w023/0.1.0/composition.json | PASS; candidate only, not native-importable |
| python -m orkestra assembly library/packs/role-w023/0.1.0/assembly.json | PASS as local preview; 2 independent contexts, both BLOCKED on required owner handoffs; no cross-scope access, approval or native effect |
| Modified pack / overlay digest | PASS; each rejected with CLI exit 2 |
| Scope | PASS; all 1,769 checkpoint files outside reserved directory unchanged, both frozen indices preserved |

Full machine-readable outputs are in test-results.json. Native Studio, owner runtime and real signature/release/receipt checks were not run; no qualification or deployment. Checker compares synthetic JSON page markers, not actual PDF rendering, cryptographic signatures or native data.

## Revision digest comparison (raw bytes)
| Artifact | Checkpoint SHA-256 | Revised SHA-256 |
|---|---|---|
| pack.json | 780bfeea56185e45f4e53b2e457937a31693dcbddf75522f1c64cb8c0b0d64c3 | 6d8d8e6855afe1113b5edf848234ac68a77f94bae66dad99abd06ea6030fdc13 |
| bindings.json | 1a84501852247ad9e3d0dd47909eb202af38440cba0abbf01a9e3284493fac15 | 389424b8c80919eaa57fe5f98436987fb9fa6ac6e21bb217ea88fc5261d450b0 |
| replay.json | 14361f01d59c3610427def994677dc8f8103f502f3cb0fc5e8e92832860ebbb1 | 1e22f6ee7f05d5e566f5c83f7bfbc21a9a1dedf55fb44ef08864121a4ff4b3eb |

All prior file digests and the new artifact digests (except the self-referential digest manifest) appear in digest-changes.json. Revised pack and overlay pins are reflected in composition and assembly fixtures.

## Authority and privacy gaps
- Orgo directory and Klinik document revision/acknowledgment interfaces, exact adopted version and digest, scope-aware identity and app-local policy, real receipt and permission evidence, and supported execution mode remain unqualified. Both required handoff proposals block. The private Klinik candidate boundary is not clinical use; no actual report or patient content.
- Konfid policies do not grant universal access. Pathos and Mediatheque are intentionally not dependencies; private clinical evidence and shared custody have no legitimate use in this fixture. No cross-Universe edge, public projection, IK adoption or DaaT connection asserted.
- W026/W022/W097 are verified role analogies only. Exact native clerk/referring specialist mandate and any sibling pack review remain unresolved. No shared schema/core changes proposed or applied.
- Local fixture role/principal strings and simulated permission flag are only test inputs. Actual document contents stay inside Klinik; no deployed security boundary, real clock data or operational metrics inferred.
