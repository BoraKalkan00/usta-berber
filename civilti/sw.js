// ağ öncelikli: internet varsa hep yeni sürüm, yoksa son indirilen
const C='civilti-1';self.addEventListener('install',()=>self.skipWaiting());self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!='GET'||u.origin!=location.origin)return;const k=u.origin+u.pathname;e.respondWith(fetch(e.request).then(r=>{if(r.ok){const c=r.clone();e.waitUntil(caches.open(C).then(q=>q.put(k,c)))}return r}).catch(()=>caches.open(C).then(q=>q.match(k)).then(r=>r||Response.error())))});
