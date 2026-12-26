# R026 — Medical receptionist: Two bookings under the same surname

**role-w026@0.1.0 · candidate_design_only · fictional booking-change documentation**

This reusable capability keeps one exact appointment reference attached to a change request from original date selection through a same-site hold, explicit acceptance, targeted change receipt and verification of the unchanged adjacent entry. All dates, booking codes, sites, names (only meaningless shared surname tokens), and receipts are fictional. No actual bookings, identity, patient data, credentials, clinical decisions, calendar writes or messages are used.

## Roles and ownership

| Role | Verified references / review gap | Sees / receives | Owns / proposes / accepts in rehearsal |
|---|---|---|---|
| Medical receptionist (focal) | W026 D01, D02, D05 | Scoped caller-supplied code/date, original target, requested site/time range, accepted current hold and receipt | Records request, verifies unique code+date selection, proposes targeted update only after accepted valid hold; scheduling clerk verifies changed target and adjacent entry. No native identity or write permission. |
| Scheduling clerk | W026 D03, D06 and M13; W025 hospital administrator is a related administrative scheduling analogy, not a separate exact clerk role | Exact target selection, original reservation, candidate site/time, current hold, adjacent entry only for scoped internal comparison | Proposes hold and retires wrong/declined/expired hold, preserves original until accepted move, verifies byte-exact adjacent entry and receipt. Owner calendar retains authority. |
| Caller | W026 D04; W007 Patient is a contextual analogy, not identity proof | Own offer date, site, time and code, then only own final minimized receipt | Explicitly accepts or refuses the exact offer; a stale acceptance does not transfer to new offer. No access to other booking or full list. |

W052 Office receptionist is a contextual analogy for nonclinical registration, not an actor or independent authority on W026. In the community-learning variant the three roles represent reception/scheduling staff and workshop participant, not clinical personnel. Roles are fixture principals and source mappings, not real mandates.

## Native-to-local decision coverage

Original W026 source member `kOA-Workflow_Code_snapshot.zip/data/roles/W026.json` SHA-256 `44d0185454be3db9d03e3db9e4068cb676baeebb21a81a2dda4025cb7089d916`. Source station labels are not implemented or adopted APIs; local step IDs differ from native decision IDs.

| Native decision | Pattern | Actor and source station | Local step / original fixture | Guard / dependency |
|---|---|---|---|---|
| D01 | M01 | Medical receptionist; Orgo reception | step-01 / original-change-request.json | false; none; preferred afternoon, exact supplied code/date/site |
| D02 | M04 | Medical receptionist; HospitalOps appointments | step-02 / original-selection.json | true; D01; unique code and original date, exact original slot pin |
| D03 | M10 | Scheduling clerk; HospitalOps afternoon slots | step-03 / original-hold-current.json | false; D02; same-site hold tied only to selected target; original reservation retained |
| D04 | M07 | Caller; Kor My bookings | step-04 / original-response-current.json | true; D03; exact current offer and explicit acceptance within hold lifetime |
| D05 | M42 | Medical receptionist; HospitalOps calendar update | step-05 / original-change-receipt.json | false; D04; apply fictional targeted revision only after acceptance, release old target slot, request scoped neighbor comparison |
| D06 | M32 | Scheduling clerk; HospitalOps change log | step-06 / original-adjacent-check.json | true; D05; exact receipt, only selected A46 time/revision changed, neighbor raw-byte pin unchanged |
| Exception before D03 | M13 | Scheduling clerk; HospitalOps site list | original-hold-initial.json → original-hold-release.json → original-hold-current.json | Wrong-site hold released; replacement shares site code with original booking, original still reserved; retain D01/D02, hold D03–D06. |

False guard still requires ordinary evidence; true guard requires explicit local proof, not native authorization. Exact W/M evidence appears in source-verification.json. Existing Kontexte `horaires-contradictoires` frame is an optional scheduling analogy, not a created mission or adopted native mapping.

**Source success measure: Count returns to the full appointment list after the clerk identifies the right booking.** The synthetic trace begins with restricted full-list lookup, then one exact identification event; subsequent events target the selected request and the final internal scoped pair comparison. The metric counts full-list events *after* the identification marker. The initial lookup is excluded and a deliberately injected subsequent full-list event is counted as one and rejected by the fixture. Trace is authored and checked, not actual owner telemetry.

## Scenario comparison

| Scope | Trigger | Interruption and recovery | Outcome |
|---|---|---|---|
| Original, fiction-reception-a | A46 and A47 share invented surname token, morning times 09:00 and 09:10 on invented date. A46 seeks afternoon at original site. | Candidate 14:30 hold belongs to MOCK-SITE-B rather than original MOCK-SITE-A. Retire exact wrong-site hold; keep original reservation and D01/D02; obtain same-site 15:00 hold and acceptance. | A46 changed once; A47 remains byte-identical. **0 full-list returns** after D02. |
| Different organizational context, fiction-learning-b | Fictional learning-center registration T21 seeks afternoon; adjacent T22 ten minutes later. Participant declines first 13:00 offer. | Explicit D04 refusal, retire first accepted-by-clerk hold, preserve D01/D02 and original reservation; invalidate D03, verify replacement same-site hold at 15:15 and new caller acceptance. | T21 changed, T22 byte-identical. **0 full-list returns**. Private reason not collected. |
| Correction, fiction-reception-c | Independent context uses same A46/A47 labels, different date/site. Initial 14:00 hold accepted but expires before D05. | D03/D04 invalidated, D05/D06 blocked; preserve target selection and original reservation. Retire expired hold, obtain current 16:00 same-site hold and fresh acceptance. Stale approval cannot move appointment. | Only this context's A46 changes; A47 unchanged. **0 full-list returns**. |

Each scope has two independently pinned booking-entry files with distinct booking codes, same synthetic surname token and exactly ten-minute spacing. No actual identity asserted by surname. The original wrong-site, alternative refusal and revision expiry all have separately pinned initial hold and retirement evidence; the latter two record the earlier response. Replacement hold has distinct revision and time, is linked to exact same request and selection, starts after retirement, and remains valid at acceptance and move. Mock move receipt preserves all non-time fields except revision number, names current hold and acceptance, records former slot released only after acceptance and compares the unchanged adjacent entry pin. Historical/request evidence retained; no other calendar entry is changed or actual reservation released.

Missing acceptance is not permission; explicit refusal is contradictory to acceptance. Expired acceptance is stale evidence, not a new approval. Independent old reservation and exact selection remain valid during interruptions; there is no parallel source branch. The scenario counts reflect local static fixture evidence only, not live measurements.

## Local review

From repository root:
```sh
python library/packs/role-w026/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w026/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w026/0.1.0/assembly.json
```

Inspect replay.json for initial state, per-step exact artifact pins, source guard/dependency mapping, blocked/invalidated steps, retained proofs, retirement/replacement and expected comparison. The static checker compares exact original and revised target, validates the current scoped hold and caller response, checks raw neighbor pin and distinct date/time evidence, derives the synthetic trace counter and restricts the caller projection. Negative tests reject wrong scope or code, nonunique selection, wrong site or morning hold, early original-slot release, wrong/stale/declined response, expired or premature move, changed neighbor, actual move, full-list return and projection leaks. No actual scheduling or identity service.

Authorized reviewers can inspect native source Workflow Studio standalone `kOA-Workflow-Studio.html`, choose **100 roles**, select W026, Brief/Rehearse and M13 interruption. Pinned docs/roles.md identifies this tooling. Studio not run here, no native adapter asserted.

## Recipes and reuse

| Model | Recipe | Model keys | Work boundary |
|---|---|---|---|
| capability | focused | lab (default) | Three collaborating participant roles in one bounded booking change |
| capability | review-context | lab (default), review | Independent local instances; typed candidate reference for separately authorized minimum status receipt; no shared booking list, identity or permission |

Both recipes carry organization, territory and language. Composition selects focused. Assembly reuses the same model on independent fictional appointment reception and learning registration contexts. Actual owner calendar/booking product owns appointment validity and slot transactions; Orgo owns change request and operational work; Kor owns owner-filtered caller surface; KeyFlow owns declarative form preview; Konfid and local apps authorize. HospitalOps is the source workshop station, no separately established catalogue booking interface or Klinik mapping. Candidate combinations with W007 patient return-shuttle, W025 room/ride matching or W052 office reception remain proposals, not dependencies or admitted sibling contributions. Any authorized status receipt requires separately verified owner scope and evidence; no actual publication.

## Privacy projection

| Data | Scoped private audience | Caller/public view |
|---|---|---|
| Caller-supplied own code/date, requested site/window | Receptionist and scheduling staff | Only own offer at authorized same scope; no full list |
| Exact selected booking, prior and corrected holds, retirement/revision, internal raw pins | Scoped authorized staff | Final own receipt projection: booking_code, date, site, time, status |
| Neighbor code, shared surname token, original/neighbor dates and times, internal pair comparison, trace | Explicitly scoped scheduling review only | Never neighbor name, surname token, code, date/time or list |
| Actual identity, patient record, phone/contact data | Not collected | None |

Caller view function permits only the named same-scope fictional caller with explicit fixture permission, exact own target and allowlisted fields. Foreign scope or principal, public/default view returns empty. Reused A46 labels do not grant access to another scope. Injected neighbor fields are stripped. Local fixture files are deliberately readable engineering artifacts, not a production access control boundary. No real identity or actual policy decision inferred.

## Owner binding boundaries

- Workflow and Kontexte are source design references. KeyFlow's local declarative form preview is a design reference for minimal code/date/site/window input; no competing form engine, no native KeyFlow form imported or run.
- Orgo required change-request handoff proposal remains blocked; exact owner identity, permission, adoption, supported interface/version/digest, effect mode and receipt validation unresolved. Actual HospitalOps booking/slot owner interface also unresolved. No native mutation, no direct state write.
- Konfid reference app-local policy, production bridge not adopted. Kor optional handoff proposal represents source D04 My bookings station; actual owner-filtered view/permission/receipt unresolved and depends on Orgo. No cross-tenant inbox or native surface.
- No Klinik/Pathos dependency, no clinical use, cross-Universe runtime edge, actual owner change, DaaT connection or IK adoption.

See REVIEW.md, test-results.json and digest-changes.json.
