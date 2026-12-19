import * as THREE from 'three';

const W = 1280, H = 720;
const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('gl'), antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1);
renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;
renderer.outputColorSpace = THREE.SRGBColorSpace;

// ---------- helpers ----------
let seed = 7;
const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => { k = clamp(k); return k * k * (3 - 2 * k); };
const easeOut = k => 1 - Math.pow(1 - clamp(k), 3);
const prog = (t, a, b) => clamp((t - a) / (b - a));
const twos = t => Math.floor(t * 12) / 12;           // character animation on twos
const V = (x, y, z) => new THREE.Vector3(x, y, z);

function canvasTex(w, h, draw, repeat = 1) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat, repeat);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  return t;
}
const feltTex = canvasTex(256, 256, (g, w, h) => {
  g.fillStyle = '#d8d8d8'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 9000; i++) {
    const x = rnd() * w, y = rnd() * h, a = rnd() * Math.PI, l = 2 + rnd() * 6, v = 170 + rnd() * 85;
    g.strokeStyle = `rgba(${v},${v},${v},0.55)`; g.lineWidth = .6;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke();
  }
}, 2);
const woodTex = canvasTex(512, 512, (g, w, h) => {
  g.fillStyle = '#b8b8b8'; g.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 2) {
    const v = 150 + 60 * Math.sin(y * 0.09 + Math.sin(y * 0.013) * 4) + rnd() * 25;
    g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(0, y, w, 2);
  }
  for (let i = 0; i < 6; i++) { g.strokeStyle = 'rgba(60,60,60,.5)'; g.lineWidth = 2; g.beginPath(); const y = rnd() * h; g.ellipse(rnd() * w, y, 18, 6, 0, 0, 7); g.stroke(); }
}, 1);
const stoneTex = canvasTex(512, 512, (g, w, h) => {
  g.fillStyle = '#5a5a5a'; g.fillRect(0, 0, w, h);
  for (let r = 0; r < 8; r++) for (let c = 0; c < 6; c++) {
    const x = c * 86 + (r % 2) * 43 + rnd() * 8, y = r * 64 + rnd() * 6, v = 150 + rnd() * 70;
    g.fillStyle = `rgb(${v},${v},${v * 0.98})`;
    g.beginPath(); g.roundRect(x + 3, y + 3, 76 + rnd() * 8, 56, 14); g.fill();
  }
}, 1);
const parchment = (g, w, h) => {
  const gr = g.createRadialGradient(w / 2, h / 2, 40, w / 2, h / 2, w * .75);
  gr.addColorStop(0, '#efe0bd'); gr.addColorStop(1, '#c9ad7c'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 1500; i++) { g.fillStyle = `rgba(120,90,50,${rnd() * .06})`; g.fillRect(rnd() * w, rnd() * h, 2, 2); }
};
function felt(color, opts = {}) {
  return new THREE.MeshStandardMaterial(Object.assign({ color, map: feltTex, roughness: 1, metalness: 0, bumpMap: feltTex, bumpScale: 1.2 }, opts));
}
const wood = (color) => new THREE.MeshStandardMaterial({ color, map: woodTex, roughness: .8, bumpMap: woodTex, bumpScale: .6 });
const stone = (color, rep = 2) => { const t = stoneTex.clone(); t.needsUpdate = true; t.repeat.set(rep, rep); return new THREE.MeshStandardMaterial({ color, map: t, roughness: .95, bumpMap: t, bumpScale: 3 }); };
const mesh = (geo, mat, x = 0, y = 0, z = 0) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); return m; };
function shadowAll(o) { o.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); }

const SKIN = 0xe9b48e, COPPER = 0xc0602a, THREAD = 0xb3261e;

function candle(h = .5) {
  const g = new THREE.Group();
  g.add(mesh(new THREE.CylinderGeometry(.07, .08, h, 16), felt(0xefe3c8), 0, h / 2, 0));
  const fl = mesh(new THREE.SphereGeometry(.05, 12, 12), new THREE.MeshBasicMaterial({ color: 0xffc46b }), 0, h + .07, 0);
  fl.scale.set(.8, 1.8, .8); g.add(fl);
  const glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: 0xffa040, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
  glow.scale.set(.8, .8, 1); glow.position.y = h + .08; g.add(glow);
  const L = new THREE.PointLight(0xffa860, 6, 9, 1.6); L.position.y = h + .25; g.add(L);
  g.userData = { L, fl, base: 6 };
  return g;
}
const glowTex = canvasTex(128, 128, (g, w, h) => {
  const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.3, 'rgba(255,255,255,.35)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = gr; g.fillRect(0, 0, w, h);
});
function flicker(c, t, k = 1) {
  const f = 1 + .12 * Math.sin(t * 23.1) + .08 * Math.sin(t * 37.7 + 1) + .05 * Math.sin(t * 61.3);
  c.userData.L.intensity = c.userData.base * f * k; c.userData.fl.scale.y = 1.8 * f;
}

function mitten(color = 0xd9b08c, s = 1) {
  const g = new THREE.Group(); const m = felt(color);
  const palm = mesh(new THREE.CapsuleGeometry(.16 * s, .22 * s, 6, 14), m); palm.scale.set(1, 1, .55); g.add(palm);
  const th = mesh(new THREE.CapsuleGeometry(.06 * s, .12 * s, 4, 10), m, .15 * s, -.02 * s, 0); th.rotation.z = -.7; g.add(th);
  return g;
}
function threadRing(r = .075) { return mesh(new THREE.TorusGeometry(r, .014, 8, 24), felt(THREAD, { emissive: 0x300505 })); }

// ---------- characters ----------
function baby() {
  const g = new THREE.Group();
  const body = mesh(new THREE.SphereGeometry(.42, 24, 18), felt(0x7f8fa3), 0, .38, 0); body.scale.set(1, 1.05, .9); g.add(body);
  const head = new THREE.Group(); head.position.set(0, 1.08, 0); g.add(head);
  const skull = mesh(new THREE.SphereGeometry(.46, 32, 24), felt(SKIN, { bumpScale: .4 })); head.add(skull);
  const tuft = mesh(new THREE.ConeGeometry(.08, .28, 10), felt(COPPER), 0, .48, .05); tuft.rotation.z = .5; tuft.rotation.x = -.3; head.add(tuft);
  const tuft2 = mesh(new THREE.TorusGeometry(.07, .03, 8, 16, Math.PI * 1.4), felt(COPPER), .08, .55, .05); tuft2.rotation.y = 1.2; head.add(tuft2);
  const eyeM = new THREE.MeshStandardMaterial({ color: 0x15100c, roughness: .25 });
  const eL = mesh(new THREE.SphereGeometry(.045, 12, 12), eyeM, -.14, .03, .42), eR = mesh(new THREE.SphereGeometry(.045, 12, 12), eyeM, .14, .03, .42);
  head.add(eL, eR);
  const browM = felt(0x5a2a14);
  const bL = mesh(new THREE.BoxGeometry(.17, .045, .05), browM, -.15, .14, .42), bR = mesh(new THREE.BoxGeometry(.17, .045, .05), browM, .15, .14, .42);
  bL.rotation.z = -.38; bR.rotation.z = .38; head.add(bL, bR);
  const blushM = new THREE.MeshBasicMaterial({ color: 0xe07a6a, transparent: true, opacity: .45 });
  head.add(mesh(new THREE.CircleGeometry(.06, 16), blushM, -.25, -.08, .39), mesh(new THREE.CircleGeometry(.06, 16), blushM, .25, -.08, .39));
  head.children.slice(-2).forEach(b => b.lookAt(b.position.clone().multiplyScalar(2)));
  const mouth = mesh(new THREE.TorusGeometry(.07, .018, 8, 16, Math.PI), felt(0x8a3a30), 0, -.17, .43); mouth.rotation.z = 0; head.add(mouth);
  const gums = mesh(new THREE.SphereGeometry(.08, 16, 12), new THREE.MeshStandardMaterial({ color: 0x6b1f22, roughness: .6 }), 0, -.19, .4);
  gums.scale.set(1, .1, .3); head.add(gums);
  const armM = felt(0x7f8fa3);
  const aL = mesh(new THREE.CapsuleGeometry(.1, .28, 4, 10), armM, -.42, .45, .12); aL.rotation.z = .6; aL.rotation.x = -.5; g.add(aL);
  const aR = mesh(new THREE.CapsuleGeometry(.1, .28, 4, 10), armM, .42, .45, .12); aR.rotation.z = -.6; aR.rotation.x = -.5; g.add(aR);
  const hL = mesh(new THREE.SphereGeometry(.1, 12, 12), felt(SKIN), -.55, .3, .3), hR = mesh(new THREE.SphereGeometry(.1, 12, 12), felt(SKIN), .55, .3, .3);
  g.add(hL, hR);
  const ring = threadRing(.09); ring.position.set(-.52, .36, .26); ring.rotation.set(1.2, 0, .6); g.add(ring);
  const legM = felt(0x6f7f93);
  g.add(mesh(new THREE.CapsuleGeometry(.12, .2, 4, 10), legM, -.2, .1, .4).rotateX(1.5));
  g.add(mesh(new THREE.CapsuleGeometry(.12, .2, 4, 10), legM, .2, .1, .4).rotateX(1.5));
  g.userData = { head, mouth, gums, bL, bR };
  return g;
}

function girl(dress = 0x6f7a45) {
  const g = new THREE.Group();
  const skirt = mesh(new THREE.ConeGeometry(.75, 1.6, 28, 1, true), felt(dress, { side: THREE.DoubleSide }), 0, .8, 0); g.add(skirt);
  const bod = mesh(new THREE.CylinderGeometry(.3, .36, .7, 24), felt(dress), 0, 1.85, 0); g.add(bod);
  const head = new THREE.Group(); head.position.set(0, 2.55, 0); g.add(head);
  head.add(mesh(new THREE.SphereGeometry(.36, 28, 20), felt(SKIN, { bumpScale: .4 })));
  const hair = mesh(new THREE.SphereGeometry(.385, 28, 20, 0, Math.PI * 2, 0, Math.PI * .62), felt(COPPER)); hair.rotation.x = .35; head.add(hair);
  const braids = [];
  for (const sx of [-1, 1]) {
    const br = new THREE.Group();
    for (let i = 0; i < 7; i++) br.add(mesh(new THREE.SphereGeometry(.1 - i * .006, 12, 10), felt(COPPER), 0, -i * .14, 0));
    br.add(mesh(new THREE.SphereGeometry(.05, 8, 8), felt(THREAD), 0, -1.0, 0));
    br.position.set(sx * .2, -.18, -.22); head.add(br); braids.push(br);
  }
  const fr = felt(0x9c4a2a);
  for (let i = 0; i < 6; i++) head.add(mesh(new THREE.SphereGeometry(.012, 6, 6), fr, -.18 + (i % 3) * .05 + (i > 2 ? .26 : 0), -.04 - (i % 2) * .03, .34));
  const eyeM = new THREE.MeshStandardMaterial({ color: 0x15100c, roughness: .25 });
  head.add(mesh(new THREE.SphereGeometry(.035, 10, 10), eyeM, -.12, .02, .33), mesh(new THREE.SphereGeometry(.035, 10, 10), eyeM, .12, .02, .33));
  const browM = felt(0x6a2e14);
  const b1 = mesh(new THREE.BoxGeometry(.13, .035, .04), browM, -.12, .12, .33), b2 = mesh(new THREE.BoxGeometry(.13, .035, .04), browM, .12, .12, .33);
  b1.rotation.z = .15; b2.rotation.z = -.15; head.add(b1, b2);
  head.add(mesh(new THREE.TorusGeometry(.05, .012, 6, 12, Math.PI), felt(0x8a3a30), 0, -.15, .33).rotateZ(Math.PI));
  const armM = felt(dress);
  const aL = new THREE.Group(), aR = new THREE.Group(); aL.position.set(-.38, 2.1, 0); aR.position.set(.38, 2.1, 0);
  aL.add(mesh(new THREE.CapsuleGeometry(.08, .6, 4, 10), armM, 0, -.38, 0)); aR.add(mesh(new THREE.CapsuleGeometry(.08, .6, 4, 10), armM, 0, -.38, 0));
  aL.add(mesh(new THREE.SphereGeometry(.09, 10, 10), felt(SKIN), 0, -.78, 0)); aR.add(mesh(new THREE.SphereGeometry(.09, 10, 10), felt(SKIN), 0, -.78, 0));
  const ring = threadRing(.075); ring.position.set(0, -.68, 0); ring.rotation.x = Math.PI / 2; aL.add(ring);
  g.add(aL, aR);
  // back laces
  const lace = new THREE.Group(); const lm = felt(0xefe2c2);
  for (let i = 0; i < 5; i++) {
    const a = mesh(new THREE.CylinderGeometry(.012, .012, .22, 6), lm, 0, 1.62 + i * .1, -.335); a.rotation.z = .9; lace.add(a);
    const b = mesh(new THREE.CylinderGeometry(.012, .012, .22, 6), lm, 0, 1.62 + i * .1, -.335); b.rotation.z = -.9; lace.add(b);
  }
  g.add(lace);
  g.userData = { head, bod, skirt, aL, aR, braids, lace };
  return g;
}

function limb(o, a, b) { const mid = a.clone().add(b).multiplyScalar(.5); o.position.copy(mid); o.scale.y = a.distanceTo(b); o.lookAt(b); o.rotateX(Math.PI / 2); }
function mother() {
  const g = new THREE.Group();
  const pts = []; for (let i = 0; i <= 20; i++) { const y = i / 20 * 3.2; pts.push(new THREE.Vector2(.28 + .6 * Math.pow(1 - y / 3.2, 1.6), y)); }
  g.add(mesh(new THREE.LatheGeometry(pts, 32), felt(0x8c8c88, { side: THREE.DoubleSide })));
  g.add(mesh(new THREE.SphereGeometry(.42, 20, 16), felt(0x8c8c88), 0, 3.0, 0));
  g.add(mesh(new THREE.CylinderGeometry(.5, .5, .12, 24), felt(0x6f6f6b), 0, 1.5, 0));
  const tape = felt(0xd8b54a);
  for (const sx of [-1, 1]) { const s = mesh(new THREE.BoxGeometry(.07, 1.2, .012), tape, sx * .16, 2.65, .4); s.rotation.x = -.2; g.add(s); for (let i = 0; i < 10; i++) g.add(mesh(new THREE.BoxGeometry(.035, .008, .015), felt(0x3a2a10), sx * .16 - .015, 2.2 + i * .1, .32 + (2.7 - (2.2 + i * .1)) * .2 + .085)); }
  const mL = mitten(0xe2b896, 1.15), mR = mitten(0xe2b896, 1.15); mR.scale.x = -1; g.add(mL, mR);
  const armM = felt(0x7d7d79);
  const aL = mesh(new THREE.CylinderGeometry(.12, .14, 1, 12), armM), aR = mesh(new THREE.CylinderGeometry(.12, .14, 1, 12), armM); g.add(aL, aR);
  const cuffM = felt(0x5e5e5a); const cL = mesh(new THREE.TorusGeometry(.13, .04, 8, 16), cuffM), cR = cL.clone(); g.add(cL, cR);
  g.userData = { mL, mR, aL, aR, cL, cR };
  return g;
}
function crownMesh(color = 0xd8a632) {
  const g = new THREE.Group(); const m = felt(color, { emissive: 0x2a1a00 });
  g.add(mesh(new THREE.CylinderGeometry(.25, .25, .14, 24, 1, true), m));
  for (let i = 0; i < 5; i++) { const a = i / 5 * Math.PI * 2; g.add(mesh(new THREE.ConeGeometry(.06, .18, 8), m, Math.cos(a) * .25, .15, Math.sin(a) * .25)); }
  g.children[0].material.side = THREE.DoubleSide; return g;
}

// ---------- shots ----------
const shots = [];
const shot = (t0, t1, build) => shots.push({ t0, t1, build, s: null });

function setup(bg, fogNear, fogFar, fogCol) {
  const scene = new THREE.Scene(); scene.background = new THREE.Color(bg);
  if (fogFar) scene.fog = new THREE.Fog(fogCol ?? bg, fogNear, fogFar);
  const cam = new THREE.PerspectiveCamera(35, W / H, .05, 200);
  return { scene, cam };
}
const camMove = (cam, t, a, b, p0, p1, l0, l1, e = ease) => { const k = e(prog(t, a, b)); cam.position.lerpVectors(p0, p1, k); cam.lookAt(new THREE.Vector3().lerpVectors(l0, l1, k)); };

// A — the long table
shot(0, 4.6, () => {
  const { scene, cam } = setup(0x0b0806, 6, 22);
  scene.add(new THREE.AmbientLight(0x6070a0, .6));
  const table = mesh(new THREE.BoxGeometry(2.2, .15, 16), wood(0x6b4426), 0, 1, -6); scene.add(table);
  for (const x of [-.95, .95]) for (const z of [1.6, -13.6]) scene.add(mesh(new THREE.BoxGeometry(.15, 1, .15), wood(0x4f311c), x, .5, z - 0));
  scene.add(mesh(new THREE.PlaneGeometry(40, 40).rotateX(-Math.PI / 2), stone(0x3a3430, 8), 0, 0, -6));
  const plate = mesh(new THREE.CylinderGeometry(.42, .34, .05, 32), new THREE.MeshStandardMaterial({ color: 0x9aa0a6, metalness: .8, roughness: .35 }), 0, 1.1, -12); scene.add(plate);
  const cl = mesh(new THREE.SphereGeometry(.34, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0xb8bcc2, metalness: .9, roughness: .25 }), 0, 1.12, -12); scene.add(cl);
  scene.add(mesh(new THREE.SphereGeometry(.04, 8, 8), cl.material, 0, 1.48, -12));
  const fork = mesh(new THREE.BoxGeometry(.04, .02, .5), plate.material, .55, 1.09, -12); scene.add(fork);
  const chair = new THREE.Group(); chair.add(mesh(new THREE.BoxGeometry(.9, .1, .8), wood(0x3e2614), 0, .9, 0), mesh(new THREE.BoxGeometry(.9, 2.2, .1), wood(0x3e2614), 0, 1.9, -.4));
  chair.position.set(0, 0, -13.4); scene.add(chair);
  const cs = [candle(.6), candle(.45), candle(.55)]; cs.forEach((c, i) => { c.position.set(-.6 + i * .6, 1.08, -10.6 + (i % 2) * .4); scene.add(c); });
  const key = new THREE.SpotLight(0xffb070, 160, 30, .4, .6, 1.0); key.position.set(0, 6, -10); key.target.position.set(0, 1, -12); key.castShadow = true; key.shadow.mapSize.set(1024, 1024); scene.add(key, key.target);
  shadowAll(scene);
  return { scene, cam, update(t) { cs.forEach((c, i) => flicker(c, t + i)); camMove(cam, t, 0, 4.6, V(0, 1.8, 0), V(0, 1.6, -8.2), V(0, 1.2, -12), V(0, 1.2, -12)); } };
});

// B — seven mountains
shot(4.6, 9.4, () => {
  const { scene, cam } = setup(0x9aa3ad, 10, 60);
  scene.add(new THREE.HemisphereLight(0xdfe6ee, 0x4a4a40, 1.2));
  const sun = new THREE.DirectionalLight(0xfff1dc, 1.6); sun.position.set(-10, 12, 8); scene.add(sun);
  const cols = [0x3e4a34, 0x51593f, 0x66705a, 0x7c8678, 0x8d9692, 0x9ca4a6, 0xa9b1b8];
  let ridge0 = null;
  for (let i = 0; i < 7; i++) {
    const s = new THREE.Shape(); const z = -2 - i * 5.5, w = 34 + i * 6, ph = i * 1.7;
    const f = x => 2.2 + i * .9 + Math.sin(x * .35 + ph) * (1.2 + i * .25) + Math.sin(x * .9 + ph * 2) * .45 + Math.sin(x * 2.1 + ph) * .15;
    s.moveTo(-w / 2, -3); for (let x = -w / 2; x <= w / 2; x += .4) s.lineTo(x, f(x)); s.lineTo(w / 2, -3); s.lineTo(-w / 2, -3);
    const m = mesh(new THREE.ExtrudeGeometry(s, { depth: .6, bevelEnabled: true, bevelThickness: .2, bevelSize: .2, bevelSegments: 2 }), felt(cols[i], { bumpScale: 2 }), 0, -1, z);
    scene.add(m); if (i === 0) ridge0 = f;
  }
  const fig = new THREE.Group();
  fig.add(mesh(new THREE.ConeGeometry(.22, .6, 12), felt(0x5a3e2a), 0, .3, 0), mesh(new THREE.SphereGeometry(.1, 10, 10), felt(0x5a3e2a), 0, .66, 0));
  fig.add(mesh(new THREE.CylinderGeometry(.015, .015, .8, 6), wood(0x3a2a1a), .18, .4, 0).rotateZ(-.15));
  scene.add(fig);
  return { scene, cam, update(t) {
    const tc = twos(t); const x = lerp(-4, 1.5, prog(tc, 4.6, 9.4));
    fig.position.set(x, ridge0(x) - 1 + Math.abs(Math.sin(tc * 9)) * .06, -1.4);
    camMove(cam, t, 4.6, 9.4, V(-6, 3.5, 12), V(2, 3.2, 11), V(-3, 2.5, -6), V(3, 2.5, -6));
  } };
});

// C — red-hot iron shoes
shot(9.4, 13.45, () => {
  const { scene, cam } = setup(0x070303, 4, 14);
  scene.add(new THREE.AmbientLight(0x301010, .5));
  scene.add(mesh(new THREE.PlaneGeometry(30, 30).rotateX(-Math.PI / 2), stone(0x2a2624, 6)));
  scene.add(mesh(new THREE.PlaneGeometry(30, 12), stone(0x1e1a18, 5), 0, 6, -4));
  const prof = new THREE.Shape(); prof.moveTo(0, 0); prof.lineTo(1.1, 0); prof.quadraticCurveTo(1.25, .05, 1.2, .2); prof.quadraticCurveTo(.9, .3, .55, .45); prof.lineTo(.45, .7); prof.lineTo(.1, .7); prof.quadraticCurveTo(-.05, .4, 0, 0);
  const shoeGeo = new THREE.ExtrudeGeometry(prof, { depth: .38, bevelEnabled: true, bevelThickness: .05, bevelSize: .05, bevelSegments: 2 });
  const crack = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#000'; g.fillRect(0, 0, w, h); for (let i = 0; i < 28; i++) { g.strokeStyle = `rgba(255,${120 + rnd() * 100},60,${.4 + rnd() * .6})`; g.lineWidth = 1 + rnd() * 3; g.beginPath(); let x = rnd() * w, y = rnd() * h; g.moveTo(x, y); for (let j = 0; j < 5; j++) { x += (rnd() - .5) * 50; y += (rnd() - .5) * 50; g.lineTo(x, y); } g.stroke(); } const gr = g.createLinearGradient(0, h, 0, 0); gr.addColorStop(0, 'rgba(255,90,20,.55)'); gr.addColorStop(1, 'rgba(255,90,20,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }, 3);
  const iron = new THREE.MeshStandardMaterial({ color: 0x241815, roughness: .55, metalness: .7, emissive: 0xff5a1c, emissiveMap: crack, emissiveIntensity: 1 });
  const s1 = mesh(shoeGeo, iron, -.9, 0, .15), s2 = mesh(shoeGeo, iron, -.2, 0, -.55); s1.rotation.y = .35; s2.rotation.y = .15; scene.add(s1, s2);
  const L = new THREE.PointLight(0xff5a20, 9, 8, 1.6); L.position.set(0, .9, .4); L.castShadow = true; scene.add(L);
  const N = 160, pos = new Float32Array(N * 3), seeds = []; for (let i = 0; i < N; i++) seeds.push([rnd() * 2 - 1, rnd() * 1.2 - .6, rnd(), .4 + rnd() * .8]);
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const emb = new THREE.Points(pg, new THREE.PointsMaterial({ color: 0xff8a30, size: .05, map: glowTex, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); scene.add(emb);
  const tongs = new THREE.Group(); const tm = new THREE.MeshStandardMaterial({ color: 0x2b2b2b, metalness: .9, roughness: .4 });
  tongs.add(mesh(new THREE.BoxGeometry(.05, 3, .05), tm, -.08, 1.5, 0).rotateZ(.06), mesh(new THREE.BoxGeometry(.05, 3, .05), tm, .08, 1.5, 0).rotateZ(-.06)); scene.add(tongs);
  shadowAll(scene);
  return { scene, cam, update(t) {
    const f = 1 + .15 * Math.sin(t * 17) + .1 * Math.sin(t * 29 + 2);
    iron.emissiveIntensity = 1.1 * f; L.intensity = 9 * f;
    for (let i = 0; i < N; i++) { const [x, z, o, sp] = seeds[i]; const y = ((t * sp + o * 3) % 2.2); pos[i * 3] = x * .9 + Math.sin(t * 2 + o * 9) * .08; pos[i * 3 + 1] = .2 + y; pos[i * 3 + 2] = z; }
    pg.attributes.position.needsUpdate = true;
    const k = easeOut(prog(twos(t), 11.6, 12.6)); tongs.position.set(.1, lerp(4.5, .75, k), .1);
    camMove(cam, t, 9.4, 13.45, V(1.6, 1.0, 3.6), V(.9, 1.1, 2.5), V(-.2, .3, -.2), V(-.2, .4, -.2));
  } };
});

// D — the mirror
const fogCanvas = document.createElement('canvas'); fogCanvas.width = 512; fogCanvas.height = 640;
shot(13.45, 18.3, () => {
  const { scene, cam } = setup(0x0a0807);
  scene.add(new THREE.AmbientLight(0x404858, .35));
  const wall = mesh(new THREE.PlaneGeometry(14, 9), wood(0x3b2616), 0, 2.5, -.2); wall.material.map.repeat.set(3, 1); scene.add(wall);
  for (let i = -6; i <= 6; i++) scene.add(mesh(new THREE.BoxGeometry(.08, 9, .08), wood(0x2a1a0e), i * 1.1, 2.5, -.15));
  const fr = mesh(new THREE.TorusGeometry(1.05, .12, 16, 64), new THREE.MeshStandardMaterial({ color: 0x7d7f80, metalness: .85, roughness: .4 }), 0, 2.4, 0); fr.scale.y = 1.35; scene.add(fr);
  const glass = mesh(new THREE.CircleGeometry(1.05, 64), new THREE.MeshStandardMaterial({ color: 0x14181d, metalness: .9, roughness: .18 }), 0, 2.4, .02); glass.scale.y = 1.35; scene.add(glass);
  const ftex = new THREE.CanvasTexture(fogCanvas); ftex.colorSpace = THREE.SRGBColorSpace;
  const fog = mesh(new THREE.PlaneGeometry(1.6, 2.0), new THREE.MeshBasicMaterial({ map: ftex, transparent: true, opacity: 0, depthWrite: false }), 0, 2.3, .05); scene.add(fog);
  const c1 = candle(.5), c2 = candle(.5); c1.position.set(-1.8, 1.2, .5); c2.position.set(1.8, 1.2, .5); scene.add(c1, c2);
  for (const c of [c1, c2]) scene.add(mesh(new THREE.BoxGeometry(.4, .06, .3), wood(0x2a1a0e), c.position.x, 1.17, .5));
  const spec = new THREE.SpotLight(0xcfd8ff, 8, 12, .35, .8); spec.position.set(2, 5, 4); spec.target = glass; scene.add(spec);
  return { scene, cam, update(t) {
    flicker(c1, t); flicker(c2, t + 3);
    const g = fogCanvas.getContext('2d'); g.clearRect(0, 0, 512, 640);
    const a = prog(t, 15.6, 16.6) * (1 - prog(t, 17.7, 18.3));
    const gr = g.createRadialGradient(256, 330, 10, 256, 330, 230); gr.addColorStop(0, `rgba(225,232,240,${.75 * a})`); gr.addColorStop(1, 'rgba(225,232,240,0)');
    g.fillStyle = gr; g.beginPath(); g.ellipse(256, 330, 240, 200, 0, 0, 7); g.fill();
    g.font = 'italic 64px Fell'; g.textAlign = 'center';
    g.fillStyle = `rgba(20,24,30,${.85 * prog(t, 16.2, 16.9) * a})`; g.fillText('I cannot lie.', 256, 345);
    ftex.needsUpdate = true; fog.material.opacity = 1;
    camMove(cam, t, 13.45, 18.3, V(0, 2.3, 7.5), V(0, 2.35, 4.3), V(0, 2.35, 0), V(0, 2.35, 0));
  } };
});

// black beat 18.3–20.3 handled by fade
shot(18.3, 20.3, () => { const { scene, cam } = setup(0x000000); return { scene, cam, update() { } }; });

// E — the baby
shot(20.3, 26.2, () => {
  const { scene, cam } = setup(0x0e1218, 8, 18);
  scene.add(new THREE.HemisphereLight(0x9fb4d0, 0x2a2420, .55));
  scene.add(mesh(new THREE.PlaneGeometry(20, 20).rotateX(-Math.PI / 2), stone(0x6d6862, 5)));
  scene.add(mesh(new THREE.PlaneGeometry(20, 10), stone(0x5e5a56, 4), 0, 5, -3));
  const win = mesh(new THREE.PlaneGeometry(1.1, 1.4), new THREE.MeshBasicMaterial({ color: 0x9fb8d8 }), -2.2, 2.4, -2.98); scene.add(win);
  for (const [x, y, w, h] of [[-2.2, 2.4, .08, 1.5], [-2.2, 2.4, 1.2, .08], [-2.2, 1.65, 1.3, .12], [-2.2, 3.15, 1.3, .12], [-2.8, 2.4, .1, 1.5], [-1.6, 2.4, .1, 1.5]]) scene.add(mesh(new THREE.BoxGeometry(w, h, .1), wood(0x3a2a1c), x, y, -2.95));
  for (const [x, y, r] of [[-2.45, 2.75, .16], [-1.95, 2.95, .09]]) scene.add(mesh(new THREE.CircleGeometry(r, 24), new THREE.MeshBasicMaterial({ color: 0xf2efe6 }), x, y, -2.94));
  const fill = new THREE.PointLight(0xffc89a, 7, 10, 1.5); fill.position.set(1.2, 2.2, 3.2); scene.add(fill);
  const winL = new THREE.SpotLight(0xbcd2f0, 40, 14, .5, .6, 1.2); winL.position.set(-2.6, 3.4, -2.4); winL.target.position.set(.2, .4, .6); winL.castShadow = true; winL.shadow.mapSize.set(1024, 1024); scene.add(winL, winL.target);
  const rug = mesh(new THREE.CircleGeometry(1.4, 40).rotateX(-Math.PI / 2), felt(0x8a5a3a), 0, .01, 0); scene.add(rug);
  const b = baby(); scene.add(b);
  const cr = crownMesh(); cr.position.set(-.95, .1, .55); cr.scale.setScalar(0.001); scene.add(cr);
  const blocks = new THREE.Group(); const bm = [wood(0xb08050), wood(0x9a6a3a), wood(0xc09060)];
  const bl = []; for (let i = 0; i < 4; i++) { const m = mesh(new THREE.BoxGeometry(.32, .3, .32), bm[i % 3], 0, .15 + i * .3, 0); blocks.add(m); bl.push(m); }
  const roof = mesh(new THREE.ConeGeometry(.24, .35, 4), felt(0x7a2a24), 0, 1.38, 0); roof.rotation.y = Math.PI / 4; blocks.add(roof); bl.push(roof);
  blocks.position.set(1.05, 0, .45); scene.add(blocks);
  shadowAll(scene);
  const grey = new THREE.Color(0x777777), gold = new THREE.Color(0xd8a632);
  return { scene, cam, update(t) {
    const tc = twos(t), u = b.userData;
    u.head.rotation.z = .05 * Math.sin(tc * 2.2); u.head.rotation.y = .1 * Math.sin(tc * 1.3);
    // No crown
    const ck = easeOut(prog(tc, 22.35, 22.7)); cr.scale.setScalar(.001 + ck * 1);
    const fade = prog(tc, 22.9, 23.4);
    cr.traverse(m => { if (m.isMesh) { m.material.color.copy(gold).lerp(grey, fade); m.material.transparent = true; m.material.opacity = 1 - fade * .85; } });
    cr.rotation.y = tc * .8;
    // No castle
    const kk = prog(tc, 23.5, 24.2);
    bl.forEach((m, i) => { const d = easeOut(clamp(kk * 1.6 - i * .15)); m.rotation.z = d * (i % 2 ? -1.2 : 1.4); m.position.x = d * (i - 1.5) * .35; m.position.y = lerp(.15 + i * .3, .15 + (i === 4 ? .02 : 0), d); });
    // No teeth
    const tk = easeOut(prog(tc, 24.7, 24.95)) * (1 - prog(tc, 25.9, 26.2));
    u.gums.scale.set(1, .1 + tk * .9, .3); u.mouth.visible = tk < .3;
    u.bL.rotation.z = -.38 - tk * .2; u.bR.rotation.z = .38 + tk * .2;
    camMove(cam, t, 20.3, 26.2, V(.3, 1.5, 5.4), V(.15, 1.3, 3.8), V(-.2, .95, 0), V(-.1, 1.0, 0));
  } };
});

// F/G — the book
const pageCanvas = document.createElement('canvas'); pageCanvas.width = 768; pageCanvas.height = 1024;
const pageCanvasL = document.createElement('canvas'); pageCanvasL.width = 768; pageCanvasL.height = 1024;
const sketch = (() => { // a dotted pencil sketch of a girl and a house
  const p = [];
  const circ = (cx, cy, r, n = 10) => { const a = []; for (let i = 0; i <= n; i++) a.push([cx + Math.cos(i / n * 6.283) * r, cy + Math.sin(i / n * 6.283) * r]); return a; };
  p.push(circ(300, 360, 60));
  p.push([[300, 420], [300, 560]]); p.push([[300, 460], [240, 540]]); p.push([[300, 460], [360, 540]]);
  p.push([[300, 560], [230, 760], [370, 760], [300, 560]]);
  p.push([[255, 380], [235, 470], [225, 560]]); p.push([[345, 380], [365, 470], [375, 560]]);
  p.push([[470, 760], [470, 560], [560, 470], [650, 560], [650, 760], [470, 760]]);
  p.push([[540, 760], [540, 680], [580, 680], [580, 760]]);
  return p;
})();
function drawPage(g, mode, t) {
  parchment(g, 768, 1024);
  g.fillStyle = 'rgba(60,40,25,.85)'; g.textAlign = 'center';
  if (mode === 'text' || mode === 'fill') {
    if (mode === 'text') { g.font = '56px Fell'; g.fillText('Sneewittchen', 384, 130); }
    const n = mode === 'fill' ? Math.floor(lerp(0, 26, t)) : 22;
    for (let i = 0; i < n; i++) { const y = (mode === 'text' ? 200 : 110) + i * 34; let x = 80; while (x < 690) { const w = 30 + ((i * 7 + x) % 70); g.fillRect(x, y, Math.min(w, 690 - x), 9); x += w + 14; } }
  } else if (mode === 'blank') {
    g.font = 'italic 64px Fell'; g.textAlign = 'left';
    const rows = [['Her name', t[0]], ['Her parents', t[1]], ['Her childhood', t[2]]];
    rows.forEach(([s, a], i) => { if (a <= 0) return; g.globalAlpha = a; g.fillText(s + ' —', 110, 300 + i * 160); g.strokeStyle = 'rgba(60,40,25,.6)'; g.lineWidth = 2; g.setLineDash([8, 10]); g.beginPath(); g.moveTo(110, 340 + i * 160); g.lineTo(660, 340 + i * 160); g.stroke(); g.setLineDash([]); g.globalAlpha = 1; });
  } else if (mode === 'sketch') {
    g.strokeStyle = 'rgba(70,60,55,.8)'; g.lineWidth = 4; g.setLineDash([2, 9]); g.lineCap = 'round';
    const total = sketch.reduce((a, s) => a + s.length - 1, 0); let budget = Math.floor(total * t);
    for (const s of sketch) { g.beginPath(); g.moveTo(...s[0]); for (let i = 1; i < s.length && budget > 0; i++, budget--) g.lineTo(...s[i]); g.stroke(); if (budget <= 0) break; }
    g.setLineDash([]); g.font = 'italic 36px Fell'; g.fillStyle = `rgba(70,60,55,${.8 * clamp(t * 2 - 1)})`; g.textAlign = 'center'; g.fillText('(imagined)', 440, 880);
  }
}
shot(28.9, 44.3, () => {
  const { scene, cam } = setup(0x0b0806, 6, 16);
  scene.add(new THREE.AmbientLight(0x50586a, .35));
  scene.add(mesh(new THREE.BoxGeometry(9, .2, 6), wood(0x4a2e18), 0, -.1, 0));
  const texR = new THREE.CanvasTexture(pageCanvas), texL = new THREE.CanvasTexture(pageCanvasL); texR.colorSpace = texL.colorSpace = THREE.SRGBColorSpace;
  scene.add(mesh(new THREE.BoxGeometry(3.4, .08, 2.4), felt(0x5a1e18), 0, .04, 0));
  const pl = mesh(new THREE.BoxGeometry(1.6, .12, 2.2), new THREE.MeshStandardMaterial({ color: 0xd8c39a, roughness: 1 }), -.82, .14, 0), pr = pl.clone(); pr.position.x = .82; scene.add(pl, pr);
  const topL = mesh(new THREE.PlaneGeometry(1.6, 2.13).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: texL, roughness: 1 }), -.82, .205, 0);
  const topR = mesh(new THREE.PlaneGeometry(1.6, 2.13).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: texR, roughness: 1 }), .82, .205, 0); scene.add(topL, topR);
  const flipPivot = new THREE.Group(); flipPivot.position.set(0, .21, 0); scene.add(flipPivot);
  const flip = mesh(new THREE.PlaneGeometry(1.6, 2.13).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0xe2cfa5, roughness: 1, side: THREE.DoubleSide }), .8, 0, 0); flipPivot.add(flip);
  const c = candle(.7); c.position.set(-2.2, 0, -.9); scene.add(c);
  const key = new THREE.SpotLight(0xffc890, 30, 12, .55, .7, 1.2); key.position.set(-1.5, 4.5, 1.5); key.target.position.set(0, 0, 0); key.castShadow = true; key.shadow.mapSize.set(1024, 1024); scene.add(key, key.target);
  shadowAll(scene); topL.castShadow = topR.castShadow = false;
  return { scene, cam, update(t) {
    flicker(c, t);
    const tc = twos(t);
    const flips = [[29.4, 30.1], [30.9, 31.6], [33.6, 34.3]];
    let ang = 0; for (const [a, b] of flips) if (tc >= a && tc <= b) ang = ease(prog(tc, a, b)) * Math.PI;
    flipPivot.rotation.z = ang; flip.visible = ang > 0 && ang < Math.PI;
    const gL = pageCanvasL.getContext('2d'), gR = pageCanvas.getContext('2d');
    if (t < 34.0) { drawPage(gL, 'text', 0); drawPage(gR, 'fill', 1); }
    else if (t < 39.2) { drawPage(gL, 'fill', 1); drawPage(gR, 'blank', [prog(t, 36.0, 36.5), prog(t, 36.9, 37.4), prog(t, 38.0, 38.5)]); }
    else if (t < 42.1) { drawPage(gL, 'fill', 0); drawPage(gR, 'sketch', prog(t, 40.6, 41.9)); }
    else { drawPage(gL, 'fill', prog(t, 42.1, 43.3)); drawPage(gR, 'sketch', 1); }
    texL.needsUpdate = texR.needsUpdate = true;
    if (t < 38.9) camMove(cam, t, 28.9, 38.9, V(0, 3.8, 3.3), V(.25, 3.0, 2.1), V(0, 0, -.1), V(.3, 0, 0));
    else camMove(cam, t, 38.9, 44.3, V(.8, 3.1, 1.9), V(.2, 3.3, 2.2), V(.8, 0, -.05), V(0, 0, 0));
  } };
});

// H — the cold stone house
shot(44.3, 46.6, () => {
  const { scene, cam } = setup(0x5d6b80, 10, 45);
  scene.add(new THREE.HemisphereLight(0xb4c4dc, 0x40464f, 1.1));
  const moon = new THREE.DirectionalLight(0xc8d8f0, 1.2); moon.position.set(6, 10, -4); moon.castShadow = true; moon.shadow.mapSize.set(1024, 1024); moon.shadow.camera.left = -10; moon.shadow.camera.right = 10; moon.shadow.camera.top = 10; moon.shadow.camera.bottom = -10; scene.add(moon);
  scene.add(mesh(new THREE.PlaneGeometry(80, 80).rotateX(-Math.PI / 2), felt(0xdfe6ee)));
  const house = new THREE.Group();
  house.add(mesh(new THREE.BoxGeometry(4, 2.4, 3), stone(0x8a8680, 2), 0, 1.2, 0));
  const rs = new THREE.Shape(); rs.moveTo(-2.3, 0); rs.lineTo(0, 1.6); rs.lineTo(2.3, 0); rs.lineTo(-2.3, 0);
  house.add(mesh(new THREE.ExtrudeGeometry(rs, { depth: 3.4, bevelEnabled: false }), felt(0x3a3f48), 0, 2.4, -1.7));
  house.add(mesh(new THREE.BoxGeometry(2.6, .15, 3.45), felt(0xeef2f6), 0, 3.25, 0).rotateZ(0));
  house.add(mesh(new THREE.BoxGeometry(.5, 1.4, .5), stone(0x7a7670, 1), 1.2, 3.6, -.5));
  house.add(mesh(new THREE.BoxGeometry(.8, 1.4, .1), wood(0x3a2414), -.9, .7, 1.52));
  const w = mesh(new THREE.PlaneGeometry(.6, .6), new THREE.MeshBasicMaterial({ color: 0xffc070 }), .9, 1.4, 1.52); house.add(w);
  const wl = new THREE.PointLight(0xffa050, 4, 5); wl.position.set(.9, 1.4, 2.2); house.add(wl);
  scene.add(house);
  for (let i = 0; i < 6; i++) { const tr = new THREE.Group(); tr.add(mesh(new THREE.CylinderGeometry(.06, .12, 3, 6), wood(0x2e241c), 0, 1.5, 0)); for (let j = 0; j < 4; j++) { const b = mesh(new THREE.CylinderGeometry(.02, .05, 1.2, 5), wood(0x2e241c), 0, 1.6 + j * .35, 0); b.rotation.z = (j % 2 ? 1 : -1) * .9; b.position.x = (j % 2 ? -.35 : .35); tr.add(b); } tr.position.set(-9 + i * 3.4 + rnd(), 0, -6 - rnd() * 6); scene.add(tr); }
  const N = 500, pos = new Float32Array(N * 3), sd = []; for (let i = 0; i < N; i++) sd.push([rnd() * 24 - 12, rnd() * 10, rnd() * 16 - 10, .5 + rnd() * .6]);
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  scene.add(new THREE.Points(pg, new THREE.PointsMaterial({ color: 0xffffff, size: .09, map: glowTex, transparent: true, depthWrite: false })));
  shadowAll(scene);
  return { scene, cam, update(t) {
    for (let i = 0; i < N; i++) { const [x, y, z, s] = sd[i]; pos[i * 3] = x + Math.sin(t + i) * .3; pos[i * 3 + 1] = ((y - t * s) % 10 + 10) % 10; pos[i * 3 + 2] = z; }
    pg.attributes.position.needsUpdate = true;
    camMove(cam, t, 44.3, 46.6, V(-3, 2.2, 12), V(-1.8, 2.0, 9.5), V(0, 1.8, 0), V(0, 1.7, 0));
  } };
});

// I — your mother
shot(46.6, 50.25, () => {
  const { scene, cam } = setup(0x15120f, 6, 16);
  scene.add(new THREE.HemisphereLight(0x8a9ab0, 0x2a2420, .6));
  scene.add(mesh(new THREE.PlaneGeometry(20, 20).rotateX(-Math.PI / 2), stone(0x5a5550, 5)));
  scene.add(mesh(new THREE.PlaneGeometry(20, 10), stone(0x4d4945, 4), 0, 5, -2));
  const mo = mother(); scene.add(mo);
  const cr = crownMesh(); cr.scale.setScalar(.75); scene.add(cr);
  const key = new THREE.SpotLight(0xffd0a0, 55, 14, .45, .7, 1.2); key.position.set(2.5, 5.5, 3.5); key.target.position.set(0, 2, 0); key.castShadow = true; key.shadow.mapSize.set(1024, 1024); scene.add(key, key.target);
  const rim = new THREE.DirectionalLight(0x9fb4d0, 1.0); rim.position.set(-4, 3, -3); scene.add(rim);
  shadowAll(scene);
  return { scene, cam, update(t) {
    const tc = twos(t), u = mo.userData;
    const k = easeOut(prog(tc, 48.7, 49.25));
    const pL = V(lerp(-.34, -.36, k), lerp(1.78, 2.28, k), lerp(.55, .75, k)), pR = V(lerp(.34, .36, k), lerp(1.78, 2.28, k), lerp(.55, .75, k));
    u.mL.position.copy(pL); u.mR.position.copy(pR); u.mL.rotation.set(0, 0, lerp(-.5, -1.4, k)); u.mR.rotation.set(0, 0, lerp(.5, 1.4, k));
    const sL = V(-.5, 2.75, .1), sR = V(.5, 2.75, .1);
    limb(u.aL, sL, pL.clone().add(V(-.05, .12, -.05))); limb(u.aR, sR, pR.clone().add(V(.05, .12, -.05)));
    u.cL.position.copy(pL).add(V(-.03, .16, -.03)); u.cR.position.copy(pR).add(V(.03, .16, -.03)); u.cL.lookAt(sL); u.cR.lookAt(sR);
    cr.visible = k > .02; cr.position.set(0, lerp(2.0, 2.32, k), lerp(.55, .78, k)); cr.rotation.y = tc * .5;
    camMove(cam, t, 46.6, 50.25, V(.35, 1.85, 4.0), V(.15, 1.9, 3.3), V(0, 1.85, 0), V(0, 1.95, 0));
  } };
});

// J — the laces
shot(50.25, 57.8, () => {
  const { scene, cam } = setup(0x1a1612, 6, 14);
  scene.add(new THREE.HemisphereLight(0xb0bccc, 0x2a2420, .55));
  scene.add(mesh(new THREE.PlaneGeometry(20, 10), stone(0x5a5550, 4), 0, 4, -3));
  scene.add(mesh(new THREE.PlaneGeometry(20, 20).rotateX(-Math.PI / 2), wood(0x4a3220)));
  const gl = girl(); gl.rotation.y = Math.PI; scene.add(gl);
  const hL = mitten(0xe2b896, 1.25), hR = mitten(0xe2b896, 1.25); hR.scale.x = -1; scene.add(hL, hR);
  const fillJ = new THREE.PointLight(0xffd0a0, 6, 10, 1.5); fillJ.position.set(1.5, 3, 3.5); scene.add(fillJ);
  const cordM = felt(0xefe2c2); const cL = mesh(new THREE.CylinderGeometry(.015, .015, 1, 6), cordM), cR = cL.clone(); scene.add(cL, cR);
  const key = new THREE.SpotLight(0xffd6a8, 60, 12, .5, .7, 1.2); key.position.set(-2, 5, 4); key.target.position.set(0, 1.8, 0); key.castShadow = true; key.shadow.mapSize.set(1024, 1024); scene.add(key, key.target);
  shadowAll(scene);
  const setCord = (c, a, b) => { const mid = a.clone().add(b).multiplyScalar(.5); c.position.copy(mid); c.scale.y = a.distanceTo(b); c.lookAt(b); c.rotateX(Math.PI / 2); };
  return { scene, cam, update(t) {
    const tc = twos(t), u = gl.userData;
    let tight = prog(tc, 52.9, 55.2), pull = 0;
    if (tc > 52.9 && tc < 57.3) pull = Math.pow(Math.max(0, Math.sin((tc - 52.9) * 6.5)), 3);
    const w = 1 - tight * .22;
    u.bod.scale.set(w, 1, w); u.lace.scale.set(w, 1, 1); u.head.position.y = 2.55 + tight * .04 + pull * .02;
    u.aL.rotation.z = -.05 - pull * .08; u.aR.rotation.z = .05 + pull * .08;
    const sx = .85 + pull * .45 + (1 - tight) * .1;
    hL.position.set(-sx, 1.85, .7); hR.position.set(sx, 1.85, .7); hL.rotation.z = -1.3; hR.rotation.z = 1.3;
    setCord(cL, V(-.05, 1.85, .36), hL.position.clone().add(V(.12, 0, 0))); setCord(cR, V(.05, 1.85, .36), hR.position.clone().add(V(-.12, 0, 0)));
    camMove(cam, t, 50.25, 57.8, V(.5, 2.4, 4.8), V(.25, 2.25, 3.6), V(0, 2.0, 0), V(0, 1.95, 0));
  } };
});

// K — the comb
shot(57.8, 64.1, () => {
  const { scene, cam } = setup(0x080605, 5, 12);
  scene.add(new THREE.AmbientLight(0x303848, .45));
  scene.add(mesh(new THREE.PlaneGeometry(20, 10), stone(0x3a3632, 4), 0, 4, -3));
  const gl = girl(); gl.rotation.y = 1.25; scene.add(gl);
  const head = gl.userData.head; gl.userData.braids.forEach(b => b.visible = false);
  const hairBack = mesh(new THREE.SphereGeometry(.36, 24, 18), felt(COPPER)); hairBack.position.set(0, -.35, -.2); hairBack.scale.set(1.05, 2.0, .7); head.add(hairBack);
  const comb = new THREE.Group(); const cm = wood(0x8a5a30);
  comb.add(mesh(new THREE.BoxGeometry(.5, .1, .05), cm)); for (let i = 0; i < 12; i++) comb.add(mesh(new THREE.BoxGeometry(.018, .14, .03), cm, -.22 + i * .04, -.11, 0));
  comb.rotation.y = Math.PI / 2; const hand = mitten(0xe2b896, 1.1); hand.rotation.set(0, Math.PI / 2, -.3);
  head.add(comb, hand);
  const tear = mesh(new THREE.SphereGeometry(.03, 10, 10), new THREE.MeshStandardMaterial({ color: 0xbfe0ff, roughness: .05, metalness: .1, transparent: true, opacity: .9 })); head.add(tear);
  const c = candle(.6); c.position.set(1.0, 1.2, 1.4); scene.add(c); scene.add(mesh(new THREE.BoxGeometry(.6, .1, .5), wood(0x2a1a0e), 1.0, 1.15, 1.4));
  shadowAll(scene);
  return { scene, cam, update(t) {
    flicker(c, t, 1.5);
    const tc = twos(t); const speed = tc > 60.2 && tc < 61.8 ? 6 : 2.6;
    const ph = ((tc - 57.8) * speed) % 1;
    const y = lerp(.38, -.95, ease(ph));
    comb.position.set(-.08, y, -.48); hand.position.set(-.1, y + .12, -.68);
    head.rotation.z = tc > 61.8 ? .08 : 0; head.rotation.x = .04 * Math.sin(tc * 3);
    const tk = prog(tc, 62.0, 63.6); tear.visible = tk > 0 && tk < 1; tear.position.set(.13, lerp(-.01, -.3, tk), .31);
    camMove(cam, t, 57.8, 64.1, V(.7, 2.75, 3.4), V(.5, 2.7, 2.7), V(-.3, 2.5, 0), V(-.3, 2.5, 0));
  } };
});

// L — the dance (a shadow on the wall)
shot(64.1, 68.2, () => {
  const { scene, cam } = setup(0x0a0706);
  scene.add(new THREE.AmbientLight(0x302820, .25));
  const wall = mesh(new THREE.PlaneGeometry(20, 10), stone(0x8a7a66, 4), 0, 4, -2.5); wall.receiveShadow = true; scene.add(wall);
  scene.add(mesh(new THREE.PlaneGeometry(20, 20).rotateX(-Math.PI / 2), wood(0x4a3220)));
  const gl = girl(); gl.scale.setScalar(.8); gl.position.set(0, 0, .2); scene.add(gl);
  const c = candle(.3); c.position.set(.35, 0, 1.5); scene.add(c); c.userData.base = 16; c.userData.L.castShadow = true; c.userData.L.shadow.mapSize.set(1024, 1024); c.userData.L.distance = 14;
  shadowAll(scene);
  return { scene, cam, update(t) {
    flicker(c, t);
    const tc = twos(t), u = gl.userData;
    gl.rotation.y = tc * 3.2; gl.position.y = Math.abs(Math.sin(tc * 6.4)) * .12;
    u.aL.rotation.z = -1.2 - .3 * Math.sin(tc * 6.4); u.aR.rotation.z = 1.2 + .3 * Math.sin(tc * 6.4);
    u.skirt.scale.set(1 + .08 * Math.sin(tc * 6.4), 1, 1 + .08 * Math.sin(tc * 6.4));
    camMove(cam, t, 64.1, 68.2, V(-1.6, 1.4, 6.5), V(-1.2, 1.8, 5.2), V(.4, 2.6, -2.5), V(.4, 2.9, -2.5));
  } };
});

// M — the apple
shot(68.2, 75.6, () => {
  const { scene, cam } = setup(0x0c0907);
  scene.add(new THREE.AmbientLight(0x505868, .3));
  scene.add(mesh(new THREE.BoxGeometry(8, .2, 6), wood(0x5a3a20), 0, -.1, 0));
  const board = mesh(new THREE.CylinderGeometry(.8, .8, .08, 40), wood(0x9a6a3a), -.3, .04, -.4); scene.add(board);
  const red = felt(0xb3261e, { bumpScale: .3, roughness: .7 }), white = felt(0xefe6c6, { bumpScale: .3, roughness: .7 }), flesh = felt(0xf4ecd0, { bumpScale: .2 });
  const mkHalf = (mat, sign) => { const g = new THREE.Group(); const sp = mesh(new THREE.SphereGeometry(.32, 32, 24, sign > 0 ? 0 : Math.PI, Math.PI), mat); sp.rotation.y = Math.PI / 2; g.add(sp); const face = mesh(new THREE.CircleGeometry(.32, 32), flesh); face.rotation.y = sign > 0 ? -Math.PI / 2 : Math.PI / 2; g.add(face); for (let i = 0; i < 3; i++) g.add(mesh(new THREE.SphereGeometry(.025, 6, 6), felt(0x3a2010), sign * -.005, -.03 + i * .04, -.02 + i % 2 * .04)); return g; };
  const hW = mkHalf(white, -1), hRd = mkHalf(red, 1); scene.add(hW, hRd);
  const stem = mesh(new THREE.CylinderGeometry(.015, .02, .14, 6), wood(0x3a2410)); scene.add(stem);
  const knife = new THREE.Group(); knife.add(mesh(new THREE.BoxGeometry(.02, .5, .12), new THREE.MeshStandardMaterial({ color: 0xc8ccd0, metalness: .9, roughness: .25 }), 0, -.25, 0), mesh(new THREE.BoxGeometry(.05, .35, .1), wood(0x3a2410), 0, .17, 0)); scene.add(knife);
  const mHand = mitten(0xd9b08c, 1.5); scene.add(mHand);
  const palm = new THREE.Group(); const pm = felt(SKIN);
  const pp = mesh(new THREE.SphereGeometry(.38, 24, 16), pm); pp.scale.set(1, .25, 1.15); palm.add(pp);
  for (let i = 0; i < 4; i++) { const f = mesh(new THREE.CapsuleGeometry(.07, .3, 4, 8), pm, -.24 + i * .16, .02, -.5 - (i === 0 || i === 3 ? -.05 : 0)); f.rotation.x = Math.PI / 2 - .2; palm.add(f); }
  const th = mesh(new THREE.CapsuleGeometry(.07, .22, 4, 8), pm, .42, .02, .05); th.rotation.set(Math.PI / 2, 0, -.9); palm.add(th);
  const wrist = mesh(new THREE.CylinderGeometry(.24, .26, .9, 16), felt(0x6f7a45), 0, 0, .75); wrist.rotation.x = Math.PI / 2; palm.add(wrist);
  const ring = threadRing(.255); ring.position.set(0, 0, .38); palm.add(ring);
  palm.position.set(1.4, .12, .7); palm.rotation.y = -.5; scene.add(palm);
  const key = new THREE.SpotLight(0xffd4a0, 40, 12, .5, .7, 1.2); key.position.set(-1.5, 5, 2); key.target.position.set(.3, 0, 0); key.castShadow = true; key.shadow.mapSize.set(1024, 1024); scene.add(key, key.target);
  shadowAll(scene);
  return { scene, cam, update(t) {
    const tc = twos(t);
    const ap = easeOut(prog(tc, 69.4, 69.9));
    const base = V(-.3, lerp(1.6, .38, ap), -.4);
    const cut = prog(tc, 70.9, 71.5), split = easeOut(prog(tc, 71.4, 71.9));
    hW.position.set(base.x - split * .35, base.y - split * .04, base.z); hRd.position.set(base.x + split * .35, base.y - split * .04, base.z);
    hW.rotation.z = split * .5; hRd.rotation.z = -split * .5;
    stem.position.set(base.x - split * .35, base.y + .34, base.z); stem.visible = true;
    // mother hand: places apple, then cuts, then takes the white half
    const take = easeOut(prog(tc, 72.5, 73.4));
    hW.position.add(V(-take * 2.2, take * 1.4, -take * .6)); stem.position.add(V(-take * 2.2, take * 1.4, -take * .6));
    const give = easeOut(prog(tc, 74.2, 74.9));
    hRd.position.lerp(V(1.35, .35, .55), give); if (give > 0) hRd.rotation.z = lerp(-.5, -Math.PI / 2, give);
    knife.visible = tc > 70.6 && tc < 72.2; knife.position.set(-.3, lerp(1.0, .48, ease(cut)), -.4); knife.rotation.y = Math.PI / 2;
    if (tc < 70.6) mHand.position.set(base.x + .05, base.y + .45, base.z - .1); else if (tc < 72.4) mHand.position.set(-.3, lerp(1.45, .95, ease(cut)), -.42); else mHand.position.copy(hW.position).add(V(0, .4, 0));
    mHand.rotation.set(-1.2, 0, 0); mHand.visible = ap > 0;
    camMove(cam, t, 68.2, 75.6, V(.4, 3.4, 2.6), V(.5, 2.8, 2.0), V(.3, .2, 0), V(.5, .2, .1));
  } };
});

// N — the four objects
shot(75.6, 82.6, () => {
  const { scene, cam } = setup(0x070504, 5, 14);
  scene.add(new THREE.AmbientLight(0x40465a, .25));
  scene.add(mesh(new THREE.BoxGeometry(10, .2, 4), wood(0x4a2e18), 0, -.1, 0));
  const objs = [];
  const laces = new THREE.Group(); const lc = mesh(new THREE.TorusKnotGeometry(.22, .035, 120, 8, 2, 5), felt(0xefe2c2)); lc.rotation.x = Math.PI / 2; lc.position.y = .1; laces.add(lc); objs.push(laces);
  const comb = new THREE.Group(); const cm = wood(0x8a5a30); comb.add(mesh(new THREE.BoxGeometry(.6, .05, .12), cm, 0, .03, -.08)); for (let i = 0; i < 14; i++) comb.add(mesh(new THREE.BoxGeometry(.02, .03, .18), cm, -.27 + i * .042, .02, .07)); objs.push(comb);
  const apple = new THREE.Group(); const ah = mesh(new THREE.SphereGeometry(.26, 32, 24, 0, Math.PI), felt(0xb3261e, { bumpScale: .3 })); ah.rotation.x = -Math.PI / 2; apple.add(ah); const af = mesh(new THREE.CircleGeometry(.26, 32), felt(0xf4ecd0)); af.rotation.x = -Math.PI / 2; af.position.y = .001; apple.add(af); apple.position.y = 0; objs.push(apple);
  const shoes = new THREE.Group(); for (const sx of [-.12, .12]) { const s = mesh(new THREE.CapsuleGeometry(.08, .22, 4, 10), felt(0x8a2a24)); s.rotation.x = Math.PI / 2; s.position.set(sx, .08, 0); s.scale.set(1, 1, .6); shoes.add(s); } objs.push(shoes);
  const xs = [-2.1, -.7, .7, 2.1]; const spots = [];
  objs.forEach((o, i) => { o.position.x = xs[i]; scene.add(o); const s = new THREE.SpotLight(0xffd4a0, 0, 8, .28, .6, 1.2); s.position.set(xs[i], 3.5, 1.2); s.target = o; s.castShadow = true; s.shadow.mapSize.set(512, 512); scene.add(s); spots.push(s); });
  const curve = new THREE.CatmullRomCurve3([V(-2.5, .05, .35), V(-2.1, .12, .1), V(-1.4, .05, .45), V(-.7, .1, .1), V(0, .05, .45), V(.7, .12, .15), V(1.4, .05, .45), V(2.1, .1, .12), V(2.5, .05, .4)]);
  const thread = mesh(new THREE.TubeGeometry(curve, 300, .012, 8), felt(THREAD, { emissive: 0x400808 })); scene.add(thread);
  const total = thread.geometry.index.count;
  shadowAll(scene);
  const on = [75.84, 76.89, 77.79, 78.6];
  return { scene, cam, update(t) {
    spots.forEach((s, i) => s.intensity = 30 * easeOut(prog(t, on[i], on[i] + .25)));
    objs.forEach((o, i) => o.rotation.y = (t - 75) * .15 * (i % 2 ? 1 : -1));
    thread.geometry.setDrawRange(0, Math.floor(total * ease(prog(t, 79.86, 81.2)) / 6) * 6);
    camMove(cam, t, 75.6, 82.6, V(0, 2.4, 5.4), V(0, 2.9, 4.4), V(0, .1, 0), V(0, .1, 0));
  } };
});
shot(82.6, 90.5, () => { const { scene, cam } = setup(0x000000); return { scene, cam, update() { } }; });

// ---------- overlays ----------
const $ = id => document.getElementById(id);
const show = (id, o) => { $(id).style.opacity = clamp(o); };
const win = (t, a, b, fi = .25, fo = .25) => Math.min(prog(t, a, a + fi), 1 - prog(t, b - fo, b));
const grain = $('grain').getContext('2d');
function drawGrain(t) {
  const img = grain.createImageData(640, 360); let s = Math.floor(t * 24) * 9973 + 1;
  for (let i = 0; i < img.data.length; i += 4) { s = (s * 16807) % 2147483647; const v = s & 255; img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255; }
  grain.putImageData(img, 0, 0);
}
function project(cam, p) { const v = p.clone().project(cam); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H]; }
function arrow(x1, y1, x2, y2, k) {
  const mx = (x1 + x2) / 2 + (y2 - y1) * .25, my = (y1 + y2) / 2 - (x2 - x1) * .25;
  const len = 600;
  return `<path d="M${x1} ${y1} Q ${mx} ${my} ${x2} ${y2}" stroke="#b3261e" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-dasharray="${len}" stroke-dashoffset="${len * (1 - k)}"/>` +
    (k > .95 ? `<circle cx="${x2}" cy="${y2}" r="6" fill="#b3261e"/>` : '');
}
function overlays(t, cur) {
  // fades: hard cuts mostly; dips to black around cards
  let f = 0;
  f = Math.max(f, prog(t, 18.3, 18.32) * (1 - prog(t, 20.2, 20.3)));             // black beat
  f = Math.max(f, prog(t, 25.9, 26.2) * (1 - prog(t, 28.9, 29.2)));             // around card 1
  f = Math.max(f, prog(t, 82.2, 82.6));                                          // end
  f = Math.max(f, 1 - prog(t, 0, .35));
  show('fade', f);
  show('card1', win(t, 26.6, 28.6, .3, .3));
  show('card2', win(t, 83.1, 85.4, .3, .35));
  show('card3', win(t, 85.9, 90.5, .4, .01));
  show('sample', t > 26.2 && t < 29 ? 0 : (t > 82.6 ? 0 : 1));
  // tally for "Three times"
  const tk = [8.1, 8.35, 8.6].map(a => easeOut(prog(t, a, a + .18)));
  $('tally').style.opacity = win(t, 8.05, 9.4, .05, .2);
  $('tally').innerHTML = `<svg width="1280" height="720">${tk.map((k, i) => `<path d="M${560 + i * 70} 250 L ${600 + i * 70} 420" stroke="#b3261e" stroke-width="12" stroke-linecap="round" fill="none" stroke-dasharray="200" stroke-dashoffset="${200 * (1 - k)}"/>`).join('')}</svg>`;
  // tags
  show('tagA', win(t, 29.4, 33.4)); show('tagB', win(t, 40.8, 42.1, .2, .15)); show('tagC', win(t, 42.2, 44.25, .2, .1));
  show('place', win(t, 44.6, 46.5));
  show('quote', win(t, 55.45, 57.7, .15, .2));
  // counter on the comb
  const c = $('counter'); show('counter', win(t, 58.3, 64.0));
  let n = 1 + Math.floor((t - 58.3) * 1.2); if (t > 60.2) n = Math.min(100, 4 + Math.floor(Math.pow(prog(t, 60.2, 61.6), 1.3) * 96)); if (t > 62.6) n = 1;
  $('cnum').textContent = n; $('cnum').style.color = t > 62.6 ? '#d23b2e' : '#f3e6cc';
  show('big', win(t, 79.9, 82.5, .3, .3));
  // labels with red-thread arrows
  let svg = ''; ['lab1', 'lab2', 'lab3', 'lab4'].forEach(id => show(id, 0));
  const lab = (id, text, x, y, tx, ty, a, b) => { const o = win(t, a, b, .2, .2); const el = $(id); el.textContent = text; el.style.left = x + 'px'; el.style.top = y + 'px'; el.style.opacity = o; if (o > 0) svg += `<g opacity="${o}">${arrow(x + 40, y + 40, tx, ty, easeOut(prog(t, a, a + .5)))}</g>`; };
  if (cur && cur.cam) {
    if (t > 46.6 && t < 50.25) { const [x, y] = project(cur.cam, V(-.3, 2.75, .4)); lab('lab1', 'YOUR MOTHER', 150, 110, x, y, 46.9, 50.2); }
    if (t > 20.3 && t < 26.2) { const [x, y] = project(cur.cam, V(-.52, .36, .26)); lab('lab1', 'THE RED THREAD', 120, 520, x - 6, y + 4, 21.0, 22.3); }
    if (t > 75.6 && t < 82.6) {
      const names = [['THE LACES', 75.84], ['THE COMB', 76.89], ['THE APPLE', 77.79], ['THE DANCING', 78.6]], xs = [-2.1, -.7, .7, 2.1];
      names.forEach(([s, a], i) => { const [x, y] = project(cur.cam, V(xs[i], -.1, .6)); const el = $('lab' + (i + 1)); el.textContent = s; el.style.left = (x - 70) + 'px'; el.style.top = (y + 30) + 'px'; el.style.opacity = win(t, a, 82.3, .2, .3); });
    }
  }
  $('arrows').innerHTML = svg;
  drawGrain(t);
}

// ---------- render API ----------
window.renderAt = (t) => {
  const s = shots.find(s => t >= s.t0 && t < s.t1) || shots[shots.length - 1];
  if (!s.s) s.s = s.build();
  s.s.update(t);
  renderer.render(s.s.scene, s.s.cam);
  overlays(t, s.s);
  return true;
};
window.prebuild = () => { shots.forEach(s => { if (!s.s) s.s = s.build(); }); return true; };
Promise.all(['64px Fell', 'italic 64px Fell', '28px FellSC', '600 22px Corm'].map(f => document.fonts.load(f))).then(() => document.fonts.ready).then(() => { window.ready = true; });
