# Proposed resolution of the three incompatible interfaces (not adopted)

Existing P001–P024 modules and contracts are immutable in this review. These
proposals are decision records for C0 / the owning products, not API adoptions,
implementation approvals, credentials, receipts or deployment instructions.

## P007 lifecycle / P021 kernel receipt

- Observed P007 needs a receipt observation with an exact receipt body, issuer,
  effect-specific intent and digest, decision, valid issue/expiry window,
  revocation state, plus an independent issuer observation. P021's
  verify_receipt only returns status, effect state, qualification and
  owner-reconciliation requirements. It does not expose the lifecycle receipt.
- Keep lifecycle verification blocked. Prefer an independently reviewed
  lifecycle issuer observation owned by the actual review parties, rather than
  converting a kernel status into acceptance. If the parties elect a shared
  profile, require the exact profile, source/contract version and digest,
  issuer/audience/scope/lifecycle intent binding, separate issuer authentication,
  revocation and expiry semantics. Confirm which component owns receipt bytes.
- Acceptance before changing a contract: wrong issuer, wrong intent, partial
  parties, expired/revoked/wrong-digest receipt, kernel-only status and absent
  profile each block. The local fixture must still never approve native action.

## P011 subscription / P021 delivery

- Observed P011 documents the absence of an adopted personal-watch profile.
  P021's captured profiles do not provide that operation. Governance profiles
  are unrelated and must not be substituted.
- Keep unsupported-no-watch-profile. A future only-if-adopted watch profile
  needs exact bilateral owner adoption, recipient-scoped topic and revision
  pins, separate follow consent and access at delivery time, revocation,
  correlation and idempotency, no content/metadata leaks on denial and an
  independently recorded delivery receipt. No external connector implied.
- Acceptance: no profile or consent => no dispatch; denied or revoked target
  => no hint; retries cannot cause duplicate effects; no native subscription
  inferred from local preference. Owners decide whether any actual watch
  transport should exist.

## P018 fork synchronization / P017 reconciliation

- Observed P018 owns recipe design fork/diff/merge candidates. P017 compares
  claim relations; it does not review recipe design graphs or authorize merging.
- Keep design merge conflict review pending. C0 should review whether the
  P018 dependency on P017 can be removed in a new reviewed contract version
  in favor of an explicit scoped design-review observation. If independent
  design review is desired, define an exact base/upstream/local candidate
  digest, review party, scope, conflict IDs, decision and revocation semantics.
  A P017 claim classification must never be treated as design compatibility.
- Acceptance: missing review, unresolved conflict, stale digest, cross-scope
  proposal or missing opt-in blocks execution. No auto-merge or canon mutation.
  All existing immutable versions are preserved pending review.

## Release gates

These decisions alone do not admit I001/I002, qualify native interfaces,
authorize access, approve product changes, or admit I004. Each affected
product owner and C0 must separately review the exact proposal. No source or
owner contract was changed by v0.3.
