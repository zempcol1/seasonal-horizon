// Opens the page from a saved copy, so nobody looks at a blank screen while the
// server wakes up. A fresh copy is fetched behind it for the next visit. The
// message always comes from the server: if it says that the page is out of date,
// app.js throws the copy away and reloads.
const CACHE = 'seasonal-horizon';

self.addEventListener('install', event => {
    self.skipWaiting();
    event.waitUntil(fetch('/').then(save));
});

self.addEventListener('fetch', event => {
    const { request } = event;
    const { origin, pathname } = new URL(request.url);
    if (request.method !== 'GET' || origin !== location.origin) return;

    if (pathname === '/') {
        const fresh = fetch(request);
        event.waitUntil(fresh.then(page => save(page.clone())).catch(() => {}));
        event.respondWith(caches.match('/').then(copy => copy || fresh));
    } else if (pathname.startsWith('/static/')) {
        event.respondWith(caches.match(request).then(copy => copy || fetch(request)));
    }
});

// The page only counts together with the files it links to.
async function save(page) {
    if (!page.ok) throw new Error(`HTTP ${page.status}`);
    const files = [...new Set((await page.clone().text()).match(/\/static\/[^"]+/g))];
    const cache = await caches.open(CACHE);
    await cache.addAll(files);
    await cache.put('/', page);

    // The version is part of a file's address, so older ones stay behind.
    const current = ['/', ...files].map(path => new URL(path, location).href);
    for (const { url } of await cache.keys()) {
        if (!current.includes(url)) await cache.delete(url);
    }
}
