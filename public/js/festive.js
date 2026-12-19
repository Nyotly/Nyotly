// Seasonal collection pages (/christmas, /new-years-eve).
// Live price + visibility from the catalogue; Christmas: snow, twinkling tree, advent doors;
// New Year: split-flap countdown to midnight IST, tap-to-launch fireworks, the hour dial.
import { getDesign } from '/engine/catalogue.js';

const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const rupee = n => `₹${Number(n).toLocaleString('en-IN')}`;

/* ── designs: only those published and on sale ── */
for (const c of document.querySelectorAll('.fl-card[data-id]')) {
  const d = getDesign(c.dataset.id);
  if (!d || d.status !== 'available') { document.querySelector(`.ny-tab[data-id="${c.dataset.id}"]`)?.remove(); c.remove(); continue; }
  const p = c.querySelector('.fl-price b'); if (p && d.price) p.textContent = rupee(d.price);
}
const grid = document.querySelector('.fl-grid');
if (grid && !grid.children.length) { grid.hidden = true; document.querySelector('.ny-dial')?.setAttribute('hidden', ''); document.querySelector('.fl-none')?.removeAttribute('hidden'); }

/* run a canvas loop only while it is on screen */
function whileVisible(el, start, stop) {
  if (!('IntersectionObserver' in window)) { start(); return; }
  new IntersectionObserver(([e]) => e.isIntersecting ? start() : stop()).observe(el);
}
function sizeCanvas(cv) {
  const r = cv.getBoundingClientRect(), dpr = Math.min(2, devicePixelRatio || 1);
  cv.width = Math.round(r.width * dpr); cv.height = Math.round(r.height * dpr);
  const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); return { g, w: r.width, h: r.height };
}

/* ══ Christmas ══ */
const snowCv = document.querySelector('.xm-snow');
if (snowCv && !still) {
  let ctx, flakes = [], raf = 0;
  const init = () => { ctx = sizeCanvas(snowCv); flakes = Array.from({ length: Math.round(ctx.w / 6) }, () => ({ x: Math.random() * ctx.w, y: Math.random() * ctx.h, r: .8 + Math.random() * 2.4, s: .3 + Math.random() * .9, d: Math.random() * 6 })); };
  const step = t => {
    const { g, w, h } = ctx; g.clearRect(0, 0, w, h); g.fillStyle = 'rgba(255,255,255,.85)';
    for (const f of flakes) { f.y += f.s; f.x += Math.sin(t / 1400 + f.d) * .35; if (f.y > h + 4) { f.y = -4; f.x = Math.random() * w; } g.beginPath(); g.arc(f.x, f.y, f.r, 0, 6.283); g.fill(); }
    raf = requestAnimationFrame(step);
  };
  init(); addEventListener('resize', init);
  whileVisible(snowCv, () => { if (!raf) raf = requestAnimationFrame(step); }, () => { cancelAnimationFrame(raf); raf = 0; });
}
document.querySelector('.xm-tree')?.classList.toggle('lit', !still);

/* advent doors: tap to open; the first opens by itself when the calendar comes into view */
const doors = [...document.querySelectorAll('.xm-door')];
const openDoor = b => { b.setAttribute('aria-expanded', 'true'); b.tabIndex = -1; };
doors.forEach(b => b.addEventListener('click', () => openDoor(b)));
const cal = document.querySelector('.xm-cal');
if (cal && doors.length) {
  if (still) doors.forEach(openDoor);
  else if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { io.disconnect(); setTimeout(() => openDoor(doors[0]), 700); } }, { threshold: .35 });
    io.observe(cal);
  }
}

/* ══ New Year's Eve ══ */
/* split-flap countdown to 1 January 2027, 00:00 India time */
const units = [...document.querySelectorAll('.ny-unit')];
if (units.length === 4) {
  const target = Date.parse('2027-01-01T00:00:00+05:30');
  const tiles = units.map(u => [...u.querySelectorAll('.ny-f b')]);
  const tick = () => {
    const s = Math.max(0, Math.floor((target - Date.now()) / 1000));
    const v = [Math.min(99, Math.floor(s / 86400)), Math.floor(s % 86400 / 3600), Math.floor(s % 3600 / 60), s % 60].map(x => String(x).padStart(2, '0'));
    tiles.forEach((pair, i) => pair.forEach((b, k) => {
      if (b.textContent !== v[i][k]) { b.textContent = v[i][k]; if (!still) { const f = b.parentNode; f.classList.remove('flip'); void f.offsetWidth; f.classList.add('flip'); } }
    }));
    if (s === 0) { const st = document.querySelector('.ny-status'); if (st) st.textContent = 'Arrived · Happy New Year'; return; }
    setTimeout(tick, 1000 - Date.now() % 1000);
  };
  tick();
}

/* the sky: tap anywhere to launch a firework; a few go up on their own while the hero is on screen */
const sky = document.querySelector('.ny-sky');
if (sky && !still) {
  const hero = sky.parentElement, COLS = ['#F5D27A', '#FF8FB6', '#7FE0A8', '#8FD3FF', '#FFFFFF'];
  let ctx, parts = [], rockets = [], raf = 0, auto = 0;
  const init = () => { ctx = sizeCanvas(sky); };
  const burst = (x, y) => { const c = COLS[(Math.random() * COLS.length) | 0], n = 46 + (Math.random() * 20 | 0);
    for (let i = 0; i < n; i++) { const a = i / n * 6.283, v = 1.6 + Math.random() * 2.2; parts.push({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, life: 1, c }); } };
  const launch = (x, y) => rockets.push({ x, y: ctx.h + 4, tx: x, ty: y, vy: -(ctx.h - y) / 38 });
  const step = () => {
    const { g, w, h } = ctx; g.clearRect(0, 0, w, h);
    rockets = rockets.filter(r => { r.y += r.vy; g.fillStyle = '#FFE9B0'; g.fillRect(r.x - 1, r.y, 2, 7); if (r.y <= r.ty) { burst(r.x, r.ty); return false; } return true; });
    parts = parts.filter(p => { p.x += p.vx; p.y += p.vy; p.vy += .035; p.vx *= .985; p.vy *= .985; p.life -= .013;
      g.globalAlpha = Math.max(0, p.life); g.fillStyle = p.c; g.beginPath(); g.arc(p.x, p.y, 1.8, 0, 6.283); g.fill(); return p.life > 0; });
    g.globalAlpha = 1; raf = requestAnimationFrame(step);
  };
  init(); addEventListener('resize', init);
  hero.addEventListener('pointerdown', e => { if (e.target.closest('a,button')) return; const r = sky.getBoundingClientRect(); launch(e.clientX - r.left, e.clientY - r.top); });
  const autoFire = () => { launch(ctx.w * (.15 + Math.random() * .7), ctx.h * (.12 + Math.random() * .3)); auto = setTimeout(autoFire, 1800 + Math.random() * 1600); };
  whileVisible(sky, () => { if (!raf) { raf = requestAnimationFrame(step); autoFire(); } }, () => { cancelAnimationFrame(raf); raf = 0; clearTimeout(auto); });
}

/* the hour dial: choose a design; the hand turns to its hour */
const tabs = [...document.querySelectorAll('.ny-tab')], panels = document.querySelector('.ny-panels'), hand = document.querySelector('.ny-hand');
if (tabs.length && panels) {
  panels.classList.add('js');
  const nums = { '10': '.n10', '11': '.n11', '12': '.n12' };
  const pick = (t, focus) => {
    tabs.forEach(x => { const on = x === t; x.setAttribute('aria-selected', String(on)); x.tabIndex = on ? 0 : -1; document.getElementById(x.getAttribute('aria-controls'))?.classList.toggle('on', on); });
    const p = document.getElementById(t.getAttribute('aria-controls')), hr = t.id.slice(5);
    hand?.style.setProperty('--deg', `${p?.dataset.deg || 0}deg`);
    document.querySelectorAll('.ny-num').forEach(n => n.classList.toggle('on', n.matches(nums[hr])));
    if (focus) t.focus();
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => pick(t));
    t.addEventListener('keydown', e => { const d = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : 0; if (d) { e.preventDefault(); pick(tabs[(i + d + tabs.length) % tabs.length], true); } });
  });
  pick(tabs[tabs.length - 1]);          // start at midnight
}
