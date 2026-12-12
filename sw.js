const CACHE_NAME = 'adrift-notes-v2';

const CORE_ASSETS = [
  './',
  './index.html',
  './styles.css',
  './app.js',
  './manifest.webmanifest',
  './icon.svg',
  './data/index.json'
];

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_NAME);
    await cache.addAll(CORE_ASSETS);

    try {
      const indexRes = await fetch('./data/index.json', { cache: 'no-cache' });
      if (indexRes.ok) {
        const indexData = await indexRes.clone().json();
        await cache.put('./data/index.json', indexRes);
        const destUrls = (indexData.destinations || []).map(
          (d) => `./data/${encodeURIComponent(d.slug)}.json`
        );
        if (destUrls.length > 0) {
          await cache.addAll(destUrls);
        }
      }
    } catch (err) {
      // Core assets are already cached; destination files will cache on first visit if install was offline.
    }

    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(
      keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))
    );
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;

  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  // Cache-first with background refresh (stale-while-revalidate) so offline reading is instant.
  event.respondWith((async () => {
    const cache = await caches.open(CACHE_NAME);
    const cached = await cache.match(req, { ignoreSearch: true });

    const networkPromise = fetch(req)
      .then((res) => {
        if (res && res.ok) {
          cache.put(req, res.clone());
        }
        return res;
      })
      .catch(() => null);

    if (cached) {
      event.waitUntil(networkPromise);
      return cached;
    }

    const networkRes = await networkPromise;
    if (networkRes) return networkRes;

    // Fallback to app shell for navigation requests while offline
    if (req.mode === 'navigate') {
      const shell = await cache.match('./index.html');
      if (shell) return shell;
    }

    return new Response('Offline', { status: 503, statusText: 'Offline' });
  })());
});
