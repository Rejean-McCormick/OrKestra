# R039 — Lawyer

**Candidate design only · fictional simulation · version 0.1.0.**

“Two drafts of the client’s covering letter” is a reusable capability for private document version control, source reconciliation, preview approval, candidate release review and receipt. The fictional lawyer traces disputed lines to dated client instructions and an independently reviewed attachment register; only one exact approved C candidate may progress. A/B are preserved, not rewritten or dispatched. No legal advice, legal argument, filing, actual mandate, real client records, legal privilege determination or legal decision. All wording is ordinary invented demonstration correspondence with symbolic return-route tokens, not an actual address or contact.

## Models and recipes

| Model | Functional boundary and actors | Scenarios | Dossiers | Recipes |
|---|---|---|---|---|
| `capability` | Private file team: paused draft history, current source instructions, enclosure register, exact approval, candidate release and receipt; lawyer, file clerk, legal assistant, client | original, transfer, correction | draft-history, address-instructions, attachment-register, print-comment, transfer, discrepancy | focused, review-context |
| `recipient-package-review` | Approved recipient-only exact package reference and private review; lawyer, client, legal assistant | projection-review | recipient-package | review-context |

Both recipes default to `lab` and take organization, territory and language parameters. The focused recipe uses one bounded multi-role laboratory. The fuller recipe adds `review`, a separate candidate recipient-copy reference/dependency, not unrestricted access to the underlying file team. Proper future boundaries include authoritative client instruction/consent and private file team, separately owned evidence custody, operational release review and explicitly authorized recipient projection. No native single-role World, shared private records, global role grants or native cross-Universe edge.

## Role scope and verified source associations

| Role | Sees or receives | Owns or proposes in rehearsal | Acceptance / limit | W refs |
|---|---|---|---|---|
| Lawyer | Held A/B; independently reviewed latest address source and enclosure register; exact approved preview and comparison | Pause draft dispatch, prepare C, mark address/list changes for review, refuse dirty or discrepant export, propose single release review | Client alone supplies fictional exact preview approval; legal assistant verifies delivery/receipt. No real legal, civic, publication or dispatch authority inferred | W039 focal role |
| File clerk | Scoped file and dated supplied address history | Verify latest dated same-client return instruction with source ref | Lawyer accepts comparison evidence; no authority to invent address, approve C or release | W039 collaborator; W097 Records officer analogous version/source custody, not an exact role |
| Legal assistant | Approved attachment list and exact versions/bytes; single candidate release and agreed channel reference | Verify distinct register entries; rehearse exact candidate delivery and collect named receipt | Client independently confirms receipt; no legal authority, changes, or permission to deliver an unapproved version | W039 collaborator; W051 Administrative assistant analogous versioned document coordination |
| Client | Only intended own exact proposed preview and subsequently eligible approved package | Check address and enclosure list, accept/refuse exact preview and confirm receipt | Fictional acceptance for this worksheet only; role does not confer real identity, mandate, or owner-local grant | W039 collaborator; W005 Homeowner analogous comparison of included items and explicit scope |

No separate exact focal role ID for file clerk, legal assistant or generic client exists in the source's 100 roles. W039 names these collaborators. Analogy references support review, not invented source IDs or authority. The origin `case:ksm-police-ops` is a related archival mapping; this pack contains no police record, procedure or native action.

## Exact native source map

Source `kOA-Workflow_Code_snapshot.zip / data/roles/W039.json`, SHA-256 `e4cc2a5ba4ac1bca071ba1eabead4304f625255c56d6dc90a48fee9387b367ce`. Native IDs in replay.json decision_mapping are references, not local executable IDs. `notice-ambigue` is an existing Kontexte frame in pinned catalogue/index, analogy only, not a deployed mission. Source places Orgo and Kor are source-native design labels, not installed surfaces or access endpoints.

| Native decision | Pattern | Actor | Local step / prerequisites | Source guard and local proof |
|---|---|---|---|---|
| D01 | M41 | Lawyer | step-01 / none | false: exact A/B retained, hashes, earlier A approval retained as history; dispatch paused |
| D02 | M38 | File clerk | step-02 / step-01 | true: verify latest same-client dated return instruction and exact source ref/digest; outdated token retained privately |
| D03 | M09 | Legal assistant | step-03 / step-01 | false: approved register with distinct document refs, version IDs and SHA-256 of concrete fictional content |
| D04 | M30 | Lawyer | step-04 / step-02, step-03 | false: C derives from independent sources, marks address and enclosure changes relative to disputed B, ties both A/B and source digests |
| D05 | M07 | Client | step-05 / step-04 | true: intended client's dated approval of exact C preview address, enclosures and complete bytes/digest, agreed channel reference |
| D06 | M35 | Lawyer | step-06 / step-05 | true: compare exact export with approved package; reject private comments/changed bytes; candidate single version C release record only |
| D07 | M53 | Legal assistant | step-07 / step-06 | true: exactly one candidate handoff and separate intended-client receipt identifying C, all enclosed document refs/versions/digests |

Original interruption **before D06, M14, Lawyer**: a tracked comment appears on the print copy. Remove the comment from the export and compare the result with the approved preview again. Proof: clean recipient preview matching the approved wording. The original candidate attempt includes the exact approved letter/attachments plus a private synthetic tracked-comment line in the rendered output. The new attempt has a different export ID/revision, no tracked comments, exact letter lines and original exact attachment bytes. Approval binds to package, not to a contaminated export; the earlier rejected copy remains private, A/B and D01–D05 remain completed. D06/D07 remain blocked until clean comparison. No actual print or send.

## Three scenarios and metric

| Scenario | Distinct interruption | Concrete evidence / expected result | Post-approval differences |
|---|---|---|---:|
| original — Fictional Birch Correspondence Office L12, 2031-11-06 | Print-only tracked comment after final C approval | Hold both drafts out of queue; select current return token and approved enclosures, verify C; refuse contaminated print, remove comment, ensure exact approved wording and bytes, rehearse one receipt | 0 (privacy defect, not an address or attachment difference) |
| transfer — Fictional Cedar Community Archive A24, 2031-12-09 | Initial preview request addressed to another organization/recipient before D05 | Archive exhibition reference package, same scoped A/B and independent source checks; refuse wrong recipient without payload and propose correct private preview, intended requester confirms exact C; no actual archive transfer | 0 after valid approval and clean comparison; undefined before D05 |
| correction — Fictional Quarry Cooperative Q38, 2032-01-12 | Post-approval export has obsolete return token plus older first attachment version | Retain refused export, log two differences, restore exact previously approved C and attachments from unchanged instructions; do not silently change content or approval; one synthetic candidate receipt | 2, one address and one attachment reference/version/content difference |
| projection-review | File-team note in recipient candidate; unrelated or wrong-channel preview request | Reject excess fields, wrong scope/recipient/version/digest/channel, only exact approved minimized C and enclosure content eligible | No extra release or metric |

**Source success measure: Count attachment or address differences found after the client approves the final preview.**

The fixture compares each observed export after dated D05 approval against exact approved C using actual fictional content hashes and references. Count distinct mismatch keys for that approval: return address once, each changed/missing/unexpected document ref once (including version, label or content digest difference), or one enclosure-order difference when otherwise identical. Multiple inspections of the same issue do not inflate the count; contradictory observations, inconsistent attachment bytes/manifest or incomplete log invalidate the full local measure. No metric before approval. The blocked original/correction cases retain known compared findings (0 and 2 respectively), but release remains ineligible. Check complete reviewed log after recovery; a rejected D07 receipt does not erase D06 comparison. Print-only private comment is a distinct privacy reason to block, not an address/enclosure discrepancy. The numbers are solely synthetic test results. If a newer client instruction or enclosure request appears after approval, the current source chain is invalid; hold release for an explicit new reviewed preview and approval. This fixture does not claim new approval or perform actual legal document control.

From repository root:

```sh
python library/packs/role-w039/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w039/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w039/0.1.0/assembly.json
```

Inspect replay.json decision_mapping, initial held drafts and historical approval, dated instruction history, approved register, step evidence, interruption and expected before/after states. Compare exact symbolic address source, letter and attachment contents, marked changes, client confirmation of hashed preview, export attempts, tracked comment and corrected version, separate release review and receipt. Both independent D02/D03 branches can remain completed if the other fails; dependent C preparation blocks. A missing valid instruction or attachment evidence is unknown; mismatched content/version is specific refused evidence. Content and SHA-256 are concrete local data, not real owner custody, truth, rights, legal validity or consent.

For qualified owner inspection, use captured `kOA-Workflow-Studio.html`, 100 roles → W039 → Brief and Rehearse interruption before D06 (R1). Compare native decision IDs, guard flags and explicit recovery. No native Studio executed, no owner adapter or workflow/dispatch engine invented.

## Privacy and handoff

| Scope | Eligible fictional fields | Restricted or excluded |
|---|---|---|
| Public | None; empty public projection | Entire correspondence, every draft, source, address, attachment, approval and receipt |
| Intended client private preview and approved recipient package | Exact candidate letter ref/version C, requested symbolic return token, ordinary fictional wording, ordered enclosure refs/versions/labels/digests, actual fictional enclosed content and full matching letter lines | File team drafts A/B, address instruction history, internal notes/comments, previous approval, refused export, comparison/release/receipt logs, other file team or client details |
| Private file-team/owner review | Scoped source instructions/register and A/B history, marked version C, intended recipient/channel envelope, approval/compared export, release and receipt candidate | No unrestricted access to other clients, organizations, public data or owner actual system |

Recipient review checks exact local scope, file, client, channel, version and preview/delivery digest without granting authorization. No public release, actual read, send, signature or legal/operational effect. Symbolic return tokens and channel IDs are intentionally not addresses, credentials or links. All documentation English.

## Binding plan and reuse

`composition.json` previews focused using exact pack hash. `assembly.json` reuses the same pack with exact overlay/ecosystem pins in independent fictional Birch Correspondence Office and Cedar Community Archive scopes, focused and review-context. Distinct world keys; both block on native unresolved required handoffs, no role grants or cross-scope data access.

Workflow/Kontexte are design references. Orgo retains operational case/task/effect and release work, not client consent, legal or civic decisions; app-local Konfid policy remains authoritative and is required for actual recipient/channel. Médiathèque owner custody proposal concerns accepted restricted source/snapshot/representation bytes and receipts if authorized; each instance retains content/rights, and evidence integrity is not legal or semantic authority. Skope optional discovery reference applies only to explicitly authorized source candidates, not scanning client records. Kor private projection requires authorized owner surfaces, not a new inbox, global identity, publication or transport. No actual custody, acquisition, access, delivery, IK, DaaT, Worlds activation or operational publication. Source-native profiles and local policy plus actual owner approval/receipts must be separately qualified.

Potential future reuse with reviewed R036 receipt reconciliation, R037 private recipient-copy review, and W097 records version management or institutional environments. These are proposals only, no sibling dependency, actual cross-Universe edge, or automatic approval. See REVIEW.md for source digests, scope gaps and actual checks.
