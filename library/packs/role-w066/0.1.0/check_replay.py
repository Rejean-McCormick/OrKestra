"""Finite offline assertions for R066's three fictional documentary fixtures.

Not an owner executor, general validator, drawing service, ACL or signature verifier.
"""
import copy
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECKS = 0


def require(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise ValueError(message)


def exact_ids(values, expected, message):
    require(len(values) == len(set(values)) and set(values) == set(expected), message)


def stale_count(orders, openings, old_ref):
    """Count distinct orders whose observed opening resolves to superseded metadata."""
    keys = [o["order_id"] for o in orders]
    require(len(keys) == len(set(keys)), "duplicate order")
    observed = {o["target_id"]: o["opened_ref"] for o in openings}
    require(len(observed) == len(openings), "duplicate opening")
    require(all(k in observed for k in keys), "order opening missing")
    return sum(observed[k] == old_ref for k in keys)


def projection(scenario, requested_scope, recipient):
    """Fixture allowlist only; no actual grant or public access."""
    require(requested_scope == scenario["scope"] and recipient == "shop-review-fixture",
            "projection scope or recipient mismatch")
    fields = {"scope", "case_ref", "review_state", "stale_order_count", "production_release"}
    result = scenario["public_projection"]
    require(set(result) == fields, "private or unexpected projection field")
    require(result == {"scope": requested_scope, "case_ref": scenario["steps"]["step-01"]["ref"],
                       "review_state": "receipt-recorded-fixture", "stale_order_count": 0,
                       "production_release": False}, "projection values mismatch")
    require(not (set(result) & set(scenario["private_fields"])), "private field projected")
    return result


def inspect(s):
    scope, item, room, floor = (s[k] for k in ("scope", "item", "room", "floor"))
    require(s["classification"] == "fictional_simulation" and not s["native_effect"], "non-fictional")
    init, steps, exc, recovery = (s[k] for k in ("initial", "steps", "interruption", "recovery"))
    reg, old, orig, designation, orders, packets = (init[k] for k in
        ("room_register", "issued_drawing", "survey", "designer_designation", "orders", "packets"))
    q, survey_check, inventory, issue, links, receipt = (steps["step-%02d" % i] for i in range(1, 7))
    effective = s["effective_opening_observation"]
    records = [reg, old, orig, designation, *steps.values(), exc, effective, *recovery.values()]
    require(len({e["ref"] for e in records}) == len(records), "duplicate evidence ref")
    for e in records:
        require(e["scope"] == scope and e["fictional"] is True and type(e["minute"]) is int,
                "foreign/nonfictional evidence")
    require([e["actor"] for e in steps.values()] ==
            ["carpenter", "survey-coordinator", "carpenter", "project-designer", "carpenter", "shop-coordinator"],
            "source stage actor mismatch")
    require(reg["room"] == room and reg["floor"] == floor and bool(reg["date"]) and bool(reg["signature_ref"]), "room register mismatch")
    require(old["item"] == orig["item"] == item and old["room"] == orig["room"] == room
            and old["unit"] == orig["unit"] == "cm" and old["width"] != orig["width"], "discrepancy missing")
    require(q["item"] == item and q["room"] == room and q["old_ref"] == old["ref"]
            and q["survey_ref"] == orig["ref"] and q["old_width"] == old["width"]
            and q["survey_width"] == orig["width"] and q["unit"] == "cm"
            and q["request"] == "design-review-only" and q["handoff"] == "held", "query mismatch")
    require(old["minute"] <= orig["minute"] <= q["minute"] < survey_check["minute"] < exc["minute"]
            and q["minute"] < inventory["minute"] < exc["minute"], "initial chronology")
    oi = [o["order_id"] for o in orders]; pi = [p["packet_id"] for p in packets]
    targets = oi + pi
    require(oi and pi and len(targets) == len(set(targets)), "duplicate active references")
    require(all(o["room"] == room and o["item"] == item and o["drawing_ref"] == old["ref"] for o in orders),
            "foreign active order")
    require(all(p["order_id"] in oi and p["drawing_ref"] == old["ref"] for p in packets), "foreign packet")
    require(survey_check["survey_ref"] == orig["ref"] and survey_check["register_ref"] == reg["ref"]
            and survey_check["room"] == room and survey_check["floor"] == floor
            and survey_check["unit"] == orig["unit"] and survey_check["date"] == orig["date"],
            "initial survey evidence mismatch")
    require(inventory["item"] == item and inventory["old_ref"] == old["ref"], "initial inventory mismatch")
    require(exc["before"] == "step-04" and exc["affected"] in ("step-02", "step-03"), "wrong interruption")
    confirmation = recovery["confirmation"]
    require(confirmation["query_ref"] == q["ref"] and exc["minute"] < confirmation["minute"] < issue["minute"],
            "confirmation not attached/current")
    if exc["affected"] == "step-02":
        require(exc["actor"] == "survey-coordinator" and exc["invalidated_ref"] == survey_check["ref"]
                and survey_check["status"] == "provisional", "affected survey not held")
        require(orig["filed_room"] != room or orig["state"] == "withdrawn", "no survey contradiction")
        exact_ids(inventory["order_ids"], oi, "independent order inventory lost")
        exact_ids(inventory["packet_ids"], pi, "independent packet inventory lost")
        require(confirmation["actor"] == "survey-office-fixture" and confirmation["old_survey"] == orig["ref"]
                and confirmation["register_ref"] == reg["ref"] and confirmation["room"] == room
                and confirmation["floor"] == floor, "survey office confirmation mismatch")
        current = recovery["survey"]
        valid_survey = recovery["survey_check"]
        valid_inventory = inventory
        require(current["actor"] == "survey-coordinator" and current["supersedes"] == orig["ref"]
                and current["ref"] == confirmation["new_survey"] and current["state"] == "current"
                and current["filed_room"] == room and current["room"] == room
                and current["floor"] == floor and current["item"] == item and current["unit"] == "cm"
                and current["width"] == orig["width"] and current["signature_ref"] != orig["signature_ref"],
                "invalid corrected survey")
        require(valid_survey["actor"] == "survey-coordinator"
                and valid_survey["confirmation_ref"] == confirmation["ref"]
                and valid_survey["supersedes"] == survey_check["ref"]
                and exc["minute"] < current["minute"] <= confirmation["minute"] <= valid_survey["minute"],
                "missing corrected survey review")
        if orig["state"] == "withdrawn":
            refused = recovery["refusal"]
            require(refused["actor"] == "project-designer" and refused["proposed_by"] == "carpenter"
                    and refused["survey_ref"] == orig["ref"] and refused["status"] == "refused"
                    and refused["issued"] is False and refused["draft_ref"] not in (old["ref"], issue["ref"])
                    and exc["minute"] < refused["minute"] < issue["minute"], "refused draft promoted")
        else:
            require(confirmation["reason"] == "corrected-filing", "wrong-room correction missing")
        retained = ["step-01", "step-03"]
    else:
        require(exc["actor"] == "carpenter" and exc["invalidated_ref"] == inventory["ref"]
                and orig["filed_room"] == room and orig["state"] == "recorded", "wrong inventory interruption")
        omitted_orders = set(oi) - set(inventory["order_ids"])
        omitted_packets = set(pi) - set(inventory["packet_ids"])
        require(omitted_orders == {confirmation["order_id"]} and omitted_packets == {confirmation["packet_id"]}
                and confirmation["actor"] == "shop-coordinator" and confirmation["old_ref"] == old["ref"]
                and confirmation["medium"] == "offline-copy", "missing offline copy confirmation")
        require(next(p for p in packets if p["packet_id"] == confirmation["packet_id"])["order_id"]
                == confirmation["order_id"], "offline packet order mismatch")
        current, valid_survey, valid_inventory = orig, survey_check, recovery["inventory"]
        require(valid_inventory["actor"] == "carpenter" and valid_inventory["supersedes"] == inventory["ref"]
                and confirmation["minute"] <= valid_inventory["minute"], "inventory not revised")
        retained = ["step-01", "step-02"]
    exact_ids(exc["retained"], retained, "independent branch reset")
    require(current["filed_room"] == reg["room"] and current["floor"] == reg["floor"]
            and current["signature_ref"] and current["date"], "survey filing not resolved")
    require(valid_survey["survey_ref"] == current["ref"] and valid_survey["register_ref"] == reg["ref"]
            and valid_survey["room"] == room and valid_survey["floor"] == floor
            and valid_survey["unit"] == current["unit"] and valid_survey["date"] == current["date"]
            and valid_survey["status"] == "verified", "current survey not verified")
    require(valid_inventory["item"] == item and valid_inventory["old_ref"] == old["ref"], "inventory wrong item")
    exact_ids(valid_inventory["order_ids"], oi, "order inventory incomplete")
    exact_ids(valid_inventory["packet_ids"], pi, "packet inventory incomplete")
    require(designation["actor"] == "fictional-project-owner" and designation["designated_role"] == "project-designer"
            and designation["item"] == item and designation["room"] == room
            and designation["authority"] == "issue-drawing-fixture-only", "designation missing")
    require(issue["actor"] == designation["designated_role"] and issue["designation_ref"] == designation["ref"]
            and issue["approval_ref"] and issue["state"] == "issued-fixture-only"
            and issue["survey_ref"] == current["ref"] and issue["survey_check_ref"] == valid_survey["ref"]
            and issue["inventory_ref"] == valid_inventory["ref"] and issue["query_ref"] == q["ref"],
            "issue lacks valid designer and evidence")
    require(issue["room"] == room and issue["item"] == item and issue["width"] == current["width"]
            and issue["unit"] == current["unit"] and issue["replaces"] == old["ref"]
            and issue["ref"] != old["ref"], "issue basis incorrect")
    exact_ids(issue["replacement_ids"], targets, "replacement list incomplete")
    require(max(valid_survey["minute"], valid_inventory["minute"], confirmation["minute"]) < issue["minute"]
            < issue["effective_minute"] <= links["minute"] < receipt["minute"], "issue/rebind chronology")
    # Immediately after fictional effective issuance, every earlier active link still opens the old reference.
    before_open = effective["opens"]
    require(effective["actor"] == "carpenter" and effective["issue_ref"] == issue["ref"]
            and issue["effective_minute"] <= effective["minute"] < links["minute"], "effective observation not current")
    exact_ids([o["target_id"] for o in before_open], oi, "effective observation incomplete")
    require(all(o["scope"] == scope and o["opened_ref"] == old["ref"] and o["minute"] == effective["minute"]
                for o in before_open), "effective opening mismatch")
    after_issue_count = stale_count(orders, before_open, old["ref"])
    require(s["metric"]["old_ref"] == old["ref"] and s["metric"]["unit"] == "orders", "metric mismatch")
    require(links["item"] == item and links["issue_ref"] == issue["ref"] and links["history_ref"] == old["ref"]
            and links["history_state"] == "retained-not-active", "history overwritten")
    require(links["order_links"] == [dict(o, drawing_ref=issue["ref"]) for o in orders]
            and links["packet_links"] == [dict(o, drawing_ref=issue["ref"]) for o in packets], "wrong active links")
    exact_ids([v["target_id"] for v in links["open_checks"]], targets, "opening inventory incomplete")
    require(all(v["scope"] == scope and v["opened_ref"] == issue["ref"]
                and issue["effective_minute"] <= v["minute"] <= links["minute"] for v in links["open_checks"]),
            "stale, foreign or premature opening")
    after_count = stale_count(orders, links["open_checks"], old["ref"])
    require(receipt["item"] == item and receipt["issue_ref"] == issue["ref"]
            and receipt["link_check_ref"] == links["ref"] and receipt["withdrawn_ref"] == old["ref"]
            and receipt["acknowledged"] is True and bool(receipt["date"])
            and receipt["manufacturing_release"] is False, "receipt does not acknowledge exact revision")
    exact_ids(receipt["received_packet_ids"], pi, "missing packet acknowledgement")
    exact_ids(receipt["withdrawn_packet_ids"], pi, "old shop copy not withdrawn")
    before = {"retained": retained, "blocked": [exc["affected"], "step-04", "step-05", "step-06"],
              "stale_order_count": None, "handoff": "held"}
    after_issue = {"stale_order_count": after_issue_count, "handoff": "held"}
    after = {"retained": ["step-%02d" % i for i in range(1, 7)], "blocked": [], "stale_order_count": after_count,
             "receipt": True, "old_ref_active": False, "production_release": False}
    require(s["expected"] == {"before": before, "after_issue": after_issue, "after": after}, "expected state mismatch")
    projection(s, scope, "shop-review-fixture")
    return {"scenario": s["id"], "before": before, "after_issue": after_issue, "after": after}


def rejected(s, label, mutation, check=inspect):
    candidate = copy.deepcopy(s)
    mutation(candidate)
    try:
        check(candidate)
    except (ValueError, KeyError, StopIteration):
        return label
    raise AssertionError("unsafe fixture accepted: " + label)


def main():
    fixture = json.loads((HERE / "replay.json").read_text())
    pack = json.loads((HERE / "pack.json").read_text())
    model = pack["models"][0]
    require(fixture["workflow_ref"] == "workflow:W066" and len(fixture["decision_mapping"]) == 6, "source map missing")
    require(fixture["success_measure"] == "Number of bench orders still opening the 180 cm drawing after the revision takes effect.", "source metric changed")
    require(fixture["privacy_boundary"] == "Record the discrepancy and request approval. Only the designated designer can issue a revised drawing.", "scope changed")
    roles = {r["title"]: r["id"] for r in model["roles"]}
    require([x["id"] for x in fixture["scenarios"]] == [x["id"] for x in model["scenarios"]], "scenario mismatch")
    results, negatives = [], []
    for s, p in zip(fixture["scenarios"], model["scenarios"]):
        require(s["scope"] == p["steps"][0]["scope"], "scenario scope mismatch")
        for mapping, st in zip(fixture["decision_mapping"], p["steps"]):
            require(st["id"] == mapping["local_step"] and st["pattern_ref"] == "pattern:" + mapping["pattern"]
                    and st["role"] == roles[mapping["actor"]] and st["scope"] == s["scope"]
                    and st["needs"] == mapping["needs"], "source step mismatch")
        results.append(inspect(s))
        negatives += [rejected(s, s["id"]+":"+label, mutate) for label, mutate in [
            ("carpenter issues", lambda x: x["steps"]["step-04"].update(actor="carpenter")),
            ("foreign survey evidence", lambda x: x["steps"]["step-02"].update(scope="unrelated")),
            ("missing replacement", lambda x: x["steps"]["step-04"]["replacement_ids"].pop()),
            ("stale order opening", lambda x: x["steps"]["step-05"]["open_checks"][0].update(opened_ref=x["initial"]["issued_drawing"]["ref"])),
            ("incomplete receipt", lambda x: x["steps"]["step-06"]["withdrawn_packet_ids"].pop()),
            ("early issue", lambda x: x["steps"]["step-04"].update(minute=5)),
            ("private projection", lambda x: x["public_projection"].update(width=176)),
            ("independent work erased", lambda x: x["interruption"]["retained"].pop()),
            ("missing confirmation", lambda x: x["recovery"].pop("confirmation")),
            ("duplicate inventory", lambda x: x["initial"]["orders"].append(copy.deepcopy(x["initial"]["orders"][0]))),
        ]]
        negatives.append(rejected(s, s["id"]+":cross-context projection", lambda x: None,
                                  lambda x: projection(x, "unrelated", "shop-review-fixture")))
        negatives.append(rejected(s, s["id"]+":unauthorized recipient", lambda x: None,
                                  lambda x: projection(x, x["scope"], "unrelated")))
        # Verify metric explicitly detects a stale order independently of guard rejection.
        checks = copy.deepcopy(s["steps"]["step-05"]["open_checks"])
        checks[0]["opened_ref"] = s["initial"]["issued_drawing"]["ref"]
        require(stale_count(s["initial"]["orders"], checks, s["metric"]["old_ref"]) == 1, "stale metric not detected")
    negatives.append(rejected(fixture["scenarios"][0], "wrong room still filed",
                              lambda x: x["recovery"]["survey"].update(filed_room="adjacent")))
    negatives.append(rejected(fixture["scenarios"][1], "offline packet still missing",
                              lambda x: x["recovery"]["inventory"]["packet_ids"].pop()))
    negatives.append(rejected(fixture["scenarios"][2], "refused draft promoted",
                              lambda x: x["recovery"]["refusal"].update(issued=True)))
    print(json.dumps({"assignment":"R066","status":"pass","fixture_checks":CHECKS,
                      "scenarios":len(results),"negative_cases_rejected":negatives,
                      "native_effect":False,"results":results},indent=2))


if __name__ == "__main__":
    main()
