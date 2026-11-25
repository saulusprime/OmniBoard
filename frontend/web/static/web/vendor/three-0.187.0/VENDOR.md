# three.js 0.187.0 (vendorizzato)

- Fonte: pacchetto npm `three@0.187.0` (pubblicato il 2026-10-30), tarball
  `https://registry.npmjs.org/three/-/three-0.187.0.tgz`, integrità verificata:
  `sha512-Qiu7R+Cmh8CstZsY1uJOSWnVlfo7ZtNLV7mF8Jltk3LB3AtDu9cRZlcnRKkAk8Y4z6KKw35z7Y7Urd7jWY8etA==`.
- File copiati SENZA modifiche: `build/three.module.js`, `build/three.core.js`
  (il primo importa il secondo con percorso relativo),
  `examples/jsm/controls/OrbitControls.js` → `addons/controls/` e `LICENSE` (MIT).
- Il pacchetto npm non contiene più build minificate: questi sono i sorgenti
  ufficiali (~2,1 MB, ~420 KB con gzip). Si caricano SOLO nelle pagine con vista
  3D, via import map (`three` → `three.module.js`, `three/addons/` → `addons/`).
- Aggiornare: scaricare la nuova versione, verificare l'integrità con l'hash del
  registro npm, copiare gli stessi file in una cartella `three-<versione>` e
  aggiornare l'import map nei template.
