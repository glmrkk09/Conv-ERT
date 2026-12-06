/* Conv;ERT service worker: makes the app open and work offline (GitHub Pages friendly). */
const V='cvert-v1';
const SKIP=/(^|\.)(lrclib\.net|genius\.com|huggingface\.co|hf\.co)$/;      /* live lookups and model files are never cached here */
const KEEP=/(^|\.)(cdn\.jsdelivr\.net|fonts\.googleapis\.com|fonts\.gstatic\.com|cdnjs\.cloudflare\.com|unpkg\.com)$/;
const put=async(req,res)=>{if(res&&(res.ok||res.type=='opaque')){const c=await caches.open(V);c.put(req,res.clone())}return res};
self.addEventListener('install',e=>{e.waitUntil((async()=>{self.skipWaiting()})())});
self.addEventListener('activate',e=>{e.waitUntil((async()=>{for(const k of await caches.keys())if(k!=V&&k.startsWith('cvert-'))await caches.delete(k);await self.clients.claim()})())});
self.addEventListener('message',e=>{const d=e.data||{};if(d.type=='cache'&&d.url)e.waitUntil(fetch(d.url,{cache:'reload'}).then(r=>put(d.url,r)).then(()=>e.source&&e.source.postMessage({type:'cached'})).catch(()=>{}))});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);
 if(r.method!='GET'||r.headers.has('range')||!/^https?:$/.test(u.protocol))return;
 if(SKIP.test(u.hostname))return;
 if(r.mode=='navigate'){e.respondWith(fetch(r).then(res=>put(u.origin+u.pathname,res)).catch(async()=>(await caches.match(u.origin+u.pathname,{ignoreSearch:true}))||(await caches.match('./'))||Response.error()));return}
 if(u.origin==location.origin||KEEP.test(u.hostname)){e.respondWith((async()=>{const hit=await caches.match(r);const net=fetch(r).then(res=>put(r,res)).catch(()=>null);return hit||(await net)||Response.error()})())}});
