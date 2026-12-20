// Seasonal pages v2 (/christmas, /new-years-eve), Dec 2026.
// Design cards: the same lookbook cards as every occasion page, filled from the live catalogue (only designs on sale).
// New Year: fireworks sky + flipping year + countdown, sparkler writing, scroll-driven clock, 3-2-1 finale.
// Christmas: snow, a snow globe that shakes, a tree to decorate, a gift that unwraps.
import { getDesign } from '/engine/catalogue.js';
import { lookCard } from './cards.js';

const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const onView = (el, fn, threshold = .35) => {
  if (!el) return;
  if (!('IntersectionObserver' in window)) return fn();
  const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { io.disconnect(); fn(); } }, { threshold });
  io.observe(el);
};
function whileVisible(el, start, stop) {
  if (!('IntersectionObserver' in window)) { start(); return; }
  new IntersectionObserver(([e]) => e.isIntersecting ? start() : stop()).observe(el);
}
function sizeCanvas(cv) {
  const r = cv.getBoundingClientRect(), dpr = Math.min(2, devicePixelRatio || 1);
  cv.width = Math.max(1, Math.round(r.width * dpr)); cv.height = Math.max(1, Math.round(r.height * dpr));
  const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); return { g, w: r.width, h: r.height };
}
const rnd = (a, b) => a + Math.random() * (b - a);

/* ── design cards (occasion-page lookbook cards, flipping in like /invitations) ── */
const strip = $('.f2-strip');
if (strip) {
  const list = strip.dataset.ids.split(',').map(getDesign).filter(d => d && d.status === 'available');
  if (list.length) {
    strip.replaceChildren(...list.map((d, i) => lookCard(d, i)));
    if (!still && 'IntersectionObserver' in window) {
      document.documentElement.classList.add('lb-js');
      const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-turned'); io.unobserve(e.target); } }), { threshold: .25 });
      $$('.lc', strip).forEach(c => io.observe(c));
    }
  } else strip.replaceChildren(Object.assign(document.createElement('p'), { className: 'f2-sub', textContent: 'These designs are being prepared. Please look again soon.' }));
}

/* ══════════ New Year's Eve ══════════ */
const target = Date.parse('2027-01-01T00:00:00+05:30');
const cells = Object.fromEntries($$('.ny2-count b').map(b => [b.dataset.u, b]));
if (cells.s) {
  const tick = () => {
    const s = Math.max(0, Math.floor((target - Date.now()) / 1000));
    const v = { d: Math.min(99, Math.floor(s / 86400)), h: Math.floor(s % 86400 / 3600), m: Math.floor(s % 3600 / 60), s: s % 60 };
    for (const k in v) cells[k].textContent = String(v[k]).padStart(2, '0');
    if (s > 0) setTimeout(tick, 1000 - Date.now() % 1000);
  };
  tick();
}

/* the year flips 2026 → 2027 and back, like a departures board */
const hero = $('.ny2-hero');
if (hero) {
  if (Date.now() >= target) hero.classList.add('is-next');
  else if (!still) setInterval(() => hero.classList.toggle('is-next'), 3200);
  const city = $('.ny2-city');
  if (city && !still) addEventListener('scroll', () => { const y = Math.min(scrollY, 600); city.style.setProperty('--py', `${y * .18}px`); }, { passive: true });
}

/* fireworks: a few on their own, and one wherever you tap the sky */
function fireworks(cv, { auto = true, trigger } = {}) {
  const COLS = ['#F5D27A', '#FF8FB6', '#7FE0A8', '#8FD3FF', '#FFFFFF', '#FFB36B'];
  let ctx, parts = [], rockets = [], raf = 0, timer = 0;
  const init = () => { ctx = sizeCanvas(cv); };
  const burst = (x, y) => {
    const c = COLS[(Math.random() * COLS.length) | 0], c2 = COLS[(Math.random() * COLS.length) | 0], n = 60 + (Math.random() * 30 | 0), ring = Math.random() < .35;
    for (let i = 0; i < n; i++) { const a = i / n * 6.283, v = ring ? 3 : rnd(.8, 3.6); parts.push({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, life: 1, c: i % 3 ? c : c2, tw: Math.random() < .3 }); }
  };
  const launch = (x, y) => rockets.push({ x, y: ctx.h + 4, ty: y, vx: rnd(-.4, .4), vy: -(ctx.h - y) / 40 });
  const step = () => {
    const { g, w, h } = ctx;
    g.globalCompositeOperation = 'destination-out'; g.fillStyle = 'rgba(0,0,0,.22)'; g.fillRect(0, 0, w, h);
    g.globalCompositeOperation = 'lighter';
    rockets = rockets.filter(r => { r.x += r.vx; r.y += r.vy; g.fillStyle = '#FFE9B0'; g.beginPath(); g.arc(r.x, r.y, 1.6, 0, 6.283); g.fill(); if (r.y <= r.ty) { burst(r.x, r.ty); return false; } return true; });
    parts = parts.filter(p => {
      p.x += p.vx; p.y += p.vy; p.vy += .03; p.vx *= .985; p.vy *= .985; p.life -= .011;
      g.globalAlpha = Math.max(0, p.tw ? p.life * (Math.random() < .5 ? 1 : .3) : p.life); g.fillStyle = p.c;
      g.beginPath(); g.arc(p.x, p.y, 1.7, 0, 6.283); g.fill(); return p.life > 0;
    });
    g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
    raf = requestAnimationFrame(step);
  };
  init(); addEventListener('resize', init);
  const autoFire = () => { launch(ctx.w * rnd(.12, .88), ctx.h * rnd(.1, .4)); timer = setTimeout(autoFire, rnd(1400, 2800)); };
  whileVisible(cv, () => { if (!raf) { raf = requestAnimationFrame(step); if (auto) autoFire(); } }, () => { cancelAnimationFrame(raf); raf = 0; clearTimeout(timer); });
  return { launch: (x, y) => ctx && launch(x, y), get size() { return ctx; } };
}
const sky = $('.ny2-sky');
if (sky && !still) {
  const fw = fireworks(sky);
  hero.addEventListener('pointerdown', e => { if (e.target.closest('a,button')) return; const r = sky.getBoundingClientRect(); fw.launch(e.clientX - r.left, e.clientY - r.top); });
}

/* sparkler: draw with a finger; "Watch it write" writes 2027 */
const pad = $('.ny2-spark');
if (pad) {
  let ctx = sizeCanvas(pad), trail = [], sparks = [], raf = 0, demo = 0;
  addEventListener('resize', () => { ctx = sizeCanvas(pad); });
  const add = (x, y) => {
    trail.push({ x, y, life: 1 });
    for (let i = 0; i < (still ? 0 : 5); i++) { const a = rnd(0, 6.283), v = rnd(.6, 3.2); sparks.push({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, life: rnd(.4, 1) }); }
    if (!raf) raf = requestAnimationFrame(step);
  };
  const step = () => {
    const { g, w, h } = ctx; g.clearRect(0, 0, w, h);
    g.lineCap = 'round'; g.lineJoin = 'round';
    // one continuous glowing line per stroke, fading from its oldest point
    g.shadowColor = '#FFB34A'; g.shadowBlur = 12; g.lineWidth = 3;
    let run = [];
    const flush = () => { if (run.length > 1) { g.strokeStyle = `rgba(255,214,130,${Math.max(0, run[run.length - 1].life)})`; g.beginPath(); g.moveTo(run[0].x, run[0].y); for (const q of run) g.lineTo(q.x, q.y); g.stroke(); } run = []; };
    for (const q of trail) { if (q.cut) flush(); run.push(q); }
    flush();
    g.shadowBlur = 0;
    trail.forEach(p => p.life -= .0045); trail = trail.filter(p => p.life > 0);
    sparks = sparks.filter(s => { s.x += s.vx; s.y += s.vy; s.vy += .06; s.life -= .03; g.fillStyle = `rgba(255,240,200,${Math.max(0, s.life)})`; g.fillRect(s.x, s.y, 1.6, 1.6); return s.life > 0; });
    raf = trail.length || sparks.length ? requestAnimationFrame(step) : 0;
  };
  let down = false;
  const pt = e => { const r = pad.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  pad.addEventListener('pointerdown', e => { down = true; clearInterval(demo); pad.setPointerCapture(e.pointerId); pad.parentElement.classList.add('is-used'); const [x, y] = pt(e); trail.push({ x, y, life: 1, cut: true }); add(x, y); });
  pad.addEventListener('pointermove', e => { if (down) add(...pt(e)); });
  addEventListener('pointerup', () => { down = false; });
  // "2027" as strokes in a 4-digit box (units of one digit cell, 0..1)
  const glyph = {
    '2': [[[0, .22], [.12, .04], [.5, 0], [.88, .06], [.96, .28], [.8, .52], [0, 1], [1, 1]]],
    '0': [Array.from({ length: 25 }, (_, i) => { const a = i / 24 * 6.283 - 1.57; return [.5 + Math.cos(a) * .46, .5 + Math.sin(a) * .5]; })],
    '7': [[[0, 0], [1, 0], [.38, 1]]]
  };
  const write = () => {
    clearInterval(demo); pad.parentElement.classList.add('is-used');
    const { w, h } = ctx, cw = Math.min(w * .18, h * .42), ch = cw * 1.5, gap = cw * .32, x0 = (w - (cw * 4 + gap * 3)) / 2, y0 = (h - ch) / 2;
    const pts = [];
    '2027'.split('').forEach((d, k) => glyph[d].forEach(stroke => {
      for (let i = 0; i < stroke.length - 1; i++) {
        const [ax, ay] = stroke[i], [bx, by] = stroke[i + 1], n = Math.max(2, Math.round(Math.hypot((bx - ax) * cw, (by - ay) * ch) / 5));
        for (let j = 0; j < n; j++) { const t = j / n; pts.push({ x: x0 + k * (cw + gap) + (ax + (bx - ax) * t) * cw, y: y0 + (ay + (by - ay) * t) * ch, cut: i === 0 && j === 0 }); }
      }
    }));
    let i = 0;
    demo = setInterval(() => { for (let k = 0; k < 3 && i < pts.length; k++, i++) { const p = pts[i]; if (p.cut) trail.push({ ...p, life: 1 }); add(p.x, p.y); } if (i >= pts.length) clearInterval(demo); }, 16);
  };
  $('.ny2-demo')?.addEventListener('click', write);
  onView(pad, () => setTimeout(() => { if (!pad.parentElement.classList.contains('is-used')) write(); }, 500), .6);
}

/* the clock follows the scroll from 9 PM to midnight; steps light up as the hand passes */
const clock = $('.ny2-clock');
if (clock) {
  const ticks = $('.ticks', clock);
  for (let i = 0; i < 60; i++) {
    const a = i * 6 * Math.PI / 180, big = i % 5 === 0, r1 = big ? 66 : 71, r2 = 76;
    const l = document.createElementNS('http://www.w3.org/2000/svg', 'line');
    l.setAttribute('x1', 100 + Math.sin(a) * r1); l.setAttribute('y1', 100 - Math.cos(a) * r1); l.setAttribute('x2', 100 + Math.sin(a) * r2); l.setAttribute('y2', 100 - Math.cos(a) * r2);
    l.setAttribute('stroke-width', big ? 2.4 : 1); ticks.append(l);
  }
  const sec = clock.closest('section'), steps = $$('.ny2-steps li');
  const upd = () => {
    const r = sec.getBoundingClientRect(), vh = innerHeight;
    const p = Math.min(1, Math.max(0, (vh * .85 - r.top) / (r.height + vh * .2)));
    // 9:00 → 12:00 is three hours: the hour hand goes 270° → 360°, the minute hand goes round three times
    clock.style.setProperty('--hr', `${270 + p * 90}deg`);
    clock.style.setProperty('--m', `${p * 1080}deg`);
    clock.classList.toggle('is-twelve', p > .97);
    steps.forEach(li => li.classList.toggle('on', p >= +li.dataset.at));
  };
  if (still) { clock.style.setProperty('--hr', '360deg'); clock.style.setProperty('--m', '0deg'); steps.forEach(li => li.classList.add('on')); }
  else { addEventListener('scroll', upd, { passive: true }); addEventListener('resize', upd); upd(); }
}

/* the finale: 3, 2, 1 … fireworks and Happy New Year */
const fin = $('.ny2-final');
if (fin) {
  if (still) fin.classList.add('is-done');
  else onView(fin, () => {
    fin.classList.add('is-go');
    setTimeout(() => {
      fin.classList.add('is-done');
      const fw = fireworks($('.ny2-burst'), { auto: true });
      setTimeout(() => { const s = fw.size; if (s) for (let k = 0; k < 4; k++) setTimeout(() => fw.launch(s.w * rnd(.15, .85), s.h * rnd(.15, .4)), k * 220); }, 60);
    }, 3000);
  }, .45);
}

/* ══════════ Christmas ══════════ */
/* soft snow over the hero */
const snow = $('.xm2-snow');
if (snow && !still) {
  let ctx, flakes = [], raf = 0;
  const init = () => { ctx = sizeCanvas(snow); flakes = Array.from({ length: Math.round(ctx.w / 7) }, () => ({ x: rnd(0, ctx.w), y: rnd(0, ctx.h), r: rnd(.8, 2.6), s: rnd(.3, 1), d: rnd(0, 6) })); };
  const step = t => {
    const { g, w, h } = ctx; g.clearRect(0, 0, w, h); g.fillStyle = 'rgba(255,255,255,.8)';
    for (const f of flakes) { f.y += f.s; f.x += Math.sin(t / 1500 + f.d) * .4; if (f.y > h + 4) { f.y = -4; f.x = rnd(0, w); } g.beginPath(); g.arc(f.x, f.y, f.r, 0, 6.283); g.fill(); }
    raf = requestAnimationFrame(step);
  };
  init(); addEventListener('resize', init);
  whileVisible(snow, () => { if (!raf) raf = requestAnimationFrame(step); }, () => { cancelAnimationFrame(raf); raf = 0; });
}

/* the snow globe: snow swirls inside when you shake it, then settles */
const globe = $('.xm2-globe');
if (globe) {
  const cv = $('.xm2-inner', globe);
  let ctx = sizeCanvas(cv), flakes = [], raf = 0, energy = 0;
  const seed = () => { const { w, h } = ctx; flakes = Array.from({ length: 140 }, () => ({ x: rnd(0, w), y: rnd(h * .55, h * .82), vx: 0, vy: 0, r: rnd(.8, 2.2) })); };
  seed();
  const step = () => {
    const { g, w, h } = ctx, cx = w / 2, cy = h / 2, R = w / 2 - 2;
    g.clearRect(0, 0, w, h); g.save(); g.beginPath(); g.arc(cx, cy, R, 0, 6.283); g.clip(); g.fillStyle = 'rgba(255,255,255,.9)';
    for (const f of flakes) {
      if (energy > 0) { const a = Math.atan2(f.y - cy, f.x - cx) + 1.57; f.vx += Math.cos(a) * energy * .12 + rnd(-.3, .3) * energy; f.vy += Math.sin(a) * energy * .12 + rnd(-.3, .3) * energy; }
      f.vy += .018; f.vx *= .96; f.vy *= .96; f.x += f.vx; f.y += f.vy;
      const dx = f.x - cx, dy = f.y - cy, d = Math.hypot(dx, dy), floor = cy + R * .62;
      if (d > R - 3) { f.x = cx + dx / d * (R - 3); f.y = cy + dy / d * (R - 3); f.vx *= -.3; f.vy *= -.3; }
      if (f.y > floor) { f.y = floor - rnd(0, 6); f.vy = 0; f.vx *= .5; }
      g.beginPath(); g.arc(f.x, f.y, f.r, 0, 6.283); g.fill();
    }
    g.restore(); energy = Math.max(0, energy - .012);
    raf = requestAnimationFrame(step);
  };
  const shake = () => {
    globe.classList.remove('is-shake'); void globe.offsetWidth; globe.classList.add('is-shake');
    energy = still ? 0 : 1; flakes.forEach(f => { f.vy -= rnd(2, 6); f.vx += rnd(-3, 3); });
  };
  globe.addEventListener('click', shake);
  addEventListener('resize', () => { ctx = sizeCanvas(cv); seed(); });
  whileVisible(globe, () => { if (!raf) raf = requestAnimationFrame(step); }, () => { cancelAnimationFrame(raf); raf = 0; });
  if (!still) onView(globe, () => setTimeout(shake, 700), .5);
}

/* decorate the tree: each tap hangs a bauble on the next branch; eight light the star */
const tree = $('.xm2-tree');
if (tree) {
  const SPOTS = [[44, 36], [57, 40], [37, 55], [62, 58], [50, 63], [30, 78], [70, 79], [48, 84]];
  const slots = $('.xm2-slots', tree), count = $('.xm2-count b');
  let n = 0;
  $$('.xm2-b').forEach(b => b.addEventListener('click', () => {
    if (n >= SPOTS.length) return;
    const [x, y] = SPOTS[n];
    const i = document.createElement('i'); i.style.cssText = `--x:${x}%;--y:${y}%;--c:${b.style.getPropertyValue('--c')};--k:${n}`; slots.append(i);
    n++; if (count) count.textContent = n;
    if (n === SPOTS.length) { tree.classList.add('is-done'); $('.xm2-count').innerHTML = 'The star is lit · <b>Merry Christmas!</b>'; }
  }));
}

/* the gift: unwraps when it comes into view, or when tapped */
const gift = $('.xm2-final');
if (gift) {
  const open = () => gift.classList.add('is-open');
  $('.xm2-gift', gift)?.addEventListener('click', open);
  if (still) open(); else onView($('.xm2-gift', gift), () => setTimeout(open, 600), .6);
}
