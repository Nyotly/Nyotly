// NYOTLY — 3D Living Envelope (Three.js + GSAP). Bundled by esbuild into /lab/envelope3d.js.
// Loaded lazily, only on capable devices. Renders on demand and pauses when hidden.
import {
  WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, MeshStandardMaterial, MeshBasicMaterial, ShadowMaterial,
  PlaneGeometry, ShapeGeometry, Shape, CylinderGeometry, BufferGeometry, Float32BufferAttribute, Points, PointsMaterial,
  CanvasTexture, SRGBColorSpace, DirectionalLight, HemisphereLight, PointLight, Sprite, SpriteMaterial, AdditiveBlending,
  FrontSide, BackSide, PMREMGenerator, ACESFilmicToneMapping, PCFSoftShadowMap, Raycaster, Vector2, MathUtils
} from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { gsap } from 'gsap';

const W = 3, H = 2.1;           // envelope size (scene units)
const V = 0.54, FLAP = 0.58;     // pocket notch depth / flap depth (fraction of H)

/* ───────── procedural textures ───────── */
function canvas(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; }
function tex(c, srgb = true) { const t = new CanvasTexture(c); if (srgb) t.colorSpace = SRGBColorSpace; t.anisotropy = 4; return t; }
const motif = new Path2D('M35 12c6 5 6 15 0 20-6-5-6-15 0-20zM35 32c-8 0-14 5-17 11 8 1 14-4 17-11zM35 32c8 0 14 5 17 11-8 1-14-4-17-11zM35 32v14');
const noiseTiles = {};
function noise(ctx, w, h, a) {
  if (!noiseTiles[a]) noiseTiles[a] = canvas(128, 128, (c) => { const d = c.createImageData(128, 128); for (let i = 0; i < d.data.length; i += 4) { const v = Math.random() < .5 ? 0 : 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = Math.random() * a * 1.6; } c.putImageData(d, 0, 0); });
  ctx.save(); ctx.fillStyle = ctx.createPattern(noiseTiles[a], 'repeat'); ctx.fillRect(0, 0, w, h); ctx.restore();
}
function pattern(ctx, w, h, style, lw = 2.2, step = 96) {
  ctx.save(); ctx.strokeStyle = style; ctx.lineWidth = lw; ctx.lineCap = 'round';
  for (let y = -40, r = 0; y < h + 40; y += step * .86, r++) for (let x = (r % 2) * step / 2 - 40; x < w + 40; x += step) { ctx.save(); ctx.translate(x, y); ctx.scale(step / 70, step / 70); ctx.stroke(motif); ctx.restore(); }
  ctx.restore();
}
let CW = 1024, CH = Math.round(1024 * H / W);
// paper colour + emboss bump + gold rims (metalness/roughness maps share the rim drawing)
function paperSet(rims) {
  const map = canvas(CW, CH, (c, w, h) => {
    const g = c.createLinearGradient(0, 0, w * .3, h); g.addColorStop(0, '#FBF3E3'); g.addColorStop(.6, '#F1E2C6'); g.addColorStop(1, '#E3CFAA');
    c.fillStyle = g; c.fillRect(0, 0, w, h); pattern(c, w, h, 'rgba(201,164,98,.35)'); noise(c, w, h, 10);
    rims(c, w, h, '#D7AE5E', 9);
  });
  const bump = canvas(CW, CH, (c, w, h) => { c.fillStyle = '#808080'; c.fillRect(0, 0, w, h); c.filter = 'blur(1.4px)'; pattern(c, w, h, '#e6e6e6', 4); c.filter = 'none'; noise(c, w, h, 18); rims(c, w, h, '#ffffff', 9); });
  const metal = canvas(CW, CH, (c, w, h) => { c.fillStyle = '#000'; c.fillRect(0, 0, w, h); rims(c, w, h, '#fff', 9); });
  const rough = canvas(CW, CH, (c, w, h) => { c.fillStyle = '#e8e8e8'; c.fillRect(0, 0, w, h); rims(c, w, h, '#3a3a3a', 9); });
  return { map: tex(map), bumpMap: tex(bump, false), metalnessMap: tex(metal, false), roughnessMap: tex(rough, false) };
}
const strokeLines = (pts) => (c, w, h, color, lw) => {
  c.save(); c.strokeStyle = color; c.lineWidth = lw; c.lineJoin = 'round';
  for (const line of pts) { c.beginPath(); line.forEach(([x, y], i) => (i ? c.lineTo(x * w, y * h) : c.moveTo(x * w, y * h))); c.stroke(); }
  c.restore();
};
function liningTexture() {
  return tex(canvas(CW, CH, (c, w, h) => {
    const g = c.createRadialGradient(w / 2, h * .35, 20, w / 2, h * .4, w * .7); g.addColorStop(0, '#7E1A35'); g.addColorStop(1, '#3E0614');
    c.fillStyle = g; c.fillRect(0, 0, w, h); pattern(c, w, h, 'rgba(228,201,142,.32)', 2, 80); noise(c, w, h, 8);
    c.strokeStyle = '#D7AE5E'; c.lineWidth = 8; c.strokeRect(6, 6, w - 12, h - 12);
  }));
}
async function cardTexture(names, date) {
  await Promise.all(['72px "Pinyon Script"', '40px "Instrument Serif"', '700 20px Manrope'].map(f => document.fonts.load(f).catch(() => {})));
  const cw = 1024, ch = Math.round(1024 * .86 / .9 * H / W);
  return tex(canvas(cw, ch, (c, w, h) => {
    const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#FBF4E6'); g.addColorStop(1, '#EFE1C8'); c.fillStyle = g; c.fillRect(0, 0, w, h); noise(c, w, h, 6);
    c.strokeStyle = '#C89B4A'; c.lineWidth = 4; c.strokeRect(26, 26, w - 52, h - 52); c.lineWidth = 1.5; c.strokeRect(40, 40, w - 80, h - 80);
    c.textAlign = 'center'; c.fillStyle = '#650D25';
    c.font = '92px "Pinyon Script"'; c.fillText('You’re', w / 2, h * .3);
    c.font = '170px "Pinyon Script"'; c.fillText('Invited', w / 2, h * .52);
    c.strokeStyle = '#B78A42'; c.lineWidth = 2; c.beginPath(); c.moveTo(w * .32, h * .6); c.lineTo(w * .45, h * .6); c.moveTo(w * .55, h * .6); c.lineTo(w * .68, h * .6); c.stroke();
    c.fillStyle = '#B78A42'; c.beginPath(); c.moveTo(w / 2, h * .6 - 9); c.lineTo(w / 2 + 9, h * .6); c.lineTo(w / 2, h * .6 + 9); c.lineTo(w / 2 - 9, h * .6); c.fill();
    c.fillStyle = '#29202A'; c.font = '64px "Instrument Serif"'; c.fillText(names, w / 2, h * .73);
    c.fillStyle = '#B78A42'; c.font = '700 26px Manrope'; c.letterSpacing = '6px'; c.fillText(date, w / 2, h * .82);
  }));
}
function glowTexture(inner = 'rgba(255,240,205,1)', mid = 'rgba(242,184,75,.45)') {
  return tex(canvas(256, 256, (c, w) => { const g = c.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); g.addColorStop(0, inner); g.addColorStop(.35, mid); g.addColorStop(1, 'rgba(242,184,75,0)'); c.fillStyle = g; c.fillRect(0, 0, w, w); }));
}
function loadImageTexture(src, size = 1024) {
  return new Promise(res => { const im = new Image(); im.decoding = 'async'; im.onload = () => { const r = im.naturalHeight / im.naturalWidth || 1; res(tex(canvas(size, Math.round(size * r), (c, w, h) => c.drawImage(im, 0, 0, w, h)))); }; im.onerror = () => res(null); im.src = src; });
}
function uvFromBounds(geo, x0, y0, w, h) {
  const p = geo.attributes.position, uv = [];
  for (let i = 0; i < p.count; i++) uv.push((p.getX(i) - x0) / w, (p.getY(i) - y0) / h);
  geo.setAttribute('uv', new Float32BufferAttribute(uv, 2)); return geo;
}

/* ───────── scene ───────── */
// give the browser a chance to handle taps/scroll between heavy setup steps
const breathe = () => new Promise(r => (window.scheduler?.yield ? scheduler.yield().then(r) : setTimeout(r, 0)));
export async function createEnvelope3D(host, opts = {}) {
  const lite = !!opts.lite;                       // mobile-tier quality
  if (lite) { CW = 768; CH = Math.round(768 * H / W); }
  await breathe();
  const lining = liningTexture();
  await breathe();
  const renderer = new WebGLRenderer({ antialias: !lite, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(devicePixelRatio, lite ? 1.5 : 2));
  renderer.outputColorSpace = SRGBColorSpace; renderer.toneMapping = ACESFilmicToneMapping; renderer.toneMappingExposure = .82;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = PCFSoftShadowMap;
  renderer.domElement.setAttribute('aria-hidden', 'true');
  host.append(renderer.domElement);

  const scene = new Scene();
  const pmrem = new PMREMGenerator(renderer);
  await breathe();
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = .38;
  const camera = new PerspectiveCamera(30, 1, .1, 50); camera.position.set(0, .15, 8.2); camera.lookAt(0, 0, 0);

  scene.add(new HemisphereLight('#FFF3E0', '#6B2A35', .75));
  const key = new DirectionalLight('#FFEBCF', 2.1); key.position.set(-3, 4.5, 6); key.castShadow = true;
  key.shadow.mapSize.set(lite ? 512 : 1024, lite ? 512 : 1024); key.shadow.radius = 6; key.shadow.bias = -.0005;
  Object.assign(key.shadow.camera, { left: -3, right: 3, top: 3, bottom: -3, near: 1, far: 15 });
  scene.add(key);
  const inner = new PointLight('#FFD79A', 0, 6, 2); inner.position.set(0, .35, .12); scene.add(inner);

  // shadow catcher behind the envelope (transparent except for the shadow)
  const catcher = new Mesh(new PlaneGeometry(12, 9), new ShadowMaterial({ opacity: .13, color: '#3A0614' }));
  catcher.position.z = -.55; catcher.receiveShadow = true; scene.add(catcher);

  const env = new Group(); env.rotation.z = -.09; scene.add(env);
  const float = new Group(); env.add(float);

  // back panel = inside lining
  const back = new Mesh(new PlaneGeometry(W, H), new MeshStandardMaterial({ map: lining, roughness: .85 }));
  back.castShadow = true; float.add(back);

  // card
  const cardW = W * .9, cardH = H * .86;
  await breathe();
  const card = new Mesh(new PlaneGeometry(cardW, cardH), new MeshStandardMaterial({ map: await cardTexture(opts.names || 'Aarav & Meera', opts.date || '20 · 02 · 2027 · JAIPUR'), roughness: .7 }));
  card.position.set(0, -.02, .006); card.castShadow = true; float.add(card);

  // pocket (front) with V notch
  const ps = new Shape(); ps.moveTo(-W / 2, H / 2); ps.lineTo(0, H / 2 - V * H); ps.lineTo(W / 2, H / 2); ps.lineTo(W / 2, -H / 2); ps.lineTo(-W / 2, -H / 2); ps.closePath();
  const pocketRims = strokeLines([[[0, 0], [.5, V], [1, 0]], [[.004, 0], [.004, .996], [.996, .996], [.996, 0]]]);
  await breathe();
  const pocketMat = new MeshStandardMaterial({ ...paperSet(pocketRims), metalness: 1, roughness: 1, bumpScale: 1.2, color: '#ffffff' });
  const pocket = new Mesh(uvFromBounds(new ShapeGeometry(ps), -W / 2, -H / 2, W, H), pocketMat);
  pocket.position.z = .014; pocket.castShadow = true; pocket.receiveShadow = true; float.add(pocket);

  // flap: hinged at the top edge; ivory outside, burgundy lining inside
  const fs = new Shape(); fs.moveTo(-W / 2, 0); fs.lineTo(W / 2, 0); fs.lineTo(0, -FLAP * H); fs.closePath();
  const flapGeo = uvFromBounds(new ShapeGeometry(fs), -W / 2, -H, W, H);
  const flapRims = strokeLines([[[0, 0], [.5, FLAP], [1, 0]], [[0, .004], [1, .004]]]);
  await breathe();
  const flapOut = new Mesh(flapGeo, new MeshStandardMaterial({ ...paperSet(flapRims), metalness: 1, roughness: 1, bumpScale: 1.2, side: FrontSide }));
  const flapIn = new Mesh(flapGeo, new MeshStandardMaterial({ map: lining, roughness: .8, side: BackSide }));
  flapOut.castShadow = true;
  const hinge = new Group(); hinge.position.set(0, H / 2, .022); hinge.add(flapOut, flapIn); float.add(hinge);

  // wax seal: gold disc, the real NYOTLY seal on its face
  const sealTex = await loadImageTexture(opts.seal || '/seal.webp', 512);
  if (sealTex) { sealTex.center.set(.5, .5); sealTex.rotation = -Math.PI / 2; }
  const gold = new MeshStandardMaterial({ color: '#C9973F', metalness: 1, roughness: .32 });
  const seal = new Mesh(new CylinderGeometry(.33, .35, .07, 64), [gold, new MeshStandardMaterial({ map: sealTex, metalness: .55, roughness: .38 }), gold]);
  seal.rotation.x = Math.PI / 2;
  seal.position.set(0, H / 2 - FLAP * H + .04, .07); seal.castShadow = true; float.add(seal);

  // light from inside + sparkles
  const glow = new Sprite(new SpriteMaterial({ map: glowTexture(), blending: AdditiveBlending, depthWrite: false, transparent: true, opacity: 0 }));
  glow.position.set(0, .35, .02); glow.scale.set(.1, .1, 1); float.add(glow);
  const sparkTex = glowTexture('rgba(255,250,230,1)', 'rgba(255,214,140,.6)');
  const N = lite ? 50 : 110, pos = new Float32Array(N * 3), seed = new Float32Array(N);
  for (let i = 0; i < N; i++) { pos[i * 3] = (Math.random() - .5) * 7; pos[i * 3 + 1] = (Math.random() - .5) * 4.6; pos[i * 3 + 2] = Math.random() * 2 - .6; seed[i] = Math.random() * 10; }
  const sg = new BufferGeometry(); sg.setAttribute('position', new Float32BufferAttribute(pos, 3));
  const sparks = new Points(sg, new PointsMaterial({ map: sparkTex, size: .07, transparent: true, opacity: .55, blending: AdditiveBlending, depthWrite: false, color: '#FFE3A8' }));
  scene.add(sparks);
  const BN = lite ? 40 : 80, bpos = new Float32Array(BN * 3), bvel = [];
  for (let i = 0; i < BN; i++) { const a = Math.random() * Math.PI * 2, s = .6 + Math.random() * 1.6; bvel.push([Math.cos(a) * s, Math.sin(a) * s * .7 + .6, Math.random() * .8]); }
  const bg = new BufferGeometry(); bg.setAttribute('position', new Float32BufferAttribute(bpos, 3));
  const burst = new Points(bg, new PointsMaterial({ map: sparkTex, size: .11, transparent: true, opacity: 0, blending: AdditiveBlending, depthWrite: false, color: '#FFD98A' }));
  burst.position.set(0, .4, .2); float.add(burst);

  // floating florals (the site's own floral artwork)
  const flowers = [];
  const floralSet = [['/img/home/florals-left.svg', -1.75, -1.05, .35, 1.7], ['/img/home/florals-right.svg', 1.8, -1.0, .3, 1.6]]
    .filter(f => (opts.florals || 'both') === 'both' || (opts.florals === 'right' && f[1] > 0));
  for (const [src, x, y, z, s] of floralSet) {
    const t = await loadImageTexture(src, 640); if (!t) continue;
    const m = new Mesh(new PlaneGeometry(s, s * 1.25), new MeshBasicMaterial({ map: t, transparent: true, depthWrite: false }));
    m.position.set(x, y, z); m.userData.base = { x, y }; env.add(m); flowers.push(m);
  }

  /* ───────── sizing, visibility, render-on-demand ───────── */
  let w = 1, h = 1;
  const resize = () => {
    w = host.clientWidth || 1; h = host.clientHeight || 1;
    renderer.setSize(w, h, false); camera.aspect = w / h;
    // keep the envelope + rising card in frame; fitWidth = scene units visible edge to edge
    camera.position.z = opts.fitWidth
      ? opts.fitWidth / (2 * Math.tan(MathUtils.degToRad(camera.fov / 2)) * camera.aspect)
      : Math.max(7.4, 7.4 * (1.15 / Math.min(camera.aspect, 1.15)));
    camera.updateProjectionMatrix(); if (!tl) camera.lookAt(0, 0, 0); invalidate();
  };
  const ro = new ResizeObserver(resize); ro.observe(host);

  let visible = true, running = false, until = 0, last = 0, raf = 0;
  const target = new Vector2(), tilt = new Vector2();
  const state = { open: 0, burst: 0, settle: 0 };
  let lastInput = performance.now(), sim = 0;
  const busy = () => (tl && tl.isActive()) || performance.now() - lastInput < 1500;
  function invalidate(ms = 1200) { until = Math.max(until, performance.now() + ms); if (!running && visible && !document.hidden) { running = true; raf = requestAnimationFrame(loop); } }
  function loop(now) {
    if (!visible || document.hidden || now > until) { running = false; return; }
    raf = requestAnimationFrame(loop);
    const fps = busy() ? 60 : 30;
    if (now - last < 1000 / fps - 2) return;
    sim += Math.min(.1, (now - (last || now)) / 1000); last = now;
    const t = sim;
    tilt.lerp(target, .07);
    env.rotation.y = tilt.x * .32; env.rotation.x = -tilt.y * .22;
    float.position.y = Math.sin(t * .9) * .05 * (1 - state.settle);
    for (const f of flowers) { f.position.x = f.userData.base.x + tilt.x * .12; f.position.y = f.userData.base.y + Math.sin(t * .7 + f.userData.base.x) * .03; }
    const p = sg.attributes.position;
    for (let i = 0; i < N; i++) { let y = p.getY(i) + .0025; if (y > 2.4) y = -2.4; p.setY(i, y); p.setX(i, p.getX(i) + Math.sin(t * .6 + seed[i]) * .0012); }
    p.needsUpdate = true; sparks.material.opacity = .4 + Math.sin(t * 1.7) * .12;
    if (state.burst > 0 && state.burst < 1) {
      const bp = bg.attributes.position, k = state.burst;
      for (let i = 0; i < BN; i++) bp.setXYZ(i, bvel[i][0] * k * 1.6, bvel[i][1] * k * 1.4 - k * k * .8, bvel[i][2] * k);
      bp.needsUpdate = true; burst.material.opacity = (1 - k) * .95;
    }
    renderer.render(scene, camera);
  }
  const io = new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) invalidate(4000); }, { threshold: .01 });
  io.observe(host);
  const onVis = () => { if (!document.hidden) invalidate(3000); };
  document.addEventListener('visibilitychange', onVis);
  // idle float/sparkle keeps rendering only while the scene is on screen; it stops when off-screen or tab hidden
  // idle float/sparkles run while on screen, before opening, and for 15 s after the last interaction
  const keepAlive = setInterval(() => { if (visible && !document.hidden && state.open < 1 && performance.now() - lastInput < 15000) invalidate(1500); }, 1000);

  // pointer / touch tilt
  const onMove = e => { lastInput = performance.now(); const r = host.getBoundingClientRect(); target.set(((e.clientX - r.left) / r.width - .5) * 2, ((e.clientY - r.top) / r.height - .5) * 2); invalidate(1500); };
  const onLeave = () => { target.set(0, 0); invalidate(1500); };
  const pt = opts.pointerTarget || host;
  pt.addEventListener('pointermove', onMove); pt.addEventListener('pointerleave', onLeave);

  // tap on the envelope opens it
  const ray = new Raycaster(), ndc = new Vector2();
  const onTap = e => {
    lastInput = performance.now();
    const r = host.getBoundingClientRect(); ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ndc, camera);
    if (ray.intersectObjects([pocket, flapOut, seal, back], false).length) open();
  };
  if (!opts.pointerTarget) host.addEventListener('click', onTap);

  /* ───────── opening timeline ───────── */
  let tl = null;
  function open() {
    if (tl) return tl;
    opts.onOpenStart?.(); lastInput = performance.now();
    const k = lite ? .85 : 1;
    tl = gsap.timeline({ defaults: { ease: 'power2.inOut' }, onUpdate: () => invalidate(400), onComplete: () => { state.settle = 1; state.open = 1; opts.onOpened?.(); invalidate(2500); } });
    tl.to(seal.scale, { x: 1.12, y: 1.12, z: 1.12, duration: .16 * k, ease: 'power1.out' })
      .to(seal.position, { z: .9, y: seal.position.y - .25, duration: .42 * k, ease: 'power2.in' }, '>')
      .to(seal.rotation, { z: -.9, duration: .42 * k }, '<')
      .to(seal.material[1], { opacity: 0, duration: .25 * k, onStart: () => seal.material.forEach(m => { m.transparent = true; m.needsUpdate = true; }) }, '<.18')
      .to(seal.material[0], { opacity: 0, duration: .25 * k, onComplete: () => { seal.visible = false; } }, '<')
      .to(inner, { intensity: 14, duration: .7 * k, ease: 'power1.out' }, '<.05')
      .to(glow.material, { opacity: .95, duration: .5 * k }, '<')
      .to(glow.scale, { x: 3.2, y: 3.2, duration: 1.1 * k, ease: 'power2.out' }, '<')
      .to(hinge.rotation, { x: -Math.PI * .97, duration: .9 * k, ease: 'power2.inOut' }, '<.05')
      .to(state, { burst: 1, duration: 1.4 * k, ease: 'power1.out' }, '<.35')
      .to(card.position, { y: H * .62, duration: .75 * k, ease: 'power2.out' }, '>-.25')
      .to(card.position, { z: .42, duration: .5 * k }, '>-.1')
      .to(card.position, { y: H * .36, duration: .6 * k, ease: 'power2.inOut' }, '<')
      .to(card.scale, { x: 1.14, y: 1.14, duration: .6 * k }, '<')
      .to(camera.position, { y: .55, duration: .9 * k, onUpdate: () => camera.lookAt(0, .35, 0) }, '<-.3')
      .to(inner, { intensity: 3, duration: .8 }, '>-.2')
      .to(glow.material, { opacity: .3, duration: .8 }, '<').to(glow.position, { z: -.05, duration: .01 }, '<');
    return tl;
  }
  function reset() {
    tl?.kill(); tl = null; state.open = 0; state.burst = 0; state.settle = 0;
    seal.visible = true; seal.scale.set(1, 1, 1); seal.position.set(0, H / 2 - FLAP * H + .04, .07); seal.rotation.z = 0; seal.material.forEach(m => { m.opacity = 1; });
    inner.intensity = 0; glow.material.opacity = 0; glow.scale.set(.1, .1, 1); glow.position.z = .02; hinge.rotation.x = 0;
    card.position.set(0, -.02, .006); card.scale.set(1, 1, 1); camera.position.set(0, .15, camera.position.z); camera.lookAt(0, 0, 0);
    burst.material.opacity = 0; lastInput = performance.now(); invalidate(3000);
  }

  await breathe();
  resize();
  try { await renderer.compileAsync(scene, camera); } catch { renderer.compile(scene, camera); }
  await breathe(); invalidate(4000);
  return {
    open, reset,
    get isOpen() { return !!tl; },
    destroy() { pt.removeEventListener('pointermove', onMove); pt.removeEventListener('pointerleave', onLeave); cancelAnimationFrame(raf); clearInterval(keepAlive); io.disconnect(); ro.disconnect(); document.removeEventListener('visibilitychange', onVis); renderer.dispose(); pmrem.dispose(); renderer.domElement.remove(); },
    stats: () => ({ calls: renderer.info.render.calls, triangles: renderer.info.render.triangles, textures: renderer.info.memory.textures })
  };
}
