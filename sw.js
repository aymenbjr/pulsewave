// Pulsewave's service worker: it lets the app install like an app and open without a connection.
// It always asks the network first, so a new version shows straight away; the saved copy is used only offline.
// It touches nothing but the app's own files: music, covers, lyrics and the services it talks to go straight past it.
const CACHE = 'pulsewave-v1';
const SHELL = ['./', './manifest.webmanifest', './icons/icon-192.png', './icons/icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== self.location.origin) return;
  e.respondWith(fetch(req).then(res => {
    // keep a copy of plain app files only: never a page address with a query (Spotify's sign-in code arrives that way)
    if (res.ok && res.type === 'basic' && !url.search) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
    return res;
  }).catch(() => caches.match(req, { ignoreSearch: true }).then(hit => hit || caches.match('./'))));
});
