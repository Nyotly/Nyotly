// NYOTLY — full-screen 3D invitation envelope (four flaps), used by the invitation engine.
// Screen-space scene: the viewport is 2 units tall, so the envelope always fills the screen.
import {
  WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, MeshStandardMaterial, MeshBasicMaterial, PlaneGeometry, ShapeGeometry, Shape,
  CylinderGeometry, BufferGeometry, Float32BufferAttribute, Points, PointsMaterial, DirectionalLight, HemisphereLight, PointLight,
  Sprite, SpriteMaterial, AdditiveBlending, PMREMGenerator, ACESFilmicToneMapping, PCFSoftShadowMap, SRGBColorSpace, Color, MathUtils
} from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { gsap } from 'gsap';
import { canvas, tex, noise, pattern, motif, glowTexture, loadImageTexture, breathe } from './three-kit.js';

const FOV = 30, CAM_Z = 1 / Math.tan(MathUtils.degToRad(FOV / 2));

function paperTextures(aspect, lite) {
  const hpx = lite ? 1024 : 1400, wpx = Math.round(hpx * aspect);
  const map = canvas(wpx, hpx, (c, w, h) => {
    const g = c.createRadialGradient(w / 2, h * .45, 10, w / 2, h * .5, Math.max(w, h) * .75);
    g.addColorStop(0, '#7E1631'); g.addColorStop(.6, '#650D25'); g.addColorStop(1, '#45081A');
    c.fillStyle = g; c.fillRect(0, 0, w, h);
    pattern(c, w, h, 'rgba(0,0,0,.22)', 2.4, 120); c.save(); c.translate(-1.2, -1.2); pattern(c, w, h, 'rgba(255,220,200,.07)', 2.4, 120); c.restore();
    noise(c, w, h, 10);
  });
  const bump = canvas(wpx, hpx, (c, w, h) => { c.fillStyle = '#808080'; c.fillRect(0, 0, w, h); c.filter = 'blur(1.5px)'; pattern(c, w, h, '#dcdcdc', 4, 120); c.filter = 'none'; noise(c, w, h, 16); });
  return { map: tex(map), bumpMap: tex(bump, false) };
}
function floralsTexture(aspect, lite) {
  const hpx = lite ? 768 : 1024, wpx = Math.round(hpx * aspect);
  return tex(canvas(wpx, hpx, (c, w, h) => {
    const rosette = (x, y, s, rot) => {
      c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
      const g = c.createLinearGradient(-30, -30, 30, 30); g.addColorStop(0, '#F6D98B'); g.addColorStop(.5, '#C9973F'); g.addColorStop(1, '#8A6224');
      c.strokeStyle = g; c.fillStyle = g; c.lineWidth = 2.2; c.lineCap = 'round';
      c.beginPath(); c.arc(0, 0, 18, 0, Math.PI * 2); c.stroke();
      for (let i = 0; i < 6; i++) { c.save(); c.rotate(i * Math.PI / 3); c.beginPath(); c.moveTo(0, -18); c.quadraticCurveTo(10, -32, 0, -44); c.quadraticCurveTo(-10, -32, 0, -18); c.fill(); c.restore(); }
      c.beginPath(); c.moveTo(-26, 26); c.bezierCurveTo(-46, 40, -66, 36, -80, 22); c.moveTo(26, 26); c.bezierCurveTo(46, 40, 66, 36, 80, 22); c.stroke();
      c.save(); c.translate(0, 0); c.scale(.55, .55); c.stroke(motif); c.restore();
      c.restore();
    };
    const S = Math.min(w, h) / 420;
    // inside the side and bottom flaps only (never on the top flap area)
    [[.16, .32, 1.15, .2], [.1, .58, .85, -.3], [.24, .8, 1, .1], [.84, .32, 1.1, -.2], [.9, .6, .9, .35], [.76, .82, 1.05, -.1], [.5, .9, .95, 0]]
      .forEach(([x, y, s, r]) => rosette(x * w, y * h, s * S, r));
  }));
}
function cardTexture(names, date) {
  const cw = 900, ch = 1260;
  return tex(canvas(cw, ch, (c, w, h) => {
    const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#FFFDF8'); g.addColorStop(1, '#F1E5D0'); c.fillStyle = g; c.fillRect(0, 0, w, h); noise(c, w, h, 6);
    c.strokeStyle = '#C89B4A'; c.lineWidth = 4; c.strokeRect(30, 30, w - 60, h - 60); c.lineWidth = 1.5; c.strokeRect(46, 46, w - 92, h - 92);
    c.textAlign = 'center';
    c.fillStyle = '#B78A42'; c.font = 'italic 54px "Cormorant Garamond", serif'; c.fillText('The wedding of', w / 2, h * .36);
    c.fillStyle = '#650D25'; c.font = '124px "Pinyon Script", cursive';
    const [a, b] = names.split(' & '); c.fillText(a || names, w / 2, h * .5); c.font = '70px "Pinyon Script", cursive'; c.fillStyle = '#B78A42'; c.fillText('&', w / 2, h * .575);
    c.fillStyle = '#650D25'; c.font = '124px "Pinyon Script", cursive'; c.fillText(b || '', w / 2, h * .68);
    c.fillStyle = '#29202A'; c.font = '600 40px "Cormorant Garamond", serif'; c.fillText(date, w / 2, h * .8);
  }));
}
function raysTexture() {
  return tex(canvas(512, 512, (c, w) => {
    c.translate(w / 2, w / 2);
    for (let i = 0; i < 40; i++) { c.rotate(Math.PI * 2 / 40); const g = c.createLinearGradient(0, 0, 0, -w / 2); g.addColorStop(0, 'rgba(255,236,190,.55)'); g.addColorStop(1, 'rgba(255,236,190,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(-2, 0); c.lineTo(-7, -w / 2); c.lineTo(7, -w / 2); c.lineTo(2, 0); c.fill(); }
  }));
}
function shapeGeo(points, X, Y, W, yOffset = 0) {
  const s = new Shape(); points.forEach(([x, y], i) => (i ? s.lineTo(x, y) : s.moveTo(x, y))); s.closePath();
  const geo = new ShapeGeometry(s), p = geo.attributes.position, uv = [];
  for (let i = 0; i < p.count; i++) uv.push((p.getX(i) + X) / W, (p.getY(i) + yOffset + Y) / (2 * Y));
  geo.setAttribute('uv', new Float32BufferAttribute(uv, 2)); return geo;
}
function strip(a, b, width, mat) {
  const dx = b[0] - a[0], dy = b[1] - a[1], len = Math.hypot(dx, dy);
  const m = new Mesh(new PlaneGeometry(len, width), mat);
  m.position.set((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0); m.rotation.z = Math.atan2(dy, dx); return m;
}

export async function createInvite3D(host, opts = {}) {
  const lite = !!opts.lite;
  await Promise.all(['124px "Pinyon Script"', 'italic 54px "Cormorant Garamond"', '600 40px "Cormorant Garamond"'].map(f => document.fonts.load(f).catch(() => {})));
  const renderer = new WebGLRenderer({ antialias: !lite, alpha: false, powerPreference: 'high-performance', preserveDrawingBuffer: !!opts.debugCapture });
  renderer.setPixelRatio(Math.min(devicePixelRatio, lite ? 1.75 : 2));
  renderer.outputColorSpace = SRGBColorSpace; renderer.toneMapping = ACESFilmicToneMapping; renderer.toneMappingExposure = .95;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = PCFSoftShadowMap;
  renderer.setClearColor('#1A0509');
  renderer.domElement.setAttribute('aria-hidden', 'true');
  host.append(renderer.domElement);

  const scene = new Scene();
  const pmrem = new PMREMGenerator(renderer);
  await breathe();
  scene.environment = pmrem.fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .3;
  const camera = new PerspectiveCamera(FOV, 1, .05, 20); camera.position.set(0, 0, CAM_Z);

  scene.add(new HemisphereLight('#FFE9D2', '#2A0610', .9));
  const key = new DirectionalLight('#FFE6C8', 1.8); key.position.set(-1.2, 2.2, 3); key.castShadow = true;
  key.shadow.mapSize.set(lite ? 1024 : 2048, lite ? 1024 : 2048); key.shadow.radius = 5; key.shadow.bias = -.0004;
  Object.assign(key.shadow.camera, { left: -2, right: 2, top: 2, bottom: -2, near: .5, far: 8 }); scene.add(key);
  const inner = new PointLight('#FFD79A', 0, 5, 1.6); inner.position.set(0, .35, -.18); scene.add(inner);

  const world = new Group(); scene.add(world);
  const gold = new MeshStandardMaterial({ color: '#D9AE5E', metalness: 1, roughness: .28 });
  const sealTex = await loadImageTexture(opts.seal || '/seal.webp', 512);
  if (sealTex) { sealTex.center.set(.5, .5); sealTex.rotation = -Math.PI / 2; }
  const cardMap = cardTexture(opts.names || 'Amit & Janaki', opts.dateText || '');
  const card = new Mesh(new PlaneGeometry(1, 1.4), new MeshStandardMaterial({ map: cardMap, roughness: .75, emissive: new Color('#ffffff'), emissiveMap: cardMap, emissiveIntensity: .38 }));
  card.castShadow = true;
  const sealGoldSide = new MeshStandardMaterial({ color: '#C9973F', metalness: 1, roughness: .32, transparent: true });
  const sealFace = new MeshStandardMaterial({ map: sealTex, metalness: .5, roughness: .38, transparent: true });
  const seal = new Mesh(new CylinderGeometry(1, 1.04, .2, 64), [sealGoldSide, sealFace, sealGoldSide]);
  seal.rotation.x = Math.PI / 2; seal.castShadow = true;
  const glow = new Sprite(new SpriteMaterial({ map: glowTexture(), blending: AdditiveBlending, depthWrite: false, transparent: true, opacity: 0 }));
  const rays = new Mesh(new PlaneGeometry(1, 1), new MeshBasicMaterial({ map: raysTexture(), blending: AdditiveBlending, transparent: true, depthWrite: false, opacity: 0 }));
  const flash = new Mesh(new PlaneGeometry(1, 1), new MeshBasicMaterial({ color: '#FFF7E8', transparent: true, opacity: 0, depthTest: false }));
  flash.renderOrder = 10;
  const flashGlow = new Sprite(new SpriteMaterial({ map: glowTexture('rgba(255,252,240,1)', 'rgba(255,225,160,.7)'), blending: AdditiveBlending, depthTest: false, transparent: true, opacity: 0 }));
  flashGlow.renderOrder = 11;
  scene.add(flash, flashGlow);

  // sparkles
  const sparkTex = glowTexture('rgba(255,250,230,1)', 'rgba(255,214,140,.6)');
  const N = lite ? 40 : 90, pos = new Float32Array(N * 3), seed = new Float32Array(N);
  const sg = new BufferGeometry(); sg.setAttribute('position', new Float32BufferAttribute(pos, 3));
  const sparks = new Points(sg, new PointsMaterial({ map: sparkTex, size: .035, transparent: true, opacity: 0, blending: AdditiveBlending, depthWrite: false, color: '#FFE3A8' }));
  scene.add(sparks);

  let parts = null, X = 1, Y = 1, W = 2, hinge = null, floralMat = null;
  const disposeParts = () => { if (!parts) return; world.remove(parts); parts.traverse(o => { if (o.geometry) o.geometry.dispose(); }); };

  // build all screen-shaped geometry for the current aspect ratio
  async function build(aspect) {
    disposeParts();
    X = aspect; Y = 1; W = 2 * aspect;
    const p = paperTextures(aspect, lite); await breathe();
    const paper = tint => new MeshStandardMaterial({ ...p, bumpScale: 1.4, roughness: .78, color: new Color(tint) });
    const insideMat = new MeshStandardMaterial({ map: tex(canvas(256, 512, (c, w, h) => { const g = c.createRadialGradient(w / 2, h * .35, 4, w / 2, h * .4, h * .7); g.addColorStop(0, '#5A1A1F'); g.addColorStop(1, '#12030A'); c.fillStyle = g; c.fillRect(0, 0, w, h); })), roughness: 1 });
    const g = new Group();
    const inside = new Mesh(new PlaneGeometry(W, 2), insideMat); inside.position.z = -.3; inside.receiveShadow = true; g.add(inside);
    const lip = .004 * Math.max(1, 1 / aspect);
    const left = new Mesh(shapeGeo([[-X, Y], [-X + .52 * W, 0], [-X, -Y]], X, Y, W), paper('#cdbfc2'));
    const right = new Mesh(shapeGeo([[X, Y], [X - .52 * W, 0], [X, -Y]], X, Y, W), paper('#cdbfc2'));
    const bottom = new Mesh(shapeGeo([[-X, -Y], [0, -Y + 1.08 * Y], [X, -Y]], X, Y, W), paper('#e4d8da')); // apex 46% from the top, as in the CSS design
    left.position.z = 0; right.position.z = 0; bottom.position.z = .01;
    [left, right, bottom].forEach(m => { m.castShadow = true; m.receiveShadow = true; g.add(m); });
    const ew = .0075;
    [[[-X, Y], [-X + .52 * W, 0]], [[-X + .52 * W, 0], [-X, -Y]], [[X, Y], [X - .52 * W, 0]], [[X - .52 * W, 0], [X, -Y]]].forEach(([a, b]) => { const s = strip(a, b, ew, gold); s.position.z = .006; g.add(s); });
    [[[-X, -Y], [0, -Y + 1.08 * Y]], [[0, -Y + 1.08 * Y], [X, -Y]]].forEach(([a, b]) => { const s = strip(a, b, ew, gold); s.position.z = .016; g.add(s); });
    // embossed gold florals on the side/bottom flaps (glow during the opening)
    const ft = floralsTexture(aspect, lite);
    floralMat = new MeshStandardMaterial({ map: ft, transparent: true, metalness: .9, roughness: .35, emissive: new Color('#F2B84B'), emissiveMap: ft, emissiveIntensity: 0, opacity: .34, depthWrite: false });
    const florals = new Mesh(new PlaneGeometry(W, 2), floralMat); florals.position.z = .018; g.add(florals);
    // top flap, hinged on the top edge
    hinge = new Group(); hinge.position.set(0, Y, .03);
    const top = new Mesh(shapeGeo([[-X, 0], [X, 0], [0, -1.12 * Y]], X, Y, W, Y), paper('#ffffff'));
    top.castShadow = true; top.receiveShadow = true; hinge.add(top);
    [[[-X, 0], [0, -1.12 * Y]], [[0, -1.12 * Y], [X, 0]]].forEach(([a, b]) => { const s = strip(a, b, ew * 1.2, gold); s.position.z = .003; hinge.add(s); });
    g.add(hinge);
    // card, seal, light
    const cw = Math.min(.72 * W, 1.05);
    card.scale.set(cw, cw, 1); card.position.set(0, -.14 * cw * 1.4, -.12); g.add(card);
    const r = (opts.sealRadius?.() ?? .2);
    seal.scale.set(r, r, r); seal.position.set(0, opts.sealY?.() ?? -.02, .07); g.add(seal);
    glow.position.set(0, .3, -.2); glow.scale.set(.1, .1, 1); g.add(glow);
    rays.position.set(0, .35, -.22); rays.scale.set(4.2, 4.2, 1); g.add(rays);
    parts = g; world.add(g);
    flash.position.set(0, 0, 2.2); flash.scale.set(4, 4, 1); flashGlow.position.set(0, .3, 2); flashGlow.scale.set(.2, .2, 1);
    for (let i = 0; i < N; i++) { pos[i * 3] = (Math.random() - .5) * W; pos[i * 3 + 1] = (Math.random() - .5) * 2; pos[i * 3 + 2] = .1 + Math.random() * .6; seed[i] = Math.random() * 10; }
    sg.attributes.position.needsUpdate = true;
  }

  let aspect = 0, w = 1, h = 1;
  async function resize() {
    w = host.clientWidth || innerWidth; h = host.clientHeight || innerHeight;
    renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix();
    if (Math.abs(camera.aspect - aspect) > .01 && !tl) { aspect = camera.aspect; await build(aspect); }
    invalidate(800);
  }

  /* render on demand */
  let running = false, until = 0, last = 0, sim = 0, raf = 0, visible = !document.hidden, tl = null, done = false;
  const tilt = { x: 0, y: 0, tx: 0, ty: 0 };
  function invalidate(ms = 1000) { until = Math.max(until, performance.now() + ms); if (!running && visible && !done) { running = true; raf = requestAnimationFrame(loop); } }
  function loop(now) {
    if (!visible || done || now > until) { running = false; return; }
    raf = requestAnimationFrame(loop);
    const fps = tl ? 60 : 30; if (now - last < 1000 / fps - 2) return;
    sim += Math.min(.1, (now - (last || now)) / 1000); last = now;
    tilt.x += (tilt.tx - tilt.x) * .06; tilt.y += (tilt.ty - tilt.y) * .06;
    world.rotation.y = tilt.x * .045; world.rotation.x = -tilt.y * .035;
    seal.position.z = (seal.userData.z ?? .07) + Math.sin(sim * 1.6) * .004;
    rays.rotation.z = sim * .06;
    const p = sg.attributes.position;
    for (let i = 0; i < N; i++) { let y = p.getY(i) + .0015; if (y > 1.1) y = -1.1; p.setY(i, y); p.setX(i, p.getX(i) + Math.sin(sim * .7 + seed[i]) * .0006); }
    p.needsUpdate = true;
    renderer.render(scene, camera);
  }
  const keepAlive = setInterval(() => { if (!tl && !done) invalidate(1200); }, 1000); // gentle idle shimmer while waiting for the tap
  const onVis = () => { visible = !document.hidden; if (visible) invalidate(1500); };
  document.addEventListener('visibilitychange', onVis);
  const pt = opts.pointerTarget || host;
  const onMove = e => { tilt.tx = (e.clientX / innerWidth - .5) * 2; tilt.ty = (e.clientY / innerHeight - .5) * 2; invalidate(1200); };
  pt.addEventListener('pointermove', onMove);
  const ro = new ResizeObserver(() => resize()); ro.observe(host);

  /* opening timeline — durations come from the template config */
  function open() {
    if (tl) return tl.then();
    const T = Object.fromEntries(Object.entries(opts.timing || { seal: 320, glow: 450, flap: 850, card: 650, light: 600 }).map(([k, v]) => [k, v / 1000]));
    seal.material.forEach(m => { m.needsUpdate = true; });
    tl = gsap.timeline({ onUpdate: () => invalidate(300) });
    tl.to(seal.scale, { x: '*=1.15', y: '*=1.15', z: '*=1.15', duration: T.seal * .45, ease: 'power1.out' })
      .to(seal.position, { z: 1.4, y: '-=.18', duration: T.seal * 1.2, ease: 'power2.in' }, '>')
      .to(seal.rotation, { z: -1, duration: T.seal * 1.2 }, '<')
      .to([sealFace, sealGoldSide], { opacity: 0, duration: T.seal * .6, onComplete: () => { seal.visible = false; } }, '<.12')
      .to(floralMat, { emissiveIntensity: 1.35, opacity: 1, duration: T.glow + T.flap * .5, ease: 'power1.out' }, '<')
      .to(inner, { intensity: 9, duration: T.glow + T.flap * .5 }, '<')
      .to(glow.material, { opacity: 1, duration: T.glow }, '<.1')
      .to(glow.scale, { x: 3.2, y: 3.2, duration: T.glow + T.flap, ease: 'power2.out' }, '<')
      .to(sparks.material, { opacity: .8, duration: T.glow }, '<')
      .to(hinge.rotation, { x: -Math.PI * .96, duration: T.flap, ease: 'power2.inOut' }, `<${T.glow * .5}`)
      .to(rays.material, { opacity: .85, duration: T.flap * .8 }, '<.2')
      .to(card.position, { y: .42 * card.scale.y * 1.4, z: -.06, duration: T.card + .15, ease: 'power2.out' }, `>-${T.flap * .25}`)
      .to(flashGlow.material, { opacity: 1, duration: T.light * .7, ease: 'power2.in' }, `>-${T.card * .3}`)
      .to(flashGlow.scale, { x: 7, y: 7, duration: T.light, ease: 'power2.in' }, '<')
      .to(flash.material, { opacity: 1, duration: T.light * .6, ease: 'power1.in' }, `<${T.light * .4}`);
    return tl.then();
  }

  await build(aspect = (host.clientWidth || innerWidth) / (host.clientHeight || innerHeight));
  renderer.setSize(host.clientWidth || innerWidth, host.clientHeight || innerHeight, false);
  camera.aspect = aspect; camera.updateProjectionMatrix();
  await breathe();
  try { await renderer.compileAsync(scene, camera); } catch { renderer.compile(scene, camera); }
  invalidate(2000);
  return {
    open,
    destroy() { done = true; tl?.kill(); cancelAnimationFrame(raf); clearInterval(keepAlive); ro.disconnect(); document.removeEventListener('visibilitychange', onVis); pt.removeEventListener('pointermove', onMove); disposeParts(); renderer.dispose(); pmrem.dispose(); renderer.domElement.remove(); }
  };
}
