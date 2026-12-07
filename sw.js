/* Conv;ERT service worker: offline app shell + cross-origin isolation (multi-threaded WASM for CPU mode).
   AI models are NOT handled here: the app keeps them in IndexedDB. */
const V='cvert-v2';
const ORT='https://cdn.jsdelivr.net/npm/onnxruntime-web@1.20.1/dist/';
const PRE=[ORT+'ort.webgpu.min.js',ORT+'ort-wasm-simd-threaded.jsep.mjs',ORT+'ort-wasm-simd-threaded.jsep.wasm']; /* AI runtime: ready offline and instant on first use */
const SKIP=/(^|\.)(lrclib\.net|genius\.com|huggingface\.co|hf\.co)$/;      /* live lookups and model downloads are never touched here */
const KEEP=/(^|\.)(cdn\.jsdelivr\.net|fonts\.googleapis\.com|fonts\.gstatic\.com|cdnjs\.cloudflare\.com|unpkg\.com)$/;
const MODEL=/\.(onnx|ort|safetensors|bin)$/i;   /* big model files: no copy in Cache Storage, no background re-download */
const MAXC=25e6;                                 /* never copy a response bigger than this into the cache */
/* COOP + COEP make the page cross-origin isolated, which unlocks SharedArrayBuffer and multi-threaded WASM.
   "credentialless" keeps CDN scripts and fonts working without extra headers. */
const iso=res=>{if(!res||res.type=='opaque'||res.type=='error'||!res.status)return res;const h=new Headers(res.headers);h.set('Cross-Origin-Opener-Policy','same-origin');h.set('Cross-Origin-Embedder-Policy','credentialless');return new Response(res.body,{status:res.status,statusText:res.statusText,headers:h})};
const put=async(req,res)=>{if(res&&(res.ok||res.type=='opaque')){const len=+(res.headers&&res.headers.get('content-length'))||0;if(len<MAXC){const c=await caches.open(V);c.put(req,res.clone())}}return res};
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil((async()=>{const c=await caches.open(V);await Promise.allSettled(PRE.map(async u=>{if(await c.match(u))return;const r=await fetch(u,{mode:'cors'});if(r.ok)await c.put(u,r)}))})())});
/* only old app-shell caches are removed; model data is never touched */
self.addEventListener('activate',e=>{e.waitUntil((async()=>{for(const k of await caches.keys())if(k!=V&&/^cvert-v\d+$/.test(k))await caches.delete(k);await self.clients.claim()})())});
self.addEventListener('message',e=>{const d=e.data||{};if(d.type=='cache'&&d.url)e.waitUntil(fetch(d.url,{cache:'reload'}).then(r=>put(d.url,r)).then(()=>e.source&&e.source.postMessage({type:'cached'})).catch(()=>{}))});
/* page loads: network first, but fall back to the saved copy after 2.5 s so a weak connection never blocks opening the app */
const nav=async(e,r,u)=>{
 const key=u.origin+u.pathname,net=fetch(r).then(res=>put(key,res)),hit=async()=>(await caches.match(key,{ignoreSearch:true}))||(await caches.match('./'));
 e.waitUntil(net.catch(()=>{}));
 try{const c=await hit();if(!c)return iso(await net);const res=await Promise.race([net,new Promise(ok=>setTimeout(ok,2500))]);return iso(res||c)}
 catch(err){const c=await hit();return c?iso(c):Response.error()}};
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);
 if(r.method!='GET'||r.headers.has('range')||!/^https?:$/.test(u.protocol))return;
 if(SKIP.test(u.hostname)||MODEL.test(u.pathname))return;
 const same=u.origin==location.origin;
 if(r.mode=='navigate'){e.respondWith(nav(e,r,u));return}
 if(same||KEEP.test(u.hostname)){e.respondWith((async()=>{
  const hit=await caches.match(r),net=fetch(r).then(res=>put(r,res)).catch(()=>null);
  if(hit){e.waitUntil(net);return same?iso(hit):hit}
  const n=await net;return n?(same?iso(n):n):Response.error()})())}});
