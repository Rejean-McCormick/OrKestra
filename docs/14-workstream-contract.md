# Platform workstream interface (draft frozen campaign boundary)

Workstreams P001–P024 build runnable modules in their own directories. Existing OrKestra core and new ecosystem binding planner remain stable. Workstreams must not duplicate an existing owner capability; see docs 15–17. This deliberately minimal boundary allows independent branches to implement real algorithms and test adapters without competing over the shared package or guessing future imports. These contracts are local OrKestra drafts, not native Konnaxion/Kristal/Orgo/Interaction Kernel schemas.

## Required tree

```text
workstreams/platform/<slug>/
  module.py
  INTERFACE.md
  REVIEW.md
  contract.json
  fixtures/
  tests/test_module.py
```

- module.py exports `run(request: dict, ports: Mapping[str, Callable[[dict], dict]]) -> dict`.
- contract.json lists slug, version, operations, declared input payload shape and response payload shape for each operation, dependencies/port names, test fixture paths, state ownership, failure cases, security boundary and version.
- Validate request/result envelope against `schemas/workstream-request.schema.json` and `schemas/workstream-result.schema.json`. The module must also reject missing or incorrectly typed operation-specific fields; define those payload schemas locally. Do not change shared schemas in an independent branch.
- `ports` are explicitly injected by the integration owner, never discovered or constructed through client data. Missing or unqualified port must return blocked/rejected, not synthesize success. Where a module depends on another not yet delivered, implement named fake ports and contract tests; list precise required I/O in INTERFACE.md.
- Use Python 3.11+, standard library and existing jsonschema for contract verification. If additional dependencies materially improve the result, pin and justify them locally; no automatic network install on module import. Do not use arbitrary execution of received source or command injection.
- Use stable IDs, deterministic outputs and versions; fixtures synthetic and side effects limited to caller-provided dedicated scratch/test stores. Never accept user-supplied arbitrary paths or real credentials. Use explicit bounded input and conflict checks for local algorithms. For read interfaces exclude denied item metadata. No real remote calls without subsequent owner approval.
- Each operation is namespaced by workstream slug and returns a single result. Status: ok (module completed its local operation, not native success), blocked (missing owner/dependency/permission/confirmation), rejected (bad or unauthorized request), error (controlled internal failure without leaking private content). A returned error is not an approval.
- Do not include a native success or truth verdict based on fixture operations. For stateful modules use caller-provided store or clearly isolated local test store interface; no import-time global connection, no global ambient principal.

## Request

Versioned envelope: format, workstream, operation, request_id, simulation_only (must be true in campaign baseline), payload. The operation receives context/subject/reference fields appropriate to its documented payload. Context is never implicit, and request data alone does not grant authority. Owner policy/grants/receipts come through injected ports configured by trusted test/integration code.

## Result

Versioned envelope: format, workstream, operation, request_id, status, data (JSON object), issues (list of code/message entries), simulation_only=true, native_effect=false. Use safe issue messages; unauthorized metadata must not appear in even rejected responses. A local state write within a synthetic store may complete, but native effect remains false. Actual adopted adapter contracts must be separately negotiated by integration I004/I005; never flip simulation_only or native_effect fields merely to declare activation.

## Example

```python
def run(request, ports):
    # Validate incoming envelope and operation-specific fields first.
    if "required-owner" not in ports:
        return {
          "format": "orkestra.workstream-result/1.0",
          "workstream": request["workstream"],
          "operation": request["operation"],
          "request_id": request["request_id"],
          "status": "blocked",
          "data": {},
          "issues": [{"code": "port-unavailable", "message": "Required approved port unavailable."}],
          "simulation_only": True,
          "native_effect": False
        }
    # actual algorithm follows: deterministic state/validation and injected fixture port only.
```

Each contract.json also records the referenced owner catalogue ID, exact file hash, owner-native contract version/digest if actually available (otherwise null/unresolved), evidence level, scope prerequisites and proposed review. A local schema pin is not adoption. Do not directly import siblings before reviewed integration. The baseline harness `tools/check_workstream_contract.py` validates request and result envelope fixtures without executing arbitrary contributor code. Each branch runs its own unit tests for the real module logic. Integration runs reviewed code in isolated staging and verifies cross-port tests. Do not load an archive's executable module into the maintainer process before reviewing it.

## Integration gates

I003 reconciles I/O contract mismatches and state ownership using real local tests; accepted modules receive a versioned integration facade with dependency injection and isolated stores; incompatible contracts get explicit ADR/version updates, never silent schema drift. I004 qualifies native conversion, lifecycle and effects only with authoritative owner contracts and receipts. I005 qualifies cross-Universe read permissions, source projection, reconciliation and the host-owned interface candidate; no private cross-tenant join and no central truth verdict. I006 packages the scope actually proven.
