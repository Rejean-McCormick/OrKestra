# R001 — Resident: The crossing by the book return

**role-w001@0.1.0 · revised candidate design only · fictional laboratory.** This is a composition capability, not a transportation map, a native World, or a workflow executor. All example locations, records, minutes, and receipts are fictional; do not use them for travel directions.

## Functional role boundary

| Role | Sees / receives | Owns or proposes in rehearsal | Accepts / hands off | Source basis |
|---|---|---|---|---|
| Resident | Own report, sketch, posted crossing and permitted revised map | Private report, endpoints, stop number correction, comparison with signs | Inspector receives scoped question; editor receives corrected sketch; resident confirms agreement only, not official safety or permission | W001 focal role, D01/D03/D06, M04 exception |
| Field inspector | Assigned local observation question, crossing and relevant shelter sign; no reporter contact needed | Dated crossing/sign observation and proposed shelter-number check | Editor receives relevant evidence; resident receives scoped stop identification for sketch revision | W001 exact collaborating actor at D02; W064 Site inspector is an analogy, not the same title, authority or mandate |
| Map editor | Permitted site observation and resolved route sketch; no reporter contact needed | Candidate draft and candidate publication/check receipt | Owner publication review required; resident receives only permitted output | W001 exact collaborating actor D04/D05; no exact independent focal Map editor W ID found in the supplied role set; review mapping with owner |

None of these functional roles grants a native application role. Acceptance above means fictional handoff within this exercise, not actual policy. Source places identify narrative surfaces rather than native API routes.

## Source-to-local decision coverage

Source: kOA-Workflow_Code_snapshot.zip / data/roles/W001.json, exact hash in REVIEW. Local identifiers are distinct from upstream IDs.

| Source | Pattern | Actor | Local step / payload | Guard and prerequisites |
|---|---|---|---|---|
| D01 | M40 | Resident | step-01: stale landmark and exact map version, private reporter ticket | false; none |
| D02 | M17 | Field inspector | step-02: crossing, nearest street sign, observed minute | true; step-01; reviewed dated observation |
| D03 | M22 | Resident | step-03: start/end, map version, unresolved stop identifier | false; step-01; independent of D02 |
| D04 | M42 | Map editor | step-04: draft, crossing, approaches, verified stop, observation and revised sketch refs | false; step-02 + step-03 + recovery before edit |
| D05 | M48 | Map editor | step-05: fictional receipt linked to draft, field observation and check minute | true; step-04; simulated editorial check only |
| D06 | M54 | Resident | step-06: exact revised map, both endpoints, stop, sign agreement and fictional receipt ref | true; step-05; confirmation on the correct version |

The source M04 interruption occurs before D04: two stops share the library name. The resident asks the inspector to verify the shelter sign and direction, then appends a corrected sketch with the stop number. The earlier observation and original sketch remain as history. The ambiguous stop identifier is never used as accepted recovery; the draft must cite the revised sketch and independent site note.

Original measure: **Minutes from the resident’s report to confirmation that the map and signs agree.** The local calculation uses fictional minute offsets, not elapsed execution speed or real road observations.

## Rehearsal and variants

| Scenario | Context | Interruption and scope | Expected result / illustrative minutes |
|---|---|---|---|
| original | Municipal library, FIC-S17, S17-v1 | Two stops share name; stop number and direction must resolve before map change | S17-v2, new crossing confirmed against signs; 24 min |
| transfer | Independent community college shuttle, FIC-CAMPUS-4, C4-v3 | Evening shuttle bays have ambiguous identity; revised sketch depends on sign and correct bay, not municipal record | C4-v4, student services entrance to verified shuttle bay; 31 min |
| correction | Independent district-library correction, FIC-S17-REV, S17-v7 | Stop identifier in sketch withdrawn; preserve crossing observation, append new stop-specific sketch rather than erase historical work | S17-v8, agreement with amended sketch and signs; 33 min |

Each scenario is independently scoped. The variants are authored analogies, not additional verified native workflows. Before recovery, steps 01–03 retain their historical evidence and 04–06 remain blocked. Wrong scope, role, case, version, receipt or recovery blocks the corresponding dependent checkpoints. A missing field observation leaves the independent resident sketch intact. The replay reports no successful finish or elapsed measure before confirmation. The checker is a narrowly scoped fixture verifier, not a general engine or domain evidence authenticator.

Run from repository root:

```sh
python library/packs/role-w001/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w001/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w001/0.1.0/assembly.json
```

An authorized developer can inspect the native design in the supplied kOA-Workflow-Studio.html: choose 100 roles, search W001, open Brief, rehearse the interruption before the edit. The source's docs/contract.md explains that patterns, guards and prerequisites are authoring proposals, not operational mandates. This branch does not run or replace that native tool.

## Model / recipe matrix

| Model | Recipe | Boundaries |
|---|---|---|
| capability (resident + inspector + editor) | focused | One multi-role candidate lab; local data boundary |
| capability (same reusable design) | review-context | Intake/field/edit lab and an independent review instance. The typed references edge is a proposal for a permitted publication receipt, not shared records. |

Both recipes provide explicit default lab and organization, territory, language parameters. The assembly request selects focused in municipal-library and review-context in college-shuttle to demonstrate isolated reuse. Native World creation is appropriate only after the owner determines independent installation, data/permission or lifecycle boundaries. A resident role alone does not justify a separate World. A local owner-controlled work model can combine with a civic communications model; the personal hub sees only authorized output. Candidate design combinations (not declared dependencies): R008/W008 Public transit rider for stop identity, R035/W035 Municipal project coordinator for work status, R064/W064 Site inspector for observation-version handling, starter-civic and starter-personal. No cross-Universe native graph edge.

## Privacy projection

Source boundary: keep reporter name and contact in the private ticket; publish the crossing and time of check. The simulated allowlist contains only crossing and check_time_minute (a fictional offset). Name, contact, stop identifiers/direction, sketch, case and observation/receipt internal references remain case-local. No candidate projection before simulated D05 check; D05 can produce a candidate preview, but public_release_authorized is always false. The checker constructs the allowlist rather than passing through private payload fields. No production access policy, permission, signature or public publication is implemented. Even these allowed fields require owner review and policy before real publication.

## Selected owner capabilities

| Owner | Need and mode | Why / limit |
|---|---|---|
| kOA-Workflow | required reference | Exact W001/M refs and graph; no native workflow runtime here |
| Kontexte | optional reference | Existing carte-incomplete frame offers incomplete-map analogy; not required, adopted mission, or replacement bank |
| Orgo | required handoff proposal for native work | Case/Task/Signal and field/edit operational responsibilities; no direct mutation, owner admission and scoped authorization missing |
| Konnaxion | required handoff proposal for native civic review | Owner authority over civic surface and accepted publication; depends on operational proposal, no publication effect |

Unselected: Worlds, because no native release is requested; Wormhole, because no verified resolver or return contract is required for fixture replay; Kor, potentially useful owner-filtered mobile projection but unnecessary until owner surface and policy are qualified; Médiathèque, potentially useful for accepted evidence custody but this fixture needs no external source ingestion. All listed catalogue evidence checked; no adopted owner contracts. The source W001 Orgo and Kor stations are narrative refs, not automatic bindings or grants. DaaT and IK not used. See REVIEW for verification and remaining gaps.
