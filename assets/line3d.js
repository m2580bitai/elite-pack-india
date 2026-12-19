// The 3D packaging line on the homepage. Everything on screen is a pure function of the time `t`,
// so the line can be played, paused, dragged or looped at one station.
import * as T from './vendor/three.module.min.js';

const END = 27;
export const STATIONS = {
  shrink: { range: [1.2, 5.4], x: -9 },
  tape: { range: [5.5, 11.6], x: -3.6 },
  strap: { range: [11.2, 16], x: 2.6 },
  stretch: { range: [17, 25.6], x: 9.6 },
};
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ease = v => v * v * (3 - 2 * v);
const step = (t, a, b) => ease(clamp((t - a) / (b - a)));
const PATH = [[0, -13.2], [5.2, -5.6], [8.2, -5.6], [11, -.6], [12.2, 2.2], [13.2, 2.2], [13.6, 3], [14.8, 3], [17, 5.9]];
const pathX = t => {
  for (let i = 1; i < PATH.length; i++) if (t <= PATH[i][0]) {
    const [a, x] = PATH[i - 1], [b, y] = PATH[i];
    return x + (y - x) * clamp((t - a) / (b - a));
  }
  return PATH.at(-1)[1];
};

export function createLine(host, { onTime, onPick, still }) {
  const renderer = new T.WebGLRenderer({ antialias: true, alpha: true });
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = T.PCFSoftShadowMap;
  host.prepend(renderer.domElement);
  const scene = new T.Scene(), cam = new T.PerspectiveCamera(20, 1, 1, 200);

  const mat = (color, rough = .6, more = {}) => new T.MeshStandardMaterial({ color, roughness: rough, ...more });
  const M = {
    white: mat('#f6f3ef', .45), ink: mat('#2a2421', .55), steel: mat('#b9b6b2', .35, { metalness: .5 }), yellow: mat('#f4b41a', .5),
    kraft: mat('#d9a066', .85), kraftIn: mat('#b98450', .9), wood: mat('#c99a63', .9), tape: mat('#fff1d2', .3), strap: mat('#1d1917', .4),
    glass: mat('#ff9a3c', .3, { transparent: true, opacity: .55, emissive: '#ff7a1a', emissiveIntensity: .5 }),
    water: mat('#8fd0e8', .15), cap: mat('#ffffff', .5),
    film: mat('#ffffff', .08, { transparent: true, opacity: .28, depthWrite: false }),
  };
  const add = (parent, geo, m, x = 0, y = 0, z = 0, shadow = true) => {
    const o = new T.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = shadow; o.receiveShadow = shadow; parent.add(o); return o;
  };
  const box = (p, w, h, d, m, x, y, z, s) => add(p, new T.BoxGeometry(w, h, d), m, x, y, z, s);
  const cyl = (p, r, h, m, x, y, z, axis) => {
    const o = add(p, new T.CylinderGeometry(r, r, h, 36), m, x, y, z);
    if (axis === 'z') o.rotation.x = Math.PI / 2; if (axis === 'x') o.rotation.z = Math.PI / 2; return o;
  };
  // Rounded housing, so machine bodies catch the light on their edges.
  const body = (p, w, h, d, m, x, y, z, r = .1) => {
    const s = new T.Shape(), a = w / 2 - r, b = h / 2 - r;
    s.absarc(a, b, r, 0, Math.PI / 2); s.absarc(-a, b, r, Math.PI / 2, Math.PI); s.absarc(-a, -b, r, Math.PI, Math.PI * 1.5); s.absarc(a, -b, r, Math.PI * 1.5, Math.PI * 2);
    const g = new T.ExtrudeGeometry(s, { depth: d - .08, bevelSize: .04, bevelThickness: .04, bevelSegments: 2, curveSegments: 5 });
    g.translate(0, 0, -(d - .08) / 2); return add(p, g, m, x, y, z);
  };

  scene.add(new T.HemisphereLight('#ffffff', '#d98a80', 1.7));
  const sun = new T.DirectionalLight('#fff4e6', 2.5);
  sun.position.set(-9, 18, 12); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0006; sun.shadow.normalBias = .03;
  Object.assign(sun.shadow.camera, { left: -17, right: 17, top: 12, bottom: -12, near: 1, far: 50 }); scene.add(sun);
  const floor = add(scene, new T.PlaneGeometry(120, 80), new T.ShadowMaterial({ color: '#4a0504', opacity: .42 }));
  floor.rotation.x = -Math.PI / 2; floor.castShadow = false;

  const DECK = 1.5, groups = {};
  for (const k in STATIONS) { const g = new T.Group(); g.position.x = STATIONS[k].x; g.userData.key = k; scene.add(g); groups[k] = g; }

  // Roller conveyor
  for (const z of [-1.12, 1.12]) box(scene, 21.4, .26, .12, M.white, -3.6, DECK - .16, z);
  for (let x = -14; x <= 6.8; x += 3.46) for (const z of [-1.12, 1.12]) box(scene, .16, DECK - .28, .14, M.ink, x, (DECK - .28) / 2, z);
  const rollers = new T.InstancedMesh(new T.CylinderGeometry(.12, .12, 2.16, 14), M.steel, 62), mx = new T.Matrix4().makeRotationX(Math.PI / 2);
  for (let i = 0; i < 62; i++) { mx.setPosition(-14.1 + i * .343, DECK - .12, 0); rollers.setMatrixAt(i, mx); }
  rollers.receiveShadow = true; scene.add(rollers);

  { // Shrink tunnel
    const g = groups.shrink;
    body(g, 3.4, .5, 2.9, M.white, 0, 3.55, 0);
    for (const z of [-1.36, 1.36]) { body(g, 3.4, .5, .18, M.white, 0, 1.72, z, .06); for (const x of [-1.45, 1.45]) box(g, .5, 1.5, .18, M.white, x, 2.6, z); box(g, 2.5, 1.4, .05, M.glass, 0, 2.6, z, false); }
    for (const x of [-1.6, 1.6]) for (let i = 0; i < 9; i++) box(g, .03, 1.3, .22, M.ink, x, 2.68, -1.04 + i * .26);
    for (const x of [-.7, .7]) { cyl(g, .32, .7, M.ink, x, 4.1, 0); cyl(g, .4, .08, M.steel, x, 3.84, 0); }
    body(g, .9, .7, .2, M.ink, 1, 3.75, 1.5, .05); box(g, .5, .3, .02, M.yellow, 1, 3.8, 1.63);
  }
  let roll;
  { // Carton taper, placed right of its group centre so the view also shows the carton folding
    const g = new T.Group(); g.position.x = 1.2; groups.tape.add(g);
    for (const z of [-1.5, 1.5]) { for (const x of [-.75, .75]) box(g, .2, 4, .2, M.ink, x, 2, z); box(g, 2.6, .3, .16, M.yellow, 0, DECK + .5, z * .72); body(g, 1.9, .9, .3, M.white, 0, 1, z * 1.02, .08); }
    body(g, 1.8, .3, 3.3, M.white, 0, 3.9, 0); body(g, .9, .75, .7, M.ink, 0, 3.35, 0);
    roll = cyl(g, .62, .22, M.tape, 0, 4.75, 0, 'z'); cyl(g, .2, .3, M.ink, 0, 4.75, 0, 'z'); box(g, .14, .9, .1, M.ink, 0, 4.4, -.2);
  }
  let reel;
  { // Arch strapper
    const g = groups.strap;
    for (const z of [-1.65, 1.65]) body(g, .55, 2.9, .34, M.white, 0, 2.8, z, .07);
    body(g, .55, .4, 3.64, M.white, 0, 4.3, 0, .07); box(g, .57, .1, 3.2, M.yellow, 0, 4.06, 0);
    body(g, 2.2, 1, 2.6, M.ink, 0, .78, 0); body(g, .5, .36, .12, M.yellow, .55, 1, 1.36, .04);
    reel = new T.Group(); reel.position.set(2, 1.15, 1.75); g.add(reel);
    cyl(reel, .8, .06, M.ink, 0, 0, .2, 'z'); cyl(reel, .8, .06, M.ink, 0, 0, -.2, 'z'); cyl(reel, .6, .34, M.white, 0, 0, 0, 'z');
    for (let i = 0; i < 3; i++) { const b = box(reel, 1.4, .1, .03, M.yellow, 0, 0, .25); b.rotation.z = i * Math.PI / 3; }
    box(g, 1.2, .1, .1, M.ink, 1.5, 1.15, 1.35);
  }
  let carriage, web;
  const film = M.film.clone(); film.opacity = .4;
  const load = new T.Group(), bands = [], PX = STATIONS.stretch.x, W = 1.7, H = 1.3, D = 1.4;
  { // Turntable stretch wrapper
    const g = groups.stretch;
    cyl(g, 2.55, .26, M.ink, 0, .13, 0); const top = cyl(g, 2.45, .1, M.yellow, 0, .31, 0); top.castShadow = false;
    body(g, 1.6, .3, 1.8, M.ink, 0, .15, -3); body(g, .8, 5.6, .7, M.white, 0, 2.95, -3.3); box(g, .2, 4.9, .04, M.ink, 0, 3, -2.93);
    carriage = new T.Group(); g.add(carriage); body(carriage, .9, .9, .45, M.ink, 0, 0, -2.72, .06); cyl(carriage, .2, .8, M.white, .62, 0, -2.6);
    web = box(carriage, .02, .6, 1.5, M.film, .9, 0, -1.9, false); web.rotation.y = .35;
    load.position.y = .36; g.add(load);
    for (const z of [-1.2, 0, 1.2]) box(load, 3.4, .16, .3, M.wood, 0, .09, z);
    for (let i = 0; i < 6; i++) box(load, .42, .08, 2.8, M.wood, -1.48 + i * .592, .21, 0);
    for (const y of [0, 1]) for (const x of [-1, 1]) for (const z of [-1, 1]) if (!(y && x < 0 && z > 0)) {
      const c = new T.Group(); c.position.set(x * W / 2, .26 + y * H, z * D / 2); load.add(c); sealed(c);
    }
    for (let i = 0; i < 12; i++) { const b = box(load, W * 2 + .08, .34, D * 2 + .08, film, 0, .32 + i * .22, 0, false); b.rotation.z = (i % 2 ? 1 : -1) * .012; bands.push(b); }
  }
  function straps(p, x) {
    const g = new T.Group(); g.position.set(x, H / 2, 0); p.add(g);
    for (const s of [-1, 1]) { box(g, .1, .025, D + .05, M.strap, 0, s * (H / 2 + .012), 0); box(g, .1, H + .05, .025, M.strap, 0, 0, s * (D / 2 + .012)); } return g;
  }
  function sealed(p) { box(p, W - .03, H - .02, D - .03, M.kraft, 0, H / 2, 0); box(p, W - .02, .02, .2, M.tape, 0, H, 0); for (const x of [-.4, .4]) straps(p, x); }

  // The carton that folds itself around the bottles
  const carton = new T.Group(), walls = [], flaps = []; scene.add(carton);
  box(carton, W, .03, D, M.kraft, 0, .015, 0);
  for (const [len, off, rot] of [[W, D / 2, 0], [W, D / 2, Math.PI], [D, W / 2, Math.PI / 2], [D, W / 2, -Math.PI / 2]]) {
    const side = new T.Group(), wall = new T.Group(), flap = new T.Group(); side.rotation.y = rot; carton.add(side);
    wall.position.z = off; side.add(wall); box(wall, len - .01, H, .03, M.kraft, 0, H / 2, 0);
    flap.position.y = H; wall.add(flap); box(flap, len - .03, D / 2 - .01, .025, M.kraft, 0, D / 4, 0);
    walls.push(wall); flaps.push({ flap, long: len === W });
  }
  const tape = box(carton, 1, .02, .2, M.tape, 0, H + .03, 0), ends = [-1, 1].map(s => box(carton, .02, .4, .2, M.tape, s * (W / 2 + .025), H - .18, 0));
  const bound = [straps(carton, .4), straps(carton, -.4)];

  const bundle = new T.Group(); scene.add(bundle);
  for (const x of [-.46, 0, .46]) for (const z of [-.23, .23]) { cyl(bundle, .2, .72, M.water, x, .38, z); cyl(bundle, .09, .2, M.water, x, .82, z); cyl(bundle, .11, .12, M.cap, x, .96, z); cyl(bundle, .206, .24, mat('#c4201d'), x, .42, z); }
  const wrapMat = M.film.clone(), wrap = box(bundle, 1.46, 1, .98, wrapMat, 0, .51, 0, false);

  function pose(t) {
    const x = pathX(t), hop = step(t, 17, 18.5), th = step(t, 19, 24.2) * Math.PI * 8, out = 1 - step(t, 25.8, 26.9), size = Math.min(step(t, 0, .8), 1) * out;
    bundle.visible = t < 8.2; bundle.position.set(x, DECK + .03, 0); bundle.scale.setScalar(Math.max(.001, step(t, 0, .6)));
    const sh = clamp((x + 10) / 2); wrap.scale.set(1.22 - sh * .22, 1.1 - sh * .1, 1.22 - sh * .22); wrapMat.opacity = .14 + sh * .22;
    carton.visible = t > 5.5;
    const lx = -W / 2, lz = D / 2, c = Math.cos(th), s = Math.sin(th);
    carton.position.set(T.MathUtils.lerp(x, PX + (lx * c + lz * s) * out, hop), T.MathUtils.lerp(DECK, (.62 + H) * (hop ? out : 1), hop) + Math.sin(hop * Math.PI) * 1.4, T.MathUtils.lerp(0, (-lx * s + lz * c) * out, hop));
    carton.rotation.y = th; carton.scale.setScalar(Math.max(.001, step(t, 5.5, 5.9) * out));
    walls.forEach((w, i) => { w.rotation.x = (1 - step(t, i < 2 ? 6 : 6.3, i < 2 ? 6.7 : 7)) * Math.PI / 2; });
    flaps.forEach(({ flap, long }) => { flap.rotation.x = -step(t, long ? 7.6 : 7.1, long ? 8.2 : 7.6) * (Math.PI / 2 - (long ? 0 : .03)); });
    const f = clamp((x + W / 2 + 2.4) / W); tape.visible = f > 0; tape.scale.x = Math.max(.001, f * W); tape.position.x = W / 2 - f * W / 2; ends[1].visible = f > 0; ends[0].visible = f >= 1;
    bound.forEach((b, i) => { const p = step(t, i ? 13.7 : 12.3, i ? 14.5 : 13.1); b.visible = p > 0; b.scale.set(1, 1.5 - p * .5, 1.5 - p * .5); });
    roll.rotation.y = -f * 5; reel.rotation.z = -(step(t, 12.3, 13.1) + step(t, 13.7, 14.5)) * 3;
    load.rotation.y = th; load.scale.setScalar(Math.max(.001, size));
    const w = step(t, 19, 24.2); carriage.position.y = .95 + w * 2.5; web.visible = t > 19 && t < 24.2;
    bands.forEach((b, i) => { b.visible = t > 19 && w * 12 >= i; });
  }

  const S = { t: still ? 22.5 : 0, playing: !still, focus: null, turn: 0, narrow: false }, look = new T.Vector3(), eye = { d: 0 };
  const want = () => {
    const v = S.narrow ? { x: pathX(S.t), y: 2.1, d: 33 } : { x: -6.9, y: 3.5, d: 51 * Math.max(1, 1.8 / cam.aspect) };
    if (S.focus) { v.x = STATIONS[S.focus].x - (S.narrow ? 0 : .6); v.y = S.narrow ? 2.2 : 2.5; v.d = S.narrow ? 32 : 31; }
    else if (S.narrow && S.t > 17) v.x = PX;
    return v;
  };
  function place(k) {
    const v = want(); if (!eye.d) k = 1;
    look.x += (v.x - look.x) * k; look.y += (v.y - look.y) * k; eye.d += (v.d - eye.d) * k;
    const a = -.42 + S.turn, e = .5; cam.position.set(look.x + Math.sin(a) * Math.cos(e) * eye.d, look.y + Math.sin(e) * eye.d, look.z + Math.cos(a) * Math.cos(e) * eye.d); cam.lookAt(look);
  }
  function draw(k = 1) { pose(S.t); place(k); renderer.render(scene, cam); onTime(S.t / END, S); }
  let raf = 0, last = 0, seen = true;
  function frame(now) {
    const dt = Math.min(.05, (now - last) / 1000); last = now;
    if (S.playing) { S.t += dt * 1.15; const r = S.focus ? STATIONS[S.focus].range : [0, END]; if (S.t > r[1]) S.t = r[0]; }
    draw(still ? 1 : 1 - Math.exp(-dt * 4)); raf = requestAnimationFrame(frame);
  }
  const run = () => { const on = seen && !document.hidden; if (on && !raf) { last = performance.now(); raf = requestAnimationFrame(frame); } if (!on && raf) { cancelAnimationFrame(raf); raf = 0; } };
  const sizeWatch = new ResizeObserver(() => {
    const w = host.clientWidth, h = host.clientHeight; S.narrow = w < 760; renderer.setPixelRatio(Math.min(devicePixelRatio, S.narrow ? 1.75 : 2)); renderer.setSize(w, h); cam.aspect = w / h; cam.updateProjectionMatrix(); draw(1);
  });
  sizeWatch.observe(host);
  const viewWatch = new IntersectionObserver(e => { seen = e.at(-1).isIntersecting; run(); }); viewWatch.observe(host);
  document.addEventListener('visibilitychange', run);

  // Drag to look around; click a machine to zoom in on it.
  const ray = new T.Raycaster(), el = renderer.domElement; let down = null;
  const hit = e => { const r = el.getBoundingClientRect(); ray.setFromCamera(new T.Vector2((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2), cam); let o = ray.intersectObjects(Object.values(groups), true)[0]?.object; while (o && !o.userData.key) o = o.parent; return o?.userData.key; };
  el.addEventListener('pointerdown', e => { down = { x: e.clientX, turn: S.turn, moved: false }; });
  addEventListener('pointermove', e => { if (down) { const d = e.clientX - down.x; if (Math.abs(d) > 5) down.moved = true; S.turn = clamp(down.turn - d * .003, -.45, .75); } else if (e.target === el && e.pointerType === 'mouse') el.style.cursor = hit(e) ? 'pointer' : 'grab'; });
  addEventListener('pointerup', e => { if (down && !down.moved && e.target === el) { const k = hit(e); if (k) onPick(k); } down = null; });
  addEventListener('pointercancel', () => { down = null; });
  run();

  return {
    state: S,
    focus(k) { S.focus = k; if (k) { const r = STATIONS[k].range; S.t = still ? (r[0] + r[1]) / 2 : r[0]; } S.playing = !still; },
    seek(f) { S.focus = null; S.playing = false; S.t = f * END; },
    toggle() { S.playing = !S.playing; },
  };
}
