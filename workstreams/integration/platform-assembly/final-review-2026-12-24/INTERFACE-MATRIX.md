# I003 — current interface review matrix

All rows are local candidates, not accepted native contracts. Ports are not automatically routed.

| ID | Operations | Tests | Fixture pairs | Dependency and review boundary |
|---|---|---:|---:|---|
| P001 | admit_candidate, list_revisions, resolve_revision | 21 | 12 | P015; exact facade review remains necessary |
| P002 | build_index, explain_match, query_models | 34 | 13 | P001, P024; exact facade review remains necessary |
| P003 | check_compatibility, impact_preview, resolve_graph | 25 | 9 | P001, P015; exact facade review remains necessary |
| P004 | compose, diff_preview, explain_conflict | 43 | 11 | P001, P003, P005; exact facade review remains necessary |
| P005 | check_required, resolve_parameters, validate_overlay | 23 | 27 | P001, P024; exact facade review remains necessary |
| P006 | compile_candidate, native_preflight_report | 34 | 11 | P004, P015, P019; exact facade review remains necessary |
| P007 | explain_upgrade, prepare_build_intent, verify_receipt | 52 | 13 | P006, P008, P009, P021; exact facade review remains necessary |
| P008 | resolve_context, list_affiliations, explain_role | 40 | 18 | P015; exact facade review remains necessary |
| P009 | authorize_read, authorize_action_intent, redact_projection | 61 | 15 | P008, P015; exact facade review remains necessary |
| P010 | register_reference, get_revision, revoke_projection | 42 | 19 | P015, P009; exact facade review remains necessary |
| P011 | follow_topic, resolve_follow, propose_delivery | 43 | 15 | P008, P009, P010, P021; exact facade review remains necessary |
| P012 | build_view, explain_why_visible, filter_context | 18 | 14 | P008, P009, P011, P010, P019, P020; exact facade review remains necessary |
| P013 | create_candidate, link_subject, revise_dossier, timeline | 44 | 17 | P015, P010, P003; exact facade review remains necessary |
| P014 | diff_snapshot, propose_update, register_source | 19 | 15 | P015, P013, P010; exact facade review remains necessary |
| P015 | resolve_ref, trace_origin, verify_digest | 14 | 8 | external owner evidence / isolated fixture; exact facade review remains necessary |
| P016 | propose_alignment, resolve_subject, review_mapping | 18 | 14 | P015, P013, P009; exact facade review remains necessary |
| P017 | classify_relation, compare, prepare_review | 22 | 18 | P016, P015, P009; exact facade review remains necessary |
| P018 | create_fork_plan, diff_upstream, propose_merge | 20 | 16 | P001, P015, P017; exact facade review remains necessary |
| P019 | compile_rehearsal, replay_fixture, resolve_workflow | 33 | 17 | P001, P015, P003; exact facade review remains necessary |
| P020 | link_task, prepare_handoff, track_receipt | 33 | 12 | P008, P009, P019, P021; exact facade review remains necessary |
| P021 | prepare_envelope, retry_intent, verify_receipt | 39 | 21 | P015, P008, P009; exact facade review remains necessary |
| P022 | append_audit, derive_health, report_validation | 50 | 14 | P015, P009; exact facade review remains necessary |
| P023 | build_export_plan, invalidate_cache, validate_bundle | 22 | 7 | P001, P015, P009, P010; exact facade review remains necessary |
| P024 | diff_translation, register_translation, resolve_locale | 20 | 9 | P015, P009; exact facade review remains necessary |
