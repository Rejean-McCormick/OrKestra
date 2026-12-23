"""Rebuild the offline launchpad from its prompt manifest; stdlib only."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent.parent
manifest=json.loads((ROOT/"branch-prompts/manifest.json").read_text(encoding="utf-8"))
# Prevent terminating the inert JSON script tag; no user content is inserted as executable HTML.
payload=json.dumps(manifest,ensure_ascii=False).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
template=r'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>OrKestra · Branch Launchpad</title>
<style>
:root{color-scheme:light;--paper:#f5f6f4;--ink:#192827;--muted:#566966;--line:#d7e0dc;--white:#fff;--accent:#174c45;--accent-dark:#123a35;--green:#16834e;--green-soft:#ecf8ee;--shadow:0 3px 14px #132c2510;}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;line-height:1.5}
header{background:#142c29;color:#fff;padding:34px max(24px,calc((100vw - 1200px)/2)) 36px}
.brand{display:flex;gap:12px;align-items:center;font-weight:700;font-size:15px;letter-spacing:.03em;color:#c4e5d6}
.mark{display:grid;place-items:center;width:34px;height:34px;border-radius:9px;background:#a9dec7;color:#143c30;font-size:18px;font-weight:850}
h1{font-size:clamp(30px,5vw,48px);line-height:1.06;margin:22px 0 14px;letter-spacing:-.033em}
header p{color:#c8dcd6;max-width:780px;margin:0;font-size:16px}
main{max-width:1200px;padding:24px 24px 44px;margin:auto}
.progress{display:grid;grid-template-columns:1fr auto;gap:8px 24px;align-items:center;background:white;border:1px solid var(--line);border-radius:14px;padding:16px 20px;margin-bottom:22px;box-shadow:var(--shadow)}
.progress strong{font-size:19px}.progress small{color:var(--muted)}
.track{grid-column:1/-1;height:8px;background:#e7eeea;border-radius:12px;overflow:hidden}.fill{height:100%;width:0;background:var(--green);transition:width .18s}
.lane-summary{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-bottom:18px}.lane-tile{background:white;border:1px solid var(--line);border-radius:11px;padding:12px 14px;cursor:pointer;text-align:left;color:var(--ink);box-shadow:none}.lane-tile strong{display:block;font-size:20px;color:var(--accent)}.lane-tile small{display:block;font-size:12px;color:var(--muted);font-weight:500}.lane-tile.active{border:2px solid var(--accent);background:#edf4ef}.toolbar{display:flex;gap:14px;align-items:end;flex-wrap:wrap;margin-bottom:24px}
.field{display:flex;flex-direction:column;gap:5px;flex:1;min-width:180px}
.field label{font-weight:650;font-size:13px;color:var(--muted)}
input,select{font:inherit;background:white;color:var(--ink);border:1px solid var(--line);border-radius:10px;padding:11px 12px;min-height:45px;width:100%}
button{font:inherit;font-weight:700;cursor:pointer;border-radius:9px;padding:10px 14px}
button:focus-visible,input:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid #6dbcae;outline-offset:3px}
.reset{background:white;border:1px solid var(--line);color:var(--ink);min-height:45px}
.section{margin:24px 0 12px;font-size:21px;letter-spacing:-.025em}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:16px;align-items:start}
article{display:flex;flex-direction:column;gap:10px;background:white;border:1px solid var(--line);border-radius:14px;padding:19px;box-shadow:var(--shadow);min-width:0}
article.copied{border-color:#8bc6a2;background:#fcfffc}
.cardtop{display:flex;gap:12px;align-items:flex-start}
.num{padding:4px 8px;border:1px solid var(--line);border-radius:7px;font-size:12px;color:var(--muted);font-variant-numeric:tabular-nums}
h3{font-size:18px;line-height:1.3;margin:0;letter-spacing:-.015em}
.mission{font-size:14px;margin:0;color:#3c504b;min-height:64px}
.path{font-family:ui-monospace,Consolas,monospace;font-size:11px;overflow-wrap:anywhere;background:#f1f5f2;border-radius:6px;padding:8px;color:#4c5f58}
.meta{font-size:12px;color:var(--muted)}
details{border-top:1px solid var(--line);padding-top:10px;min-width:0}
summary{font-size:13px;font-weight:700;cursor:pointer;color:var(--accent)}
textarea{display:block;width:100%;height:300px;font:12px/1.5 ui-monospace,Consolas,monospace;color:var(--ink);background:#f9faf9;border:1px solid var(--line);border-radius:8px;padding:10px;margin-top:10px;resize:vertical;white-space:pre-wrap}
.copy{background:var(--accent);border:1px solid var(--accent);color:#fff;display:block;width:100%;min-height:46px;transition:background .15s,border-color .15s}
.copy:hover{background:var(--accent-dark)}.copy.done{background:var(--green);border-color:var(--green)}
.copy.done:hover{background:#106c3f}.copy.fail{background:#9f3b24;border-color:#9f3b24}
.status{font-size:12px;min-height:19px;color:var(--muted);margin:0}
.copied .status{color:#106c3f;font-weight:650}
.notice{border-left:4px solid #72ab93;padding:12px 14px;background:#e8f2eb;border-radius:0 9px 9px 0;margin-top:20px;font-size:14px}
.foot{font-size:12px;color:var(--muted);margin-top:30px}
[hidden]{display:none!important}
@media(max-width:600px){.lane-summary{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.lane-tile{padding:10px}main{padding:16px 14px 34px}header{padding:25px 18px}article{padding:15px}.mission{min-height:0}.progress{padding:14px}.toolbar{gap:10px}.field{min-width:130px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</head>
<body>
<header><div class="brand"><span class="mark" aria-hidden="true">O</span> OrKestra / Ecosystem edition</div>
<h1>Parallel branch launchpad</h1>
<p>170 missions across 55 ecosystem components. Start 164 isolated role, environment and platform branches from the same pinned repository. Run six integration gates after their prerequisites are reviewed.</p></header>
<main>
<section class="progress" aria-label="Copy progress">
<div><strong id="progress-label">0 of 170 prompts copied</strong><br><small>Green buttons mark prompts copied during this session.</small></div>
<div><strong id="parallel-label"></strong><br><small>parallel assignments</small></div>
<div class="track" role="progressbar" aria-label="Copied prompts" aria-valuemin="0" aria-valuemax="170" aria-valuenow="0"><div class="fill" id="progress-fill"></div></div>
</section>
<div class="lane-summary" id="lanes" aria-label="Assignment lanes"></div>
<div class="toolbar">
<div class="field"><label for="search">Find a branch</label><input id="search" type="search" placeholder="Task, role, domain, capability or owner"></div>
<div class="field"><label for="lane">Lane</label><select id="lane"><option value="">All lanes</option></select></div>
<div class="field"><label for="filter">Collection</label><select id="filter"><option value="">All collections</option></select></div>
<div class="field"><label for="owner-filter">Ecosystem owner</label><select id="owner-filter"><option value="">All owners</option></select></div>
<div class="field"><label for="status-filter">Copy state</label><select id="status-filter"><option value="">All prompts</option><option value="pending">Not copied</option><option value="done">Copied</option></select></div>
<button class="reset" id="reset" type="button">Reset copied state</button>
</div>
<div id="groups"></div>
<p id="empty" hidden>No branches match the current filters.</p>
<div class="notice"><strong>Handoff rule:</strong> each role/environment contributor returns a pack and capability-binding sidecar; platform contributors return their reserved workstream module, contract and tests. Owner references are proposals, not active connections. Integration gates I001–I006 wait for their explicit prerequisites. Clipboard copying does not launch a branch, publish content or start Konnaxion.</div>
<p class="foot">Offline, single-file HTML. No tracking, network requests or persisted state. Download and open in a browser for native clipboard support. If copying is blocked, the prompt is selected for manual copying.</p>
</main>
<script id="manifest" type="application/json">__PAYLOAD__</script>
<script>
"use strict";
const data=JSON.parse(document.getElementById("manifest").textContent);
const groups=document.getElementById("groups");
const filter=document.getElementById("filter");
const search=document.getElementById("search");
const lane=document.getElementById("lane");
const statusFilter=document.getElementById("status-filter");
const lanes=document.getElementById("lanes");
const ownerFilter=document.getElementById("owner-filter");
for(const [cap,name] of Object.entries(data.capabilities).sort((a,b)=>a[1].localeCompare(b[1]))){const option=document.createElement("option");option.value=cap;option.textContent=name;ownerFilter.append(option);}
const copied=new Set(), cards=[];
const el=(tag,cls,content)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(content!==undefined)n.textContent=content;return n};
const groupMap=new Map(),laneTiles=new Map();
const laneLabels={"Role laboratory":"Role laboratories","Environment":"Worlds & environments","Platform":"Platform engineering","Integration":"Integration gates"};
for(const [name,count] of Object.entries(data.lane_counts)){
 const option=el("option","",laneLabels[name]||name);option.value=name;lane.append(option);
 const tile=el("button","lane-tile");tile.type="button";tile.setAttribute("aria-label","Filter "+name);
 const amount=el("strong","",String(count)),caption=el("small","",laneLabels[name]||name);
 const state=el("small","","0 copied");tile.append(amount,caption,state);lanes.append(tile);
 laneTiles.set(name,{tile,state,count});
 tile.addEventListener("click",()=>{lane.value=lane.value===name?"":name;filter.value="";applyFilters();});
}
for(const branch of data.branches){
 if(!groupMap.has(branch.group)){
   const container=el("section","collection");container.append(el("h2","section",branch.group));
   const grid=el("div","cards");container.append(grid);groups.append(container);
   groupMap.set(branch.group,{container,grid});
   const option=el("option","",branch.group);option.value=branch.group;filter.append(option);
 }
 const article=el("article");article.dataset.branch=branch.id;article.dataset.group=branch.group;article.dataset.lane=branch.lane;
 const top=el("div","cardtop");top.append(el("span","num",branch.task_id),el("h3","",branch.title));article.append(top);
 article.append(el("p","mission",branch.mission),el("div","path",branch.path));
 const meta=branch.lane==="Integration"?"Prerequisites: "+branch.dependencies.join(" · "):branch.lane==="Platform"?branch.models.length+" operations · "+(branch.dependencies.length?branch.dependencies.join(", ")+" ports":"independent core") : branch.roles.length+" role workflow references · "+branch.models.length+" design targets";
 article.append(el("div","meta",meta+" · "+branch.ecosystem_capabilities.length+" owner refs: "+branch.ecosystem_capabilities.map(x=>data.capabilities[x]).join(", ")));
 const details=el("details");details.append(el("summary","","Read complete prompt"));
 const area=el("textarea");area.readOnly=true;area.value=branch.prompt;area.setAttribute("aria-label","Complete prompt for "+branch.title);details.append(area);article.append(details);
 const button=el("button","copy","Copy to pasteboard");button.type="button";button.setAttribute("aria-label","Copy to pasteboard: "+branch.title);article.append(button);
 const status=el("p","status","Not copied.");status.setAttribute("aria-live","polite");article.append(status);
 const card={branch,article,button,status,area,details};
 button.addEventListener("click",async () => {
  button.disabled=true;
  let ok=false;
  try {
   if(navigator.clipboard && navigator.clipboard.writeText){await navigator.clipboard.writeText(branch.prompt);ok=true;}
  }catch(e){/* fallback below */}
  if(!ok){
   const temp=el("textarea");temp.value=branch.prompt;temp.setAttribute("readonly","");temp.style.position="fixed";temp.style.left="-9999px";document.body.append(temp);temp.select();temp.setSelectionRange(0,temp.value.length);
   try{ok=Boolean(document.execCommand("copy"));}catch(e){ok=false;}finally{temp.remove();}
  }
  if(ok){
   copied.add(branch.id);article.classList.add("copied");button.classList.remove("fail");button.classList.add("done");button.textContent="Copied ✓ · Copy again";status.textContent="Copied to pasteboard.";
  }else{
   details.open=true;area.focus();area.select();button.classList.add("fail");button.textContent="Copy manually · Retry";status.textContent="Clipboard blocked. Press Ctrl+C or Command+C on the selected prompt.";
  }
  button.disabled=false;updateProgress();applyFilters();
 });
 groupMap.get(branch.group).grid.append(article);cards.push(card);
}
function updateProgress(){
 const n=copied.size,total=data.branches.length;
 document.getElementById("progress-label").textContent=n+" of "+total+" prompts copied";
 document.getElementById("parallel-label").textContent=data.parallel;
 document.getElementById("progress-fill").style.width=(100*n/total)+"%";
 const track=document.querySelector(".track");track.setAttribute("aria-valuemax",String(total));track.setAttribute("aria-valuenow",String(n));
 for(const [name,entry] of laneTiles){const completed=cards.filter(c=>c.branch.lane===name && copied.has(c.branch.id)).length;entry.state.textContent=completed+" of "+entry.count+" copied";}
}
function applyFilters(){
 const q=search.value.trim().toLowerCase(),g=filter.value,l=lane.value,st=statusFilter.value,o=ownerFilter.value;
 for(const [name,entry] of laneTiles){ if(name===l)entry.tile.classList.add("active");else entry.tile.classList.remove("active"); }
 // Hide unrelated collection choices when a lane is selected.
 for(const option of Array.from(filter.children)){if(!option.value)continue;option.hidden=Boolean(l&&!data.branches.some(b=>b.lane===l&&b.group===option.value));}
 let n=0;
 for(const {branch,article} of cards){
  const hay=[branch.title,branch.id,branch.task_id,branch.lane,branch.group,branch.mission,...branch.roles,...branch.models,...branch.refs,...branch.dependencies,...branch.ecosystem_capabilities,...branch.ecosystem_capabilities.map(x=>data.capabilities[x])].join(" ").toLowerCase();
  const show=(!g||branch.group===g)&&(!l||branch.lane===l)&&(!q||hay.includes(q))&&(!o||branch.ecosystem_capabilities.includes(o))&&(!st||(st==="done"?copied.has(branch.id):!copied.has(branch.id)));
  article.hidden=!show;if(show)n++;
 }
 for(const {container,grid} of groupMap.values()){container.hidden=[...grid.children].every(x=>x.hidden);}
 document.getElementById("empty").hidden=n!==0;
}
document.getElementById("reset").addEventListener("click",()=>{
 copied.clear();for(const c of cards){c.article.classList.remove("copied");c.button.classList.remove("done","fail");c.button.textContent="Copy to pasteboard";c.status.textContent="Not copied.";}updateProgress();applyFilters();
});
search.addEventListener("input",applyFilters);filter.addEventListener("change",applyFilters);lane.addEventListener("change",()=>{filter.value="";applyFilters();});statusFilter.addEventListener("change",applyFilters);ownerFilter.addEventListener("change",applyFilters);updateProgress();
</script></body></html>'''
out=ROOT/"OrKestra_Branch_Launchpad.html"
out.write_text(template.replace("__PAYLOAD__",payload),encoding="utf-8")
print(out)
