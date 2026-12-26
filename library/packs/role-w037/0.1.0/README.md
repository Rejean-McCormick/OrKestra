# R037 — Police officer

**Candidate design only · fictional simulation · version 0.1.0.**

“A French copy of the front desk conversation” is a reusable documentation and service-copy capability. A visitor's account is an attributed statement, not verified fact; a desk observation is separately attributed; a reviewed contact is a dated, scoped directory observation. A printed or text candidate must match the reviewed copy before a recipient identifies the requested language, event and correction contact. All situations are lost-property/front-desk exchanges only. No police functions, investigations, enforcement, legal advice, actual records or permissions are implemented. No public copy is proposed.

## Model and recipe matrix

| Model | Functional boundary and roles | Scenarios | Dossiers | Recipes |
|---|---|---|---|---|
| `capability` | Scoped front desk intake, account, directory observation, French copy preparation, review and candidate handover; officer, desk clerk, language reviewer, visitor | original, transfer, correction | request-account, contact-directory, print-recovery, transfer, reissue | focused, review-context |
| `private-copy-review` | Exact minimized recipient copy only, distinct from private source accounts or delivery authority; officer and visitor | projection-review | private-delivery | review-context |

Both recipes have explicit default `lab` and organization, territory and language parameters. The focused recipe has one multi-role model, not a World per role. Review-context adds a separate review model with typed candidate reference/dependency only; no shared sources, global identity, public release or native cross-Universe data transfer. The proper future boundaries are the owner-local private service desk/case, explicitly authorized directory observation, scoped language review and intended recipient's separate copy. Native World's release and lifecycle belong to its owner.

## Roles and verified source associations

| Role | Sees or receives | Proposes or owns in fixture | Acceptance / authority boundary | Workflow mapping |
|---|---|---|---|---|
| Police officer | Copy request, attributed visitor and desk account, checked directory row and draft | Record request and separate claims, compare both sources, withhold private fields, propose exact copy and check recipient response | Language reviewer provides draft, desk clerk verifies directory and paper, visitor confirms references. No real disclosure, investigative or police authority inferred | W037 focal role |
| Desk clerk | Requested event and applicable directory evidence; output comparison | Current dated correction-contact row; full-page reprint and repeat comparison | Officer checks against exact reviewed copy; no authority to invent contact, release notes or issue copy | Named W037 collaborator; W036 Public service counter clerk is a service-desk analogy, not exact role grant |
| Language reviewer | Only scoped account and current approved-for-review contact | Attributed French draft, revision if privacy review fails | Officer compares, not automatic authorization. No translation qualifies or changes the claim | Named W037 collaborator; W030 Interpreter is a multilingual-reference analogy, not exact mandate |
| Visitor | Own requested, reviewed minimized copy only | Provides description, identifies requested language/event/contact; recipient acknowledgment | Officer records response as evidence, not legal acceptance or owner authorization | Material W037 recipient (not a decision actor); W083 Reader and witness is analogy for private response, not exact role ID |

No separate exact focal workflow named Desk clerk, Language reviewer or Visitor was found within the 100-role capture. Their W037 collaboration is explicit. Analogous W refs are design review aids only. The visitor remains the independent recipient of D06, which is performed by the officer in the source; the local recipient confirmation does not invent a native decision or change the source actor.

## Exact decision coverage

Source: `kOA-Workflow_Code_snapshot.zip / data/roles/W037.json`, SHA-256 `dfef2af31c315c7dfdd83b4a21fbb0db562c6378aa1b8de08a828eab8bd040a4`. W037 origins `case:ksm-police-ops` and `case:ksm-jeremie` are verified registry/capture references only, not native task or police authority. Kontexte frame `invitation-multilingue` is verified in the existing frame index and catalogue; analogy, not deployed mission.

| Native decision | Pattern | Source actor | Local step / prerequisites | Source guard and reviewed proof |
|---|---|---|---|---|
| D01 | M01 | Police officer | step-01 / none | false: C15 request language French, printed, exact supplied event |
| D02 | M22 | Police officer | step-02 / step-01 | false: dated attributed umbrella description vs separately recorded desk receipt/observation |
| D03 | M38 | Desk clerk | step-03 / step-01 | false: dated same-event directory/contact and validity at review |
| D04 | M24 | Language reviewer | step-04 / step-02, step-03 | true: draft language, event, correction contact, account and source digests; no release |
| D05 | M32 | Police officer | step-05 / step-04 | true: compare against both sources, exact minimized payload, no private note or unrelated details |
| D06 | M53 | Police officer | step-06 / step-05 | true: exact complete output, visitor independently locates French/event/contact; candidate receipt only |

Native IDs remain map references; local step IDs are not native. Source location labels PoliceOps, Kristal and Orgo are archival references, not installed surfaces or live interfaces. No separate PoliceOps owner interface was identified in the pinned 55-component catalogue. Orgo is not authority for police records. Real domain disclosure and receiving-party approval remain unresolved.

Original M42 interruption **before D06**, desk clerk: “The printout omits the last line.” Switch to the full-page layout and repeat the paper comparison before handover; proof is complete contact line on the checked printout. In fixture, cropped output contains the first four lines only; full-page replacement has all five lines, same reviewed copy digest, new output ID, later render/check time and exact complete contact. D01–D05 remain completed; D06 blocked until recovery. No actual printer or rendering engine used — the exercise compares concrete lines.

## Compare and rehearse

| Fictional scenario | Trigger and scoped interruption | Evidence and outcome | Measure |
|---|---|---|---|
| original — Birch Station C15/C15B, 2031-05-03 | Lost blue umbrella reported; French printed copy requested; final correction-contact line omitted before D06 | Preserve request, attributed report, directory, reviewed copy. Full-page layout candidate and repeated comparison; visitor recognizes both refs. | 0: cropped print attempt never issued |
| transfer — Cedar Museum M24/M24B, 2031-06-07 | Lost green notebook, French plain-text copy requested at museum welcome desk; directory contact unavailable before D03 | Preserve independent D02 account and D01 request; invalid/unavailable old row retained, current same-scope row supplied without another-context read. Reviewed complete text and recipient acknowledgment. | 0: no earlier erroneous issued copy |
| correction — Quarry Event Welcome Desk Q38/Q38B, 2031-07-08 | Visitor requests correction to earlier fictional issued copy with wrong language, event and correction contact; current draft includes a private shift note before D05 | Keep original requested parameters and earlier issue history. Refuse contaminated draft v2; reviewer supplies clean v3. Compare both sources, check full print candidate and intended visitor confirmation. | 1: one issued replacement, despite three mismatch fields |
| projection-review | Excess shift note in delivery candidate; a different recipient requests copy | Refuse excess or wrong scope/recipient/revision; compare clean exact reviewed copy with candidate, no publicity. | Projection only, no additional issuance |

**Source success measure: Count copies reissued because the language, event reference or correction contact differs from the visitor’s request.**

The finite fictional issuance history identifies distinct issue IDs, prior issue refs, same recipient/case, copy family/revision, actual parameter mismatches and correction reason fields. It counts a synthetic issued replacement once, not every mismatch field, draft revision, preview or unissued reprint. The original request predates the historical erroneous issue; the new correction request and current candidate issue are later. An issue must match exact scope and references; identical repeated log entries deduplicate and conflicting or incomplete logs invalidate the measure. Until a complete eligible recipient confirmation and evidence log are present, the metric is undefined. Values 0/0/1 are not real service statistics. The earlier incorrect copy is fictional history only, not authorized or simulated as a permissible new handover.

From the repository root:

```sh
python library/packs/role-w037/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w037/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w037/0.1.0/assembly.json
```

Inspect replay.json decision_mapping, initial, evidence, interruption/recovery and expected before/after states. Compare dated account source, separately attributed statements, directory validity, draft and reviewed payload digests, output lines and acknowledgment. Test original cropped last line, museum missing row and rejected excess note. A missing directory row is unavailable evidence, not contradiction. A mismatched reference or note is explicit refused evidence, not promoted. The French payload lines in replay.json are deliberately retained as **fictional requested-language data**; the specifications, keys, code comments, technical prose and reports are English. This does not implement a translation or accessibility engine; English and French equivalents are fixed synthetic test examples requiring actual human review in real usage. Plain text is only a format candidate, not certified assistive accessibility.

For owner-qualified inspection of the native exercise, use captured `kOA-Workflow-Studio.html`, 100 roles → W037 → Brief and role rehearsal → R1 interruption before D06. Compare the native decisions, pattern refs, guards and recovery; native Studio is not executed here and no native executor is provided.

## Privacy and scope

| Projection boundary | What may appear in this fictional candidate | Must stay restricted / excluded |
|---|---|---|
| Public | Nothing; empty projection | Entire service record, copy, recipient and internal evidence |
| Intended visitor copy | Fictional label, copy ref/revision, French language and requested format, requested event, separately attributed visitor statement and desk observation, current correction-contact route, exact lines | Shift notes, unrelated visitor details, recipient identifier, internal source record, directory history, review/issuance history and acknowledgment |
| Private desk/review | Scoped request, attributed account and internal notes, directory evidence, refused draft, both sources and hashes, print comparison, issuance log, recipient envelope and acknowledgment; least required by each review | No unrelated record or other organization's data; no public disclosure or private data cross-scope |

A role label, source reference or translated text is not authorization. The recipient candidate is compared by scope, intended recipient, copy ID/version and digest. The copy itself contains no identity or real correction contact; all IDs, dates, events and contact routes are synthetic markers, not addresses or operational links. No real images, printouts or messages sent. No real source, public claim, approval, identity, operational handover or native effect.

## Binding plan and reuse

`composition.json` previews focused with exact pack SHA-256. `assembly.json` reuses the same pack independently for Fictional Birch Station and Fictional Cedar Museum (focused and review-context); pins exact ecosystem, overlay and pack bytes. Both contexts remain blocked; distinct candidate World keys, no role grants or native effects.

Workflow and Kontexte are required design references. Orgo retains operational case/task/effect, not police records or civic decisions; Konfid policy binding must be owner-local, not universal permission. KeyFlow optional reference supports multilingual parameter form/layout planning only; no direct form, translation or print. Optional Kristal Integration Pack read handoff is merely a candidate reference to private derived observation, not proof that a native event directory or exact contact exists. Manager owns federation/routing metadata, not the directory contents or truth; authoritative directory source, appropriate read profile, rights, actual record and separate receipt are unresolved. Actual civic decision authority is separate from all desk work; no Konnaxion final decision, publication, DaaT, IK or Worlds activation proposed.

Future reuse could include R030 multilingual interpreter workflow, R036 service counter intake/receipt, R032 constituent inquiries, or reviewed institutional environments. These are candidate references for a maintainer and owner review, not dependencies, adopted contracts, data links or current deployments. See REVIEW.md for precise source evidence and test results.
