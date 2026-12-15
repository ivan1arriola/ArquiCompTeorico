const CACHE_NAME = 'arqui-comp-static-v2';
const SCOPE_URL = new URL('./', self.location.href);
const MANIFEST_URL = new URL('./precache-manifest.json', SCOPE_URL);

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_NAME);
    try {
      const response = await fetch(MANIFEST_URL);
      if (!response.ok) throw new Error(`Precache manifest: ${response.status}`);
      const paths = await response.json();
      await cache.addAll(paths.map((path) => new URL(path, SCOPE_URL).href));
    } catch (error) {
      console.warn('La precarga sin conexión quedó incompleta:', error);
      await cache.add(new URL('./index.html', SCOPE_URL));
    }
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const names = await caches.keys();
    await Promise.all(names.filter((name) => name.startsWith('arqui-comp-') && name !== CACHE_NAME).map((name) => caches.delete(name)));
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (event) => {
  const request = event.request;
  if (request.method !== 'GET' || new URL(request.url).origin !== self.location.origin) return;
  event.respondWith((async () => {
    // Red primero (siempre la versión nueva); la caché solo sirve sin conexión.
    try {
      const response = await fetch(request, { cache: 'no-cache' });
      if (response.ok && response.type === 'basic') {
        const cache = await caches.open(CACHE_NAME);
        cache.put(request, response.clone());
      }
      return response;
    } catch {
      const cached = await caches.match(request);
      if (cached) return cached;
      if (request.mode === 'navigate') return caches.match(new URL('./index.html', SCOPE_URL));
      throw new Error('Este recurso no está disponible sin conexión.');
    }
  })());
});
