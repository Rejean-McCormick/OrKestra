# R070 — Architect: Two room numbers for one doorway

**role-w070@0.1.0 — candidate_design_only.** Multi-role documentary rehearsal of a room-identifier discrepancy, exact occurrence inventory, complete revised set, designated review, late-draft separation and scoped fictional distribution. All sheet files under fixture-files/ are invented small JSON record-metadata specimens, not CAD files, architectural drawings, construction documents or physical design guidance. All evidence, actors, dates and project references are fictional.

## Capability and roles

| Local role | Verified W references and caveats | Scope and handoff |
|---|---|---|
| Architect (architect) | W070 focal exact | Receives plan/schedule metadata, query, approved register, inventory and reviewer decision. Owns discrepancy/hold, exact occurrence comparison and coordinated revision proposal; simulates distribution only after exact current sign-off and restored queue. Team reads exact approved file references. No self-approval or real issuance. |
| Document coordinator (document-coordinator) | W070 exact authored actor; W097 Records officer is a source analogy | Receives signed room-list reference, issue date and version/custody; verifies exact doorway label for architect. No mandate inferred from role name; no physical design or sign-off. |
| Review architect (review-architect) | W070 exact authored actor; W063 Civil engineer (review engineer collaborator) and W064 Site inspector are related analogies | Receives complete reviewed set and documented designation. Alone supplies fictional exact-byte approval; resolves late-draft exception, separates review and may require fresh approval. Actual authority and signature independently verified by project owner. |
| Project team reader (project-team-reader) | W070 source outcome contributor; W059 Project manager / W097 Records officer related team/readership analogies, not standalone exact focal-role match | Receives only exact owner-approved set in designated project scope and opens every file reference. No draft, other project, actual link or approval authority. |

W070 explicitly lists origin relation to pilote-meubles, Noé (furniture drafter), kind related, D02. The source origin is retained as related provenance in replay.json, not promoted to verified native task equivalence. All three decision actors preserved; team reader is a supporting contributor, not a fourth W070 decision actor. Document coordinator/review architect/team reader are not exact standalone focal labels. Fictional project record owner and designating owner are external evidence ports, not fabricated native W IDs.

## Source decision coverage

Source kOA-Workflow_Code_snapshot.zip/data/roles/W070.json, SHA-256 58f3f2b88ee19623bf5c13b21f27d04856a51282b4a506ed0afc869adf630ba4. Local step IDs are not actual upstream decisions. Guards are authoring confirmation flags, not authorization; false still requires documentary evidence. Exact source places in replay.json decision_mapping.

| Decision | Pattern | Actor | Local step / fixture evidence | Guard; prerequisites |
|---|---|---|---|---|
| D01 | M40 | Architect | step-01: initial exact manifest and both labels at same doorway, issue hold | true; none |
| D02 | M38 | Document coordinator | step-02: signed room-list metadata reference, issue date, exact register digest and expected label | true; D01 |
| D03 | M23 | Architect | step-03: complete inventory of target occurrences across all sheets/rows, exact initial manifest digest | false; D01 |
| D04 | M42 | Architect | step-04: all reconciled metadata sheets and unchanged control rows in exact submitted manifest | false; D02 + D03 |
| D05 | M35 | Review architect | step-05: named fictional designation, exact manifest/bytes and register digest approval; renewed approval if revoked | true; D04 |
| D06 | M48 | Architect | step-06: exact restored queue, approval and scoped distribution preview with separate project team readback | true; D05 |

Original M33 interruption before D06: another edit arrives after sign-off. Review architect compares queued files to reviewed bytes, removes late draft and sends it for separate review. Proof: release signature covers exact queued files. Prior valid D01–D05 remain complete on original/transfer; D06 held until exact restoration. Correction withdraws D05 approval as well; independent D01–D04 remain valid, and fresh reviewer designation/approval is mandatory. A prior signature is not authority over changed bytes or a withdrawn designation.

**Original success measure:** Number of conflicting room references per issued set during the final cross-check.

## Concrete scenarios

| Scenario | Original trigger | Exception/recovery | Initial → final conflicting occurrences |
|---|---|---|---:|
| original AR70 archive | plan 204 vs door schedule 204A | signed set uses 204A; late schedule draft reintroduces 204; remove it and preserve separately pending review; original exact sign-off remains valid | 1 → 0 |
| transfer CP70 campus | plan/index L12 vs door schedule L12B; three-document set | late index changes non-room metadata note only; all labels correct but bytes no longer match reviewed manifest; quarantine and restore reviewed three files | 2 → 0 |
| correction MU70 museum | plan G7 vs schedule G7A | late schedule plus withdrawal of prior reviewing designation; refuse draft, preserve reconciled pair, require separately designated reviewer and fresh exact approval | 1 → 0 |

Final cross-check counts separate row occurrences whose room label differs from approved room-list entry for the exact doorway ID; checks **all** rows including control doorway. This explicit local counting convention does not create native metric semantics. While held, issued-set result unavailable (not zero). For transfer, the held queue has zero label conflicts yet fails byte/approval match; zero conflicts is necessary, not sufficient. No real review, issue or publication occurs. Variants are source-graph analogies, not additional verified native workflows.

### Rehearse the file evidence

1. Inspect replay.json and 20 fixture-files JSON metadata specimens: 3 signed room-list specimens, initial, revised and late-draft sheet specimens. Actual bytes are read and SHA-256 checked for each path; full manifest gets deterministic canonical JSON digest. No real CAD/drawing geometry, signatures or identifiers beyond fictional examples.
2. D01 flags two labels for one doorway. D02 verifies current project register, exact digest and issue date; D03 inventories all occurrences matching doorway ID, including same labels on different teams' sheets. Independent branch evidence retained. The control doorway intentionally uses the old label; it is preserved, preventing global text replacement.
3. D04 revises entire scoped set, changing target rows only. Compare every row and exact file reference. D05 is only fictional designated-reviewer sign-off, names exact sheet IDs/revisions/digests and register digest. The fixture signature reference is a token, not cryptographic authentication.
4. Before D06, compare queued manifest, detect late file. Original: quarantine changed room label. Transfer: detect the actual changed metadata file even though labels are correct. Correction: withdraw prior designation/approval, quarantine refused late draft and require new designated review of unchanged reconciled bytes. Late draft goes to separate restricted review, not active issue. Verify restored queue exact approved manifest and retention of independent earlier work.
5. At D06, simulate only a scoped distribution-reference preview. Project team reader opens each exact approved metadata file using local read-only fixture lookup, compares complete manifest and room list, no late draft. Compute final conflicts by row; receipt preview not actual publication.
6. Run local checker; negative cases include actual-byte mutation in memory without writing files, foreign register, missed occurrence, omitted sheet, wrong reviewer, wrong manifest, late queue entry, missing quarantine, stale approval, unauthorized publication, missing team sheet, private projection, path escape, cross-scope/recipient and late-draft lookup.

## Privacy and rights

Source boundary: **Use approved project records for this document exercise. Issuing a drawing set requires the designated reviewer’s sign-off.**

| Restricted owner evidence | Proposed authorized review projection |
|---|---|
| Register, room and doorway labels, raw metadata sheets, draft, exact manifest/paths/hashes, collaborator identity/designation, signature reference, separate review, project recipient | scope, fictional case ref, approved-set-preview fixture state, aggregate conflict count, actual_publication=false |
| Exact approved version | Only explicitly designated project team reader in same fixture scope with exact approved manifest; draft access denied |
| Other project or unauthorized recipient | Denied; no public distribution, shared canon, global grant or raw source copy |

All file paths constrained to fixture-files/ inside reservation and checked against exact digest; no actual network link, project storage, source modification, owner ACL or generalized security validator. Real authorization, file retention, revocation and approved distribution require independent owner contracts/policy. Fixture JSON digest proves byte equality in this exercise only, not authenticity, truth, engineering approval or signer identity.

## Model and recipes

| Model | Recipe | Candidate World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-role documentary exercise with exact set review and reader. |
| capability | review-context | lab (default), review | Fuller review context with typed references relation to an owner-authorized receipt only; no native private records/edges. |

Organization, territory and language parameters (en/fr on synthetic assembly, no translated content). Both recipes use only local model. A real project would keep authoritative room-list/sheets in owner project documentation, operational discrepancy/review case in its separately authorized case scope, exact approved distribution and late-draft review separate, with recipients owner-filtered. A model need not be a deployed World. Related source packs W066 bench revision/reference, W064 discrepancy and receipt, W063 scope of approved revisions, W097 records custody/approved copy and W059 project handoff: proposals only. Example reviewed building renovation environment may combine W070 drawing-set reconciliation and W066 shop-copy references, without shared private records or assumed integration.

## Owner references

| Capability | Candidate binding/limits |
|---|---|
| koa-workflow.role-rehearsal | Required exact W/M source reference; owner Studio is native rehearsal tool. |
| kontexte.mission-frames | Optional existing carte-incomplete incomplete-plan frame analogy; not adopted architecture procedure. |
| orgo.operational-work | Required unresolved handoff for query, inventory, revision/review case and exact receipt evidence. Orgo owns actual operational effects; project owner/designated reviewer retain decision/issue authority. |
| mediatheque.evidence-custody | Optional unresolved handoff for accepted source/file-version custody and integrity receipts only, not design authority or publication. |
| kristal-manager.federation-registry | Optional reference to pinned revision inventory because D02/D06 name Kristal. Manager observes revisions, not authority to issue a project set or expose private registry. |
| katalyse.research-return | Omitted: no research workbench needed for finite signed-record reconciliation; Keen Konnect retains authority. |
| iconik.visual-assets | Omitted: no visual generation or design asset conversion needed; no paid generation. |

Exact project-record custody, genuine reviewer designation/signature, native approved-file issuance, supported application interfaces, reader access policy and receipts unresolved; no adopted owner contract or qualification. DaaT external only, zero declared active connections; IK only with exact owner adoption.

## Reproduction

From repository root in isolated review copy:

    python -m orkestra validate
    python -m unittest discover -s tests -v
    node --test tests/launchpad.test.js
    python library/packs/role-w070/0.1.0/check_replay.py
    python -m orkestra preview library/packs/role-w070/0.1.0/composition.json
    python -m orkestra assembly library/packs/role-w070/0.1.0/assembly.json

The checker is finite read-only documentary assertions, not an actual drawing, release, version store, hash signature authenticator, generic validator, ACL, native runtime or source editor. Authorized reviewers may open supplied kOA-Workflow 1.2.1 standalone kOA-Workflow-Studio.html offline, choose 100 roles → W070 → Brief → Rehearse the interruption, inspect M33 and History (docs/studio.md, docs/contract.md). No owner Studio session/import or native qualification executed. REVIEW.md and validation-evidence.json record actual source pins, exact additional fixture bytes, checks and admission limits.
