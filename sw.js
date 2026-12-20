/* Mi dinero — funciona sin internet.
   La app se guarda en el teléfono al abrirla con conexión; las actualizaciones
   llegan solas la siguiente vez que se abre con internet. */
const VERSION = 'mi-dinero-v1';
const FUENTES = 'mi-dinero-fuentes';
const APP = [
  './', './index.html', './manifest.webmanifest',
  './icons/icon.svg', './icons/favicon-32.png', './icons/apple-touch-icon.png',
  './icons/icon-192.png', './icons/icon-512.png', './icons/icon-maskable-512.png'
];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(APP)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(ks => Promise.all(ks.filter(k => k !== VERSION && k !== FUENTES).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);

  // Letras de Google: se guardan la primera vez y después salen del teléfono.
  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {
    e.respondWith(
      caches.open(FUENTES).then(c => c.match(req).then(hit => hit || fetch(req).then(res => {
        if (res.ok) c.put(req, res.clone());
        return res;
      })))
    );
    return;
  }

  if (url.origin !== location.origin) return;

  // Archivos de la app: responde al instante con lo guardado y actualiza por detrás.
  const key = req.mode === 'navigate' ? './index.html' : req;
  e.respondWith(
    caches.open(VERSION).then(c => c.match(key, { ignoreSearch: true }).then(hit => {
      const red = fetch(req).then(res => {
        if (res.ok) c.put(key, res.clone());
        return res;
      }).catch(() => hit);
      if (hit) { e.waitUntil(red); return hit; }
      return red;
    }))
  );
});
