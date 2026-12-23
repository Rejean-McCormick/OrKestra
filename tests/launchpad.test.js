// Headless JS contract test with a small DOM/clipboard double.
// This checks event logic and exact data, not browser rendering or OS clipboard.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const path = require('node:path');
const { test }=require('node:test');
const root=path.join(__dirname,'..');
const html=fs.readFileSync(path.join(root,'OrKestra_Branch_Launchpad.html'),'utf8');
const manifest=JSON.parse(html.match(/<script id="manifest" type="application\/json">([\s\S]*?)<\/script>/)[1]);
const code=html.match(/<script>\s*("use strict";[\s\S]*?)<\/script>/)[1];
class Node {
 constructor(tag='div'){this.tagName=tag;this.children=[];this.dataset={};this.style={};this.handlers={};this.attrs={};this.className='';this.hidden=false;this.textContent='';this.value='';this.classList={
  add:(...names)=>{this.className=[...new Set([...this.className.split(' ').filter(Boolean),...names])].join(' ')},
  remove:(...names)=>{this.className=this.className.split(' ').filter(x=>!names.includes(x)).join(' ')},
  contains:name=>this.className.split(' ').includes(name)
 };}
 append(...children){for(const n of children){n.parent=this;this.children.push(n);}}
 addEventListener(name,fn){this.handlers[name]=fn;}
 setAttribute(k,v){this.attrs[k]=v;}
 remove(){if(this.parent)this.parent.children=this.parent.children.filter(x=>x!==this);}
 focus(){this.focused=true;}
 select(){this.selected=true;}
 setSelectionRange(a,b){this.selection=[a,b];}
}
function setup({clipboard=true,exec=true}={}){
 const ids={};for(const id of ['groups','filter','search','reset','empty','progress-label','parallel-label','progress-fill','manifest','lane','lanes','status-filter','owner-filter'])ids[id]=new Node();
 ids.manifest.textContent=JSON.stringify(manifest);
 const track=new Node(), body=new Node();
 let payload;
 const document={getElementById:id=>ids[id],querySelector:()=>track,createElement:t=>new Node(t),body,execCommand:()=>exec};
 const navigator=clipboard?{clipboard:{writeText:async text=>{payload=text;}}}:{};
 vm.runInNewContext(code,{document,navigator,Set,Map,JSON,String,console});
 const cards=ids.groups.children.flatMap(section=>section.children[1].children);
 const button=card=>card.children[5];
 return {ids,track,cards,button,payload:()=>payload};
}
test('all reserved prompts embedded, no external script or persistent browser storage',()=>{
 const file=JSON.parse(fs.readFileSync(path.join(root,'branch-prompts/manifest.json')));
 assert.deepEqual(manifest,file);
 assert.equal(manifest.parallel,164);
 assert.equal(manifest.branches.length,170);
 assert.equal(new Set(manifest.branches.map(x=>x.path)).size,170);
 assert(!/localStorage|sessionStorage|<script[^>]+src=/.test(html));
});
test('copy success changes state and exact text, reset removes state',async()=>{
 const x=setup();
 const button=x.button(x.cards[0]);
 assert.equal(button.textContent,'Copy to pasteboard');
 assert(x.ids['progress-label'].textContent.startsWith('0 of 170'));
 await button.handlers.click();
 assert.equal(x.payload(),manifest.branches[0].prompt);
 assert(button.classList.contains('done'));
 assert(x.cards[0].classList.contains('copied'));
 assert(x.ids['progress-label'].textContent.startsWith('1 of 170'));
 await button.handlers.click();
 assert(x.ids['progress-label'].textContent.startsWith('1 of 170'));
 x.ids.reset.handlers.click();
 assert.equal(button.textContent,'Copy to pasteboard');
 assert(!button.classList.contains('done'));
 assert(x.ids['progress-label'].textContent.startsWith('0 of 170'));
});
test('filter by task, lane, collection, copy state and clean initial state',async()=>{
 const x=setup();
 x.ids.search.value='role-w001';x.ids.search.handlers.input();
 assert.equal(x.cards.filter(c=>!c.hidden).length,1);
 x.ids.search.value='';x.ids.lane.value='Environment';x.ids.lane.handlers.change();
 assert.equal(x.cards.filter(c=>!c.hidden).length,40);
 x.ids.filter.value='Worlds · Municipal governance';x.ids.filter.handlers.change();
 assert.equal(x.cards.filter(c=>!c.hidden).length,8);
 x.ids.lane.value='Platform';x.ids.lane.handlers.change();
 assert.equal(x.cards.filter(c=>!c.hidden).length,24);
 x.ids.lane.value='';x.ids.lane.handlers.change();
 await x.button(x.cards[0]).handlers.click();
 x.ids['status-filter'].value='done';x.ids['status-filter'].handlers.change();
 assert.equal(x.cards.filter(c=>!c.hidden).length,1);
 x.ids['status-filter'].value='pending';x.ids['status-filter'].handlers.change();
 assert.equal(x.cards.filter(c=>!c.hidden).length,169);
 const fresh=setup();assert(fresh.ids['progress-label'].textContent.startsWith('0 of 170'));
});
test('fallback copies or selects manually without false success',async()=>{
 let x=setup({clipboard:false,exec:true});
 await x.button(x.cards[0]).handlers.click();
 assert(x.button(x.cards[0]).classList.contains('done'));
 x=setup({clipboard:false,exec:false});
 await x.button(x.cards[0]).handlers.click();
 assert(x.button(x.cards[0]).classList.contains('fail'));
 assert(!x.button(x.cards[0]).classList.contains('done'));
 const details=x.cards[0].children[4];
 assert(details.open);
 assert(details.children[1].selected);
 assert(x.ids['progress-label'].textContent.startsWith('0 of 170'));
});

test('owner capability filter shows exactly the relevant assignments',()=>{
 const x=setup(), id='konductor.agent-run';
 assert.equal(Object.keys(manifest.capabilities).length,55);
 x.ids['owner-filter'].value=id;x.ids['owner-filter'].handlers.change();
 const visible=x.cards.filter(c=>!c.hidden);
 assert.equal(visible.length,manifest.branches.filter(b=>b.ecosystem_capabilities.includes(id)).length);
 assert(visible.length>0&&visible.length<170);
 x.ids['owner-filter'].value='';x.ids['owner-filter'].handlers.change();
 assert.equal(x.cards.filter(c=>!c.hidden).length,170);
});
