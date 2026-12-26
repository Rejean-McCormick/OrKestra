# R023 — Specialist physician: A new cover sheet for report S14

**role-w023@0.1.0 · candidate_design_only · fictional administrative documentation only**

This reusable capability rehearses a routing-only document correction, an immutable previous revision, complete preview comparison and exact-version acknowledgment. It is not a medical report system, a signature implementation, a routing service or a native World. No patient, diagnostic, treatment, report-content, actual directory or credential data is included. All minute values and code tokens are fabricated for deterministic local checks, not empirical performance.

## Role and authority model

| Role | Verified references and gap | Sees / receives | Owns / proposes / accepts in the rehearsal |
|---|---|---|---|
| Specialist physician (focal) | W023 focal and D01/D03/D04/M32 actor | Scoped correction request, private synthetic archive/draft, directory confirmation, preview, acknowledgment | Proposes routing-only revision; checks unchanged body markers, every page, current directory; records mock signature/release; accepts exact acknowledgment only. Real document, signature and release authority stays with Klinik and its authorized users. |
| Referral clerk | Exact named collaborator at W023 D02; W026 medical receptionist is a contextual analogy, not a verified clerk W ID or mandate | Request ref and directory code, timestamp, office token; never report body | Supplies verified scoped directory evidence, accepted for rehearsal by specialist. Orgo decides directory authority; no runtime directory access. |
| Referring physician | Exact named collaborator at W023 D05; W022 family physician is a contextual analogy, not verified authorization for this receipt | Authorized mock revision/release envelope for own scope, not global records | Proposes/returns an acknowledgment of exact revision and archive supersession; specialist verifies the receipt. Native receiving rights, signature, identity and acknowledgment unresolved. |

W097 (Records officer, “Two files called final”) supplies only a verified analogous archive/version-management role reference, not an actor on the W023 route or permission to expose records. In the equipment-workshop variant the three roles are analogical document author, routing clerk, and receiving reviewer, retaining W023 pattern labels for source tracking rather than claiming the workshop uses clinical actors.

## Source coverage

The exact W023 source is `kOA-Workflow_Code_snapshot.zip/data/roles/W023.json` (SHA-256 `f623c42a0708eb478477e9f297b8c7314c940b18f2fd3923e8b3f93b0f871b83`). Source places identify existing owner responsibilities. Local step IDs are not native decision IDs.

| Native decision | Pattern | Actor and source station | Local step / original fixture | Guard and dependencies |
|---|---|---|---|---|
| D01 | M01 | Specialist physician; Klinik signed reports | step-01 / original-request.json | false; no dependency; dated request pins the archive and routing-only scope |
| D02 | M38 | Referral clerk; Orgo routing directory | step-02 / original-directory.json | true; D01; exact request, current entry, office, code and scope verified |
| D03 | M42 | Specialist physician; Klinik revision | step-03 / original-draft.json | false; D02; linked revision, preserved original bytes and unchanged body markers |
| D04 | M35 | Specialist physician; Klinik signature | step-04 / original-release.json | true; D03; all pages compare, current directory, mock signature and release time only |
| D05 | M26 | Referring physician; Klinik incoming reports | step-05 / original-ack-current.json | true; D04; exact revision, release/draft pin, superseded archive, receiver and timestamp |
| Exception before D04 | M32 | Specialist physician; Klinik print preview | original-preview-rejected.json → original-preview-current.json | Hold D04 and D05; retain D01–D03. Regenerate from S14B and compare cover and every page. |

Exact W/M refs and snapshot evidence are listed in `source-verification.json`. Kontexte's existing `notice-ambigue` frame is an optional document-clarity analogy only, not a new mission or adopted mapping. Source guards are evidence gates in the fixture, not native authorization; false is not permission to skip proof.

**Source success measure: Minutes between the revised signature and acknowledgement of that exact version.**

## Three independent scenarios

| Scenario and scope | Trigger / change | Interruption and scoped recovery | Expected result / measurement |
|---|---|---|---|
| Original, fiction-s14-a | S14 office code changed to current fictional code in linked S14B | Preview page 2 retains old footer; withhold D04 and D05, retain D01–D03; replace preview with exact draft and compare three pages | S14B exact ack, S14 retained; mock signature minute 25, ack minute 38 → **13 min** |
| Alternative context, fiction-inspection-b | Nonclinical equipment-document placeholder Q09 needs routing to a different workshop receipt desk | Fourth preview page is absent; do not confuse absence with contradiction; retain archive, request, directory and draft, regenerate four pages in order | Q09R exact ack, Q09 retained; minutes 31→50 = **19 min** |
| Correction, fiction-s14-c | Unrelated scope deliberately reuses S14/S14B labels; receiving desk acknowledges old version | Refuse erroneous D05 receipt; retain completed D01–D04 including valid release; receive exact acknowledgment instead | S14B exact ack, old receipt retained as rejected evidence; minutes 21→47 = **26 min** |

The third fixture deliberately allows duplicate display labels across scopes. A matching label is not evidence of a shared record, and resolving the other scope's artifact fails. All original archive files are preserved byte-for-byte. Only routing markers (cover code and derived per-page footer code) change in a revision; version metadata and archive links identify revision lineage, not body changes. The placeholder page bodies are deliberately meaningless. The mock release references the exact draft and complete preview digest, current directory, recipient, minute of simulated signature and simulated release; there is no cryptographic signature, owner receipt, rendering engine or external delivery. The ack pins exact revision, draft and release bytes, refers back to the archive, and occurs after release. All elapsed times are scenario data only.

## Local inspection

Run these commands from the repository root (standard-library Python checker, no network):
```sh
python library/packs/role-w023/0.1.0/check_replay.py
python -m orkestra preview library/packs/role-w023/0.1.0/composition.json
python -m orkestra assembly library/packs/role-w023/0.1.0/assembly.json
```
Open `replay.json` for initial state, native-to-local mapping, expected blocked/unblocked decisions, pinned artifact locations, recovery and expected final results. `fixtures/` contains concrete JSON evidence, not actual reports. The checker inspects the expected decision dependencies and validates static evidence and exception cases; it does not execute native decisions, generate signatures, or mimic a clinical workflow engine. Inspect the rejected artifact and verified replacement side by side. For the original, compare page 2's footer; for the equipment variant, count and compare all pages; for the correction case, compare the rejected and current acknowledgments. The checked report includes negative tests for wrong scope, raw pins, expired or refused directory access, wrong recipient, mutated body/metadata, incomplete/reordered/foreign previews, wrong release/ack version/digest, wrong principal and invalid times.

For source-owner tooling, authorized reviewers may open the supplied `kOA-Workflow-Studio.html` locally, choose **100 roles**, select W023, and inspect its Brief/Rehearse views and exception. See the pinned `docs/roles.md`. No native import adapter is asserted and owner Studio rehearsal was not executed by this assignment.

## Recipe matrix and reuse boundaries

| Model | Recipe | World model keys | Scope |
|---|---|---|---|
| capability | focused | lab (default) | Complete three-role documentation rehearsal, one bounded model |
| capability | review-context | lab (default), review | Two distinct model instances and a typed candidate references relation; no report or directory sharing; only a separately authorized minimal status receipt could be considered |

Both accept organization, territory, language. The composition request selects the minimal lab; the assembly request reuses the same model in independently scoped fictional organizations and includes the fuller review-context. No native World is created. In a real composition, Klinik owns private document revisions and incoming reports; Orgo owns its operational directory; referring organization owns its receiving rights and context; no OrKestra record replaces any owner. Potential combinations with reviewed W022 referral follow-up, W026 administrative booking or W097 records-version lab remain design proposals, not dependencies or assumptions of admission. W023 makes no actual publication; a future authorized minimized status receipt would go through the relevant owner, not a shared record.

## Privacy projection

| Data | Private / fictional-only audience | Public or independent-scope projection |
|---|---|---|
| Original and revision page/body markers, raw bytes, signature/release history | Private synthetic owner-document inspection inside the bounded rehearsal; actual report contents stay inside Klinik | None |
| Directory code/office, revision request, scope and recipient tokens | Scoped routing clerk and specialist for verification; no report body, no patient identity | None |
| Exact draft/release pins, revision and superseded archive references, receipt time | Intended scoped sender/receiver if separately authorized; actual authority unresolved | None |
| Minimal fixture status | Local checker can project only case_ref, revision and status with explicit same-scope fixture permission; never body, directory or identity | None by default or for any other scope |

A fixture boolean is not an authorization contract. Role titles, translations, same report labels and relation metadata convey no permission; local fixture files are deliberately shipped for engineering inspection, not access-controlled private runtime data. Missing evidence prevents completion; contradictory present evidence is explicitly rejected. No real clinical or personally identifiable information is stored.

## Owner bindings and unresolved gaps

Workflow, Kontexte and Konfid references are design metadata. The actual source Orgo directory station and private Klinik routing-only revision/acknowledgment require separate owner-supported interface, exact contract/version/digest, identity and app-local authorization, effect policy and verified receipts. Both required proposals consequently block assembly. Klinik's v0.2.0 structured snapshot contracts and Pathos engineering boundary do not qualify an administrative report revision or clinical release; no supported bilateral profile was established. Pathos is not used (private unqualified reference only; no pathology data). Mediatheque evidence custody is not necessary or authorized for private report content; no owner publication or Kristal/IK adoption assumed. No DaaT, cross-Universe edges, shared data or runtime grants.

See REVIEW.md for verification, test outcomes, source rights and change status.
