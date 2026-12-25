// Marble & Rose — a Mughal garden seen from above. The opening is its pool, covered with rose petals: sweep them aside with a finger and
// the names are lying in the water. Inside, one long water channel runs through the garden from the first line to the last, and every part
// is a marble platform across it, each cut to its own shape. Petals float down the channel as you scroll; a touch on the water sends rings.
import { h } from '../../render.js';
import { ownOpening, loop, onScroll } from '../../openings/shell.js';
const TAU = 6.2832, COLS = [['#F7C9CF', '#E88FA0'], ['#E88FA0', '#C9536E'], ['#FBE3E1', '#F0B4BD'], ['#D9677F', '#A83753'], ['#FFFDF8', '#F0DCD4']];
/** petals are drawn once each, then only stamped */
const stamps = d => COLS.map(([a, b], i) => { const c = document.createElement('canvas'), n = 44 * d; c.width = c.height = n; const g = c.getContext('2d'); g.scale(d, d); g.translate(22, 22); const f = g.createLinearGradient(-14, -16, 12, 16); f.addColorStop(0, a); f.addColorStop(1, b); g.fillStyle = f; g.shadowColor = 'rgba(6,50,46,.42)'; g.shadowBlur = 4 * d; g.shadowOffsetY = 3 * d; g.beginPath(); if (i % 2) { g.moveTo(0, 17); g.bezierCurveTo(-19, 9, -17, -13, -5, -15); g.quadraticCurveTo(0, -11, 4, -15); g.bezierCurveTo(17, -13, 18, 9, 0, 17); } else { g.moveTo(0, 16); g.bezierCurveTo(-15, 7, -13, -12, 1, -17); g.bezierCurveTo(15, -10, 14, 8, 0, 16); } g.fill(); g.shadowColor = 'transparent'; g.strokeStyle = 'rgba(255,255,255,.35)'; g.lineWidth = .9; g.beginPath(); g.moveTo(0, 13); g.quadraticCurveTo(-3, 0, 0, -10); g.stroke(); return c; });

export const opening = args => ownOpening(args, 'nk', s => {
  const cv = h('canvas', { class: 'nk-cv' }), name = h('b', { class: 'nk-name' }), line = h('span', { class: 'nk-line' }), pool = h('div', { class: 'nk-pool' }, h('div', { class: 'nk-caust' })), o = args.config.opening;
  const say = h('p', { class: 'nk-say', 'aria-hidden': 'true' }, h('span', { text: o.sayKick || '' }), name, line);
  s.stage.append(pool, say, cv, h('div', { class: 'nk-kerb' }), h('p', { class: 'nk-bis', lang: 'ar', text: o.kickerHi || '' }));
  const words = () => { if (name.childElementCount) return; name.replaceChildren(...s.names.flatMap((n, i) => [i ? h('i', { text: '&' }) : null, h('span', { text: n })]).filter(Boolean)); name.style.setProperty('--n', String(Math.max(6, ...s.names.map(n => [...n].length)))); line.textContent = s.line; };
  if (s.still) return { auto: () => { s.begin(); words(); s.set('is-open'); s.set('is-name'); cv.remove(); s.after(2400, () => s.finish()); } };
  const c = cv.getContext('2d'), d = Math.min(2, devicePixelRatio || 1), art = stamps(d); let W, H, P = [], R = [], held = false, done = false, lx, ly, wind = 0, moved = 0, pathLen = 0;
  const size = () => { W = s.stage.clientWidth; H = s.stage.clientHeight; cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0); }; size(); addEventListener('resize', size); s.onEnd(() => removeEventListener('resize', size));
  const N = Math.min(330, Math.round(W * H / 1050)), cols = Math.ceil(Math.sqrt(N * W / H)), rows = Math.ceil(N / cols); for (let i = 0; i < cols * rows; i++) P.push({ x: (i % cols + .5 + (Math.random() - .5) * 1.3) / cols * W, y: (Math.floor(i / cols) + .5 + (Math.random() - .5) * 1.3) / rows * H, vx: 0, vy: 0, a: Math.random() * TAU, w: 0, k: i % 5, z: .85 + Math.random() * .55 });
  const ring = (x, y, p = 1) => { if (R.length < 14) R.push({ x, y, r: 4, l: 1, p }); }, inner = p => Math.abs(p.x - W / 2) < W * .4 && Math.abs(p.y - H * .47) < H * .24, total = P.filter(inner).length || 1;
  const finish = () => { if (done) return; done = true; held = false; wind = 1; ring(W / 2, H * .47, 2.4); s.set('is-open'); words(); s.after(350, () => s.set('is-name')); s.after(5200, () => s.leave(1500)); };
  loop(s, (dt, t) => { const k = dt / 16.7; c.clearRect(0, 0, W, H);
    for (const r of R) { r.r += 2.5 * k * r.p; r.l -= .013 * k; if (r.l > 0) for (const q of [0, 16]) if (r.r > q) { c.strokeStyle = `rgba(255,255,255,${(r.l * (q ? .3 : .55)).toFixed(3)})`; c.lineWidth = 2; c.beginPath(); c.arc(r.x, r.y, r.r - q, 0, TAU); c.stroke(); } } R = R.filter(r => r.l > 0);
    for (const p of P) { if (wind) { const dx = p.x - W / 2, dy = p.y - H * .47, m = Math.hypot(dx, dy) || 1; if (m < H * .62) { p.vx += dx / m * .34 * k; p.vy += dy / m * .34 * k; } } for (const r of R) { const dx = p.x - r.x, dy = p.y - r.y, m = Math.hypot(dx, dy) || 1; if (Math.abs(m - r.r) < 14) { p.vx += dx / m * .05 * r.l * k; p.vy += dy / m * .05 * r.l * k; } }
      p.vx *= .955 ** k; p.vy *= .955 ** k; p.w *= .97 ** k; p.x += (p.vx + Math.sin(t / 1900 + p.y / 90) * .05) * k; p.y += (p.vy + Math.cos(t / 2300 + p.x / 80) * .05) * k; p.a += (p.w + Math.sin(t / 1700 + p.x) * .0012) * k; if (p.x < -40 || p.x > W + 40 || p.y < -40 || p.y > H + 40) continue; const n = 44 * p.z, sq = 1 - Math.min(.28, Math.hypot(p.vx, p.vy) * .03); c.save(); c.translate(p.x, p.y); c.rotate(p.a); c.scale(1, sq); c.drawImage(art[p.k], -n / 2, -n / 2, n, n); c.restore(); } });
  const push = (x, y, dx, dy) => { const v = Math.min(26, Math.hypot(dx, dy)); for (const p of P) { const ex = p.x - x, ey = p.y - y, m = Math.hypot(ex, ey); if (m < 74) { const f = (1 - m / 74); p.vx += dx * f * .34 + ex / (m || 1) * f * v * .17; p.vy += dy * f * .34 + ey / (m || 1) * f * v * .17; p.w += (ex * dy - ey * dx) * -.00022 * f; } } pathLen += v; if (pathLen > 90) { pathLen = 0; ring(x, y, .7); } };
  const pos = e => { const r = s.stage.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  s.stage.addEventListener('pointerdown', e => { if (done) return; s.begin(); held = true; moved = 0; [lx, ly] = pos(e); s.stage.setPointerCapture?.(e.pointerId); ring(lx, ly); });
  s.stage.addEventListener('pointermove', e => { if (!held || done) return; const [x, y] = pos(e), dx = x - lx, dy = y - ly, n = Math.max(1, Math.ceil(Math.hypot(dx, dy) / 24)); for (let i = 1; i <= n; i++) push(lx + dx * i / n, ly + dy * i / n, dx / n, dy / n); moved += Math.hypot(dx, dy); lx = x; ly = y; if (moved > 130) { words(); s.set('is-seen'); } const left = P.filter(inner).length / total; if (left < .58 && moved > 260) finish(); else if (moved > 700) s.prompt('A little more'); });
  const up = () => { if (!held) return; held = false; if (moved < 10) finish(); else if (moved > 1100) finish(); }; s.stage.addEventListener('pointerup', up); s.stage.addEventListener('pointercancel', up);
  return { auto: () => { s.begin(); finish(); } };
});

export function page(root, { still, cleanups }) {
  const first = root.querySelector('.sec:not(.sec-cover)'); if (!first) return; root.classList.add('nk-on');
  const garden = h('div', { class: 'nk-garden' }); first.before(garden); garden.append(...[...root.children].filter(e => e !== garden && !e.matches('.sec-cover,.demo-badge')));
  const shapes = ['oct', 'arch', 'cusp', 'plain']; let n = 0;
  [...garden.querySelectorAll('.sec')].forEach(sec => { const k = sec.dataset.section, shape = { invite: 'arch', countdown: 'star', events: 'plain', venue: 'cusp', rsvp: 'oct', closing: 'end' }[k] || shapes[n++ % 4]; sec.classList.add('nk-sec', 'nk-' + shape); sec.append(h('div', { class: 'nk-slab' }, h('div', { class: 'nk-in' }, [...sec.children]))); if (shape === 'star') { const cap = sec.querySelector('.sec-head,.sec-title'); if (cap) { cap.classList.add('nk-cap'); sec.prepend(cap); } } if (k !== 'closing') sec.append(h('div', { class: 'nk-gap', 'aria-hidden': 'true' }, h('i', { class: 'nk-jet' }))); });
  garden.querySelectorAll('.evs').forEach((e, i) => e.classList.add(i % 2 ? 'nk-er' : 'nk-el'));
  const cv = h('canvas', { class: 'nk-water', 'aria-hidden': 'true' }); garden.prepend(cv); if (still) return;
  const c = cv.getContext('2d'), w = root.ownerDocument.defaultView || window, d = Math.min(1.5, w.devicePixelRatio || 1), art = stamps(d); let W = 0, H = 0, raf = 0, on = false, R = [], l = 0;
  const P = Array.from({ length: 40 }, (_, i) => ({ u: (i * .618) % 1, y: (i * .377) % 1, z: .45 + (i * .29 % 1) * .4, a: i * 2.1, k: i % 5, s: .35 + (i * .53 % 1) * .4 }));
  const size = () => { W = cv.clientWidth; H = cv.clientHeight; if (!W) return; cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0); };
  // the canvas is as large as the screen and stays with it; the garden scrolls over it
  const tick = t => { if (!on) return; raf = w.requestAnimationFrame(tick); const dt = Math.min(40, t - l); l = t; const y0 = w.scrollY; c.clearRect(0, 0, W, H); c.lineWidth = 1.5; c.lineCap = 'round';
    for (let i = 0; i < 16; i++) { const y = ((i * 83 - y0 * .92 + t * .018) % (H + 80) + H + 80) % (H + 80) - 40, x = W * (.2 + .6 * ((i * .618) % 1)), a = 12 + i % 4 * 8; c.strokeStyle = `rgba(255,255,255,${(.16 + .14 * Math.sin(t / 900 + i)).toFixed(3)})`; c.beginPath(); c.moveTo(x - a, y); c.quadraticCurveTo(x, y + 5 * Math.sin(t / 700 + i * 2), x + a, y); c.stroke(); }
    for (const r of R) { r.r += dt * .11; r.l -= dt / 1500; if (r.l > 0) for (const q of [0, 13]) if (r.r > q) { c.strokeStyle = `rgba(255,255,255,${(r.l * .7).toFixed(3)})`; c.lineWidth = 1.8; c.beginPath(); c.arc(r.x, r.y - (y0 - r.o), r.r - q, 0, TAU); c.stroke(); } } R = R.filter(r => r.l > 0);
    for (const p of P) { const y = ((p.y * (H + 90) - y0 * p.s + t * .02 * p.z) % (H + 90) + H + 90) % (H + 90) - 45, x = W * (.1 + .8 * p.u) + Math.sin(t / 1600 + p.a) * 7, n = 40 * p.z; c.save(); c.translate(x, y); c.rotate(p.a + t / 4200 + y0 / 260 * (p.k - 2) * .3); c.drawImage(art[p.k], -n / 2, -n / 2, n, n); c.restore(); } };
  const go = v => { if (v === on) return; on = v; if (on) { size(); l = w.performance.now(); raf = w.requestAnimationFrame(tick); } else w.cancelAnimationFrame(raf); };
  const io = new IntersectionObserver(es => go(es[0].isIntersecting)); io.observe(garden); w.addEventListener('resize', size, { passive: true }); cleanups?.push(() => { io.disconnect(); go(false); w.removeEventListener('resize', size); });
  const drop = (x, y) => R.length < 10 && R.push({ x, y, r: 3, l: 1, o: w.scrollY });
  garden.addEventListener('pointerdown', e => { const b = cv.getBoundingClientRect(); if (e.target.closest('.nk-slab')) return; drop(e.clientX - b.left, e.clientY - b.top); });
  root.ownerDocument.addEventListener('nyotly:replied', e => { if (e.detail === 'yes' && root.isConnected) for (let i = 0; i < 8; i++) setTimeout(() => drop(W * (.2 + .6 * Math.random()), H * Math.random()), i * 170); });
  onScroll(root, () => garden.querySelectorAll('.nk-jet:not(.is-on)').forEach(j => { if (j.getBoundingClientRect().top < w.innerHeight * .8) j.classList.add('is-on'); }), cleanups);
}
