"""Explicit local verifier and answer-free packet export for fictional W088.

Not Workflow Studio, an owner adapter, a generic workflow engine or a publication action.
"""
import json
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).parent
RULE = ("First tile has no prior neighbor; each subsequent tile must share exactly "
        "one whole orthogonal unit edge with the occupied shape.")
KEYS = {"tile_unit", "origin", "positive_x", "positive_y", "coordinate_order",
        "placement_order", "neighbor_rule", "overlap_policy"}
PACKET_FIELDS = {"classification", "scope", "packet_id", "drawing_id", "revision",
                 "drawing_sha256", "dated_on", "instructions", "placements",
                 "credits", "practice_point"}
SHAPES = {"staircase", "counterexample"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest(value):
    """Stable local JSON fingerprint only, not an owner signature or JCS."""
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                      ensure_ascii=False, allow_nan=False).encode()).hexdigest()


def clone(value):
    return json.loads(json.dumps(value))


def cells_valid(cells):
    return (isinstance(cells, list) and 1 <= len(cells) <= 32
            and all(isinstance(c, list) and len(c) == 2
                    and all(type(i) is int and 0 <= i <= 31 for i in c) for c in cells)
            and len({tuple(c) for c in cells}) == len(cells))


def author_counts(cells):
    """Method A: incremental orthogonal neighbor count, P += 4 - 2k."""
    require(cells_valid(cells), "invalid/overlapping placement")
    occupied = set()
    total = 0
    result = {"shared_edges": [], "exposed_edges": [], "excluded_placements": []}
    for i, (x, y) in enumerate(cells, 1):
        k = sum((x + dx, y + dy) in occupied for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        total += 4 - 2 * k
        occupied.add((x, y))
        result["shared_edges"].append(k)
        result["exposed_edges"].append(total)
        if i > 1 and k != 1:
            result["excluded_placements"].append(i)
    return result


def independent_counts(cells):
    """Method B: toggle each undirected unit segment; count remaining segments."""
    require(cells_valid(cells), "invalid/overlapping placement")
    boundary = set()
    result = {"shared_edges": [], "exposed_edges": [], "excluded_placements": []}
    for i, (x, y) in enumerate(cells, 1):
        corners = [(x, y), (x+1, y), (x+1, y+1), (x, y+1)]
        segments = {tuple(sorted((corners[j], corners[(j+1) % 4]))) for j in range(4)}
        shared = len(boundary & segments)
        boundary.symmetric_difference_update(segments)
        result["shared_edges"].append(shared)
        result["exposed_edges"].append(len(boundary))
        if i > 1 and shared != 1:
            result["excluded_placements"].append(i)
    return result


def decode(pair, order):
    require(isinstance(pair, list) and len(pair) == 2
            and all(type(x) is int and 0 <= x <= 31 for x in pair), "bad coordinate")
    require(order in (["x", "y"], ["y", "x"]), "invalid coordinate key")
    return pair if order == ["x", "y"] else [pair[1], pair[0]]


def blind_packet(packet):
    """Closed exercise payload: no tally, excluded-placement answer, author log or private receipt."""
    require(isinstance(packet, dict) and set(packet) == PACKET_FIELDS, "packet fields/answer leakage")
    require(packet["classification"] == "fictional_simulation", "not a fictional packet")
    require(isinstance(packet["instructions"], dict) and set(packet["instructions"]) <= KEYS,
            "unexpected instruction/answer field")
    require(set(packet["placements"]) == SHAPES
            and all(cells_valid(c) for c in packet["placements"].values()), "invalid packet placements")
    require(set(packet["credits"]) == SHAPES
            and all(isinstance(c, str) and c.startswith("Fictional ") for c in packet["credits"].values())
            and len(set(packet["credits"].values())) == 2, "separate fictional credits required")
    require(isinstance(packet["practice_point"], list) and len(packet["practice_point"]) == 2,
            "practice point missing")
    return packet


def missing_choices(packet):
    return len(KEYS - {key for key, value in packet["instructions"].items() if value})


def validated_instructions(packet):
    blind_packet(packet)
    instructions = packet["instructions"]
    require(missing_choices(packet) == 0 and set(instructions) == KEYS, "undocumented coordinate key")
    require(instructions["tile_unit"] == "one unit square per grid cell"
            and instructions["origin"] == "lower-left corner cell (0,0)"
            and instructions["positive_x"] == "right" and instructions["positive_y"] == "up"
            and instructions["placement_order"] == "list order, one tile at a time"
            and instructions["neighbor_rule"] == RULE
            and instructions["overlap_policy"] == "distinct occupied grid cells only"
            and instructions["coordinate_order"] in (["x", "y"], ["y", "x"]), "unsupported instructions")
    return instructions


def packet_matches_source(packet, source, scope):
    instructions = validated_instructions(packet)
    require(packet["scope"] == scope and packet["revision"] == source["revision"]
            and packet["drawing_id"] == source["drawing_id"]
            and packet["drawing_sha256"] == digest(source)
            and packet["dated_on"] == source["dated_on"], "stale or wrong scope drawing")
    require(packet["credits"] == source["credits"], "attribution mismatch")
    decoded = {k: [decode(pair, instructions["coordinate_order"]) for pair in v]
               for k, v in packet["placements"].items()}
    require(decoded == source["coordinates"], "exact ordered coordinates differ")
    return decoded


def source_valid(f):
    d = f["source_drawing"]
    require(d["classification"] == "fictional_simulation" and d["rule"] == RULE
            and f["source_drawing_sha256"] == digest(d), "drawing integrity")
    require(set(d["coordinates"]) == SHAPES and set(d["credits"]) == SHAPES
            and all(cells_valid(c) for c in d["coordinates"].values()), "drawing shape")
    require(len(set(d["credits"].values())) == 2, "drawing credit")
    return d


def check_before(f):
    """Reproduce the actual interruption before D05, including the equal-count stale edition."""
    initial = blind_packet(f["initial_received_packet"])
    source = source_valid(f)
    intr = f["interruption"]
    practice_given = decode(initial["practice_point"], intr["provisional_order"])
    require(practice_given == intr["initial_practice_cell"], "initial practice cell not reproduced")
    if f["scenario"] == "correction":
        stale = f["superseded_drawing"]
        coords = packet_matches_source(initial, stale, f["scope"])
        require(stale["revision"] != source["revision"] and stale["coordinates"] != source["coordinates"],
                "stale edition not distinct")
        require({k: independent_counts(v)["exposed_edges"][-1] for k, v in coords.items()}
                == {k: author_counts(v)["exposed_edges"][-1] for k, v in source["coordinates"].items()},
                "stale edition must illustrate equal totals, not same drawing")
        require(initial["drawing_sha256"] != f["source_drawing_sha256"], "stale digest unexpectedly agrees")
        return "stale-edition", missing_choices(initial)
    require(practice_given != intr["recovery_evidence"]["researcher_practice_cell"], "practice should mismatch")
    require(missing_choices(initial) == 2, "missing origin/order choices")
    return "undocumented-coordinate-key", missing_choices(initial)


def validate_recovery(f):
    intr, packet = f["interruption"], f["recovered_packet"]
    source = source_valid(f)
    proof = intr["recovery_evidence"]
    require(proof["fictional"] is True and proof["reviewed"] is True
            and proof["scope"] == f["scope"] and proof["revision"] == source["revision"]
            and proof["prior_packet_sha256"] == digest(f["initial_received_packet"])
            and proof["packet_sha256"] == digest(packet), "recovery receipt does not match exact revision/scope")
    coords = packet_matches_source(packet, source, f["scope"])
    cell = decode(packet["practice_point"], packet["instructions"]["coordinate_order"])
    require(cell == proof["researcher_practice_cell"] == proof["independent_practice_cell"],
            "practice cells disagree")
    require(cell[0] != cell[1], "practice must distinguish transposed axes")
    return coords


def expected_step(f, sid):
    source = source_valid(f)
    dsha = f["source_drawing_sha256"]
    if sid == "step-01":
        return {"drawing_id": source["drawing_id"], "revision": source["revision"],
                "drawing_sha256": dsha, "dated_on": source["dated_on"], "rule": RULE}
    if sid in ("step-02", "step-03"):
        shape = "staircase" if sid == "step-02" else "counterexample"
        cells = source["coordinates"][shape]
        return {"shape": shape, "coordinates": cells, **author_counts(cells)}
    if sid == "step-04":
        issued, initial = blind_packet(f["issued_packet"]), blind_packet(f["initial_received_packet"])
        require(issued["revision"] == source["revision"] and issued["drawing_sha256"] == dsha
                and issued["scope"] == f["scope"] and issued["credits"] == source["credits"],
                "issued packet not scoped to exact source")
        require(issued["placements"] == f["recovered_packet"]["placements"], "issued coordinates changed unexpectedly")
        return {"issued_packet_sha256": digest(issued), "initial_received_packet_sha256": digest(initial),
                "answer_fields_present": False}
    if sid == "step-05":
        coords = validate_recovery(f)
        packet = f["recovered_packet"]
        independent = {k: independent_counts(v) for k, v in coords.items()}
        require(not independent["staircase"]["excluded_placements"]
                and independent["counterexample"]["excluded_placements"] == [4], "counterexample not discriminating")
        return {"packet_sha256": digest(packet), "drawing_sha256": dsha,
                "revision": source["revision"],
                "practice_cell": decode(packet["practice_point"], packet["instructions"]["coordinate_order"]),
                "independent_observations": independent, "undocumented_choices": missing_choices(packet)}
    if sid == "step-06":
        # Compare independently recorded method B to the accepted author method A observations.
        independent = f["evidence"]["step-05"]["body"]
        authored = {k: {j:v for j,v in f["evidence"][sid0]["body"].items()
                        if j in ("shared_edges","exposed_edges","excluded_placements")}
                    for k,sid0 in (("staircase","step-02"),("counterexample","step-03"))}
        require(independent["independent_observations"] == authored, "independent comparison disagrees")
        totals = {k:v["exposed_edges"][-1] for k,v in authored.items()}
        return {"packet_sha256": digest(f["recovered_packet"]), "drawing_sha256": dsha,
                "revision": source["revision"], "compared_totals": totals,
                "excluded_placements": authored["counterexample"]["excluded_placements"],
                "credits": source["credits"], "undocumented_choices": independent["undocumented_choices"],
                "status": "classroom_candidate_only", "public_release_authorized": False}
    raise ValueError("unknown local decision")


def rehearse(f, scenario, guards, recovered):
    """Evaluate exactly six W088 fixture steps using scoped proof and prerequisite checks."""
    done, pending = set(), {s["id"]:s for s in scenario["steps"]}
    reasons = {}
    while pending:
        ready = []
        for sid, step in sorted(pending.items()):
            if not set(step["needs"]) <= done:
                reasons[sid] = "prerequisite"
                continue
            if sid == f["interruption"]["before"] and not recovered:
                reasons[sid] = "interruption-not-recovered"
                continue
            try:
                evidence = f["evidence"][sid]
                require(evidence["fictional"] is True and evidence["scope"] == f["scope"]
                        and evidence["revision"] == f["source_drawing"]["revision"]
                        and evidence["actor"] == step["role"] and evidence["work_scope"] == step["scope"],
                        "wrong fictional scope/actor/edition")
                require(not guards[sid] or evidence.get("guard_reviewed") is True, "guard review unavailable")
                require(evidence["body"] == expected_step(f, sid), "computed evidence mismatch")
            except (ValueError, KeyError, TypeError):
                reasons[sid] = "evidence-unresolved"
                continue
            ready.append(sid)
        if not ready:
            break
        for sid in ready:
            done.add(sid)
            del pending[sid]
            reasons.pop(sid, None)
    return {"completed": sorted(done), "blocked": sorted(pending),
            "reasons": {k: reasons[k] for k in sorted(pending)}, "native_effect": False}


def candidate_projection(f, outcome, decision):
    """Fixture-only permitted projection after local comparison; default deny."""
    if not (isinstance(decision, dict) and decision.get("fictional_permit") is True
            and decision.get("scope") == f["scope"]
            and decision.get("drawing_sha256") == f["source_drawing_sha256"]
            and decision.get("revision") == f["source_drawing"]["revision"]
            and decision.get("public_release_authorized") is False
            and not outcome["blocked"] and "step-06" in outcome["completed"]):
        return {}
    report = f["evidence"]["step-06"]["body"]
    return {"scope": f["scope"], "revision": report["revision"], "drawing_sha256": report["drawing_sha256"],
            "totals": report["compared_totals"], "excluded_placements": report["excluded_placements"],
            "credits": report["credits"], "undocumented_choices": report["undocumented_choices"],
            "status": "classroom_candidate_only"}


def run_checks(pack, replay):
    model = pack["models"][0]
    scenarios = {s["id"]:s for s in model["scenarios"]}
    guards = {s["local_step"]:s["source_guard"] for s in replay["decision_mapping"]}
    require(set(scenarios) == {s["scenario"] for s in replay["scenarios"]}, "scenario set")
    require(replay["projection"]["public_release_authorized"] is False, "publication forbidden")
    checks, summaries = 0, []
    def check(test, message):
        nonlocal checks
        require(test, message)
        checks += 1
    for f in replay["scenarios"]:
        sc = scenarios[f["scenario"]]
        before = rehearse(f, sc, guards, False)
        after = rehearse(f, sc, guards, True)
        prior, final = f["expected_before_recovery"], f["expected_after_recovery"]
        reason, missing = check_before(f)
        check(reason == prior["reason"] and missing == prior["undocumented_choices"], "actual interruption/measure")
        check(before["completed"] == prior["retained"] and before["blocked"] == prior["blocked"], "before recovery")
        check(after["completed"] == final["completed"] and after["blocked"] == final["blocked"], "after recovery")
        check(set(before["completed"]) <= set(after["completed"]), "retained completed work")
        check(f["evidence"]["step-06"]["body"]["compared_totals"] == final["totals"]
              and f["evidence"]["step-06"]["body"]["excluded_placements"] == final["excluded_placements"]
              and f["evidence"]["step-06"]["body"]["undocumented_choices"] == final["undocumented_choices"], "actual final values")
        check(not after["native_effect"] and not f["initial_state"]["native_effect"], "no native effect")
        # Explicit scope/version/guard/evidence corruption tests; D01–D04 remain complete for D05 failure.
        for field, value in (("scope","fictional-other"),("revision","withdrawn-edition"),("guard_reviewed",False)):
            bad = clone(f)
            bad["evidence"]["step-05"][field] = value
            out = rehearse(bad, sc, guards, True)
            check(out["completed"] == prior["retained"] and out["blocked"] == prior["blocked"], "scope/version/guard failure")
        bad = clone(f)
        bad["evidence"]["step-06"]["guard_reviewed"] = False
        check(rehearse(bad,sc,guards,True)["blocked"] == ["step-06"], "final guard")
        bad = clone(f)
        bad["evidence"]["step-05"]["body"]["independent_observations"]["staircase"]["exposed_edges"][-1] += 2
        check(rehearse(bad,sc,guards,True)["blocked"] == prior["blocked"], "independent count not an arbitrary token")
        bad = clone(f)
        bad["interruption"]["recovery_evidence"]["independent_practice_cell"] = [0,0]
        check(rehearse(bad,sc,guards,True)["blocked"] == prior["blocked"], "wrong practice cell")
        bad = clone(f)
        bad["recovered_packet"]["exposed_edges"] = [10]
        check("step-05" in rehearse(bad,sc,guards,True)["blocked"], "blind packet answer leakage")
        bad = clone(f)
        bad["recovered_packet"]["credits"]["counterexample"] = bad["recovered_packet"]["credits"]["staircase"]
        check("step-05" in rehearse(bad,sc,guards,True)["blocked"], "separate credit protected")
        bad = clone(f)
        bad["evidence"]["step-02"]["body"]["exposed_edges"][-1] += 2
        out = rehearse(bad,sc,guards,True)
        check("step-03" in out["completed"] and "step-04" in out["blocked"], "independent assistant work retained")
        permit={"fictional_permit":True,"scope":f["scope"],"revision":f["source_drawing"]["revision"],
                "drawing_sha256":f["source_drawing_sha256"],"public_release_authorized":False}
        projection = candidate_projection(f,after,permit)
        check(set(projection) == set(replay["projection"]["allowed_candidate_fields"])
              and not set(projection).intersection(replay["projection"]["private_fields"]), "allowlisted private projection")
        check(candidate_projection(f,before,permit) == {}, "hold projection before recovery")
        for denial in (None,{**permit,"scope":"other"},{**permit,"revision":"stale"},
                       {**permit,"drawing_sha256":"0"*64},{**permit,"public_release_authorized":True}):
            check(candidate_projection(f,after,denial) == {}, "no inherited rights/real publication")
        # Independent algorithms agree even under a coordinate transpose; practice and pin must still match.
        swapped = [[y,x] for x,y in f["source_drawing"]["coordinates"]["staircase"]]
        check(independent_counts(swapped) == author_counts(f["source_drawing"]["coordinates"]["staircase"]),
              "transpose preserves edge counts, not route identity")
        summaries.append({"scenario":f["scenario"],"before":before,"after":after,
                          "undocumented_choices_before":missing,"undocumented_choices_after":final["undocumented_choices"],
                          "totals":final["totals"],"excluded_placements":final["excluded_placements"]})
    return {"assignment":replay["assignment"],"fixture_checks":checks,"scenarios":len(summaries),
            "results":summaries,"status":"pass","native_effect":False}


def main():
    pack, replay = [json.loads((ROOT / f).read_text(encoding="utf-8")) for f in ("pack.json","replay.json")]
    if len(sys.argv) == 3 and sys.argv[1] == "--packet":
        # Explicit output of answer-free fixture only; no write, permission or native action.
        case = next((f for f in replay["scenarios"] if f["scenario"] == sys.argv[2]), None)
        require(case is not None, "unknown scenario")
        validate_recovery(case)
        print(json.dumps(blind_packet(case["recovered_packet"]),indent=2,ensure_ascii=False))
    elif len(sys.argv) == 3 and sys.argv[1] == "--recount":
        # Reviewer can copy a separately exported packet to scratch; local input is data only.
        path = Path(sys.argv[2])
        require(path.is_file() and path.stat().st_size <= 64*1024, "packet file too large or absent")
        packet = blind_packet(json.loads(path.read_text(encoding="utf-8")))
        order = validated_instructions(packet)["coordinate_order"]
        results = {name:independent_counts([decode(cell,order) for cell in cells])
                   for name,cells in packet["placements"].items()}
        print(json.dumps({"packet_sha256":digest(packet),"fictional_recount":results,
                          "practice_cell":decode(packet["practice_point"],order),
                          "undocumented_choices":missing_choices(packet),"native_effect":False},indent=2))
    else:
        require(len(sys.argv) == 1, "use --packet SCENARIO or --recount PACKET.json")
        print(json.dumps(run_checks(pack,replay),indent=2))


if __name__ == "__main__":
    main()
