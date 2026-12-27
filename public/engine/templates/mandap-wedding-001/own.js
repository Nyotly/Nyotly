// Mandap, second edition. Every picture is a 3D scene modelled for this design and lit like a photograph (scripts/art/mandap3d): the mandap, its
// flowers, velvet, brass and lamps. The opening is a real curtain of garlands: each strand is a hanging chain that follows the guest's finger,
// swings, and is drawn aside while the lens finds the lit mandap behind it. The cover is that same picture, so nothing jumps. Inside, each part
// has its own set: an ivory card on velvet, an urli of floating lamps for the days, garlands for the couple, one still life for each function.
import { h } from '../../render.js';
import { ownOpening, loop, onScroll } from '../../openings/shell.js';
const A = '/engine/templates/mandap-wedding-001/assets/', im = src => { const i = new Image(); i.decoding = 'async'; i.src = A + src; return i; };
const wide = () => matchMedia('(min-aspect-ratio: 1/1)').matches;
// where the fire and the lamps stand in the picture, as a share of its width and height: x, y, size
const LIT = { tall: [[.505, .776, 1.5], [.255, .851, .42], [.38, .851, .42], [.50, .851, .42], [.62, .851, .42], [.745, .851, .42], [.036, .91, .6], [.215, .882, .55], [.13, .897, .55], [.78, .882, .55], [.87, .897, .55], [.965, .91, .6]], wide: [[.65, .782, 1.5], [.606, .845, .4], [.632, .845, .4], [.668, .845, .4], [.694, .845, .4], [.55, .885, .5], [.75, .885, .5]] };

/** the picture with its living light: fire in the kund, a breath of glow on each lamp */
function scene(still) {
  const w = wide(), img = h('img', { src: A + (w ? 'mandap-wide.webp' : 'mandap.webp'), alt: '', decoding: 'async', fetchpriority: 'high' }), cv = h('canvas'), el = h('div', { class: `mp-scene${w ? ' is-wide' : ''}`, 'aria-hidden': 'true' }, img, cv);
  let c, W = 0, H = 0, P = [], on = true, id = 0; const L = LIT[w ? 'wide' : 'tall'];
  const size = () => { W = el.clientWidth; H = el.clientHeight; const k = Math.min(1.25, devicePixelRatio || 1); cv.width = W * k; cv.height = H * k; c = cv.getContext('2d'); c.setTransform(k, 0, 0, k, 0, 0); };
  const G = (x, y, r, a, col) => { const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(1, `rgba(${col},0)`); c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); };
  const draw = t => { if (!W) size(); if (!W) return; c.clearRect(0, 0, W, H); c.globalCompositeOperation = 'lighter'; const u = H / 844; L.forEach(([x, y, s], i) => { const f = .75 + .16 * Math.sin(t / 130 + i * 2.1) + .09 * Math.sin(t / 47 + i * 5); G(x * W, y * H - s * 10 * u, s * 46 * u * f, .20, '255,140,50'); });
    const [fx, fy, fs] = L[0]; if (P.length < 46) P.push({ x: (Math.random() - .5) * 13, y: 0, v: .035 + Math.random() * .035, r: 5 + Math.random() * 6, l: 0, m: 420 + Math.random() * 420, q: Math.random() * 6 }); P = P.filter(p => { p.l += 17; if (p.l > p.m) return false; p.y -= p.v * 17; p.x += Math.sin(p.l / 90 + p.q) * .22 - p.x * .012; const k = p.l / p.m, a = (k < .15 ? k / .15 : 1 - (k - .15) / .85); G(fx * W + p.x * u * fs * .72, fy * H + p.y * u * fs * .8, p.r * u * fs * (1.15 - k * .85), .34 * a, k < .3 ? '255,214,120' : k < .65 ? '255,140,40' : '235,70,16'); return true; }); c.globalCompositeOperation = 'source-over'; };
  let last = 0; const run = t => { if (!el.isConnected && last) return; if (on && t - last > 30) { draw(t); last = t; } id = requestAnimationFrame(run); };
  const ro = new ResizeObserver(size); ro.observe(el); if (still) requestAnimationFrame(() => { for (let i = 0; i < 60; i++) draw(900 + i * 17); }); else id = requestAnimationFrame(run);
  const io = new IntersectionObserver(e => { on = e[0].isIntersecting; }); io.observe(el);
  return { el, stop: () => { cancelAnimationFrame(id); ro.disconnect(); io.disconnect(); } };
}

export const opening = args => ownOpening(args, 'mp', s => {
  const pic = scene(s.still), haze = h('i', { class: 'mp-haze' }), cv = h('canvas', { class: 'mp-cv' }), name = h('p', { class: 'mp-name' }), say = h('div', { class: 'mp-say', 'aria-hidden': 'true' }, h('span', { class: 'mp-k', text: args.config.opening.sayKick || '' }), name), ask = h('p', { class: 'mp-ask' }, h('span', { lang: 'hi', text: args.config.opening.kickerHi || '' }), args.config.opening.kicker || '');
  s.stage.append(h('div', { class: 'mp-lens' }, pic.el), haze, say, cv, ask); s.onEnd(pic.stop);
  const words = () => { const n = s.names; name.replaceChildren(h('b', { text: n[0] || '' }), ...(n[1] ? [h('i', { text: '&' }), h('b', { text: n[1] })] : [])); const cn = document.querySelector('.sec-cover .cover-names'); if (cn) { const b = cn.getBoundingClientRect(), z = s.stage.getBoundingClientRect(); name.style.font = getComputedStyle(cn).font; name.style.letterSpacing = getComputedStyle(cn).letterSpacing; say.style.cssText = `top:${b.top - z.top}px;left:${b.left - z.left}px;width:${b.width}px;transform:none`; } };
  // the cover settles its own lines as the curtain leaves: slide onto its names before the picture fades, so they are never seen twice
  const glide = () => { const cn = document.querySelector('.sec-cover .cover-names'); let y = 0, n = 0; if (cn) (function go() { const d = cn.getBoundingClientRect().top - name.getBoundingClientRect().top; y += d * (n > 24 ? 1 : .22); say.style.transform = `translateY(${y.toFixed(2)}px)`; if (++n < 80) requestAnimationFrame(go); })(); };
  if (s.still) return { auto: () => { s.begin(); haze.remove(); words(); s.set('is-open'); s.set('is-name'); s.after(2600, () => s.finish()); } };
  const S = im('flowers.webp'); let ok = false; S.onload = () => { ok = true; }; let W, H, c, R = [], part = 0, goal = 0, held = false, px = -999, py = 0, vx = 0, done = false, auto = 0, idle = 0, lift = 0, far = 0;
  const size = () => { W = s.stage.clientWidth; H = s.stage.clientHeight; const k = Math.min(1.75, devicePixelRatio || 1); cv.width = W * k; cv.height = H * k; c = cv.getContext('2d'); c.setTransform(k, 0, 0, k, 0, 0); c.imageSmoothingQuality = 'high'; };
  const hang = () => { size(); const F = Math.max(44, Math.min(66, W * .122)), gap = F * .80, n = Math.ceil(W / gap) + 1; R = []; for (let i = 0; i < n; i++) { const big = i % 3 !== 1, x0 = (i - (n - 1) / 2) * gap + W / 2, step = big ? F * .56 : F * .40, m = Math.ceil((H * (big ? .93 : .86) + Math.sin(i * 2.4) * H * .035) / step), N = []; for (let j = 0; j <= m; j++) N.push({ x: x0, y: -F * .6 + j * step, ox: x0, oy: -F * .6 + j * step, r: (Math.random() - .5) * .9, k: big ? (i % 6 === 0 && j % 7 === 6 ? 8 + (i % 4 === 0 ? 1 : 0) : Math.floor(Math.random() * 5)) : 5 + Math.floor(Math.random() * 3), f: Math.random() < .5 ? -1 : 1 }); R.push({ big, x0, step, F: big ? F * 1.16 : F * .62, N, u: i / (n - 1), z: big ? 1 : 0 }); } R.sort((a, b) => a.z - b.z); };
  hang(); addEventListener('resize', hang); s.onEnd(() => removeEventListener('resize', hang));
  const ease = k => k * k * (3 - 2 * k);
  const open = () => { if (done) return; done = true; held = false; goal = 1; s.set('is-open'); navigator.vibrate?.(12); s.after(1500, () => { words(); s.set('is-name'); }); s.after(5600, () => { lift = .001; }); s.after(6300, () => { s.leave(1250); glide(); }); };
  loop(s, (dt, t) => { idle += dt; if (auto && !done) { auto += dt; const k = auto / 900; px = W * (.5 + Math.sin(k * 5) * .36); py = H * .45; vx = Math.cos(k * 5) * 9; goal = Math.min(.5, k * .4); if (k > 1.1) open(); }
    part += (goal - part) * Math.min(1, dt / (done ? 620 : 200)); if (lift) lift = Math.min(1.4, lift + dt / 700); vx *= .9; const g = .0016 * dt * dt, wind = Math.sin(t / 1700) * .010 * dt;
    haze.style.opacity = (1 - Math.min(1, part * 1.15)).toFixed(3); pic.el.parentNode.style.transform = `scale(${(1.16 - .16 * ease(Math.min(1, part))).toFixed(4)})`;
    c.clearRect(0, 0, W, H); if (!ok) return;
    for (const r of R) { const side = r.u < .5 ? -1 : 1, q = r.u < .5 ? r.u * 2 : (1 - r.u) * 2, home = r.x0, away = side < 0 ? -r.F * .30 + q * W * .10 : W + r.F * .30 - q * W * .10, k = ease(Math.max(0, Math.min(1, part * 1.35 - (1 - q) * .28))); const ax = home + (away - home) * k, N = r.N; N[0].x = ax; N[0].y = -r.F * .6 - lift * H * 1.15;
      for (let j = 1; j < N.length; j++) { const p = N[j], dx = (p.x - p.ox) * (done ? .955 : .985), dy = (p.y - p.oy) * .985; p.ox = p.x; p.oy = p.y; p.x += dx + wind * (j / N.length) * Math.sin(t / 900 + r.u * 7); p.y += dy + g; if (done) p.x += (ax - p.x) * .0016 * dt; if (held || auto && !done) { const ex = p.x - px, ey = p.y - py, d = Math.hypot(ex, ey), rr = W * .17; if (d < rr) { const f = (1 - d / rr); p.x += (ex >= 0 ? 1 : -1) * f * 5.5 + vx * f * .30; } } }
      for (let it = 0; it < 7; it++) for (let j = 1; j < N.length; j++) { const a = N[j - 1], b = N[j], dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1, e = (d - r.step) / d; if (j === 1) { b.x -= dx * e; b.y -= dy * e; } else { a.x += dx * e * .5; a.y += dy * e * .5; b.x -= dx * e * .5; b.y -= dy * e * .5; } }
      for (let j = 1; j < N.length; j++) { const p = N[j], a = N[j - 1]; if (p.y < -r.F || p.x < -r.F || p.x > W + r.F) continue; const an = Math.atan2(p.x - a.x, p.y - a.y), z = r.F * (p.k > 7 ? 1.12 : 1); c.setTransform(cv.width / W, 0, 0, cv.height / H, 0, 0); c.translate(p.x, p.y); c.rotate(-an + p.r); c.scale(p.f, 1); c.drawImage(S, (p.k % 7) * 146, p.k > 6 ? 146 : 0, 146, 146, -z / 2, -z / 2, z, z); } }
    c.setTransform(cv.width / W, 0, 0, cv.height / H, 0, 0); });
  const at = e => { const b = s.stage.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top]; }; let sx = 0;
  s.stage.addEventListener('pointerdown', e => { if (done || auto) return; s.begin(); held = true; [px, py] = at(e); sx = px; far = 0; s.stage.setPointerCapture?.(e.pointerId); });
  s.stage.addEventListener('pointermove', e => { if (!held) return; const [x, y] = at(e); vx = vx * .5 + (x - px) * .5; far += Math.abs(x - px); px = x; py = y; if (!done) { goal = Math.min(.5, far / W * .62); if (far > W * .8) open(); else if (far > W * .3) s.prompt('A little more'); } }); void sx;
  const go = () => { if (done || auto) return; s.begin(); auto = 1; }, up = () => { if (!held) return; held = false; if (far < 10) go(); else if (!done) { goal = Math.max(.12, goal * .5); far *= .6; } }; s.stage.addEventListener('pointerup', up); s.stage.addEventListener('pointercancel', up);
  return { auto: go };
});

// which still life belongs to a function, read from its name; anything else gets the kalash
const SET = [[/mehe?n?di|henna/i, 'mehendi'], [/haldi|pithi|turmeric/i, 'haldi'], [/sangeet|dance|music|dj|cocktail|garba|bhangra/i, 'sangeet']], setFor = n => (SET.find(([r]) => r.test(n)) || [0, 'pheras'])[1];
export function page(root, { still, cleanups }) {
  const cover = root.querySelector('.sec-cover'), w = root.ownerDocument.defaultView || window; root.classList.add('mx'); if (cover) { const pic = scene(still); cover.prepend(pic.el, h('i', { class: 'mx-shade', 'aria-hidden': 'true' })); cleanups?.push(pic.stop); }
  const q = c => root.querySelector(`.sec-${c}`), art = (sec, cls, src, before) => { if (!sec) return null; const i = h('img', { class: 'mx-im', src: A + src, alt: '', loading: 'lazy', decoding: 'async' }), e = h('div', { class: `mx-art ${cls}`, 'aria-hidden': 'true' }, i); before ? sec.insertBefore(e, before) : sec.prepend(e); return i; }, Z = [];
  const inv = q('invite'); if (inv) { const card = inv.querySelector('.invite-card'); card?.prepend(h('i', { class: 'mx-c1', 'aria-hidden': 'true' }), h('i', { class: 'mx-c2', 'aria-hidden': 'true' }), h('i', { class: 'mx-c3', 'aria-hidden': 'true' })); }
  const cd = q('countdown'); if (cd) { const g = cd.querySelector('.cd-grid,.cd-classic'); if (g) { const b = h('div', { class: 'mx-urli' }); g.before(b); b.append(h('img', { src: A + 'urli.webp', alt: '', loading: 'lazy', decoding: 'async', 'aria-hidden': 'true' }), g); } }
  const cp = q('couple'); if (cp) Z.push([art(cp, 'mx-gar', 'garlands.webp'), .10]);
  root.querySelectorAll('.evs').forEach(e => { if (e.classList.contains('has-photo')) return; const n = e.querySelector('.evs-name')?.textContent || ''; Z.push([art(e, 'mx-set', `${setFor(n)}.webp`), .12]); });
  const end = q('closing'); if (end) { const i = h('img', { class: 'mx-im', src: A + 'lamps.webp', alt: '', loading: 'lazy', decoding: 'async' }); end.append(h('div', { class: 'mx-art mx-end', 'aria-hidden': 'true' }, i)); Z.push([i, .08]); }
  const T = [...root.querySelectorAll('.sec-title,.closing-title,.invite-names,.evs-name,.cp-person b,.mx-urli .cd-cell:first-child b')]; T.forEach(e => e.classList.add('mx-foil'));
  if (still) { root.classList.add('mx-still'); return; }
  onScroll(root, () => { const H = w.innerHeight; for (const [i, k] of Z) { const r = i?.parentNode.getBoundingClientRect(); if (r && r.bottom > -50 && r.top < H + 50) i.style.transform = `translate3d(0,${(((r.top + r.height / 2) / H - .5) * -k * r.height).toFixed(1)}px,0) scale(${1 + k})`; } for (const e of T) { const r = e.getBoundingClientRect(); if (r.bottom > 0 && r.top < H) e.style.setProperty('--g', `${(r.top / H * 130).toFixed(1)}%`); } }, cleanups);
}
