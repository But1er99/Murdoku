const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict');
class El {
 constructor(tag='div'){this.tag=tag;this.children=[];this.dataset={};this.style={setProperty(){}};this.attrs={};this.className='';this.value='';this.textContent='';this.scrollTop=0;this.classList={contains:c=>this.className.split(' ').includes(c),add:c=>{if(!this.className.split(' ').includes(c))this.className+=' '+c},toggle:(c,on)=>{let a=this.className.split(' ').filter(x=>x!==c);if(on)a.push(c);this.className=a.join(' ')}}}
 append(...x){this.children.push(...x)} replaceChildren(...x){this.children=x} setAttribute(k,v){this.attrs[k]=v} addEventListener(){} showModal(){this.open=true} close(){this.open=false}
}
function page(file,search,shared=new Map){
 const html=fs.readFileSync('web/'+file,'utf8'),ids={};for(const m of html.matchAll(/id="([^"]+)"/g))ids[m[1]]=new El;
 const data={};for(const m of html.matchAll(/data-(mode|close|v|f)="([^"]+)"/g)){const e=new El('button');e.dataset[m[1]]=m[2];(data[m[1]]??=[]).push(e)}
 const doc={getElementById:i=>ids[i]??=new El,createElement:t=>new El(t),createTextNode:s=>s,querySelectorAll:q=>data[q.slice(6,-1)]||[]};
 const storage={getItem:k=>shared.has(k)?shared.get(k):null,setItem:(k,v)=>shared.set(k,v),removeItem:k=>shared.delete(k)};
 const ctx=vm.createContext({document:doc,window:{addEventListener(){},scrollTo(){}},location:{search,href:''},URLSearchParams,localStorage:storage,sessionStorage:storage,confirm:()=>true,requestAnimationFrame:()=>{},Option:function(t,v){return Object.assign(new El('option'),{textContent:t,value:v})},console});
 for(const m of html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)){const src=m[1].match(/src="([^"]+)"/)?.[1];if(src==='offline-register.js')continue;let code=src?fs.readFileSync('web/'+src,'utf8'):m[2];if(code.trim())vm.runInContext(code,ctx)}
 return {ids,data,ctx,run:code=>vm.runInContext(code,ctx)}
}
let store=new Map(),g=page('index.html','',store);assert.equal(g.ids.gallery.children.filter(x=>x.tag==='a').length,260);
g.data.v.find(b=>b.dataset.v==='3').onclick();assert.equal(g.ids.gallery.children.filter(x=>x.tag==='a').length,20);
const p=page('original-play.html','?volume=3&case=1',store),{ids,data,run}=p;
const n=run('n'),a=run('c.solution.slice()'),s=a[0],el=()=>ids.grid.children[s];
assert.equal(ids.grid.children.length,n*n);assert(el().classList.contains('possible'));
data.mode.find(b=>b.dataset.mode==='note').onclick();el().onclick();assert.equal(run('st.pencils['+s+'][0]'),0);
data.mode.find(b=>b.dataset.mode==='place').onclick();el().onclick();assert(el().classList.contains('placed'));assert(ids.cards.children[0].classList.contains('placed'));assert.equal(ids.grid.children.filter(x=>x.classList.contains('auto')).length,2*(n-1));assert.equal(run('Object.keys(st.pencils).length'),0);
ids.cards.children[1].onclick();assert(ids.grid.children[a[1]].classList.contains('possible'));
ids.undo.onclick();assert.equal(run('Object.keys(st.fixed).length'),0);assert.equal(run('Object.keys(st.pencils).length'),1);ids.tools.onclick();ids.solve.onclick();assert(ids.resultDialog.open);assert.equal(run('Object.keys(st.fixed).length'),n);assert(run('st.closed'));
g=page('index.html','?volume=3',store);assert.equal(g.ids.gallery.children.filter(x=>x.className.includes('file solved')).length,1);
const reload=page('original-play.html','?volume=3&case=1',store);assert.equal(reload.run('Object.keys(st.fixed).length'),n);assert(reload.run('st.closed'));
console.log('DOM-logic simulation passed: catalog, volume filters, notes, candidate highlights, automatic crosses, portraits, undo, solving, saved progress and reopening.');
