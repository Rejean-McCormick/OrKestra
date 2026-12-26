"""Finite documentary assertions; no procurement, part choice, quote engine,
payment, repair, native workflow/runtime or permission."""
import copy
import json
import hashlib
from datetime import date,timedelta
from pathlib import Path

HERE=Path(__file__).resolve().parent
CHECKS=0


def require(c,m):
    global CHECKS
    CHECKS+=1
    if not c:
        raise ValueError(m)


def digest(record):
    return hashlib.sha256(json.dumps(record,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def match(record,**wanted):
    require(all(record.get(k)==v for k,v in wanted.items()),"record mismatch: "+record.get("ref","unknown"))


def quote_check(q,customer,part,qty,allow_refused_charge=False):
    match(q,customer_ref=customer,unit="fictional-credits",terms="documentary-return-visit-only",repair_authorized=False)
    lines=q["lines"];ids=[l["line"] for l in lines]
    require(len(ids)==len(set(ids)) and set(ids)==({"part","visit-admin","unrelated-charge"} if allow_refused_charge else {"part","visit-admin"}),"quote lines not exact")
    require(all(set(l)=={"line","part_ref","quantity","unit_amount"} and type(l["quantity"]) is int
                and type(l["unit_amount"]) is int and l["quantity"]>0 and l["unit_amount"]>=0 for l in lines),"invalid fictional line")
    require(q["total"]==sum(l["quantity"]*l["unit_amount"] for l in lines),"quote total mismatch")
    match(next(l for l in lines if l["line"]=="part"),part_ref=part,quantity=qty)
    match(next(l for l in lines if l["line"]=="visit-admin"),part_ref=None,quantity=1,unit_amount=20)
    if allow_refused_charge:
        match(next(l for l in lines if l["line"]=="unrelated-charge"),part_ref=None,quantity=1,unit_amount=7)


def compare(c,old,new):
    changes=sorted({l["line"] for l in old["lines"] if l not in new["lines"]}|{l["line"] for l in new["lines"] if l not in old["lines"]})
    match(c,old_quote_ref=old["ref"],new_quote_ref=new["ref"],old_quote_sha256=digest(old),
          new_quote_sha256=digest(new),old_total=old["total"],new_total=new["total"],
          changed_line_ids=changes,earliest_return_day=new["earliest_return_day"])


def supplier_check(av,review,selection,qty,day):
    match(av,selection_ref=selection["ref"],part_ref=selection["part_ref"],quantity_confirmed=qty,
          earliest_day=day, status="confirmed")
    match(review,selection_ref=selection["ref"],availability_ref=av["ref"],part_ref=selection["part_ref"],
          quantity=qty,earliest_day=day,status="verified")
    require(selection["tick"]<av["tick"]<review["tick"],"availability not currently verified")


def premature_count(s, ledger):
    """Audit creation, not final status: cancelled bookings still count."""
    initial=s["initial"];steps=s["steps"];rec=s["recovery"];exc=s["interruption"]
    av0=initial["supplier_availability"];a0=steps["step-04"]
    av=rec.get("availability",av0);review=rec.get("parts_review",steps["step-02"])
    a=rec["acceptance"];bad=set()
    for e in ledger:
        require(e["kind"] in ("offer","booked","cancelled"),"unknown booking event")
        if e["kind"]!="booked":
            continue
        t=e["tick"]
        if a0["tick"]<=t<exc["tick"]:
            valid=(e["quote_ref"],e["availability_ref"])==(a0["quote_ref"],av0["ref"]) and steps["step-02"]["tick"]<=t
        elif t>=max(a["tick"],review["tick"]):
            valid=(e["quote_ref"],e["availability_ref"])==(a["quote_ref"],av["ref"])
        else:
            valid=False
        if not valid:
            bad.add(e["appointment_ref"])
    return len(bad)


def project(s,scope,recipient):
    require(scope==s["scope"] and recipient=="receipt-review-fixture","projection denied")
    expected={"scope":scope,"case_ref":s["steps"]["step-01"]["request_ref"],"state":"return-confirmed-fixture",
              "premature_bookings":0,"repair_authorized":False}
    require(s["public_projection"]==expected and not set(expected)&set(s["private_fields"]),"private projection")
    return expected


def inspect(s):
    scope,visit,customer,qty=(s[k] for k in ("scope","visit","customer_ref","required_quantity"))
    epoch=date.fromisoformat(s["calendar_epoch"])
    day=lambda d:(epoch+timedelta(days=d)).isoformat()
    require(s["classification"]=="fictional_simulation" and s["native_effect"] is False,"nonfictional")
    ini,st,exc,rec=(s[k] for k in ("initial","steps","interruption","recovery"))
    q1,qa1,slip,selection,av1,c1=(ini[k] for k in ("quote","quote_acceptance","supplier_slip","qualified_reference","supplier_availability","comparison"))
    discrepancy,review1,q2,a1,booking,readback=(st["step-%02d"%i] for i in range(1,7))
    records=[*ini.values(),*st.values(),exc,*rec.values()]
    require(len({x["ref"] for x in records})==len(records),"duplicate evidence id")
    for e in records:
        require(e["scope"]==scope and e["visit"]==visit and e["fictional"] is True
                and e["event_date"]==s["calendar_epoch"] and type(e["tick"]) is int,"foreign or non-fictional evidence")
    roles=["plumber","parts-coordinator","plumber","customer","plumber","customer"]
    require([e["actor"] for e in st.values()]==roles,"wrong source actors")
    require(q1["actor"]=="plumber" and qa1["actor"]=="customer" and slip["actor"]=="supplier-fixture"
            and selection["actor"]=="qualified-service-team-fixture" and av1["actor"]=="supplier-fixture"
            and c1["actor"]=="plumber","owner role mismatch")
    oldpart=discrepancy["approved_part"];part=selection["part_ref"]
    require(oldpart!=part,"no discrepancy")
    quote_check(q1,customer,oldpart,qty)
    match(q1,quote_number="Q1",supersedes=None)
    match(qa1,customer_ref=customer,quote_ref=q1["ref"],quote_sha256=digest(q1),decision="accept")
    match(slip,part_ref=part,quantity=qty)
    match(discrepancy,quote_ref=q1["ref"],slip_ref=slip["ref"],approved_part=oldpart,slip_part=part,status="held-for-review")
    match(selection,request_ref=discrepancy["request_ref"],part_ref=slip["part_ref"],quantity=qty,decision="opaque-reference-reviewed-fixture")
    require(q1["tick"]<qa1["tick"]<slip["tick"]<discrepancy["tick"]<selection["tick"],"initial chronology")
    supplier_check(av1,review1,selection,qty,av1["earliest_day"])
    match(av1,earliest_date=day(av1["earliest_day"]))
    quote_check(q2,customer,part,qty,s["id"]=="correction")
    match(q2,quote_number="Q2",supersedes=q1["ref"],availability_ref=av1["ref"],
          earliest_return_day=av1["earliest_day"]+1,earliest_return_date=day(av1["earliest_day"]+1))
    compare(c1,q1,q2)
    match(a1,customer_ref=customer,quote_ref=q2["ref"],quote_sha256=digest(q2),decision="accept")
    require(review1["tick"]<q2["tick"]==c1["tick"]<a1["tick"]<exc["tick"],"quote or initial choice not current")
    match(exc,actor="plumber",before="step-05",prior_quote_ref=q2["ref"],prior_acceptance_ref=a1["ref"],
          prior_availability_ref=av1["ref"],status="held",booked=False)
    if s["id"]=="correction":
        require(set(rec)=={"refusal","quote","comparison","window_offer","acceptance"},"wrong recovery set")
        rf=rec["refusal"]
        match(rf,actor="customer",customer_ref=customer,quote_ref=q2["ref"],quote_sha256=digest(q2),
              prior_acceptance_ref=a1["ref"],decision="withdraw-and-refuse",reason="unrelated-charge")
        require(rf["tick"]==exc["tick"],"refusal missing at hold")
        av,review=av1,review1
        retained=["step-01","step-02"];affected=["step-03","step-04"]
    else:
        require(set(rec)=={"availability_withdrawal","availability","parts_review","quote","comparison","window_offer","acceptance"},"wrong recovery set")
        wd,av,review=(rec[k] for k in ("availability_withdrawal","availability","parts_review"))
        match(wd,actor="supplier-fixture",prior_availability_ref=av1["ref"],part_ref=part,
              status="partial" if s["id"]=="transfer" else "date-changed")
        require(wd["tick"]==exc["tick"] and wd["earliest_day"]>av1["earliest_day"] and wd["earliest_date"]==day(wd["earliest_day"]),"old availability not superseded")
        require(wd["quantity_confirmed"]<qty if s["id"]=="transfer" else wd["quantity_confirmed"]==qty,"withdrawal not meaningful")
        match(av,actor="supplier-fixture",supersedes=av1["ref"],earliest_day=wd["earliest_day"],earliest_date=day(wd["earliest_day"]))
        match(review,actor="parts-coordinator",supersedes=review1["ref"])
        supplier_check(av,review,selection,qty,wd["earliest_day"])
        require(wd["tick"]<av["tick"]<review["tick"],"new availability not verified")
        retained=["step-01"];affected=["step-02","step-03","step-04"]
    require(exc["retained"]==retained and exc["affected"]==affected,"unaffected evidence erased")
    q,c,offer,a=(rec[k] for k in ("quote","comparison","window_offer","acceptance"))
    quote_check(q,customer,part,qty)
    require(q["actor"]==c["actor"]==offer["actor"]=="plumber" and a["actor"]=="customer","quote choice actor wrong")
    match(q,quote_number="Q2",supersedes=q2["ref"],availability_ref=av["ref"],
          earliest_return_day=av["earliest_day"]+1,earliest_return_date=day(av["earliest_day"]+1))
    compare(c,q2,q)
    if s["id"]=="correction":
        require(c["changed_line_ids"]==["unrelated-charge"],"unapproved charge not removed")
    else:
        require(c["changed_line_ids"]==[] and q["total"]==q2["total"],"timing revision silently changed commercial terms")
    match(offer,quote_ref=q["ref"],quote_sha256=digest(q),availability_ref=av["ref"],
          visit_day=q["earliest_return_day"],visit_date=q["earliest_return_date"],state="proposed-unbooked")
    match(a,customer_ref=customer,quote_ref=q["ref"],quote_sha256=digest(q),decision="accept",
          supersedes=a1["ref"],window_offer_ref=offer["ref"],agreed_visit_day=offer["visit_day"],agreed_visit_date=offer["visit_date"])
    require(max(exc["tick"],review["tick"])<q["tick"]==c["tick"]<offer["tick"]<a["tick"]<booking["tick"],
            "booking before fresh agreement or availability")
    match(booking,quote_ref=q["ref"],quote_sha256=digest(q),acceptance_ref=a["ref"],availability_ref=av["ref"],
          parts_review_ref=review["ref"],part_ref=part,quantity=qty,visit_day=offer["visit_day"],visit_date=offer["visit_date"],
          window_offer_ref=offer["ref"],quote_link_ref=q["ref"],state="booked")
    require(booking["visit_day"]>av["earliest_day"],"appointment before confirmed availability")
    match(readback,customer_ref=customer,appointment_ref=booking["ref"],quote_ref=q["ref"],quote_sha256=digest(q),
          quote_number="Q2",visit_day=booking["visit_day"],visit_date=booking["visit_date"],decision="confirmed",repair_authorized=False)
    require(booking["tick"]<readback["tick"],"readback before booking")
    expected_ledger=[{"event_ref":offer["ref"],"kind":"offer","tick":offer["tick"],"appointment_ref":booking["ref"],"quote_ref":q["ref"],"availability_ref":av["ref"]},
                     {"event_ref":booking["ref"],"kind":"booked","tick":booking["tick"],"appointment_ref":booking["ref"],"quote_ref":q["ref"],"availability_ref":av["ref"]}]
    metric=premature_count(s,s["booking_ledger"])
    require(metric==0 and s["booking_ledger"]==expected_ledger,"premature or untraceable booking")
    require(s["metric"]["name"]=="Number of return appointments booked before both the revised quote and part availability are confirmed.","wrong metric")
    before={"retained":retained,"blocked":affected+["step-05","step-06"],"return_booked":False,"premature_bookings":0,"status":"held"}
    after={"retained":["step-%02d"%i for i in range(1,7)],"blocked":[],"return_booked":True,"premature_bookings":metric,"customer_confirmed":True,"repair_authorized":False}
    require(s["expected"]=={"before":before,"after":after},"state mismatch")
    project(s,scope,"receipt-review-fixture")
    return {"scenario":s["id"],"before":before,"after":after,"availability_date":av["earliest_date"],
            "return_date":booking["visit_date"],"native_effect":False}


def reject(s,label,mutate,test=inspect):
    x=copy.deepcopy(s);mutate(x)
    try:test(x)
    except (ValueError,KeyError,StopIteration):
        return label
    raise AssertionError("invalid fixture accepted: "+label)


def main():
    r=json.loads((HERE/"replay.json").read_text());pack=json.loads((HERE/"pack.json").read_text());m=pack["models"][0]
    require(r["workflow_ref"]=="workflow:W068" and len(r["decision_mapping"])==6,"source map")
    require(r["success_measure"]=="Number of return appointments booked before both the revised quote and part availability are confirmed.","source metric")
    require(r["privacy_boundary"]=="The exercise covers the quote and appointment. Leave part selection and any repair decisions to the qualified service team.","source boundary")
    roles={x["title"]:x["id"] for x in m["roles"]}
    require([s["id"] for s in r["scenarios"]]==[s["id"] for s in m["scenarios"]],"scenario mismatch")
    results=[];negatives=[];audit=[]
    for s,p in zip(r["scenarios"],m["scenarios"]):
        for d,st in zip(r["decision_mapping"],p["steps"]):
            require(st["id"]==d["local_step"] and st["pattern_ref"]=="pattern:"+d["pattern"] and st["role"]==roles[d["actor"]]
                    and st["scope"]==s["scope"] and st["needs"]==d["needs"],"source step mismatch")
        results.append(inspect(s))
        for label,mutate in [
            ("plumber selects reference",lambda x:x["initial"]["qualified_reference"].update(actor="plumber")),
            ("foreign quote acceptance",lambda x:x["recovery"]["acceptance"].update(scope="foreign")),
            ("stale quote acceptance",lambda x:x["recovery"]["acceptance"].update(quote_ref=x["steps"]["step-03"]["ref"])),
            ("quote total altered",lambda x:x["recovery"]["quote"].update(total=0)),
            ("part changed by quote",lambda x:x["recovery"]["quote"]["lines"][0].update(part_ref="other")),
            ("customer declines",lambda x:x["recovery"]["acceptance"].update(decision="decline")),
            ("early booking",lambda x:x["steps"]["step-05"].update(tick=13)),
            ("return before availability",lambda x:x["steps"]["step-05"].update(visit_day=0)),
            ("stale availability",lambda x:x["steps"]["step-05"].update(availability_ref="expired")),
            ("readback mismatch",lambda x:x["steps"]["step-06"].update(quote_number="Q1")),
            ("repair falsely authorized",lambda x:x["steps"]["step-06"].update(repair_authorized=True)),
            ("private quote projection",lambda x:x["public_projection"].update(total=123)),
            ("independent work erased",lambda x:x["interruption"]["retained"].pop()),
        ]:
            negatives.append(reject(s,s["id"]+":"+label,mutate))
        negatives.append(reject(s,s["id"]+":cross-scope",lambda x:None,lambda x:project(x,"foreign","receipt-review-fixture")))
        negatives.append(reject(s,s["id"]+":wrong recipient",lambda x:None,lambda x:project(x,x["scope"],"other")))
        # Count premature creation even after a later cancellation. No real booking.
        ledger=copy.deepcopy(s["booking_ledger"]);bad=copy.deepcopy(ledger[1]);bad.update(event_ref="premature-fixture-event",appointment_ref="premature-fixture-appointment",tick=10)
        cancel=dict(bad,event_ref="cancel-fixture-event",kind="cancelled",tick=11)
        ledger=[bad,cancel]+ledger
        require(premature_count(s,ledger)==1,"cancelled premature booking escaped metric")
        negatives.append(reject(s,s["id"]+":cancelled premature booking counted",lambda x:x.update(booking_ledger=ledger)))
        audit.append({"scenario":s["id"],"counterfactual_premature_then_cancelled":1,"actual_fixture_premature":0})
    negatives.append(reject(r["scenarios"][0],"new date not confirmed",lambda x:x["recovery"]["availability"].update(status="unknown")))
    negatives.append(reject(r["scenarios"][1],"partial stock treated as full",lambda x:x["recovery"]["availability"].update(quantity_confirmed=1)))
    negatives.append(reject(r["scenarios"][2],"withdrawal missing",lambda x:x["recovery"].pop("refusal")))
    print(json.dumps({"assignment":"R068","status":"pass","fixture_checks":CHECKS,"scenarios":len(results),
                      "negative_cases_rejected":negatives,"metric_counterfactuals":audit,"native_effect":False,"results":results},indent=2))


if __name__=="__main__":
    main()
