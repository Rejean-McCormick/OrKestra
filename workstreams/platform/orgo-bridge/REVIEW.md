# P020 review — 24 December 2026 — candidate, not admission

## Summary

Implemented typed local Orgo handoff proposals, receipt observation and task reference links. One scoped immutable CAS reservation and one optional immutable local link prevent duplicate local proposals/links even under a concurrent race. No actual Case/Task, workflow, agent run or owner effect is ever created. Unknown effect stays unresolved and requires owner reconciliation; blind retry is impossible through this interface. The required acceptance is demonstrated under explicit fictional ports, not against a live owner.

## Source and scope evidence

Fresh staged snapshot: znapshot_OrKestra_12241805(3).zip. SHA-256 5498abe236e20d614ff9802b3a8a1165993448a5d0c523e3daba2797052ea9d6.
Expanded SmartDump: kOA_SMARTDUMP_1d1c36b1-b34d-4a40-b3cb-7d60d19904db.zip (2026-12-23). SHA-256 d3ed7545efe9d3caf6f46755e1acaa8d8bb6f474fc60beefcd333f1b0d73f526.
Both frozen catalogues unchanged: upstream b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f; ecosystem e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783. Verified 401 upstream references, 55 ecosystem components and 62 indexed source member hashes. No conversion of source evidence into claims of current deployment.

The exact installed P008/P009/P019/P021 module and contract digests are in contract.json. Their contracts, representative fixtures and implementation semantics were inspected, but no sibling module is imported or executed by this workstream. Exact catalogue entries for Orgo, Orgo-Worlds, Konductor, Kompose and Interaction-Kernel are preserved, with supplementary raw file-byte pins for owner instructions and contract evidence. Orgo Work owns canonical work; Orgo P2 educational review-only plans are not importable workflows. Orgo-Worlds' educational bridge is a simulation, with persistent replay protection and real participant grants unresolved. Kompose ADR 0008 keeps Orgo operational authority distinct from local simulation. Konductor ABI 2.0 is an observed schema, not qualification. IK descriptor 1.0.0 and payload raw hash match the historical Konnaxion–Orgo lock. The lock is neither release authorization nor P020 adoption. Native contract version/digest for an adopted P020 interface is null/unresolved; the separately observed ABI and historical descriptor/version are pinned in the contract.

## Validation actually run

- Python 3.12.16, baseline jsonschema 4.26.0; intended compatible with Python 3.11+ (3.11 was not available/tested on this host).
- 33/33 P020 unittest tests passed, including replay, concurrent CAS, identity role/scoped denial, permission revocation before CAS, pointer read denial after link, changed input conflict, cross-scope owner pointer, wrong profile/source, forged native effect, wrong child correlation and plan key, bound receipt mismatch, unknown/accepted/rejected/succeeded observation, missing ports and malformed/cyclic payload. Twelve fixture pairs replayed with explicit test-local setup.
- 42/42 shared Python tests passed.
- 5/5 Node launchpad tests passed.
- 12/12 frozen envelope fixture checks passed. These checks do not execute code; the local tests independently execute the fixture scenarios.
- `python -m orkestra validate` passed (143 packs, 401 upstream refs, 55 components, 143 binding overlays); qualification offline schema/semantic only.
- `python -m orkestra assembly examples/assembly-municipal-personal.json` returned simulation_only=true, native_effect=false. No shared code changes.

## Decisions, limits, open review

The portable fixture path is deliberately narrower than generic Orgo operational handoff: only historical Konnaxion→Orgo governance.decision.execute/1.0.0 with a fictional revision and no effective time is supported. No arbitrary task payload, real learner or work record, actual native receipt, broad owner API, endpoint or native execution is supported. Track reads fresh owner fixture observations rather than keeping a competing receipt ledger. Even a fictional recorded effect remains native-unverified. A link is a single local pointer pair, not assignment or operational completion. Case/task pointers are locally typed review references, **not** asserted native Orgo object schema.

Local CAS semantics are verified on an in-memory fixture store, not a durable transactional database. It cannot guarantee global uniqueness or cross-process durability. A production store and exact owner authorization are outside scope. Rechecks reduce stale policy exposure but are not an atomic authorization transaction with an owner; no live guarantee is claimed. The fixture callbacks are test doubles, not trusted native adapters; exact predecessor bytes on disk do not attest injected callback identity. Port output is checked for exact shapes and bindings but a malicious injected implementation could lie; I003 must control adapter admission/identity and enforce independent authorization. No live valid receipt or native task mapping is established. P021 receipt validation requires history and fixture owner evidence; the P020 reservation/history adapter and actual permission registration remain I003 integration proposals. No shared code was altered to make this pass.

Review / admission remains blocked on integration contract approval, native exact owner contracts, owner grant checks, qualification and receipts. This ZIP is only the assigned namespace. It does not complete I001 or I003, and it cannot cause any real action.
