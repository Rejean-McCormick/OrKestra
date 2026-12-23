COMMON BASELINE
You are working in a parallel conversation derived from the OrKestra system architecture discussion. Use the expanded OrKestra 170-assignment repository ZIP, not the older 20-prompt starter edition. If it is not available, ask for the expanded repository before producing files. Consult the owner's partial SmartDump of 2026-12-23 for the relevant original source.
- All repository content and documentation must be in English. Read AGENTS.md, README.md, docs/01-architecture.md, docs/07-security.md, docs/13-parallel-program-170.md and the specific contract below.
- Exact frozen upstream index: library/upstream/index.json; expected SHA-256 b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f. Verify its bytes, do not overwrite it. Existing refs are source pointers, not runtime qualifications or license grants.
- OrKestra provides composition, coordination and comparison. Konnaxion Worlds owns Universe/World/Release isolation and lifecycle, Konnaxion host owns native UI and its data, kOA-Workflow owns design, Orgo owns real work, Kristal/Kristall owns knowledge semantics, and the approved Interaction Kernel profile/owner owns cross-system effect contracts. No cross-Universe native WorldRelation/WorldSubscription, global shared tenant data, implicit grants, source rewriting or automatic truth verdict.
- Work in isolation, return your assigned repository-relative files as a ZIP. No real private/identifiable data, no fabricated live facts/quotes/permissions, no owner changes, pushes, imports, promotions, external activation or real effects. In sensitive domains, demonstrate documentation, source review, coordination and accountability only; no clinical treatment, financial/legal advice, tactical safety/attack guidance, dangerous procedures or sensitive records.
- All fixtures are explicitly fictional. Actual public-source candidates must be verified from dated public/primary sources with rights/provenance review; if unavailable, report research gaps, mark historical or fictional, and do not misrepresent current status. Preserve source identifiers and evidence context.

ASSIGNMENT P006 — PLATFORM IMPLEMENTATION / Konnaxion native manifest conversion
Reserved workstream: native-compiler, draft version 0.1.0
Write only under workstreams/platform/native-compiler/
Implementation dependency ports (not code imports): composer (P004), provenance (P015), workflow-bridge (P019)

You are responsible for delivering working local code, tests and an interface proposal. This is an actual implementation mission, not a library example or an architecture essay. Read docs/14-workstream-contract.md and schemas/workstream-request.schema.json / workstream-result.schema.json. Keep the baseline core unchanged; integration I003 will review and wire contributions.

OWNED OPERATIONS
compile_candidate, native_preflight_report
OWNED DATA/OUTPUTS
Candidate native universe.yaml/world.yaml and scenario conversion report, no activation token
IMPLEMENTATION
Inspect actual Konnaxion Worlds contracts in SmartDump. Implement dry-run conversion for explicitly supported fixture subset with exact version/digest/identity, scenario and persona mapping gaps, user scope and native key collisions. Output marked not importable until host qualification; do not add unsupported schema fields.

CONTRACT AND CODE DELIVERABLES
- Implement module.py with run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict, conforming to the frozen workstream envelope. Verify operation and payload-specific shapes, bound inputs and return deterministic correlation-preserving status/issues. Owner-supplied ports are injected. Mock all unresolved ports using explicit fixtures; do not call real services or generate supposed acceptance receipts. Block missing dependencies, policies, source versions and native owner qualification. Native_effect=false; simulation_only=true in the baseline. Do not make decisions or execute on behalf of a real organization.
- Implement actual state/algorithm behavior (including test-local state store if relevant), not a hardcoded happy-path return. Never load arbitrary contributor code before review, trust request-supplied authority, expose denied metadata or allow a template choice to trigger a native effect.
- contract.json: workstream ID/version, exact operations, per-operation request/result payload schemas, dependencies/port names and their request/response expectations, state ownership, failure cases and fixture paths. INTERFACE.md: architecture, I/O example per operation, invariants, explicit owner boundaries, planned integration contract and compatibility with the current v0.1 core. REVIEW.md: limitations, decisions, actual tests and coverage, open questions.
- Provide tests/test_module.py with executable positive, negative and adversarial tests; fixtures/request*.json and result*.json for representative valid and blocked/rejected scenarios. Use Python 3.11+ and existing dependencies where practical. Prefer deterministic plain JSON and standard library; keep dependencies pinned and justified. Include no production credentials or endpoint guess.
- Validate each example pair using "python tools/check_workstream_contract.py REQUEST RESULT". Run your module test suite and the shared "python -m unittest discover -s tests -v" plus "python -m orkestra validate". If workstream imports need a test path, document the exact command. Do not change shared code to make a module pass; record any proposed API/schema extension locally for I003.
- Return only the assigned namespace, repository-relative in a ZIP, a module digest and English overview of operations, tests, expected benefit, integration ports and blocked/native qualification conditions. A test double is not a live adapter, and a contract proposal is not an adopted profile.

REQUIRED ACCEPTANCE
Golden fixture comparison to observed native format; wrong version/key/host requirement rejects; source refs remain; unsupported scenario explicitly blocked, never synthesized; zero live writes.
Demonstrate these cases using repeatable code tests and synthetic data. Where applicable include an explicit success and blocked path, a version mismatch, repeated intent, authorization/revocation, malformed input or ownership conflict. Any missing upstream contract is a structured blocker, not permission to infer it.
