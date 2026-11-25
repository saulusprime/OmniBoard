// Vista 3D del Filetto 3D (tris 4×4×4): uno strato VISIVO sopra la griglia HTML.
//
// La griglia di bottoni di play.html resta la fonte di verità per interazione e
// accessibilità (tastiera, screen reader, controlli di legalità): questa vista
// la RISPECCHIA. Legge lo stato che la pagina pubblica in window.OmniBoard,
// ascolta l'evento "omniboard:board" a ogni ridisegno e, quando si clicca una
// cella nella scena, PREME il bottone corrispondente — stessa mossa, stessi
// controlli. Nessuno stato di gioco proprio: se il modulo non si carica o il
// browser non ha WebGL, resta semplicemente la vista a piani.
//
// Scena disegnata solo quando serve (cambio di stato, rotazione, animazione):
// una partita è ferma quasi sempre, niente ciclo continuo che consuma batteria.

import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

const SIZE = 4;
const MID = (SIZE - 1) / 2;
const STEP = 1; // passo fra le celle di un livello
// Distanza fra i livelli: abbastanza ampia perché, nella vista dall'alto
// inclinata, un livello non si sovrapponga alle righe di quello sotto.
const LEVEL_GAP = 1.55;
const COLOR = {
  x: 0xe8eaed, // gli stessi colori della vista a piani (.cell.x / .cell.o)
  o: 0xd9a441,
  plate: 0x5d7fa6,
  grid: 0xa9bed6,
  post: 0x7f93a8,
  peg: 0x3a4756,
  last: 0x7fc8ff,
  focus: 0xd9a441,
  win: 0xffffff,
  label: "#9aa4af",
};
const PREF_KEY = "omniboard.view3d";

// ----- Geometria del cubo (la stessa di engine/tictactoe3d/geometry.py) -----
// Indice di cella = posizione nella griglia 8×8 a quadranti (un livello per
// quadrante: L1 in alto a sinistra, L2 in alto a destra, L3 e L4 sotto).
export function coords(i) {
  const gr = Math.floor(i / 8);
  const gc = i % 8;
  return [Math.floor(gr / 4) * 2 + Math.floor(gc / 4), gr % 4, gc % 4];
}

export function cellIndex(z, r, c) {
  return (Math.floor(z / 2) * 4 + r) * 8 + (z % 2) * 4 + c;
}

function buildLines() {
  const lines = [];
  const seen = new Set();
  for (const dz of [-1, 0, 1]) {
    for (const dr of [-1, 0, 1]) {
      for (const dc of [-1, 0, 1]) {
        const d = [dz, dr, dc];
        const first = d.find((v) => v !== 0);
        if (first === undefined || first < 0) continue; // direzioni canoniche
        for (let z = 0; z < SIZE; z++) {
          for (let r = 0; r < SIZE; r++) {
            for (let c = 0; c < SIZE; c++) {
              const pts = [0, 1, 2, 3].map((k) => [z + k * dz, r + k * dr, c + k * dc]);
              if (!pts.every((p) => p.every((a) => a >= 0 && a < SIZE))) continue;
              const line = pts.map((p) => cellIndex(...p));
              const key = [...line].sort((a, b) => a - b).join(",");
              if (!seen.has(key)) { seen.add(key); lines.push(line); }
            }
          }
        }
      }
    }
  }
  return lines;
}

export const LINES = buildLines(); // 76

function winningLine(board) {
  for (const line of LINES) {
    const v = board[line[0]];
    if (v && line.every((i) => board[i] === v)) return line;
  }
  return null;
}

function cellPos(i, lift = 0) {
  const [z, r, c] = coords(i);
  return new THREE.Vector3((c - MID) * STEP, z * LEVEL_GAP + lift, (r - MID) * STEP);
}

// ----- Pezzi: X = croce di due barre, O = anello (forme diverse, non solo colori) -----
const GEO = {
  bar: new THREE.CapsuleGeometry(0.1, 0.56, 6, 12),
  ring: new THREE.TorusGeometry(0.27, 0.09, 16, 40),
};
const LIFT = { X: 0.11, O: 0.1 }; // altezza del centro del pezzo sopra la lastra

function pieceMaterial(side, ghost) {
  const solid = side === "X"
    ? { color: COLOR.x, roughness: 0.35, metalness: 0.05 }
    : { color: COLOR.o, roughness: 0.3, metalness: 0.35 };
  return new THREE.MeshStandardMaterial(
    ghost ? { ...solid, transparent: true, opacity: 0.4, depthWrite: false } : solid
  );
}

const MAT = {
  X: pieceMaterial("X", false),
  O: pieceMaterial("O", false),
  ghostX: pieceMaterial("X", true),
  ghostO: pieceMaterial("O", true),
};

function makePiece(side, material) {
  const group = new THREE.Group();
  if (side === "X") {
    for (const angle of [Math.PI / 4, -Math.PI / 4]) {
      const bar = new THREE.Mesh(GEO.bar, material);
      bar.rotation.z = Math.PI / 2; // distesa sulla lastra
      const holder = new THREE.Group();
      holder.rotation.y = angle;
      holder.add(bar);
      group.add(holder);
    }
  } else {
    const ring = new THREE.Mesh(GEO.ring, material);
    ring.rotation.x = Math.PI / 2;
    group.add(ring);
  }
  return group;
}

function textSprite(text, height = 0.36) {
  const canvas = document.createElement("canvas");
  canvas.width = 128;
  canvas.height = 64;
  const g = canvas.getContext("2d");
  g.font = "600 40px system-ui, sans-serif";
  g.fillStyle = COLOR.label;
  g.textAlign = "center";
  g.textBaseline = "middle";
  g.fillText(text, 64, 34);
  const tex = new THREE.CanvasTexture(canvas);
  tex.colorSpace = THREE.SRGBColorSpace;
  const sprite = new THREE.Sprite(
    new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false })
  );
  sprite.scale.set(height * 2, height, 1);
  return sprite;
}

function flatRing(inner, outer, color) {
  const mesh = new THREE.Mesh(
    new THREE.RingGeometry(inner, outer, 40),
    new THREE.MeshBasicMaterial({ color, side: THREE.DoubleSide, transparent: true, opacity: 0.95 })
  );
  mesh.rotation.x = -Math.PI / 2;
  mesh.visible = false;
  return mesh;
}

// ----- Struttura: quattro lastre di vetro, griglie, pioli e montanti -----
function buildStand(scene) {
  const half = (SIZE * STEP) / 2 + 0.15;
  const plateGeo = new THREE.BoxGeometry(half * 2, 0.04, half * 2);
  const plateMat = new THREE.MeshStandardMaterial({
    color: COLOR.plate, transparent: true, opacity: 0.18, roughness: 0.5, depthWrite: false,
  });
  const gridMat = new THREE.LineBasicMaterial({ color: COLOR.grid, transparent: true, opacity: 0.55 });
  const pegGeo = new THREE.CylinderGeometry(0.06, 0.06, 0.03, 12);
  const pegMat = new THREE.MeshStandardMaterial({ color: COLOR.peg, roughness: 0.8 });
  const edge = (SIZE * STEP) / 2;
  for (let z = 0; z < SIZE; z++) {
    const y = z * LEVEL_GAP;
    const plate = new THREE.Mesh(plateGeo, plateMat);
    plate.position.y = y - 0.025;
    scene.add(plate);
    const pts = [];
    for (let k = 0; k <= SIZE; k++) {
      const t = -edge + k * STEP;
      pts.push(-edge, y + 0.002, t, edge, y + 0.002, t); // linee lungo x
      pts.push(t, y + 0.002, -edge, t, y + 0.002, edge); // linee lungo z
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.Float32BufferAttribute(pts, 3));
    scene.add(new THREE.LineSegments(geo, gridMat));
    for (let r = 0; r < SIZE; r++) {
      for (let c = 0; c < SIZE; c++) {
        const peg = new THREE.Mesh(pegGeo, pegMat);
        peg.position.copy(cellPos(cellIndex(z, r, c), 0.015));
        scene.add(peg);
      }
    }
    // Etichetta a metà del bordo destro della SUA lastra: sugli angoli la
    // prospettiva la faceva sembrare del piano sotto.
    const tag = textSprite("L" + (z + 1));
    tag.position.set(edge + 0.62, y + 0.05, 0);
    scene.add(tag);
  }
  const postGeo = new THREE.CylinderGeometry(0.035, 0.035, (SIZE - 1) * LEVEL_GAP + 0.3, 10);
  const postMat = new THREE.MeshStandardMaterial({ color: COLOR.post, roughness: 0.4, metalness: 0.5 });
  for (const sx of [-1, 1]) {
    for (const sz of [-1, 1]) {
      const post = new THREE.Mesh(postGeo, postMat);
      post.position.set(sx * half, ((SIZE - 1) * LEVEL_GAP) / 2, sz * half);
      scene.add(post);
    }
  }
  // Coordinate sul livello più basso, come nella vista a piani (a-d, righe 1-4).
  for (let c = 0; c < SIZE; c++) {
    const s = textSprite("abcd"[c]);
    s.position.set((c - MID) * STEP, -0.05, edge + 0.45);
    scene.add(s);
  }
  for (let r = 0; r < SIZE; r++) {
    const s = textSprite(String(r + 1));
    s.position.set(-edge - 0.45, -0.05, (r - MID) * STEP);
    scene.add(s);
  }
  scene.add(new THREE.HemisphereLight(0xdde6f0, 0x1b232d, 1.6));
  const sun = new THREE.DirectionalLight(0xffffff, 2.2);
  sun.position.set(4, 9, 6);
  scene.add(sun);
}

function rodBetween(a, b) {
  const dir = new THREE.Vector3().subVectors(b, a);
  const rod = new THREE.Mesh(
    new THREE.CylinderGeometry(0.045, 0.045, dir.length() + 0.5, 12),
    new THREE.MeshBasicMaterial({ color: COLOR.win, transparent: true, opacity: 0.85 })
  );
  rod.position.addVectors(a, b).multiplyScalar(0.5);
  rod.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir.normalize());
  return rod;
}

const easeOut = (t) => 1 - Math.pow(1 - t, 3);

export function mountFiletto3D() {
  const ob = window.OmniBoard;
  const host = document.getElementById("board3d");
  const btn = document.getElementById("btn-3d");
  const area = document.getElementById("boardarea");
  const help = document.getElementById("board3d-help");
  if (!ob || !host || !btn || !area) return;

  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  } catch (e) {
    return; // niente WebGL: resta la vista a piani (il bottone 3D non compare)
  }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  const canvas = renderer.domElement;
  canvas.setAttribute("aria-hidden", "true"); // le informazioni le dà la griglia HTML
  host.appendChild(canvas);

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(38, 1, 0.1, 100);
  // Inquadratura iniziale: dall'alto a destra, abbastanza lontano da tenere in
  // vista anche le coordinate del livello più basso.
  const target = new THREE.Vector3(0, ((SIZE - 1) * LEVEL_GAP) / 2 - 0.25, 0);
  const home = new THREE.Vector3(3.4, target.y + 5.4, 9.9);
  camera.position.copy(home);
  const controls = new OrbitControls(camera, canvas);
  controls.target.copy(target);
  controls.enablePan = false;
  controls.minDistance = 6;
  controls.maxDistance = 20;
  controls.maxPolarAngle = Math.PI * 0.62; // poco sotto l'orizzonte: le lastre restano leggibili
  controls.update();

  buildStand(scene);
  const pieceLayer = new THREE.Group();
  scene.add(pieceLayer);
  const lastRing = flatRing(0.38, 0.45, COLOR.last);
  const focusRing = flatRing(0.4, 0.5, COLOR.focus);
  scene.add(lastRing, focusRing);
  let ghost = null;
  let winRod = null;

  // Bersagli per il clic: sfere invisibili sulle 64 celle, FUORI dalla scena
  // disegnata (nessun costo di rendering, solo raycasting).
  const pickRoot = new THREE.Group();
  const pickGeo = new THREE.SphereGeometry(0.34, 12, 8);
  for (let i = 0; i < 64; i++) {
    const m = new THREE.Mesh(pickGeo);
    m.position.copy(cellPos(i, 0.1));
    m.userData.index = i;
    pickRoot.add(m);
  }
  pickRoot.updateMatrixWorld(true);

  // ----- Disegno su richiesta + animazioni brevi -----
  const tweens = new Set();
  let raf = 0;
  function frame(now) {
    raf = 0;
    for (const tw of [...tweens]) {
      const t = Math.min(1, (now - tw.start) / tw.ms);
      tw.obj.position.y = tw.from + (tw.to - tw.from) * easeOut(t);
      if (t >= 1) tweens.delete(tw);
    }
    renderer.render(scene, camera);
    if (tweens.size) raf = requestAnimationFrame(frame);
  }
  function requestRender() {
    if (!raf && !host.hidden) raf = requestAnimationFrame(frame);
  }
  controls.addEventListener("change", requestRender);

  function resize() {
    const w = host.clientWidth;
    if (!w) return;
    const h = Math.round(w * 0.95);
    renderer.setSize(w, h);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    requestRender();
  }
  new ResizeObserver(resize).observe(host);

  // ----- Rispecchiamento dello stato pubblicato da play.html -----
  const pieces = new Array(64).fill(null); // { side, obj }
  let snap = null;
  let firstSync = true;

  function placePiece(i, side, animate) {
    const obj = makePiece(side, MAT[side]);
    const pos = cellPos(i, LIFT[side]);
    obj.position.copy(pos);
    pieceLayer.add(obj);
    pieces[i] = { side, obj };
    if (animate && !reduceMotion && (ob.animMs || 0) > 0) {
      obj.position.y = pos.y + 1.2;
      tweens.add({ obj, from: pos.y + 1.2, to: pos.y, start: performance.now(), ms: Math.max(120, ob.animMs * 1.4) });
    }
  }

  function sync(next) {
    snap = next;
    const board = next.board;
    const changed = [];
    for (let i = 0; i < 64; i++) {
      const want = board[i] || null;
      const have = pieces[i] ? pieces[i].side : null;
      if (want === have) continue;
      if (pieces[i]) { pieceLayer.remove(pieces[i].obj); pieces[i] = null; }
      if (want) changed.push(i);
    }
    // Una sola pedina nuova durante il gioco = una mossa: cade dall'alto.
    // Salti di moviola o risincronizzazioni: comparsa immediata.
    const animate = !firstSync && changed.length === 1;
    for (const i of changed) placePiece(i, board[i], animate);
    firstSync = false;

    const last = next.lastId !== null && next.lastId !== undefined && /^\d+$/.test(next.lastId)
      ? Number(next.lastId) : null;
    lastRing.visible = last !== null && !!board[last];
    if (lastRing.visible) lastRing.position.copy(cellPos(last, 0.006));

    if (winRod) { scene.remove(winRod); winRod = null; }
    const line = winningLine(board);
    if (line) {
      winRod = rodBetween(cellPos(line[0], 0.1), cellPos(line[3], 0.1));
      scene.add(winRod);
    }
    setHover(hoverIndex);
    requestRender();
  }

  // ----- Anteprima al passaggio del puntatore -----
  let hoverIndex = null;
  function playable(i) {
    return i !== null && snap && snap.myTurn && !snap.board[i] && snap.legal.includes(i);
  }
  function setHover(i) {
    hoverIndex = i;
    if (ghost) { scene.remove(ghost); ghost = null; }
    canvas.style.cursor = playable(i) ? "pointer" : "";
    if (playable(i)) {
      const side = snap.current === "o" ? "O" : "X";
      ghost = makePiece(side, side === "X" ? MAT.ghostX : MAT.ghostO);
      ghost.position.copy(cellPos(i, LIFT[side]));
      scene.add(ghost);
    }
    requestRender();
  }

  // ----- Puntamento: un clic (non un trascinamento) preme il bottone della cella -----
  const raycaster = new THREE.Raycaster();
  const ndc = new THREE.Vector2();
  function pickAt(ev) {
    const rect = canvas.getBoundingClientRect();
    ndc.set(((ev.clientX - rect.left) / rect.width) * 2 - 1,
            -((ev.clientY - rect.top) / rect.height) * 2 + 1);
    raycaster.setFromCamera(ndc, camera);
    const hit = raycaster.intersectObjects(pickRoot.children, false)[0];
    return hit ? hit.object.userData.index : null;
  }
  let down = null;
  canvas.addEventListener("pointerdown", (ev) => {
    down = { x: ev.clientX, y: ev.clientY, t: performance.now() };
  });
  canvas.addEventListener("pointerup", (ev) => {
    if (!down) return;
    const moved = Math.hypot(ev.clientX - down.x, ev.clientY - down.y);
    const quick = performance.now() - down.t < 600;
    down = null;
    if (moved > 6 || !quick) return; // era una rotazione della vista
    const i = pickAt(ev);
    if (i === null) return;
    const cell = document.getElementById("grid")?.children[i];
    if (cell) cell.click(); // stesso gestore (e stessi controlli) della vista a piani
  });
  canvas.addEventListener("pointermove", (ev) => {
    if (ev.buttons) return;
    const i = pickAt(ev);
    if (i !== hoverIndex) setHover(i);
  });
  canvas.addEventListener("pointerleave", () => setHover(null));

  // ----- Tastiera: il fuoco resta sui bottoni (nascosti alla vista), qui si vede -----
  const grid = document.getElementById("grid");
  if (grid) {
    grid.addEventListener("focusin", (ev) => {
      const bi = ev.target && ev.target.dataset ? ev.target.dataset.bi : undefined;
      if (bi === undefined) return;
      focusRing.position.copy(cellPos(Number(bi), 0.008));
      focusRing.visible = true;
      requestRender();
    });
    grid.addEventListener("focusout", (ev) => {
      if (grid.contains(ev.relatedTarget)) return;
      focusRing.visible = false;
      requestRender();
    });
  }

  window.addEventListener("omniboard:board", (ev) => sync(ev.detail));
  if (ob.snapshot) sync(ob.snapshot);

  // ----- Interruttore vista 3D / vista a piani (preferenza del browser) -----
  function readPref() {
    try { return localStorage.getItem(PREF_KEY); } catch (e) { return null; }
  }
  function writePref(on) {
    try { localStorage.setItem(PREF_KEY, on ? "1" : "0"); } catch (e) { /* storage negato */ }
  }
  function apply(on) {
    host.hidden = !on;
    if (help) help.hidden = !on;
    // La griglia resta nell'albero di accessibilità e riceve il fuoco: la si
    // nasconde solo alla VISTA (classe vh), mai con display:none.
    area.classList.toggle("vh", on);
    btn.setAttribute("aria-pressed", on ? "true" : "false");
    if (on) { resize(); requestRender(); }
  }
  btn.hidden = false;
  btn.addEventListener("click", () => {
    const on = btn.getAttribute("aria-pressed") !== "true";
    writePref(on);
    apply(on);
  });
  apply(readPref() !== "0"); // 3D di default per questo gioco
}
