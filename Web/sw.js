/* Casebook 10 — versioned, optional complete offline pack. No automatic reloads. */
importScripts('offline-files.js');
const CACHE='casebook-v10-originals-20261217',ROOT=self.registration.scope,MARK=new URL('__offline_complete__',ROOT).href;
const url=x=>new URL(x,ROOT).href,core=['index.html','launch-94.html','original-play.html','play.html','history.html','solver.html','offline.html','recover.html','manifest.json','manifest-online.json','offline-register.js','offline-files.js','originals/cases.js','originals/solver.js','logic.js','history-logic-v8.js','history-logic-data-v8.js','icon-192.png','icon-512.png'];
async function clean(r){if(!r.ok)throw Error('HTTP '+r.status);if(!r.redirected)return r;return new Response(await r.blob(),{status:200,headers:r.headers})}
async function getFile(x,cache){const u=url(x);let r=await fetch(u,{cache:'reload'});await cache.put(u,await clean(r))}
self.addEventListener('install',e=>e.waitUntil((async()=>{const c=await caches.open(CACHE);await Promise.all(core.map(x=>getFile(x,c)));await self.skipWaiting()})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{await self.clients.claim();for(const k of await caches.keys())if(k.startsWith('casebook-')&&k!==CACHE)await caches.delete(k)})()));
function canonical(request){let u=new URL(request.url);u.search='';u.hash='';if(u.pathname===new URL(ROOT).pathname)u=new URL('index.html',ROOT);return u.href}
self.addEventListener('fetch',e=>{
 const req=e.request,u=new URL(req.url);if(req.method!=='GET'||!u.href.startsWith(ROOT))return;
 const canonicalUrl=canonical(req),nav=req.mode==='navigate';
 e.respondWith((async()=>{const cache=await caches.open(CACHE);
  if(nav){try{const response=await fetch(req,{cache:'no-cache'});if(response.ok){const r=await clean(response);if(core.some(x=>url(x)===canonicalUrl))try{await cache.put(canonicalUrl,r.clone())}catch{}return r}}catch{}const cached=await cache.match(canonicalUrl);if(cached)return cached;return (await cache.match(url('offline.html')))||new Response('Open Casebook online once to download it.',{status:503,headers:{'Content-Type':'text/plain'}})}
  const hit=await cache.match(canonicalUrl);if(hit)return hit;
  try{const r=await clean(await fetch(req));if(OFFLINE_FILE_SET.has(canonicalUrl))try{await cache.put(canonicalUrl,r.clone())}catch{}return r}catch{return new Response('Not yet downloaded',{status:503})}
 })());
});
let downloading=null;
self.addEventListener('message',e=>{const port=e.ports[0];if(!port)return;
 const post=x=>{try{port.postMessage(x)}catch{}};
 if(e.data?.type==='STATUS'){e.waitUntil((async()=>{const cache=await caches.open(CACHE),keys=new Set((await cache.keys()).map(r=>r.url));const done=OFFLINE_FILES.filter(x=>keys.has(url(x))).length;post({version:'10',done,total:OFFLINE_FILES.length,complete:done===OFFLINE_FILES.length})})());return}
 if(e.data?.type!=='DOWNLOAD')return;
 e.waitUntil((async()=>{if(downloading){post({error:'A download is already running. Check status shortly.'});return}
  downloading=(async()=>{const cache=await caches.open(CACHE),keys=new Set((await cache.keys()).map(r=>r.url)),missing=OFFLINE_FILES.filter(x=>!keys.has(url(x)));let done=OFFLINE_FILES.length-missing.length,index=0,err=null;post({done,total:OFFLINE_FILES.length});
   await Promise.all(Array.from({length:6},async()=>{while(index<missing.length&&!err){const x=missing[index++];try{await getFile(x,cache);done++;if(done%12===0||done===OFFLINE_FILES.length)post({done,total:OFFLINE_FILES.length})}catch(e){err=x+': '+e.message}}}));
   if(err){post({error:err,done,total:OFFLINE_FILES.length});return}await cache.put(MARK,new Response('complete'));post({done,total:OFFLINE_FILES.length,complete:true})
  })();try{await downloading}catch(err){post({error:err.message})}finally{downloading=null}
 })())
});
