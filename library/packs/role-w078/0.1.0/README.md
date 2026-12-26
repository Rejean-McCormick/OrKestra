# W078 — The cropped practice result

R078 | role-w078@0.1.0 | candidate_design_only | English | entirely fictional

## Capability and collaborators

The apprentice knows which attempt the screenshot came from and can preserve the difference between a practice run and a reviewed submission. This reusable laboratory links a selected practice result to its scoring sheet and portfolio entry, preserves the restricted original, permits only a synthetic exact-trial peer view after supervisor review, and links peer feedback to the same source version. It does not decide competence, grant real rights, create an educational runtime, publish evidence or prescribe trade operations.

| Local role | Verified native source | Sees, owns, receives, proposes, accepts or hands off |
|---|---|---|
| trade-apprentice | W078 exact focal role D01/D02/D03/D06 | Sees own practice log, screenshot and original; selects attempt, identifies scoring sheet version, writes omission note, proposes portfolio entry and indexes comments; receives peer feedback and requests supervisor retrieval. Does not grant access or certify competency. |
| training-supervisor | W078 exact D04 actor and M14 interruption owner; collaborates at D06 | Reviews restricted original and failed export, authorizes only a fictional selected-trial view and tests the link; retrieves original and feedback from one entry with apprentice. Actual competency decisions, rights and retention remain with qualified supervisor and learning owner. No competency decision is performed here. |
| peer-reviewer | W078 exact D05 actor | Receives approved trial-only entry, opens exact selected result, provides dated evidence-reference feedback citing exact view and source. Not authorized to see other attempts, classmate data, restricted source, grades or competencies beyond selected fictional practice mark. |

All three actors occur directly in W078; supporting standalone W role IDs were not invented. W077 (record review), W079 (production label evidence) and W080 (independent quality review) are verified adjacent source references; proposed reuse/analogy only, no sibling pack imported.

## Source to local decision coverage

Source: `kOA-Workflow_Code_snapshot.zip / data/roles/W078.json`, SHA-256 `47e680dd4a3a3ca3e239f5b55476795d6e818e8ff59c2fb0ce68462a5b3b622a`. replay.json records the native decision/pattern/actor/place/prerequisites/guards exactly. Local step identifiers are not native decisions.

| Native decision | Pattern | Native actor | Local step / concrete fictional proof (scenarios[*].evidence) | Source guard / prerequisites |
|---|---|---|---|---|
| D01 | M04 | Trade apprentice | step-01: date, capture time, exercise and unique scoped trial 03 practice-log row; crop omits trial | false; none |
| D02 | M38 | Trade apprentice | step-02: exact restricted result reference and matching scoring sheet version/digest, original date | true; D01 |
| D03 | M22 | Trade apprentice | step-03: private portfolio entry refers to exact full source and records screenshot omission; original retained | false; D02 |
| D04 | M49 | Training supervisor | step-04: explicit fixture grant, exact trial-only view and verified preview; other trials/raw export denied | true; D03 |
| D05 | M32 | Peer reviewer | step-05: entry-only lookup receipt with start/found times and dated comments on exact trial result/view | true; D04 |
| D06 | M58 | Trade apprentice | step-06: private source/feedback index and exact supervisor retrieval evidence; no competency ruling | true; D05 |

A guard flag is not authority; both false and true source steps receive concrete local validation. M14 exception before D04: initial export identifies a classmate. Block peer access until the supervisor preserves the restricted original, creates a linked trial-only view, validates its field list and explicit approval; denied lookup returns no metadata. Earlier D01–D03 remain complete because this is a pre-share interruption, not corruption of the source or portfolio record. D04–D06 must remain blocked until safe recovery. Distinct independent records/attempts are not changed or leaked.

## Three concrete rehearsals

**Source success measure: Minutes a peer needs to find the original trial from the portfolio entry alone.**

Computed from the explicitly recorded fictional retrieval start and successful exact-result timestamps in the source receipt, from an entry-only input (entry_id and link_ref), not wall-clock performance or a human timing experiment. Before permitted successful retrieval the measure is unavailable, not zero; denied requests reveal no result. The actual local lookup test checks exact returned fields and source/view digests. The durations are synthetic.

| Scenario | Distinct trigger and source concern | Before safe view | After valid recovery |
|---|---|---|---|
| original | Fictional Alder Trade Training Centre, exercise EX-LOG-A, 03. Cropped practice card shows 8/10 passing in practice, hides trial and scoring sheet. Export contains fictional classmate marker and attempt 04. | D04–D06 blocked, no peer view/time | 2 fixture minutes, exact trial 03, result v1 / sheet v1, dated comments and supervisor retrieval |
| community | Fictional Cedar Community Workshop, EX-ARCH-B, 03. Separate organization and a reused local trial label/reference in another scope; exercise and scoring sheet version differ. | Access withheld, independent-scope record unavailable | 3 fixture minutes, exact own-scope result v1 / sheet v3, no cross-scope leakage; other records unchanged |
| revision | Fictional Birch Adult Learning Lab, EX-LOG-C, 03. Original crop shows 8/10 on sheet v1, revised result v2 uses sheet v2 (7/10, review-required-in-practice); stale view and grant withdrawn. | Restricted history and earlier portfolio evidence retained, D04–D06 blocked; stale access denied | 4 fixture minutes, current exact result v2 / sheet v2; older crop, result, sheet, view and grant history retained; peer sees only current trial, no competency inference |

All records, fictional aliases, practice marks, dates and organizations are invented. The restricted-card PNG is a synthetic illustrated original of the first practice record, not an actual screenshot or training artifact. Its literal cropped-card PNG is created by cropping the upper 740x190 pixels (full image 740x390); the test checks both file hashes, geometry and pixel equivalence. The fixture's practice mark is a simulated documentary field, not an assessment or trade qualification. In the revision scenario the screenshot remains tied to the first result; the selected current result is the revised structured source, not a modified old screenshot. Original restricted export, selected result, score sheet, prior version and unrelated attempt identities are preserved.

## Reproduce locally

From repository root (normal OrKestra requirements plus Pillow for this pack's synthetic PNG pixel verification; tested with Pillow 13.0.0):

```sh
python library/packs/role-w078/0.1.0/check_replay.py
python library/packs/role-w078/0.1.0/check_evidence.py /path/to/expanded-SmartDump.zip
python -m orkestra preview library/packs/role-w078/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w078/0.1.0/assembly.json
```

Inspect replay.json and replay-result.json. D01 selects one unique scoped attempt from the screenshot's time/exercise and matching practice log. D02 verifies the original result/scoring sheet version and links exact source. D03 attaches privately with omission. Before recovery, the same fixture lookup returns uniform denial (no entry, payload or timing); D01–D03 preserved. The supervisor reviews safe view + grant at D04, then a peer lookup from the delivered entry alone resolves the exact payload using the known scoped fixture grant. No separate trial search key is supplied by the peer. Test wrong scope/recipient, raw/other-trial link, expired/revoked/unapproved grant, view/source/approval digest, withdrawn revision, comment mismatch and incorrect supervisor retrieval. D05 computes elapsed fictional minutes from receipt records and pins dated comments. D06 executes a fixed private index lookup from the entry ID with the scoped supervisor marker, verifies both returned records and rejects direct peer, foreign-scope and unknown-entry lookups without metadata. There is no real ACL service, hosted access, image OCR, rating or independent runtime; the checker is a reviewer-invoked fixed-fixture test. Canonical JSON digests and synthetic approval booleans establish only fixture consistency, not real identity/signatures/permission.

Authorized source developers may inspect the original workflow via the supplied kOA-Workflow local Workflow Studio: docs/roles.md, open kOA-Workflow-Studio.html, select **100 roles**, W078, **Brief**, then **Rehearse the interruption** before D04. Native tooling has not been executed here and no import/execution adapter is claimed.

## Model and recipe matrix

| Model | Recipe | World keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | One supervised multi-actor simulated practice evidence context |
| capability | review-context | lab (default), peer-context | Independent learning and peer-review contexts using same reusable model, typed reference to owner-approved selected-trial evidence and feedback only |

Both recipes require organization, territory and language parameters. composition.json selects focused for the fictional Alder training center. assembly.json selects focused and review-context in independently scoped Alder and Cedar organizations using exact pack and binding digests. Application owners must review actual learning context, institution, peer audience, exact record version and source link. A separate training institution, employer or mentor context does not inherit learner access by role label, program ID or similar attempt number. A multi-role lab is not a native World per role. No native cross-Universe relation, global identity, shared record or portfolio replication. Candidate combinations W077 documentation identity, W079 versioned label evidence, W080 independent review are proposals only, not cross-pack dependencies.

## Privacy and authority

**Use simulated training records. Share only the selected trial with the peer and leave competency decisions to the supervisor.** The grant is an explicit fictional bounded permission marker, not access to the ZIP or a real owner resource. Full artifacts are reviewer-visible because all data is invented; do not populate this demo with real trainee data.

| Classification | Scope and fields |
|---|---|
| Training-private | Scope/program/learner identities, original unclipped card, classmate alias, full restricted export and other attempts, raw source paths/pins, grant and prior versions, supervisor index/retrieval, internal notes. No peer enumeration, all-attempt counts, source file access, public projection or role-based grant. |
| Peer entry | entry_id and opaque link_ref only. Resolved under exact same-scope viewer, explicit supervisor fixture approval, active grant window, current source/version/view digests and exact link. |
| Peer payload | trial_id, exercise_code, practice_date, result_version, scoring_sheet_id, scoring_sheet_version, practice_mark, practice_status, record_kind. Exact selected record only; no other trainee, other trial, original card, source path, classmate metadata, history or grant in output. |
| Peer feedback | Scoped dated comment pins the selected exact source/view and receipt; no grade/competency award. Owner review before any handoff. |
| Supervisor | Exact source and comments from single entry; competence remains undecided in every fixture. |
| Authorized public fields | None. No publication or disclosure authority. |

A record reference, practice score, peer comment and supervisor competence decision are distinct. Unavailable source, withheld grant or stale view stays blocked, not evidence of failure of competence. The four dossiers are fictional/not_applicable questions; no public-source facts.

## Owner references

- Required reference `koa-workflow.role-rehearsal`, docs/roles.md: existing W/M source route, not a competing Workflow Studio.
- Optional reference `kontexte.mission-frames`, exact `photo-ou-pas` frame from the pinned frame index (protecting a creation analogy, not an adopted training workflow).
- Required handoff proposal `ekole.learning-workspace`, docs/ECOSYSTEME.md: owner learning workspace and private evidence/portfolio references; Ekole documentation distinguishes practice, evidence, contribution and instructor-recognized competency. Actual selected source, portfolio adapter, authorized audience, instructor review and release remain unresolved; no learning state mutation.
- Required handoff proposal `orgo.operational-work`, README.md: scoped peer-review work/acceptance, depends on workflow reference and learning handoff; Orgo owns operational cases/tasks/effects, not school competency or global grant. No native task, permission or receipt operation adopted.
- Omitted `kompose.educational-rehearsal`: local simulation reference useful for future capsule rehearsal but not necessary for this fixed proof fixture. Its 0.2.0 reference and owner constraints prohibit sensitive/public pupil events; no grade/score event publication or operational Tandem ownership. No native integration. Source Kor/Kristal place labels are preserved without assuming navigation, raw source retrieval or semantic authority.

All five assignment owners have archive/member hashes verified; both learning and operational handoffs remain blocked in each context. No live adapter, access, identity, authorization, network, deployment, DaaT or IK activation. See REVIEW.md and validation/evidence.json for exact owner evidence and remaining qualification gaps.
