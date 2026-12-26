"""Opt-in checks of finite fictional material records, not an inventory engine."""
import copy
import json
from pathlib import Path

ROOT=Path(__file__).parent
PACK=json.loads((ROOT/"pack.json").read_text())
REPLAY=json.loads((ROOT/"replay.json").read_text())
ROLE={"step-01":"construction-labourer","step-02":"construction-labourer","step-03":"receiving-clerk",
      "step-04":"construction-foreperson","step-05":"construction-labourer","step-06":"construction-labourer"}
CASES={
 "STOCK-A":("renovation-a","TILE-18","floor-tile-box","level three store","level two store",18,12,"T","duplicate-label",240),
 "STOCK-B":("campus-b","PANEL-10","panel-carton","east wing store","central receiving store",10,6,"P","foreign-order",300),
 "STOCK-C":("regional-c","FIXTURE-8","ordered-fixture-carton","assembly room store","temporary receiving store",8,5,"F","wrong-item",390)}


def distinct_scans(rows):
    """Labels, physical carton references and scope/order/destination must be validated separately."""
    return len({row["label"] for row in rows})


def inspect(f, *, recovered=False):
    case=f["case_ref"];scope,order,item,dest,origin,total,num,prefix,kind,slot=CASES[case]
    ids=f["identities"];ev=f["evidence"];intr=f["interruption"];initial=f["initial"]
    labour,clerk,fore,sender,fromteam,toteam=[ids[x] for x in ["construction-labourer","receiving-clerk","construction-foreperson","sender","source-team","destination-team"]]
    labels=[prefix+f"{i:03}" for i in range(1,total+1)]
    first=labels[:num];missing=labels[num:]
    phys={label:case+"-box-"+label for label in labels}
    packref=case+"-packing-v1";newref=case+"-packing-v2";countref=case+"-initial-count";transfer=case+"-transfer";schedule=case+"-room-slot-v2";issue=case+"-shortage"

    def rows(xs,where):
        return [{"label":x,"physical_ref":phys[x],"scope":scope,"order_ref":order,"item":item,"destination":where} for x in xs]

    initial_rows=rows(first,dest);dock=rows(missing,origin);arrivals=rows(missing,dest);rejected=copy.deepcopy(arrivals)
    target=missing[1] if kind=="duplicate-label" else missing[-1]
    bad=next(x for x in rejected if x["label"]==target)
    if kind=="duplicate-label":
        bad["label"]=missing[0];disputed=[rejected[0]["physical_ref"],bad["physical_ref"]]
    elif kind=="foreign-order":
        bad.update(scope="other-campus",order_ref="OTHER-ORDER",physical_ref="FOREIGN-CARTON");disputed=[bad["physical_ref"]]
    else:
        bad["item"]="unapproved-alternative";disputed=[bad["physical_ref"]]
        next(x for x in arrivals if x["label"]==target)["physical_ref"]=case+"-replacement-"+target
    rescans=[x for x in arrivals if x["physical_ref"] in disputed or x["label"]==target]
    corrected_pack=rows(labels,dest)
    if kind=="wrong-item":next(x for x in corrected_pack if x["label"]==target)["physical_ref"]=case+"-replacement-"+target

    good_initial=(f["scope"]==scope and initial=={"order_ref":order,"item":item,"destination":dest,"source_store":origin,"expected_labels":labels,
                  "counted_labels":first,"first_count_minute":0,"shortage_status":"open","schedule_owner_role":"construction-foreperson",
                  "substitution_authorized":False,"native_effect":False}
                  and f["packing_list_original"]=={"ref":packref,"scope":scope,"order_ref":order,"sender":sender,
                  "rows":rows(labels,dest),"fictional":True,"issued_date":"2030-04-14"}
                  and len(set(ids.values()))==6)
    guards={m["local_step"]:m["source_guard"] for m in REPLAY["decision_mapping"]}
    steps=next(s["steps"] for s in PACK["models"][0]["scenarios"] if s["id"]==f["scenario"])
    retained=[];status="open";quantity=0;elapsed=None
    for s in steps:
        sid=s["id"];e=ev.get(sid,{});d=e.get("data",{})
        if (not good_initial or not set(s["needs"]).issubset(retained)
                or e.get("scope")!=scope or s["scope"]!=scope or e.get("case_ref")!=case or e.get("actor")!=ids[ROLE[sid]]
                or e.get("fictional") is not True or type(e.get("minute")) is not int
                or any(e["minute"]<ev[k]["minute"] for k in s["needs"])
                or (guards[sid] and e.get("source_guard_reviewed") is not True)
                or d.get("order_ref")!=order or d.get("issue")!=issue):continue
        minute=e["minute"];ok=False
        if sid=="step-01":
            ok=(minute==0 and d.get("count_minute")==0 and d.get("count_date")=="2030-04-15"
                and d.get("count_ref")==countref and d.get("room")==dest and d.get("quantity")==num
                and d.get("scans")==initial_rows and distinct_scans(d["scans"])==num)
            if ok:quantity=distinct_scans(d["scans"])
        elif sid=="step-02":
            ok=(d.get("count_ref")==countref and d.get("packing_ref")==packref
                and d.get("ordered_quantity")==total and d.get("ordered_labels")==labels
                and d.get("missing_labels")==missing
                and set(missing)==set(labels)-set(x["label"] for x in ev["step-01"]["data"]["scans"]))
        elif sid=="step-03":
            ok=(d.get("dock_ref")==case+"-dock" and d.get("recorded_destination")==origin and d.get("dock_date")=="2030-04-15"
                and d.get("dock_entries")==dock and distinct_scans(d["dock_entries"])==len(missing))
        elif sid=="step-04":
            ok=(d.get("missing_labels")==missing and d.get("agreement")=={"transfer_owner":fore,"source_team":fromteam,
                "destination_team":toteam,"source_agrees":True,"destination_agrees":True,"origin":origin,"destination":dest,
                "transfer_ref":transfer,"schedule_ref":schedule,"schedule_owner":fore,"revised_slot_minute":slot,
                "substitution_authorized":False,"agreed_transfer_minute":minute+20})
        elif sid=="step-05":
            r=intr["recovery_evidence"];corr=r.get("sender_correction",{});arrived=r.get("corrected_arrival",[])
            ok=(recovered and intr.get("before")=="step-05" and intr.get("type")==kind and intr.get("conflict_ref")==case+"-conflict"
                and intr.get("rejected_scans")==rejected and intr.get("disputed_physical_refs")==disputed
                and intr.get("disputed_entries_held") is True and intr.get("history_only") is True
                and r.get("scope")==scope and r.get("order_ref")==order and r.get("actor")==clerk
                and r.get("fictional") is True and r.get("source_guard_reviewed") is True and type(r.get("minute")) is int
                and ev["step-04"]["minute"]<r["minute"]<minute<slot
                and corr=={"sender":sender,"original_packing_ref":packref,"corrected_ref":newref,"scope":scope,
                    "order_ref":order,"conflict_ref":case+"-conflict","target_label":target,"rows":corrected_pack,
                    "rejected_physical_refs":disputed,"approved_item":item,"substitution":False,"fictional":True,"issued_date":"2030-04-15"}
                and r.get("rescans")==rescans and arrived==arrivals
                and d.get("transfer_ref")==transfer and d.get("receipt_ref")==case+"-receipt"
                and d.get("received_minute")==minute and d.get("receipt_date")=="2030-04-15"
                and d.get("scope")==scope and d.get("destination")==dest and d.get("received_quantity")==len(missing)
                and d.get("received_scans")==arrivals and d.get("accepted_by")==labour
                and d.get("packing_ref")==newref and d.get("substitution") is False
                and distinct_scans(arrived)==len(missing) and len({x["physical_ref"] for x in arrived})==len(missing)
                and not set(x["physical_ref"] for x in arrived)&set(x["physical_ref"] for x in initial_rows))
            if ok:quantity=num+distinct_scans(arrived);elapsed=(minute-ev["step-01"]["minute"])/60
        elif sid=="step-06":
            recount=d.get("recount",[])
            ok=(d.get("receipt_ref")==case+"-receipt" and recount==initial_rows+arrivals
                and distinct_scans(recount)==total and len({x["physical_ref"] for x in recount})==total
                and set(x["label"] for x in recount)==set(labels) and d.get("quantity")==total
                and d.get("destination")==dest and d.get("schedule_ref")==schedule and d.get("schedule_owner")==fore
                and d.get("notified_role")=="construction-foreperson" and d.get("notification_ack_by")==fore
                and d.get("shortage_status")=="closed-fixture" and d.get("substitution") is False)
            if ok:status="closed-fixture"
        if ok:retained.append(sid)
    return {"retained":retained,"blocked":[s["id"] for s in steps if s["id"] not in retained],
            "distinct_count":quantity,"outstanding":total-quantity,"shortage_status":status,
            "schedule_owner_role":"construction-foreperson","substitution_authorized":False,
            "receipt_elapsed_hours":elapsed,"native_effect":False}


def projection(f, *, scope, reader, recovered=False, public=False):
    """Construct finite role-only quantity/destination status, never sender/person metadata."""
    if public or f["case_ref"] not in CASES:return None
    case=f["case_ref"];expected,order,item,dest,origin,total,num,prefix,kind,slot=CASES[case]
    p=f["fixture_projection_policy"]
    if (scope!=expected or scope!=f["scope"] or scope!=p.get("scope") or reader!=case+"-reviewer"
            or p.get("foreperson_reader")!=reader or p.get("public_release_authorized") is not False):return None
    state=inspect(f,recovered=recovered)
    if "step-04" not in state["retained"]:return None
    return {"scope":scope,"case_ref":case,"order_ref":order,"destination":dest,
            "distinct_count":state["distinct_count"],"outstanding":state["outstanding"],"shortage_status":state["shortage_status"],
            "schedule_ref":case+"-room-slot-v2","schedule_owner_role":"construction-foreperson","substitution_authorized":False}


def main():
    count=0
    def check(condition,label):
        nonlocal count
        if not condition:raise AssertionError(label)
        count+=1
    graph=[("D01","M17","Construction labourer",False,[]),("D02","M23","Construction labourer",True,["step-01"]),
           ("D03","M38","Receiving clerk",True,["step-02"]),("D04","M29","Construction foreperson",False,["step-03"]),
           ("D05","M36","Construction labourer",True,["step-04"]),("D06","M59","Construction labourer",True,["step-05"])]
    mapping=REPLAY["decision_mapping"]
    check([(m["native_decision"],m["pattern"],m["actor"],m["source_guard"],m["needs"]) for m in mapping]==graph,"source graph")
    check(REPLAY["source_exception"]["native_before"]=="D05" and REPLAY["source_exception"]["pattern"]=="M41","source interruption")
    scenarios={s["id"]:s for s in PACK["models"][0]["scenarios"]}
    check(set(scenarios)=={f["scenario"] for f in REPLAY["scenarios"]},"scenario coverage")
    check(len({f["scope"] for f in REPLAY["scenarios"]})==3,"independent contexts")
    outputs=[]
    for f in REPLAY["scenarios"]:
        label=f["scenario"];sc=scenarios[label];case=f["case_ref"];scope,order,item,dest,origin,total,num,prefix,kind,slot=CASES[case]
        for m,s in zip(mapping,sc["steps"]):
            check(s["id"]==m["local_step"] and s["pattern_ref"]=="pattern:"+m["pattern"] and s["needs"]==m["needs"] and s["role"]==ROLE[s["id"]],label+" graph "+s["id"])
        before=inspect(f);after=inspect(f,recovered=True)
        check(before==f["expected_before_recovery"],label+" held with original count")
        check(after==f["expected_after_recovery"],label+" exact final count and receipt metric")
        check(set(before["retained"]).issubset(after["retained"]),label+" prior evidence retained")
        for sid in ROLE:
            for key,value in [("scope","foreign"),("case_ref","foreign"),("actor","unassigned"),("fictional",False)]:
                bad=copy.deepcopy(f);bad["evidence"][sid][key]=value
                check(sid in inspect(bad,recovered=True)["blocked"],label+" invalid "+sid+" "+key)
            if next(m["source_guard"] for m in mapping if m["local_step"]==sid):
                bad=copy.deepcopy(f);bad["evidence"][sid]["source_guard_reviewed"]=False
                check(sid in inspect(bad,recovered=True)["blocked"],label+" unreviewed guard")
        mutations=[
            ("step-01",("quantity",),total),("step-01",("room",),origin),
            ("step-01",("scans",0,"physical_ref"),"unknown"),("step-02",("missing_labels",),[]),
            ("step-02",("ordered_quantity",),0),("step-02",("packing_ref",),"wrong"),
            ("step-03",("recorded_destination",),dest),("step-03",("dock_entries",),[]),
            ("step-04",("agreement","schedule_owner"),f["identities"]["construction-labourer"]),
            ("step-04",("agreement","source_agrees"),False),("step-04",("agreement","destination_agrees"),False),
            ("step-04",("agreement","agreed_transfer_minute"),-1),("step-04",("agreement","substitution_authorized"),True),
            ("step-05",("received_quantity",),total),("step-05",("destination",),origin),("step-05",("accepted_by",),"unassigned"),
            ("step-05",("packing_ref",),case+"-packing-v1"),("step-05",("substitution",),True),
            ("step-05",("received_scans",0,"order_ref"),"other"),("step-05",("received_scans",0,"item"),"substitute"),
            ("step-06",("quantity",),num),("step-06",("schedule_ref",),"labourer-new-slot"),
            ("step-06",("schedule_owner",),f["identities"]["construction-labourer"]),("step-06",("notification_ack_by",),"wrong"),
            ("step-06",("substitution",),True)]
        for sid,path,value in mutations:
            bad=copy.deepcopy(f);node=bad["evidence"][sid]["data"]
            for k in path[:-1]:node=node[k]
            node[path[-1]]=value;res=inspect(bad,recovered=True)
            check(sid in res["blocked"] and "step-06" in res["blocked"] and res["shortage_status"]=="open"
                  and res["schedule_owner_role"]=="construction-foreperson" and not res["substitution_authorized"],label+" rejected "+str(path))
            if sid=="step-05":check(res["distinct_count"]==num and res["receipt_elapsed_hours"] is None,label+" no silent receipt")
        for key,val in [("scope","foreign"),("order_ref","other"),("actor","wrong"),("minute",0),("source_guard_reviewed",False),("rescans",[])]:
            bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"][key]=val
            check("step-05" in inspect(bad,recovered=True)["blocked"],label+" recovery invalid "+key)
        for key,val in [("sender","wrong"),("original_packing_ref","unknown"),("corrected_ref",case+"-packing-v1"),("scope","foreign"),("order_ref","other"),("substitution",True),("approved_item","substitute"),("rows",[])]:
            bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"]["sender_correction"][key]=val
            check("step-05" in inspect(bad,recovered=True)["blocked"],label+" sender correction invalid "+key)
        for key,val in [("label","UNKNOWN"),("physical_ref","FOREIGN"),("scope","other"),("destination",origin),("item","substitute")]:
            bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"]["corrected_arrival"][0][key]=val
            check("step-05" in inspect(bad,recovered=True)["blocked"],label+" corrected scan invalid "+key)
        bad=copy.deepcopy(f);rows=bad["evidence"]["step-05"]["data"]["received_scans"];rows[1]=copy.deepcopy(rows[0])
        check(distinct_scans(rows)==total-num-1 and "step-05" in inspect(bad,recovered=True)["blocked"],label+" duplicate does not count")
        bad=copy.deepcopy(f);rows=bad["evidence"]["step-06"]["data"]["recount"];rows[-1]=copy.deepcopy(rows[0])
        check(distinct_scans(rows)==total-1 and "step-06" in inspect(bad,recovered=True)["blocked"],label+" duplicate final count rejected")
        bad=copy.deepcopy(f);bad["interruption"]["disputed_entries_held"]=False
        check("step-05" in inspect(bad,recovered=True)["blocked"],label+" unheld dispute denied")
        if kind=="duplicate-label":
            rejected=f["interruption"]["rejected_scans"]
            check(distinct_scans(rejected)==total-num-1 and len(f["interruption"]["disputed_physical_refs"])==2,label+" two disputed physical entries")
            bad=copy.deepcopy(f);bad["interruption"]["recovery_evidence"]["rescans"].pop()
            check("step-05" in inspect(bad,recovered=True)["blocked"],label+" both disputed boxes must be rescanned")
        reader=f["fixture_projection_policy"]["foreperson_reader"]
        v0=projection(f,scope=scope,reader=reader);v=projection(f,scope=scope,reader=reader,recovered=True)
        check(v0["distinct_count"]==num and v0["shortage_status"]=="open",label+" unresolved count projected")
        check(v["distinct_count"]==total and v["shortage_status"]=="closed-fixture",label+" exact final quantity projected")
        check(all(x not in json.dumps(v) for x in [f["private_evidence"]["restricted_note"],*f["identities"].values()]),label+" restricted details excluded")
        check(projection(f,scope="foreign",reader=reader,recovered=True) is None,label+" other scope denied")
        check(projection(f,scope=scope,reader="other",recovered=True) is None,label+" wrong reader denied")
        check(projection(f,scope=scope,reader=reader,recovered=True,public=True) is None,label+" public denied")
        bad=copy.deepcopy(f);bad["private_evidence"]["restricted_note"]="PRIVATE-INJECT"
        check(projection(bad,scope=scope,reader=reader,recovered=True)==v,label+" private note excluded")
        outputs.append({"scenario":label,"before":before,"after":after})
    a,b,*_=REPLAY["scenarios"]
    check(projection(b,scope=a["scope"],reader=a["fixture_projection_policy"]["foreperson_reader"],recovered=True) is None,"cross-context reuse denied")
    print(json.dumps({"assignment":"R065","fixture_checks":count,"scenarios":len(outputs),"status":"pass","native_effect":False,"results":outputs},indent=2))


if __name__=="__main__":main()
