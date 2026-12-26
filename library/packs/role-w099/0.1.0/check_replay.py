"""Fixed fictional W099 receipt/readability checker. No uploads, adjudication or custody runtime."""
import copy
from datetime import datetime
import hashlib
import json
from pathlib import Path
import struct
import unittest
import zlib

ROOT=Path(__file__).parent
STEPS=[f"step-0{i}" for i in range(1,7)]
PATTERNS=["M40","M38","M52","M42","M32","M53"]
ROLES=["insurance-claims-adjuster","intake-clerk","insurance-claims-adjuster","claimant","file-reviewer","insurance-claims-adjuster"]
GUARDS=[False,True,False,False,True,True]
MARKERS={"front":(220,50,50),"side":(40,120,210),"hinge":(35,160,80),"label":(150,70,180)}
SCOPE_MARKERS={"original":(70,40,80),"transfer":(120,40,80),"correction":(170,40,80)}


def require(ok,msg):
    if not ok:
        raise ValueError(msg)


def digest(v):
    return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()


def timestamp(t):
    v=datetime.fromisoformat(t)
    require(v.tzinfo is not None,"Unqualified timestamp")
    return v


def validate_mapping(pack,replay):
    roles={r["id"]:r["title"] for r in pack["models"][0]["roles"]}
    mapping=replay["decision_mapping"]
    require(len(mapping)==6,"Incomplete source graph")
    for i,m in enumerate(mapping):
        require((m["native_decision"],m["local_step"],m["pattern"],m["actor"],m["source_guard"],m["needs"])==
                (f"D0{i+1}",STEPS[i],PATTERNS[i],roles[ROLES[i]],GUARDS[i],[] if i==0 else [STEPS[i-1]]),
                "Source map mismatch")
    require(replay["source_exception"]["pattern"]=="M23" and replay["source_exception"]["native_before"]=="D05",
            "Source exception mismatch")
    for scenario in pack["models"][0]["scenarios"]:
        require(len(scenario["steps"])==6,"Missing steps")
        for i,s in enumerate(scenario["steps"]):
            require((s["id"],s["role"],s["pattern_ref"],s["needs"])==
                    (STEPS[i],ROLES[i],"pattern:"+PATTERNS[i],mapping[i]["needs"]),"Scenario graph mismatch")


def decode_fixture_png(asset,scenario,kind):
    """Read only the exact simple RGB/unfiltered synthetic PNG format in this pack.

    View markers are artificial and not a classifier of real photographs. Fixed
    dimensions, chunk types, length, CRC and bounded decompression fail closed.
    """
    require(set(asset)=={"path","sha256","view"} and scenario in SCOPE_MARKERS and asset["view"] in MARKERS and
            kind in ("full","preview") and asset["path"]==f"images/{scenario}/{asset['view']}-{kind}.png",
            "Unrecognized or cross-context image path")
    path=ROOT/asset["path"]
    require(path.resolve().is_relative_to(ROOT.resolve()) and not path.is_symlink() and path.is_file(),
            "Missing or unsafe image")
    require(path.stat().st_size<=32768,"Fixture file too large")
    data=path.read_bytes()
    require(hashlib.sha256(data).hexdigest()==asset["sha256"] and data[:8]==b"\x89PNG\r\n\x1a\n",
            "Image byte digest or signature mismatch")
    pos=8;chunks=[]
    while pos<len(data):
        require(pos+12<=len(data),"Truncated PNG chunk")
        size=struct.unpack(">I",data[pos:pos+4])[0]
        end=pos+12+size
        require(end<=len(data),"Truncated PNG payload")
        kind_b=data[pos+4:pos+8];body=data[pos+8:pos+8+size]
        crc=struct.unpack(">I",data[pos+8+size:end])[0]
        require(zlib.crc32(kind_b+body)&0xffffffff==crc,"PNG CRC mismatch")
        chunks.append((kind_b,body));pos=end
    require([t for t,b in chunks]==[b"IHDR",b"IDAT",b"IEND"] and len(chunks[0][1])==13 and
            chunks[2][1]==b"","Unsupported fixture PNG chunks")
    w,h,depth,color,cm,fm,interlace=struct.unpack(">IIBBBBB",chunks[0][1])
    require((w,h)==((96,64) if kind=="full" else (48,32)) and (depth,color,cm,fm,interlace)==(8,2,0,0,0),
            "Unexpected fixture raster format")
    stride=w*3+1; expected=stride*h
    decomp=zlib.decompressobj();raw=decomp.decompress(chunks[1][1],expected+1)
    require(len(raw)==expected and decomp.eof and not decomp.unconsumed_tail and not decomp.unused_data,
            "Incomplete or unsupported compressed pixels")
    require(all(raw[y*stride]==0 for y in range(h)),"Unsupported PNG filter")
    rows=[raw[y*stride+1:(y+1)*stride] for y in range(h)]
    require(tuple(rows[0][:3])==MARKERS[asset["view"]] and
            tuple(rows[0][(8 if kind=="full" else 4)*3:(8 if kind=="full" else 4)*3+3])==SCOPE_MARKERS[scenario],
            "Fictional view/context marker mismatch")
    return rows


def check_image_pair(full,preview,scenario):
    rows=decode_fixture_png(full,scenario,"full")
    thumb=decode_fixture_png(preview,scenario,"preview")
    require(full["view"]==preview["view"] and thumb==[
        b"".join(row[x*3:x*3+3] for x in range(0,96,2)) for row in rows[::2]],
        "Preview pixels do not derive from exact full image")
    return full["view"]


def validate_file(f,scope,case,slot,version,view,readers,scenario):
    require(set(f)=={"file_id","scope","case","slot","version","view","full","preview","readers","fictional"} and
            f["file_id"]==f"{case}-FILE-{slot}-V{version}" and f["scope"]==scope and f["case"]==case and
            f["slot"]==slot and f["version"]==version and f["view"]==view and f["readers"]==readers and
            f["fictional"] is True and check_image_pair(f["full"],f["preview"],scenario)==view,
            "File/slot/version/readability scope mismatch")


def link(f):
    return {k:f[k] for k in ("slot","file_id","full","preview")}


def upload_receipt(f,receipt,scope,case,version,initial):
    require(receipt=={"receipt_id":f"{case}-RECEIPT-{version}","scope":scope,"case":case,"version":version,
            "slot":3,"file_id":f["file_id"],"full_sha256":f["full"]["sha256"],"preview_sha256":f["preview"]["sha256"],
            "original_receipt_sha256":digest(initial),"received_at":receipt["received_at"],
            "status":"received-only","fictional":True},"Upload receipt/version mismatch")
    timestamp(receipt["received_at"])


def repeat_count(request,available):
    """A request for any already readable view in the private file is a repeat."""
    return int(request["requested_view"] in available)


def check_request(req,ver,scope,case,adj,sender,detail,initial,available):
    require(req=={"request_id":f"{case}-REQUEST-{ver}","scope":scope,"case":case,"actor":adj,"recipient":sender,
            "requested_view":detail,"requested_slot":3,"already_present_views":available,
            "original_receipt_sha256":digest(initial),"requested_at":req["requested_at"],
            "private":True,"fictional":True},"Request target/recipient/scope mismatch")
    require(repeat_count(req,available)==0,"Requested view already present")
    timestamp(req["requested_at"])


def simulate(f,*,recovered):
    scope,case,scenario=f["scope"],f["case"],f["scenario"]
    actors=f["actors"]
    adj,intake,sender,reviewer=(actors[k] for k in ("insurance-claims-adjuster","intake-clerk","claimant","file-reviewer"))
    readers=[adj,intake,sender,reviewer]
    require(len(set(readers))==4 and all(a.startswith(scope+":") for a in readers) and
            scope=={"original":"fiction-a","transfer":"fiction-b","correction":"fiction-c"}[scenario],
            "Scope-specific actors mismatch")
    views=f["expected_views"]
    require(views==["front","side","label" if scenario=="transfer" else "hinge"],"Unexpected view configuration")
    detail=views[2];initial=f["initial"];originals=initial["files"]
    require(initial=={"completed":[],"files":originals,"slot_three":None,"native_effect":False} and len(originals)==2,
            "Initial missing slot not established")
    for i,doc in enumerate(originals):
        validate_file(doc,scope,case,i+1,1,views[i],readers,scenario)
    e=f["evidence"]
    require(set(e)==set(STEPS),"Missing evidence")
    for step,role in zip(STEPS,ROLES):
        rec=e[step]
        require(rec["fictional"] is True and rec["scope"]==scope and rec["case"]==case and rec["actor"]==actors[role],
                "Wrong evidence scope/actor")
    note,orig_receipt,req,upload,review,delivery=[e[s]["body"] for s in STEPS]
    require(note=={"readable_slots":[1,2],"missing_slot":3,"missing_view":detail,"completeness":"held"},
            "Missing intake observation")
    require(orig_receipt=={"receipt_id":case+"-RECEIPT-1","scope":scope,"case":case,"version":1,
            "files":[{"slot":v["slot"],"file_id":v["file_id"],"sha256":v["full"]["sha256"]} for v in originals],
            "failed_slot":3,"failed_view":detail,"status":"two-received-one-failed","received_at":orig_receipt["received_at"]},
            "Original receipt does not prove failed third upload and two exact files")
    check_request(req,1,scope,case,adj,sender,detail,orig_receipt,views[:2])
    require(timestamp(req["requested_at"])>timestamp(orig_receipt["received_at"]),"Receipt/request chronology")
    rec=f["interruption"];kind=rec["kind"]
    require(rec["fictional"] is True and rec["scope"]==scope and rec["case"]==case and rec["owner"]==adj and
            rec["intake_actor"]==intake and rec["before"]=="step-05" and
            kind=={"original":"wrong-link","transfer":"stale-preview","correction":"wrong-upload"}[scenario] and
            rec["retained_links"]==[link(v) for v in originals],"Interruption or independent original links changed")
    submitted=upload["file"]
    validate_file(submitted,scope,case,3,1,"side" if kind=="wrong-upload" else detail,readers,scenario)
    upload_receipt(submitted,upload["upload_receipt"],scope,case,2,orig_receipt)
    require(upload=={"file":submitted,"upload_receipt":upload["upload_receipt"],"preview_opened":True,
                    "observed_view":submitted["view"]} and
            timestamp(upload["upload_receipt"]["received_at"])>timestamp(req["requested_at"]),"Upload proof mismatch")
    held=rec["held_link"]
    if kind=="wrong-link":
        require(held=={**link(originals[1]),"slot":3} and check_image_pair(held["full"],held["preview"],scenario)=="side",
                "Wrong target of held third link not demonstrated")
    elif kind=="stale-preview":
        require(held=={**link(submitted),"preview":originals[0]["preview"]} and
                held["full"]["view"]!=held["preview"]["view"],"Stale preview mismatch absent")
        decode_fixture_png(held["full"],scenario,"full");decode_fixture_png(held["preview"],scenario,"preview")
    else:
        require(held==link(submitted) and submitted["full"]["sha256"]==originals[1]["full"]["sha256"] and
                check_image_pair(held["full"],held["preview"],scenario)=="side","Wrong upload not truly duplicate side")
    if not recovered:
        return {"completed":STEPS[:4],"blocked":STEPS[4:],"measure_repeat_requests":None,"native_effect":False}
    repeats=repeat_count(req,views[:2]);requests=1
    if kind=="wrong-upload":
        require(rec["wrong_upload_sha256"]==digest(upload["upload_receipt"]) and
                rec["wrong_upload_status"]=="retained-not-accepted-for-hinge" and rec["replacement_by"]==sender,
                "Wrong upload provenance lost")
        # The side duplicate is readable but does not add the missing view to the known set.
        available=sorted({v["view"] for v in originals+[submitted]},key=views.index)
        check_request(rec["replacement_request"],2,scope,case,adj,sender,detail,orig_receipt,available)
        latest=rec["replacement_receipt"];final=rec["replacement_file"]
        validate_file(final,scope,case,3,2,detail,readers,scenario)
        upload_receipt(final,latest,scope,case,3,orig_receipt)
        require(timestamp(upload["upload_receipt"]["received_at"])<timestamp(rec["replacement_request"]["requested_at"])<
                timestamp(latest["received_at"]),"Replacement chronology")
        repeats+=repeat_count(rec["replacement_request"],available);requests+=1
    else:
        require(not any(k in rec for k in ("replacement_request","replacement_receipt","replacement_file")),
                "Redundant request after correct view upload")
        final=submitted;latest=upload["upload_receipt"]
    links=[link(v) for v in originals+[final]]
    require(rec["relinked"]==link(final) and rec["receipt_sha256"]==digest(latest) and
            rec["recovered_review_links"]==links and rec["status"]=="review-copy-rebuilt" and
            timestamp(rec["recovered_at"])>timestamp(latest["received_at"]),"Relink must match exact upload receipt")
    # Independently decode full images and rebuilt previews. Do not trust the file label alone.
    observed=[]
    for i,x in enumerate(links):
        view=check_image_pair(x["full"],x["preview"],scenario)
        require(view==views[i],"Reviewed image is not expected view")
        observed.append({"slot":x["slot"],"file_id":x["file_id"],"full_sha256":x["full"]["sha256"],
                         "preview_sha256":x["preview"]["sha256"],"view":view,"readable":True})
    require(len({v["full_sha256"] for v in observed})==3 and review==
            {"reviewed_at":review["reviewed_at"],"review_links_sha256":digest(links),
             "receipt_sha256":digest(latest),"rows":observed} and
            timestamp(review["reviewed_at"])>timestamp(rec["recovered_at"]),"Independent review/checklist mismatch")
    listing={"file_refs":[{"slot":v["slot"],"file_id":v["file_id"],"full_sha256":v["full_sha256"],"view":v["view"]}
                for v in observed],"checklist_sha256":digest(review),"original_receipt_sha256":digest(orig_receipt),
             "latest_upload_receipt_sha256":digest(latest),"recipient":sender,"purpose":"receipt-and-readability-only","private":True}
    ack=delivery["sender_ack"]
    require(delivery=={"review_list":listing,"sender_ack":ack} and
            ack=={"fictional":True,"scope":scope,"case":case,"sender":sender,"list_sha256":digest(listing),
                  "confirmed_at":ack["confirmed_at"],"status":"received-list"} and
            timestamp(ack["confirmed_at"])>timestamp(review["reviewed_at"]),"Sender receipt does not identify exact private list")
    return {"completed":STEPS,"reviewed_views":[x["view"] for x in observed],"readable_count":len(observed),
            "targeted_requests":requests,"measure_repeat_requests":repeats,"original_files_preserved":True,
            "coverage_fault_payment":"undecided","native_effect":False}


PACK=json.loads((ROOT/"pack.json").read_text())
REPLAY=json.loads((ROOT/"replay.json").read_text())
FIXTURES={f["scenario"]:f for f in REPLAY["scenarios"]}


class ReplayTests(unittest.TestCase):
    def test_source_map(self):
        validate_mapping(PACK,REPLAY)
        self.assertEqual(REPLAY["success_measure"],"Count repeat requests for images already present in the file.")

    def test_three_rehearsals(self):
        for f in FIXTURES.values():
            with self.subTest(scenario=f["scenario"]):
                before=simulate(f,recovered=False)
                self.assertEqual({k:before[k] for k in f["expected_before"]},f["expected_before"])
                self.assertEqual(simulate(f,recovered=True),f["expected_after"])

    def reject(self,scenario,change):
        f=copy.deepcopy(FIXTURES[scenario])
        change(f)
        with self.assertRaises(ValueError):
            simulate(f,recovered=True)

    def test_actual_preview_bytes(self):
        f=FIXTURES["original"];front,side=f["initial"]["files"]
        self.assertEqual(check_image_pair(front["full"],front["preview"],"original"),"front")
        with self.assertRaises(ValueError):
            check_image_pair(front["full"],side["preview"],"original")
        self.reject("original",lambda f:f["initial"]["files"][0]["full"].update(sha256="0"*64))
        self.reject("original",lambda f:f["initial"]["files"][0]["full"].update(path="../outside.png"))
        self.reject("original",lambda f:f["initial"]["files"][0].update(full=FIXTURES["transfer"]["initial"]["files"][0]["full"]))

    def test_targeted_requests(self):
        self.assertEqual(repeat_count({"requested_view":"front"},["front","side"]),1)
        self.assertEqual(simulate(FIXTURES["correction"],recovered=True)["targeted_requests"],2)
        self.reject("original",lambda f:f["evidence"]["step-03"]["body"].update(requested_view="side"))
        self.reject("correction",lambda f:f["interruption"]["replacement_request"].update(requested_view="side"))
        self.reject("original",lambda f:f["interruption"].update(replacement_request=f["evidence"]["step-03"]["body"]))

    def test_relink_and_retained_originals(self):
        self.reject("original",lambda f:f["interruption"].update(relinked=f["interruption"]["held_link"]))
        self.reject("transfer",lambda f:f["interruption"]["recovered_review_links"][2].update(preview=f["initial"]["files"][0]["preview"]))
        self.reject("original",lambda f:f["interruption"]["retained_links"].pop())
        self.reject("correction",lambda f:f["interruption"].update(wrong_upload_status="accepted-hinge"))
        self.reject("correction",lambda f:f["interruption"]["replacement_receipt"].update(full_sha256=f["initial"]["files"][1]["full"]["sha256"]))

    def test_scope_and_private_receipt(self):
        self.reject("original",lambda f:f["evidence"].update({"step-04":FIXTURES["transfer"]["evidence"]["step-04"]}))
        self.reject("original",lambda f:f["initial"]["files"][0]["readers"].append("fiction-b:sender"))
        self.reject("original",lambda f:f["evidence"]["step-06"]["body"]["review_list"].update(private=False))
        self.reject("original",lambda f:f["evidence"]["step-06"]["body"]["review_list"].update(purpose="payment-approved"))

    def test_review_and_ack(self):
        self.reject("original",lambda f:f["evidence"]["step-05"]["body"]["rows"][2].update(view="side"))
        self.reject("transfer",lambda f:f["evidence"]["step-05"]["body"]["rows"][2].update(readable=False))
        self.reject("original",lambda f:f["evidence"]["step-06"]["body"]["review_list"]["file_refs"].pop())
        self.reject("original",lambda f:f["evidence"]["step-06"]["body"]["sender_ack"].update(list_sha256="0"*64))


if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplayTests))
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps({"assignment":"R099","test_methods":result.testsRun,"native_effect":False,
        "scenarios":[{"scenario":f["scenario"],"before":simulate(f,recovered=False),
                      "after":simulate(f,recovered=True)} for f in FIXTURES.values()]}))
