// App shell cache. Data from Apps Script is never cached here; the page keeps
// the last good copy in localStorage for offline viewing.
const CACHE = 'fitness-tracker-v32';
const SHELL = ['./', './index.html', './manifest.json', './icon-192.png', './icon-512.png'];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

// Open instantly from the phone's copy and refresh it in the background (the new version shows on the next open).
// Fonts and the hero photo are kept on the phone too, so they do not wait for other sites.
const EXT = ['fonts.googleapis.com', 'fonts.gstatic.com', 'images.unsplash.com'];
self.addEventListener('fetch', (e) => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET') return;
  const ext = EXT.includes(url.hostname);
  if (url.origin !== self.location.origin && !ext) return;
  e.respondWith(caches.open(CACHE).then((c) => c.match(e.request, { ignoreSearch: false }).then((hit) => {
    const net = fetch(e.request).then((res) => { if (res && (res.ok || res.type === 'opaque')) c.put(e.request, res.clone()); return res; }).catch(() => hit || (url.origin === self.location.origin ? c.match('./index.html') : Response.error()));
    return hit || net;
  })));
});
