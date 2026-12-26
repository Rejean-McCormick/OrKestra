# R002 — Parent or guardian: A day away from the B12 bakery

**role-w002@0.1.0 · revised candidate design only.** A reusable multi-actor catch-up coordination laboratory, not a school portal, family account, permission service, gradebook, or native World. All lessons, families, circumstances, delivery references, releases and measurements here are fictional.

## Functional role boundary

| Role | Sees / receives | Owns or proposes in this exercise | Handoff / acceptance | Source basis |
|---|---|---|---|---|
| Parent or guardian | Own family record, date, learning request, class preview, permitted current family sheet | Private request, privacy preview review, check of readability and return note | Educator receives date and learning request; parent confirms readable copy and pupil starting point, not a native entitlement or assessment | W002 exact focal role D01/D03/D05 |
| Class teacher | Private date and learning request, current learning drawing, task and permissible class preview | Author current sheet, propose family delivery, check and replace unreadable/withdrawn reference | Family confirms receipt; owner controls actual publication, family eligibility and access | W002 exact collaborating actor D02/D04 and exception; W015 Primary school teacher is a related focal-role analogy, not automatic mandate |
| Pupil | Only the permitted current drawing and one learning task via the family or educator | Points to starting point and identifies first task in the rehearsal; not an additional decision owner | Parent records the response; educator may review under actual owner rights, without grade or diagnostic claim | W002 beneficiary, W011 Primary school pupil, age 8 analogous focal role; no new decision ID invented |

Family circumstances remain with the family. No identity inferred from a title. No other family's data is available; all rights would be independently resolved by the owner.

## Exact source-to-local coverage

Source: `kOA-Workflow_Code_snapshot.zip / data/roles/W002.json`. REVIEW records verified byte hashes. Upstream decision IDs are preserved as references; these local steps are not native operations.

| Source | Pattern | Actor | Local step / evidence | Guard / prerequisites |
|---|---|---|---|---|
| D01 | M01 | Parent or guardian | step-01: private date and learning request, linked lesson and request event | false; none |
| D02 | M16 | Class teacher | step-02: current Plan B, old/current doorway drawing and prompt; exact file digest | false; D01 |
| D03 | M14 | Parent or guardian | step-03: class preview contains only task_status | true; D01; independent of D02 |
| D04 | M49 | Class teacher | step-04: proposed family reference to exact current sheet and intended family | true; D02 + D03; simulated issuance, not current entitlement |
| D05 | M37 | Parent or guardian | step-05: return note identifies starting point and first task on the received version | true; D04 and successful scoped recovery |

Source M24 exception belongs to the class teacher before D05: the family link opens a blank page. Check the print preview for the doorway and prompt on the same page, send the checked sheet through the family folder and confirm it reached home. The fixture supplies an actual compact, readable one-page plain-text sheet with drawing and prompt, file SHA-256, receipt correlation and fictional recipient confirmation. The old link cannot be used. D02 and D03 complete independently; if one fails the other can still retain valid historical work. After D04 issuance, a blank, unavailable or withdrawn link blocks D05 without erasing D01–D04. No posted external link, actual email, file transfer or publication.

## Scenario comparison

| Scenario | Context / distinct interruption | Current sheet and task | Illustrative count |
|---|---|---|---|
| original | Fictional primary class B12; blank page despite proposed family link; family asks again for drawing | sheet-original.txt: Plan B, square → new doorway; trace route | 2 |
| transfer | Independent youth art club ART9; home is offline; teacher-role analogy supplies paper-only alternative without another request | sheet-transfer.txt: Studio board 2, sketch table → glaze sample board; match a paper colour swatch | 1 |
| correction | Independent library design group LIB3; cached link is readable but withdrawn; family must seek current drawing and next task, not cached access | sheet-correction.txt: Reading nook plan C, story mat → new shelf entrance; mark corrected entrance | 3 |

The two variants adapt the same decision graph as design analogies, not additional verified native W workflows. The youth club educator and library group facilitator occupy the teacher-role analogy; owner role matching and actual context-specific authorization remain open.

**Original success measure:** Count how many times the family has to ask for the current drawing or the next task.

Count distinct submitted family messages requesting either or both topics, including the initial request and genuine follow-ups. A single message asking for both counts once; receipt acknowledgements count zero. Duplicate fixture message IDs are rejected, not inflated; a final count is returned only after D05 verifies receipt and response. The example counts are invented exercise data, not school performance measures. All sheets are plain-text offline artifacts, not actual course publications or rendered PDF print proofs.

## Local rehearsal

From repository root:

```sh
python library/packs/role-w002/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w002/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w002/0.1.0/assembly.json
```

Inspect replay.json for all five step records, request events, the exception, the exact replacement sheet and family receipt. Check the retained and blocked states before recovery; compare them with the expected final state. The checker verifies the actual UTF-8 sheet bytes, scope/case/family/version, guarded decisions, receipt association, number of requests and projection fields. It rejects blank/altered sheets, stale versions, denied fixture access, wrong recipient, missing receipt, and privacy-field leakage into a class preview. It is a fixed authored exercise checker, not a general workflow engine, policy resolver, native delivery or real learning evaluation.

Authorized developers can inspect the supplied kOA-Workflow-Studio.html, choose **100 roles**, search W002, open Brief, then Rehearse the interruption before D05. The owner docs/contract.md describes prerequisites and guards as exercise conditions rather than professional mandates. No native rehearsal or integration was executed here.

## Models and recipes

| Model | Recipe | Boundaries |
|---|---|---|
| capability (parent, teacher, pupil) | focused | One local multi-actor lab for private request, current sheet, task status and family receipt |
| capability (reused design, independent data) | review-context | Lab and separately scoped review model instance; typed references edge proposes only a future owner-authorized minimal review receipt. No copying private family record. |

Organization, territory and language parameters and explicit default world are present in both. Example assembly uses focused in bakery-class and review-context in youth-art-club. A model is a reusable work boundary, not a deployed World or one World per family. Actual school, club, independent tenant and class group lifecycle/authority must be assessed by native owner before choosing native World boundaries. Candidate reuse with starter-personal and starter-education, R011/W011 pupil, R015/W015 teacher, and a later personal hub recipe is design-only; no cross-pack dependency, native cross-Universe edge or private projection inheritance. Maintain distinct course, institution, family and language context. Language display does not establish common identity or rights.

## Privacy projections

| Audience / boundary | Permitted candidate content | Kept out |
|---|---|---|
| Assigned educator (private) | date, learning_request | family circumstances; unrelated family identity/contact and other private notes |
| Class feed / class preview | task_status only | date, reason for absence, family circumstances, private request, family/receipt identifiers, return note, request-count history |
| Shared learning plan | lesson, version, previous/current learning markers, diagram, first task | all family/context identifiers, circumstances, dates, status history, receipts and return notes |
| Intended family folder (private) | Exact reviewed current sheet and synthetic receipt; pupil return note local | other family's records; withdrawn reference not usable |

The teacher view and class preview are constructed by separate allowlists. The class preview is blocked if its supplied record includes unauthorized fields; the checked plain-text sheet is rendered from learning-only content. The checker handles structural fixture leakage, not automated free-text privacy classification, real grant enforcement, authentication or live policy. Its return object is a private developer fixture report containing separate draft projections, never a class-feed payload. Native release authorization and native effects are always false. No actual pupil/family data or real publication is used.

## Owner bindings and rejected alternatives

| Owner | Need / mode | Purpose and limit |
|---|---|---|
| kOA-Workflow | required reference | Verified W002/M decision and pattern source; no Workflow Studio replacement |
| Kontexte | optional reference | Existing accueil-nouveaux welcome/return frame and carte-incomplete drawing frame; analogies only, no deployed mission |
| Ekole | required handoff proposal for native use | Actual learning workspace, course rights, family-scoped delivery, learning-state and local access authority; no owner contract, native entitlement or effect established |
| Konfid | optional handoff proposal | Only if separately adopted: contextual policy/revocation. BRANCH08 records incompatible observed envelopes and production transport decision required; no assumed bridge or universal grant |

Akor is not selected: this catch-up task is not a coordinated collaborative mission, and its integration guide explicitly records draft contracts. Wormhole is not selected: task-site routing and return could be useful after authorized destination resolution, but an offline checked sheet suffices and navigation cannot imply access. No connector, external DaaT link or IK profile is adopted. The archive is partial; neither example receipts nor role names prove permissions. See REVIEW for verified evidence and gaps.
