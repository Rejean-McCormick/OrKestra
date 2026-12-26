"""Verify fictional W047 comparison evidence; no kitchen, atlas or publication execution."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent
PACK = json.loads((ROOT / "pack.json").read_text())
REPLAY = json.loads((ROOT / "replay.json").read_text())
SCENARIOS = {s["id"]: s for s in PACK["models"][0]["scenarios"]}
FIXTURES = {f["scenario"]: f for f in REPLAY["scenarios"]}
IDS = [f"step-0{i}" for i in range(1, 7)]
ROLES = ["cook", "kitchen-assistant", "cook", "cook", "taster", "cook"]
PATTERNS = ["M16", "M15", "M13", "M20", "M55", "M48"]
AREAS = ["trial", "prep", "clearance", "trial", "tasting", "authoring"]
NEEDS = [[], [IDS[0]], [IDS[0]], IDS[1:3], [IDS[3]], [IDS[4]]]
GUARDS = [False, False, True, False, True, True]
CLAIM_LIMIT = "This observation describes only the recorded replacement pair under these fictional conditions. It is not a general substitution, nutrition or safety claim."


def digest(obj):
    """Local deterministic JSON fixture hash; not Kristal canonical commitment."""
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


def matches(obj, **expected):
    return all(obj.get(k) == v for k, v in expected.items())


def scoped(obj, f, area):
    return (isinstance(obj, dict) and obj.get("fictional") is True
            and obj.get("organization_scope") == f["organization_scope"]
            and obj.get("scope") == f["organization_scope"] + "-" + area)


def valid_step(f, i):
    s = SCENARIOS[f["scenario"]]["steps"][i]
    e = f["evidence"][IDS[i]]
    return (matches(s, id=IDS[i], role=ROLES[i], pattern_ref="pattern:" + PATTERNS[i],
                    needs=NEEDS[i], scope=f["organization_scope"] + "-" + AREAS[i])
            and scoped(e, f, AREAS[i]) and matches(e, decision=IDS[i], role=ROLES[i],
                pattern_ref="pattern:" + PATTERNS[i], source_guard=GUARDS[i])
            and bool(e["evidence_ref"]) and (not GUARDS[i] or e.get("reviewed") is True))


def positive_int(x):
    return type(x) is int and x > 0


def valid_plan(f):
    p, recipe = f["plan"], f["initial"]["recipe_before"]
    return (scoped(recipe, f, "atlas") and scoped(p, f, "trial")
            and digest(recipe) == f["initial"]["recipe_sha256"]
            and matches(p["recipe_ref"], recipe_id=recipe["recipe_id"], revision=recipe["revision"],
                        reference_date=recipe["reference_date"], sha256=digest(recipe))
            and bool(recipe["reference_date"]) and bool(p["trial_id"])
            and p["fruit_choices"] == ["apple", "pear"]
            and positive_int(p["fruit_mass_g"]) and positive_int(p["serving_mass_g"])
            and p["serving_mass_g"] >= p["fruit_mass_g"]
            and all(isinstance(p[k], str) and p[k] for k in ("bowl_format", "preparation_ref", "other_conditions", "clock_ref"))
            and p["label_mode"] in ("direct-labelled", "coded-paper")
            and p == f["retained_independent"]["plan"])


def valid_bowls(f, bowls, revision):
    p = f["plan"]
    mapping = f["label_mapping"]
    expected_mapping = {"A": "apple", "B": "pear"} if p["label_mode"] == "coded-paper" else {"APPLE": "apple", "PEAR": "pear"}
    return (len(bowls) == 2 and mapping == expected_mapping
            and all(scoped(x, f, "prep") and matches(x, trial_id=p["trial_id"],
                    bowl_format=p["bowl_format"], pair_rev=revision) and bool(x["bowl_id"]) for x in bowls)
            and len({x["bowl_id"] for x in bowls}) == 2
            and {x["label"] for x in bowls} == set(mapping))


def valid_clearance(f, revision):
    c, p = f["clearance"], f["plan"]
    return (scoped(c, f, "clearance") and matches(c, trial_id=p["trial_id"],
                        fruit_choices=p["fruit_choices"], fruit_mass_g=p["fruit_mass_g"], serving_mass_g=p["serving_mass_g"],
                        reviewed=True, approved_for_fixture=True)
            and bool(c["clearance_id"]) and revision in c["valid_pair_revisions"]
            and all(c["available_sample_units"].get(x, 0) >= revision for x in p["fruit_choices"])
            and c == f["retained_independent"]["clearance"])


def valid_pair_records(f, samples, bowls, revision, *, allow_missing_wait=False):
    """Require identity, equal conditions, both distinct fruits and exact bowl-label mapping."""
    p, mapping = f["plan"], f["label_mapping"]
    if not (valid_bowls(f, bowls, revision) and valid_clearance(f, revision) and len(samples) == 2):
        return False
    if len({x["sample_id"] for x in samples}) != 2 or {x["bowl_id"] for x in samples} != {x["bowl_id"] for x in bowls}:
        return False
    for s in samples:
        bowl = next(x for x in bowls if x["bowl_id"] == s["bowl_id"])
        if not (scoped(s, f, "trial") and matches(s, trial_id=p["trial_id"], pair_revision=revision,
                   label=bowl["label"], fruit=mapping[bowl["label"]], fruit_mass_g=p["fruit_mass_g"],
                   serving_mass_g=p["serving_mass_g"], bowl_format=p["bowl_format"],
                   preparation_ref=p["preparation_ref"], other_conditions=p["other_conditions"],
                   clock_ref=p["clock_ref"])
                and bool(s["sample_id"]) and positive_int(s["prepared_minute"])
                and positive_int(s["tasted_minute"]) and s["prepared_minute"] > f["clearance"]["minute"]):
            return False
        served = s["served_minute"]
        if served is None and allow_missing_wait:
            continue
        if not positive_int(served) or not s["prepared_minute"] <= served <= s["tasted_minute"]:
            return False
    return {x["fruit"] for x in samples} == set(p["fruit_choices"])


def comparable(samples):
    """A missing timestamp is unknown, not evidence of equality."""
    if len(samples) != 2 or any(x["served_minute"] is None for x in samples):
        return False
    # Both prepared together and served together on the same traceable fictional clock.
    return (samples[0]["prepared_minute"] == samples[1]["prepared_minute"]
            and samples[0]["served_minute"] == samples[1]["served_minute"]
            and samples[0]["tasted_minute"] - samples[0]["served_minute"]
                == samples[1]["tasted_minute"] - samples[1]["served_minute"])


def valid_recovery(f):
    it = f["interruption"]
    old, new = f["original_samples"], it["replacement_samples"]
    exclusion, receipt = it["excluded"], it["recovery_receipt"]
    trial_id = f["plan"]["trial_id"]
    if not (valid_pair_records(f, old, f["bowl_setup"], 1, allow_missing_wait=True)
            and valid_pair_records(f, new, it["replacement_bowls"], 2)
            and not comparable(old) and comparable(new)
            and f["bowl_setup"] == f["retained_independent"]["bowl_setup"]
            and matches(it, before=IDS[4], pattern_ref="pattern:M32", owner="cook")):
        return False
    reason = it["reason"]
    if reason == "missing-wait":
        if not any(x["served_minute"] is None for x in old):
            return False
    elif reason == "unequal-wait":
        if any(x["served_minute"] is None for x in old) or len({x["tasted_minute"]-x["served_minute"] for x in old}) != 2:
            return False
    else:
        return False
    older, newer = [x["sample_id"] for x in old], [x["sample_id"] for x in new]
    return (not (set(older) & set(newer))
            and not ({x["bowl_id"] for x in old} & {x["bowl_id"] for x in new})
            and scoped(exclusion, f, "trial") and matches(exclusion, trial_id=trial_id,
                    status="set-aside-not-for-comparison", sample_refs=older, reason=reason)
            and scoped(receipt, f, "trial") and matches(receipt, trial_id=trial_id, pattern_ref="pattern:M32",
                    excluded_refs=older, replacement_refs=newer, recovered=True)
            and max(x["tasted_minute"] for x in old) < exclusion["minute"]
            < min(x["prepared_minute"] for x in new)
            and max(x["tasted_minute"] for x in new) < receipt["minute"])


def expected_conditions(f):
    p, samples = f["plan"], f["interruption"]["replacement_samples"]
    return {"label_mode": p["label_mode"], "fruit_label_mapping": f["label_mapping"],
            **{key: p[key] for key in ("fruit_mass_g", "serving_mass_g", "bowl_format", "preparation_ref", "other_conditions", "clock_ref")},
            "samples": [{"sample_ref": s["sample_id"], "bowl_label": s["label"], "fruit": s["fruit"],
                         "prepared_minute": s["prepared_minute"], "served_minute": s["served_minute"],
                         "tasted_minute": s["tasted_minute"], "waiting_minutes": s["tasted_minute"]-s["served_minute"]}
                        for s in samples]}


def valid_consent(f, note):
    """Only the exact current approved excerpt and chosen credit; no permission inference."""
    consent, old = f["consent"], f["withdrawn_note"]
    p = f["plan"]
    refs = [x["sample_id"] for x in f["interruption"]["replacement_samples"]]
    if not (valid_recovery(f) and scoped(consent, f, "tasting") and scoped(old, f, "tasting")
            and matches(old, trial_id=p["trial_id"], note_revision=1, withdrawn=True, approved_for_candidate=False,
                        sample_refs=f["interruption"]["excluded"]["sample_refs"])
            and matches(consent, trial_id=p["trial_id"], sample_refs=refs, note_revision=2,
                        withdrawn=False, approved_for_candidate=True, approval_scope="candidate-review-only",
                        claim_limit=CLAIM_LIMIT)
            and old["consent_id"] != consent["consent_id"] and old["participant_id"] == consent["participant_id"]
            and f["interruption"]["recovery_receipt"]["minute"] < consent["minute"]
            and isinstance(consent["chosen_credit"], str) and consent["chosen_credit"].strip()
            and isinstance(consent["approved_excerpt"], str) and consent["approved_excerpt"].strip()):
        return False
    return (isinstance(note, dict) and set(note) == set(REPLAY["projection"]["allowed_candidate_fields"])
            and matches(note, recipe_ref=p["recipe_ref"], trial_ref=p["trial_id"], sample_refs=refs,
                        trial_conditions=expected_conditions(f), observation=consent["approved_excerpt"],
                        credit=consent["chosen_credit"], claim_limit=CLAIM_LIMIT))


def project_excerpt(f, access, private_record):
    """Return only approved fields after exact fixture scope and nested record checks."""
    if not (scoped(access, f, "authoring") and matches(access, role="cook", reviewed=True, active=True,
                 scope_purpose="candidate-review-only") and scoped(private_record, f, "authoring")
            and matches(private_record, consent_id=f["consent"]["consent_id"])):
        return None
    fields = REPLAY["projection"]["allowed_candidate_fields"]
    if not all(k in private_record for k in fields):
        return None
    projected = {k: deepcopy(private_record[k]) for k in fields}
    return projected if valid_consent(f, projected) else None


def details_to_ask(note):
    """Independent fictional reader's explicit missing-detail checklist; no actual replication."""
    missing = []
    if not isinstance(note, dict):
        return ["candidate excerpt"]
    def require(obj, key, path):
        if not isinstance(obj, dict) or obj.get(key) is None or obj[key] == "" or obj[key] == [] or obj[key] == {}:
            missing.append(path)
    for k in ("recipe_id", "revision", "reference_date", "sha256"):
        require(note.get("recipe_ref"), k, "recipe_ref." + k)
    require(note, "trial_ref", "trial_ref")
    require(note, "sample_refs", "sample_refs")
    conditions = note.get("trial_conditions", {})
    for k in ("label_mode", "fruit_label_mapping", "fruit_mass_g", "serving_mass_g", "bowl_format", "preparation_ref", "other_conditions", "clock_ref"):
        require(conditions, k, "trial_conditions." + k)
    samples = conditions.get("samples", []) if isinstance(conditions, dict) else []
    for i in range(2):
        s = samples[i] if i < len(samples) else {}
        for k in ("sample_ref", "bowl_label", "fruit", "prepared_minute", "served_minute", "tasted_minute", "waiting_minutes"):
            require(s, k, f"trial_conditions.samples[{i}].{k}")
    return missing


def valid_authoring(f):
    note, proposal, reader = f["candidate_excerpt"], f["authoring_proposal"], f["reader_check"]
    recipe = f["initial"]["recipe_before"]
    projected = project_excerpt(f, f["projection_access"], f["private_source_record"])
    return (valid_consent(f, note) and projected == note
            and scoped(f["recipe_after"], f, "atlas") and f["recipe_after"] == recipe
            and digest(f["recipe_after"]) == f["initial"]["recipe_sha256"]
            and scoped(proposal, f, "authoring") and matches(proposal, trial_id=f["plan"]["trial_id"],
                   status="candidate-review-only", recipe_ref=note["recipe_ref"], sample_refs=note["sample_refs"],
                   content_sha256=digest(note), consent_id=f["consent"]["consent_id"], note_revision=2,
                   actual_receipt=None, owner_approval=False, native_effect=False)
            and bool(proposal["proposal_id"]) and proposal["minute"] > f["consent"]["minute"]
            and scoped(reader, f, "review") and matches(reader, role="cook", sample_refs=note["sample_refs"],
                    content_sha256=digest(note), details_to_ask=details_to_ask(note))
            and bool(reader["reader_id"]) and reader["minute"] > proposal["minute"]
            and not reader["details_to_ask"])


def replay(f, recovered=False):
    """Evaluate only local evidence dependency graph, retaining historical independent work."""
    def prep():
        if recovered:
            return valid_recovery(f)
        # Unequal wait is observed history; a missing timestamp leaves the record incomplete.
        return valid_pair_records(f, f["original_samples"], f["bowl_setup"], 1)
    checks = [lambda: valid_plan(f),
              lambda: valid_bowls(f, f["bowl_setup"], 1) and f["bowl_setup"] == f["retained_independent"]["bowl_setup"],
              lambda: valid_clearance(f, 1), prep,
              lambda: recovered and valid_consent(f, f["candidate_excerpt"]), lambda: valid_authoring(f)]
    done = []
    for i, sid in enumerate(IDS):
        if set(NEEDS[i]) <= set(done) and valid_step(f, i) and checks[i]():
            done.append(sid)
    return {"completed": done, "blocked": [x for x in IDS if x not in done],
            "eligible_pair": recovered and IDS[3] in done,
            "candidate_excerpt": IDS[5] in done, "publication": False, "native_effect": False}


class ReplayTests(unittest.TestCase):
    def test_source_graph_and_roles(self):
        self.assertEqual(REPLAY["workflow_ref"], "workflow:W047")
        self.assertEqual(REPLAY["workflow_sha256"], "d45b0a9cf1c33f4ca1555061815c0fd1d3bc926c347b9f477d1c62f7feca16f8")
        for i, mapping in enumerate(REPLAY["decision_mapping"]):
            self.assertTrue(matches(mapping, native_decision=f"D0{i+1}", local_step=IDS[i], pattern=PATTERNS[i],
                                    source_guard=GUARDS[i], needs=NEEDS[i]))
        for f in FIXTURES.values():
            for i in range(6):
                self.assertTrue(valid_step(f, i))
        self.assertTrue(matches(REPLAY["source_exception"], native_before="D05", pattern="M32", owner="cook"))

    def test_three_original_and_variant_replays(self):
        for sid, f in FIXTURES.items():
            with self.subTest(scenario=sid):
                before = replay(f)
                self.assertEqual(before["completed"], f["expected_before"]["retained"])
                for key in ("blocked", "eligible_pair", "candidate_excerpt"):
                    self.assertEqual(before[key], f["expected_before"][key])
                after = replay(f, True)
                self.assertEqual(after["completed"], f["expected_after"]["completed"])
                self.assertTrue(after["candidate_excerpt"])
                self.assertFalse(after["publication"])
                self.assertEqual(details_to_ask(f["candidate_excerpt"]), [])
                self.assertEqual(f["recipe_after"], f["initial"]["recipe_before"])

    def test_equal_conditions_and_replacement_pair(self):
        for key, val in (("fruit_mass_g", 999), ("serving_mass_g", 999), ("bowl_format", "different"),
                         ("preparation_ref", "different"), ("other_conditions", "different"),
                         ("clock_ref", "different"), ("served_minute", 16), ("tasted_minute", 19),
                         ("served_minute", None), ("fruit", "apple"), ("organization_scope", "elsewhere")):
            with self.subTest(field=key, value=val):
                f = deepcopy(FIXTURES["original"])
                f["interruption"]["replacement_samples"][1][key] = val
                self.assertIn(IDS[3], replay(f, True)["blocked"])
                self.assertFalse(replay(f, True)["candidate_excerpt"])
        f = deepcopy(FIXTURES["original"])
        f["interruption"]["replacement_samples"][1]["sample_id"] = f["original_samples"][1]["sample_id"]
        self.assertFalse(valid_recovery(f))
        f = deepcopy(FIXTURES["original"])
        f["interruption"]["excluded"]["sample_refs"].pop()
        self.assertFalse(valid_recovery(f))

    def test_unknown_wait_and_retained_work(self):
        f = FIXTURES["correction"]
        self.assertFalse(comparable(f["original_samples"]))
        self.assertEqual(replay(f)["completed"], IDS[:3])
        f = deepcopy(FIXTURES["original"])
        f["interruption"]["reason"] = "missing-wait"
        self.assertFalse(valid_recovery(f))
        f = deepcopy(FIXTURES["transfer"])
        f["evidence"][IDS[2]]["reviewed"] = False
        self.assertEqual(replay(f, True)["completed"], IDS[:2])
        f = deepcopy(FIXTURES["original"])
        f["evidence"][IDS[1]]["role"] = "cook"
        self.assertEqual(replay(f, True)["completed"], [IDS[0], IDS[2]])

    def test_clearance_and_label_scope(self):
        for key, value in (("approved_for_fixture", False), ("reviewed", False),
                           ("valid_pair_revisions", [1]), ("available_sample_units", {"apple":1,"pear":1}),
                           ("organization_scope", "other")):
            f = deepcopy(FIXTURES["original"])
            f["clearance"][key] = value
            f["retained_independent"]["clearance"] = deepcopy(f["clearance"])
            with self.subTest(field=key):
                self.assertIn(IDS[3], replay(f, True)["blocked"])
        f = deepcopy(FIXTURES["transfer"])
        f["label_mapping"] = {"A": "pear", "B": "apple"}
        self.assertIn(IDS[1], replay(f, True)["blocked"])

    def test_exact_consent_current_credit_and_claim_limit(self):
        for key, value in (("withdrawn", True), ("approved_for_candidate", False),
                           ("chosen_credit", ""), ("note_revision", 1), ("claim_limit", "general superiority"),
                           ("sample_refs", ["old-pair"]), ("organization_scope", "other")):
            f = deepcopy(FIXTURES["correction"])
            f["consent"][key] = value
            with self.subTest(field=key):
                self.assertIn(IDS[4], replay(f, True)["blocked"])
        for key, value in (("credit", "not chosen"), ("observation", "unapproved quote"), ("claim_limit", "Always substitute pears")):
            f = deepcopy(FIXTURES["correction"])
            f["candidate_excerpt"][key] = value
            self.assertIn(IDS[4], replay(f, True)["blocked"])
        f = deepcopy(FIXTURES["correction"])
        f["candidate_excerpt"]["sample_refs"] = f["withdrawn_note"]["sample_refs"]
        self.assertFalse(valid_consent(f, f["candidate_excerpt"]))

    def test_recipe_unchanged_and_authoring_receipt(self):
        for key, val in (("status", "published"), ("actual_receipt", "invented"), ("owner_approval", True),
                         ("content_sha256", "wrong"), ("native_effect", True), ("sample_refs", ["old"])):
            f = deepcopy(FIXTURES["original"])
            f["authoring_proposal"][key] = val
            with self.subTest(field=key):
                self.assertIn(IDS[5], replay(f, True)["blocked"])
        f = deepcopy(FIXTURES["original"])
        f["recipe_after"]["revision"] = "silently-changed"
        self.assertIn(IDS[5], replay(f, True)["blocked"])
        f = deepcopy(FIXTURES["original"])
        f["evidence"][IDS[5]]["reviewed"] = False
        self.assertIn(IDS[5], replay(f, True)["blocked"])

    def test_privacy_projection(self):
        for f in FIXTURES.values():
            access, source = f["projection_access"], f["private_source_record"]
            result = project_excerpt(f, access, source)
            self.assertEqual(result, f["candidate_excerpt"])
            self.assertFalse(set(result) & set(REPLAY["projection"]["private_fields"]))
            self.assertIsNone(project_excerpt(f, dict(access, active=False), source))
            self.assertIsNone(project_excerpt(f, dict(access, role="taster"), source))
            self.assertIsNone(project_excerpt(f, dict(access, organization_scope="other"), source))
            q = deepcopy(source)
            q["trial_conditions"]["private_restrictions"] = "private"
            self.assertIsNone(project_excerpt(f, access, q))
        self.assertIsNone(project_excerpt(FIXTURES["original"], FIXTURES["original"]["projection_access"], FIXTURES["transfer"]["private_source_record"]))
        self.assertFalse(REPLAY["projection"]["public_release_authorized"])

    def test_repeatability_measure(self):
        for f in FIXTURES.values():
            self.assertEqual(len(details_to_ask(f["candidate_excerpt"])), f["expected_after"]["details_to_ask"])
        note = deepcopy(FIXTURES["transfer"]["candidate_excerpt"])
        del note["trial_conditions"]["bowl_format"]
        note["trial_conditions"]["samples"][1]["served_minute"] = None
        self.assertEqual(details_to_ask(note), ["trial_conditions.bowl_format", "trial_conditions.samples[1].served_minute"])
        f = deepcopy(FIXTURES["transfer"])
        f["candidate_excerpt"] = note
        self.assertIn(IDS[5], replay(f, True)["blocked"])

    def test_handoff_subset(self):
        f = FIXTURES["correction"]
        h = REPLAY["handoff_model_fixture"]
        s = PACK["models"][1]["scenarios"][0]
        keys = ["review-pair", "approve-excerpt", "author-candidate"]
        self.assertEqual(s["id"], h["scenario"])
        self.assertEqual([x["id"] for x in s["steps"]], keys)
        self.assertEqual([x["pattern_ref"] for x in s["steps"]], ["pattern:M20", "pattern:M55", "pattern:M48"])
        for recovered in (False, True):
            done = []
            if recovered and valid_recovery(f):
                done.append(keys[0])
                if valid_consent(f, f["candidate_excerpt"]):
                    done.append(keys[1])
                    if valid_authoring(f):
                        done.append(keys[2])
            self.assertEqual(done, h["expected_after" if recovered else "expected_before"])
        self.assertFalse(h["native_effect"])


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps({"assignment":"R047","fixture_tests":result.testsRun,"full_scenarios":len(FIXTURES),
                      "handoff_model_fixture":1,"sample_details_to_ask":{k:len(details_to_ask(f["candidate_excerpt"])) for k,f in FIXTURES.items()},
                      "native_effect":False,"publication":False,"status":"pass"}))
