const C='sales-laptop-v366-1';
const ASSETS=['.','index.html','manifest.webmanifest','icon-192.png','css/fonts.css','js/xlsx.full.min.js','ctv/hakuhodo.xlsx.b64','ctv/hcm10.0.b64','ctv/hcm10.1.b64','ctv/hcm10.2.b64','ctv/hcm10.3.b64','ctv/hcm10.4.b64','ctv/hcm10.5.b64'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(ASSETS)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request)))});
