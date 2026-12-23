# ADR 0001 — Count-independent overlay completeness test

Status: local maintainer patch for candidate review.

The frozen test asserted exactly three binding overlays because only starter packs were shipped. The 140 new role and environment candidates intentionally extend the library. The updated test retains a requirement for all three named starter overlays and additionally requires *every* installed pack to have an overlay, with model coverage checked as before. It does not weaken the schema, pack digest, capability evidence or dependency invariants. No core implementation, schema, source index or owner catalogue was modified.

Compatibility: old starter-only checkout still passes; this candidate tests all packs. Rollback: restore tests/test_ecosystem.py from the original baseline archive when removing the new campaign packs.
