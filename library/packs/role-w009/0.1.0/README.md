# R009 — Job seeker: Three repairs for a portfolio

Candidate design only. This offline, multi-role capability rehearses personal contribution evidence, scoped sample permission, an application preview and a receipt. It is not a real application, hiring platform, skills certification, publication engine or native World. All repair identifiers, vacancies, rights decisions, contributors, samples and receipts are synthetic.

## Roles and responsibility

| Actor | Verified W references | Receives, owns, proposes, reviews and hands off |
|---|---|---|
| Job seeker | W009 focal | Sees fictional vacancy and own repair evidence; selects hand-stitching examples, receives witness review and sample permission, reviews own contribution and recipient; proposes and releases only the exact simulated selected packet. Receives matching receipt. Cannot certify skill, claim another's work, grant sample rights or make hiring decision. |
| Volunteer coordinator | W009 exact collaborator; W087 Librarian and W010 Community volunteer analogies | Receives private shift record and contribution accounts; reviews the portion performed personally, separates shared credits, requests contributor checks on same revision, preserves private history; sends minimal verified witness summary to applicant. No authority to release third-party images merely from role label. |
| Co-contributor | W009 material participant in M23; W010 analogy | Receives own shared-repair attribution for review; checks the exact revised note, can dispute credit, does not approve the applicant's whole packet or grant unrelated rights. Hands review to coordinator only. |
| Hiring coordinator | W009 exact collaborator; W056 Human resources adviser analogy | Receives only approved fictional packet; acknowledges exact vacancy, packet digest and files received; returns applicant-visible receipt, not a job offer or skills validation. |

W087 concerns library mending coordination, W010 concerns shared mending handoff, W056 concerns private personnel coordination. They are verified focal-role analogies, not equivalent mandates or independent native mappings. W078 Trade apprentice is a future portfolio-evidence reuse candidate. No exact independent focal workflow exists for Volunteer coordinator, Hiring coordinator or Co-contributor; W009 is the exact collaborator source and M23 adds the material co-contributor review.

## Source-to-local decision coverage

Source W009: kOA-Workflow_Code_snapshot.zip / data/roles/W009.json, SHA-256 `328d47f37ae995b0ccad3adca768a8cb55938efdeec2b4d4c44e1bad02ebff91`. Native IDs are mapped, not executed as local/native commands.

| Decision / pattern | Native actor | Local step / proof | Prerequisites | Source guard and review |
|---|---|---|---|---|
| D01 / M03 | Job seeker | step-01: fictional vacancy, hand-stitching skill and three repair IDs | None | false; exact vacancy and three distinct repair IDs |
| D02 / M38 | Volunteer coordinator | step-02: scoped private fictional shift log/witness note naming applicant parts | D01 | true; fictional witness review and all three repair IDs |
| D03 / M14 | Job seeker | step-03: three initially approved, byte-pinned labelled close-up samples; remove patron tags | D01 | true; matching scope, recipient, rights state and exact sample bytes |
| D04 / M09 | Job seeker | step-04: application preview containing one contribution sentence, matching sample/witness rows, no disputed material | D02, D03 | false; require M23 recovery with exact revised-note review |
| D05 / M35 | Job seeker | step-05: verified recipient, exact packet digest, attachment manifest and synthetic submission ref | D04 | true; explicit fictional access marker and simulation-only release |
| D06 / M26 | Hiring coordinator | step-06: receipt lists same vacancy, recipient, packet digest and attachments, visible to applicant | D05 | true; receipt-only, no hiring decision |

Original M23 exception before D04, Volunteer coordinator: A repair has two contributors. Source action: Match the seam and the replacement handle to the people who worked on them. Recovery: Ask both contributors to check the revised note and omit any disputed claim. Proof: Separate credits for the seam and handle. The co-contributor is explicit in the local recovery fixture; not a fabricated new native decision. D02 and D03 are independent; before recovery D01–D03 remain complete, D04–D06 blocked. In the correction case, the initial D03 selection remains historical evidence but its withdrawn sample becomes ineligible for release. Source places (Kor, EkoH, Orgo) remain narrative references in replay.json, not verified endpoints.

**Source success measure:** Count skill claims in the submitted application that lack a matching work sample or witness note.

Count distinct submitted skill claims by repair, part and skill match against permitted samples **or** minimized witness rows. The fixture also requires positively reviewed applicant attribution and (for each example selected here) both matching witnesses and sample rights; a sample alone cannot establish authorship. Unsupported outcomes are tested with missing/wrong matching rows. No final numeric value is reported before the simulated submission (D05); D06 verifies receipt, not merit. No assertion of successful hiring or real skills.

## Concrete scenarios and artifacts

| Scenario | Context and trigger | Recovery and output | Submitted / unsupported claims |
|---|---|---|---|
| original | Library wardrobe assistant vacancy; B101 lining hem, B102 side seam, B103 pocket patch | B102 seam credited to applicant, handle to co-contributor; both review same revised note. All three samples allowed. | 3 / 0 |
| transfer | Community theatre costume repair vacancy; T201 folded hem, T202 edge seam, T203 corner patch | Shared costume pouch T202 strap separate from applicant's edge seam; contributors check note and three close-up diagrams remain permitted. | 3 / 0 |
| correction | Repair cooperative vacancy; C301 lining hem, C302 side seam, C303 corner patch | Shared C302 handle credit disputed and omitted; C303 permission withdrawn after initial selection. Exclude C303 sample and claim from packet, preserve private history. Release only C301 and C302 in simulation. | 2 / 0 |

Every case has its own fictional organization, vacancy, recipient, scoped initial log, sample byte pins, individual permission records, contributor review, packet bytes, simulated submission and receipt. Missing proof is unavailable evidence; disagreement in attribution, stale note digest or revoked permission is a contradictory/ineligible state. Never claim the whole shared repair.

Nine `sample-*.svg` files are original illustrative close-up diagrams of stitch areas, not photographs or evidence of actual stitching. They are labelled fictional with no people or patron tags; source asks for close-ups, so these safely stand in for permitted photographs. The C303 file is present only in the synthetic private lab archive to exercise withdrawal; it is not in the correction application manifest. Do not reuse it as an authorized sample. The three `packet-*.json` files are actual minimized preview bytes, not native uploads; each identifies only allowed sample digests and witness summary. The three `receipt-*.json` files list precisely the submitted attachment manifest and packet SHA-256; simulated receipt-only, not a signature, transmission receipt, job offer or rights confirmation. No real photos, patron names, records or submissions.

## Inspect and replay

`replay.json` holds source mapping, initial state, private fictional logs, exact permissions, current contributor note and separate contributor checks, withdrawal evidence and expected states. `check_replay.py` tests concrete SVG and packet bytes, exact scoped guards, attribution and revision, matching skill claims, consent/withdrawal, release and receipt. It is a fixed fictional regression checker, not a generalized photo scrubber, authorization engine or native executor.

From repository root:

```sh
python library/packs/role-w009/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w009/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w009/0.1.0/assembly.json
```

Inspect owner source using supplied kOA-Workflow standalone Workflow Studio: select 100 roles, W009, Brief and Rehearse the interruption. Use only if owner-qualified. Do not import this JSON as a native owner format. Native execution not attempted.

## Model and recipe matrix

| Model | Recipe | Local keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | One fictional applicant, coordinator, contributor, and hiring coordination context |
| capability | review-context | lab (default), review | Independent review instance; typed references relation proposes future authorized minimum receipt reference, not private samples or records |

Both recipes use organization, territory and language parameters. Preview pins pack bytes. Assembly uses exact pack/overlay hashes and separates library and theatre contexts. In a real composition keep applicant's private portfolio context separate from volunteer coordinator's source shift/rights context and hiring recipient's application context. Contributions and permissions remain with their owners. Transfer only a reviewed applicant-selected packet and separately verified receipt under scoped owner contract; do not expose recipient's wider files or transform receipt into public publication. Candidate reuse: W010/W087 mending volunteering, W078 portfolio evidence, W056 personnel privacy; no sibling pack dependency or cross-Universe grants.

## Privacy projection

**Source boundary:** Use a fictional vacancy. Exclude patron names, unrelated volunteer shifts and photographs without permission.

| Fields | Fixture audience |
|---|---|
| Raw shift log, private tags, unrelated shifts, internal witness ref and contributor checks, withheld claims/diagrams | Appropriate coordinator/applicant/contributor scope only; not hiring or public |
| Selected repair IDs, personally attributed contribution sentence/claims, permitted sample metadata and minimal witness summary, fictional vacancy and recipient | Only matching simulated hiring recipient with explicit local fixture marker after D05 |
| Exact receipt attachment list, vacancy and submission reference | Applicant's own simulated receipt after D06 |
| Public | None |

The rights-holder is represented only by the explicit fictional permit/withdrawal evidence port, not an added native role or inferred grant. Applicant receipt projection independently requires matching scope, vacancy, applicant audience and receipt completion. Local hiring projection returns empty for denied marker, foreign scope/vacancy or audience, and incomplete release. Withdrawal or dispute does not delete permitted historical evidence but blocks it from the application. The sample diagrams contain no private information by construction; the fixed checker is not an actual photo redaction or rights resolver. Real owners must verify privacy, rights, revocation, source provenance and authority before exposure.

## Owner bindings and unresolved authority

- Required kOA-Workflow reference to W/M graph; optional Kontexte reference to existing `reparer-pour-un-autre` frame (repair-workshop analogy, not native mission).
- Required Orgo handoff proposal for operational witness review, application/receipt coordination. Orgo owns its work state and authorization, not contribution truth, media rights or hiring decisions.
- KeyFlow omitted: fixed fixture preview does not require a forms engine. Owner's local declarative preview does not establish an adopted application schema or publication contract. Future authorized form reference could be considered if needed.
- Kor/EkoH source place labels do not establish adopted connections. No actual hiring workflow, identity/consent, witness validation, media ownership, verified sample access, receipt signature or owner release contract. No active connections or native effects.
 
See REVIEW.md, checkpoint-digests.json and validation-evidence.json.
