# R006 — Driver: Two places on the wharf road

Candidate design only. This reusable multi-actor capability rehearses language access and record correction, not an investigation, legal decision, navigation route, or standalone native World. All encounter data, persons, notes and receipts are fictional. Q17 is the original source's fictional encounter. The paper artifacts use Spanish as requested by W006; repository prose and code are English.

## Roles and responsibility

| Local actor | Verified workflow references | Sees/receives; owns/proposes; accepts/hands off |
|---|---|---|
| driver | W006 (focal) | Own example account and private request; receives checked Spanish paper copy; describes distinct landmarks and requests separation; acknowledges receipt of both pages, never establishes incident truth or approves a legal finding. Hands request to clerk. |
| records-clerk | W006 exact collaborator; W097 Records officer analogy | Receives the request and participant account and reviews dated original note with its fictional author. Proposes attributed revision while retaining history; accepts language-review evidence for the packet and hands checked paper to driver; only actual records owner can authorize real amendments or release. |
| language-reviewer | W006 exact collaborator; W030 Interpreter analogy | Receives minimal two-entry current revision and attributed labels (no contact or private unrelated note history). Proposes and reviews Spanish key preserving source and location; hands review back to clerk. Does not authorize release or determine truth. |

W097 and W030 are role analogies, not equivalent mandates or independently verified mappings of the W006 collaborators to other native workflows. W071 Truck driver is a possible adjacent role, not an extra actor here. No actual identity, permission, translation certification or participant claim is inferred.

## Source-to-local decision coverage

Source W006, data/roles/W006.json, SHA-256 c4549c19b9e7f01fe4e828d9e09a49c6a66ea887b395e1ba36f41148e6f7fbca. Local stable identifiers are distinct from source IDs.

| Native decision / pattern | Native actor | Local evidence in each replay scenario | Prerequisites | Source guard and local review |
|---|---|---|---|---|
| D01 / M01 | Driver | step-01: Spanish paper request; two landmarks | None | false; valid scoped request |
| D02 / M17 | Driver | step-02: pins A/B with distinct account locations | D01 | false; report not corroborated fact |
| D03 / M38 | Records clerk | step-03: dated original note, author and gate | D01 | true; require fictional guard review plus dated attribution |
| D04 / M42 | Records clerk | step-04: revision with both sources and prior wording | D02, D03 | false; enforce both sources and retain history |
| D05 / M32 | Language reviewer | step-05: current Spanish key with two distinct labels and source links | D04 | true; reviewed key must match current revision |
| D06 / M26 | Driver | step-06: acknowledgement of checked paper revision and both labels | D05 | true; require actual valid two-page fixture, scoped recovery and receipt-only acknowledgement |

Native places from source are recorded in replay.json as source narrative references (Kor, PoliceOps, diK). These are not discovered runtime endpoints or an owner contract. W006 interruption M24 before D06, Records clerk: printer drops the key; print the key on page two with the same revision; deliver both pages together; proof is preview with both pins and their key. D01–D05 survive the print failure. D02 and D03 can independently remain complete if the other fails.

**Source success measure:** Count requests the driver makes before both locations are labelled correctly on the copy. Count discrete driver request events, including initial request, not the number of topics in one request. Do not count receipt or clerk activity. The fixture checker computes counts only after successful paper receipt; incomplete branches provide no final measure. These three counts are synthetic examples, not observed outcome statistics.

## Rehearsal and scoped variants

| Local scenario / context | Trigger | Failed evidence and recovery | Expected result / requests |
|---|---|---|---|
| original / q17-mock-roadside | Q17 driver asks for Spanish paper: note conflates wharf gate meeting and sign beyond bend | Q17-R2 page 1 missing key; print page 2 of Q17-R2 with source-attributed labels and hand both together | Driver distinguishes the two source-attributed locations; 2 |
| transfer / waterfront-shuttle | Fictional shuttle passenger pickup driver needs a Spanish kiosk copy; meeting booth confused with reported luggage pickup at shelter | PICKUP9-R2 kiosk export omits key; offline paper fallback with matching page 2 | Independent transport organization's driver reads booth and shelter separately; 1 |
| correction / depot-record-review | Fictional depot driver refuses a stale, conflated key about receiving desk and reported loading sign at service bay | DEPOT3-R2 map plus DEPOT3-R1 key; refuse acknowledgment, preserve reviewed R2 and earlier internal wording, replace key with matching R2 | Current paper has two separate source-attributed entries and explicit receipt; 3 |

These variants apply the same W006-specific concern as analogies, not new native workflows or records from other people. Each has distinct scope, case, revision, account, dated note, key, request events, failed copy, recovery and receipt. Missing evidence is unavailable; incompatible revision, conflated location or wrong attribution is contradictory. Neither constitutes a finding. All keep contact, author identity, record history, internal request/receipt events private. No cross-case recovery.

The six `preview-*.pdf` files are actual printable local fixture artifacts, not screenshots or native outputs: separate marker diagram and Spanish source key. `*-incomplete.pdf` deliberately demonstrates each fault; `*-complete.pdf` shows the recovery. Page numbers and revision identifiers are visible; the map is abstract and not geographically actionable. The synthetic receipt pins the exact complete PDF, records both labels and confirms delivery together. The PDF itself carries no real receipt signature. Actual Spanish terminology needs qualified human review for any real use.

From repository root (Python with pypdf 6.21.4; ReportLab 4.4.10 only for regeneration):

```sh
python library/packs/role-w006/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w006/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w006/0.1.0/assembly.json
# Optional deterministic fixture regeneration:
python library/packs/role-w006/0.1.0/render_copies.py
```

Inspect the original source via the supplied kOA-Workflow standalone Workflow Studio, select 100 roles, W006, Brief and Rehearse. Use its interruption exercise if owner-qualified; no native execution or integration was performed. The local checker is a fixed regression fixture, not a Workflow Studio executor, general authorization engine or proof of linguistic correctness.

## Model and recipe matrix

| Model | Recipe | Context keys | Boundary |
|---|---|---|---|
| capability | focused | lab (default) | Multi-role capability in one scoped local lab |
| capability | review-context | lab (default), review | Two independent instances; typed references relation proposes a permitted minimal receipt reference only, no private record read |

Parameters: organization, territory, language (Spanish in the paper fixture). Composition pins pack bytes. Assembly reuses the local model across independent fictional contexts, pins overlay bytes, and retains blocked required handoffs. In real compositions separate participant identity and request context, records owner's private case and history context, and qualified language review context. Only a minimal scoped revision/key may be proposed for review; only the records owner can release a copy, and receipt is not publication approval. Candidate reuse: W001 (separating locations where appropriate), W030 (language), W097 (records), W071 (transport); later reviewed packs only, no sibling dependencies or native connections. No global records, shared Universe access, or inherited rights.

## Privacy projection and authority

| Field category | Fixture audience |
|---|---|
| contact, raw participant account, author reference, original note and prior wording, internal evidence refs, request events, receipt | Private case/appropriate actor only; review receives minimal attribution without internal identity |
| case ref, current revision, Spanish language, marker ID, current location label, source label | Simulated same-case driver with explicit fixture marker after complete verified packet |
| Public | None; no publication |
| Legal finding | Open throughout; no finding or acceptance implied |

Foreign scope/case, public audience, missing marker, incomplete recovery, stale/wrong receipt and wrong owner all fail local projection or completion. Fictional scope checks are not real policy, rights or authorization.

## Owner binding rationale

Workflow required reference verifies W/M graph, does not recreate it. Kontexte optional reference to existing frame `carte-incomplete` (analogy only, not native mission). Required Orgo handoff proposal is scoped operational work coordination, subject to owner adoption; it is not incident record authority. Optional Kor owner-filtered request/receipt projection with paper fallback; not global inbox, policy authority or source of case records. KeyFlow not selected: one fixed request fixture does not justify a form engine or owner coupling. diK and PoliceOps narrative place labels are evidence only, not integration or adjudication contracts. No qualified language service, actual records owner contract, release receipt, grant or deployed endpoint was established. See REVIEW.md and validation-evidence.json.
