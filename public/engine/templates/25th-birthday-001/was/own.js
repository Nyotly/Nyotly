// Twenty-Five Matches — the page is a shelf of matchboxes. Strike a real match (speed lights it, not distance), it lights twenty-five,
// and the paper burns away on the invitation. Inside, every part is a box whose tray slides out of its printed sleeve as you scroll,
// and one long match burns down the edge of the screen: how much is left is how far you are.
import { h } from '../../../render.js';
import { ownOpening, svg, loop, onScroll } from '../../../openings/shell.js';

const FLAME = '<svg viewBox="-14 -44 28 46" aria-hidden="true"><path class="mb-fo" d="M0 0C-15-3-13-18-3-42-1-29 6-29 8-23 15-14 12-2 0 0Z"/><path class="mb-fi" d="M0-1C-8-3-7-13 0-24 8-13 8-3 0-1Z"/></svg>';
const flame = () => { const f = h('i', { class: 'mb-flame', 'aria-hidden': 'true' }); f.append(svg(FLAME)); return f; };

export const opening = args => ownOpening(args, 'mb', s => {
  const N = 25, row = h('div', { class: 'mb-row' }, Array.from({ length: N }, (_, i) => { const m = h('i', { class: 'mb-m', style: `--i:${i};--t:${((i * 7) % 5) - 2}` }); m.append(flame()); return m; }));
  const match = h('div', { class: 'mb-match' }, h('i', { class: 'mb-stick' }), h('i', { class: 'mb-head' })), strip = h('div', { class: 'mb-strip' }), marks = h('div', { class: 'mb-marks' }), cv = h('canvas', { class: 'mb-cv' });
  const name = h('p', { class: 'mb-name', 'aria-hidden': 'true' }), sub = h('p', { class: 'mb-sub', 'aria-hidden': 'true' });
  strip.append(marks); match.append(flame());
  s.stage.append(h('div', { class: 'mb-rays' }), h('p', { class: 'mb-kick', text: args.config.opening.kicker || '' }), row, name, sub, strip, match, cv);
  if (s.still) return { auto: () => { s.begin(); s.set('is-lit'); s.set('is-open'); s.set('is-name'); words(); s.after(2200, () => s.finish()); } };
  const c = cv.getContext('2d'); let W, H, sparks = [], heat = 0, down = false, lit = false, last = null, strokes = 0, travelled = 0;
  const size = () => { const r = s.stage.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); W = r.width; H = r.height; cv.width = W * d; cv.height = H * d; c.setTransform(d, 0, 0, d, 0, 0); }; size(); addEventListener('resize', size); s.onEnd(() => removeEventListener('resize', size));
  const spark = (x, y, vx, n) => { for (let i = 0; i < n && sparks.length < 160; i++) sparks.push({ x, y, vx: vx * (120 + Math.random() * 260) + (Math.random() - .5) * 160, vy: -60 - Math.random() * 340, l: 1, r: .8 + Math.random() * 2.2 }); };
  loop(s, dt => { c.clearRect(0, 0, W, H); if (!sparks.length) return; const k = dt / 1000; c.lineCap = 'round'; sparks = sparks.filter(p => (p.l -= k * 1.9) > 0); for (const p of sparks) { const x = p.x, y = p.y; p.vy += 900 * k; p.x += p.vx * k; p.y += p.vy * k; c.strokeStyle = p.l > .6 ? '#fff6d8' : p.l > .3 ? '#ffc02e' : '#d3281c'; c.globalAlpha = Math.min(1, p.l * 2); c.lineWidth = p.r; c.beginPath(); c.moveTo(x, y); c.lineTo(p.x, p.y); c.stroke(); } c.globalAlpha = 1; });
  const Y = () => strip.offsetTop + strip.offsetHeight / 2, put = (x, y) => { match.style.transform = `translate(${x}px,${y}px) rotate(-24deg)`; }; let px = 0, py = 0; const home = () => { px = W * .2; py = Y(); put(px, py); }; home();
  function words() { name.textContent = s.names.join(' & '); sub.textContent = s.line; name.style.setProperty('--n', String(Math.max(4, [...name.textContent].length))); }
  const ignite = () => { if (lit) return; lit = true; s.begin(); match.classList.remove('is-hint'); match.classList.add('is-lit'); spark(px, py, .6, 46); s.set('is-open'); navigator.vibrate?.(18);
    // the match crosses the row and hands its fire on, one head at a time
    const a = row.getBoundingClientRect(), b = s.stage.getBoundingClientRect(), y = a.top - b.top + 6;
    match.animate([{ transform: `translate(${px}px,${py}px) rotate(-24deg)` }, { transform: `translate(${a.left - b.left}px,${y}px) rotate(18deg)`, offset: .42, easing: 'linear' }, { transform: `translate(${a.right - b.left}px,${y}px) rotate(18deg)`, offset: .9 }, { transform: `translate(${W + 260}px,${y - 60}px) rotate(30deg)` }], { duration: 2300, easing: 'cubic-bezier(.4,0,.3,1)', fill: 'forwards' });
    s.after(960, () => s.set('is-lit')); s.after(1900, () => { words(); s.set('is-name'); }); s.after(5000, () => s.leave(1500)); };
  const auto = () => { if (lit || down === 2) return; down = 2; s.begin(); const t0 = performance.now(), x0 = px; const f = t => { const k = Math.min(1, (t - t0) / 260); px = x0 + (W * .84 - x0) * k * k; put(px, py = Y()); spark(px, py, .5, 3); k < 1 ? requestAnimationFrame(f) : ignite(); }; requestAnimationFrame(f); };
  s.stage.addEventListener('pointerdown', e => { if (lit || down === 2) return; s.begin(); s.stage.setPointerCapture?.(e.pointerId); down = true; travelled = 0; last = [e.clientX, performance.now()]; match.classList.remove('is-hint'); });
  s.stage.addEventListener('pointermove', e => { if (down !== true || lit) return; const b = s.stage.getBoundingClientRect(), t = performance.now(), dx = e.clientX - last[0], dt = Math.max(4, t - last[1]), v = Math.abs(dx) / dt; travelled += Math.abs(dx); last = [e.clientX, t];
    px = Math.max(18, Math.min(W - 14, px + dx)); py = Math.max(Y() - 26, Math.min(Y() + 26, e.clientY - b.top)); put(px, py);
    if (v > .25) { spark(px, py, Math.sign(dx) * Math.min(1, v), Math.ceil(v * 4)); if (Math.random() < .5 && marks.childElementCount < 40) marks.append(h('i', { style: `left:${px / W * 100}%;top:${(py - strip.offsetTop) / strip.offsetHeight * 100}%;width:${8 + v * 26}px` })); }
    heat = Math.max(0, heat + (v > .45 ? v * dt * .0075 : -dt * .002)); strip.style.setProperty('--h', Math.min(1, heat)); if (heat > 1) { down = false; ignite(); } });
  const up = () => { if (down !== true) return; down = false; if (lit) return; if (travelled < 8) return auto(); if (++strokes >= 2) return auto(); s.prompt('Almost! Strike it faster'); heat *= .5; };
  s.stage.addEventListener('pointerup', up); s.stage.addEventListener('pointercancel', () => { if (down === true) down = false; });
  s.after(700, () => { if (!down && !lit) match.classList.add('is-hint'); });
  return { auto };
});

/* what is printed on the sleeves */
const P = 'fill="none" stroke="currentColor" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"';
const ART = {
  countdown: `<path ${P} d="M22 12h56M22 88h56M30 12c0 26 40 24 40 76M70 12c0 26-40 24-40 76"/><path fill="currentColor" d="M38 84c4-12 20-12 24 0z"/>`,
  events: `<path ${P} d="M50 62V88M32 88h36M28 40a22 22 0 0 0 44 0"/><rect x="36" y="8" width="28" height="46" rx="14" fill="currentColor"/>`,
  venue: `<path ${P} d="M50 92S18 62 18 38a32 32 0 0 1 64 0c0 24-32 54-32 54z"/><path fill="currentColor" d="M50 56c-14-2-13-16-4-32 3 8 7 8 9 12 8 8 6 18-5 20z"/>`,
  info: `<path ${P} d="M50 14v70a9 9 0 0 1-18 0"/><path fill="currentColor" d="M10 52a40 38 0 0 1 80 0c-7-8-19-8-27 0-7-8-19-8-26 0-8-8-20-8-27 0z"/>`,
  rsvp: `<path ${P} d="M12 26h76v52H12zM12 28l38 30 38-30"/>`, gallery: `<path ${P} d="M12 30h18l8-12h24l8 12h18v50H12z"/><circle cx="50" cy="54" r="13" fill="currentColor"/>`,
  star: `<path fill="currentColor" d="M50 8l12 28 30 2-23 20 7 30-26-16-26 16 7-30L8 38l30-2z"/>`, menu: `<path ${P} d="M14 58a36 32 0 0 1 72 0zM10 72h80M50 26v-9"/>`
};
export function page(root, { still, cleanups }) {
  const boxes = [];
  [...root.querySelectorAll('.sec:not(.sec-cover)')].forEach((sec, i) => {
    const head = sec.querySelector(':scope > .sec-head'), key = sec.dataset.section; if (!head) return;
    const tray = h('div', { class: 'mb-tray' }, h('div', { class: 'mb-in' }, [...sec.children].filter(x => x !== head))), sleeve = h('div', { class: 'mb-sleeve' });
    head.before(sleeve); sleeve.append(head, svg(`<svg viewBox="0 0 100 100" aria-hidden="true">${ART[key] || ART.star}</svg>`, 'mb-ico')); sec.append(h('div', { class: 'mb-well' }, tray)); sec.classList.add('mb-box', `mb-p${boxes.length % 4}`); boxes.push([sleeve, sec]);
  });
  root.querySelectorAll('.evs').forEach(e => { const m = h('span', { class: 'mb-line', 'aria-hidden': 'true' }, h('i')); m.append(flame()); e.prepend(m); });
  const cl = root.querySelector('.sec-closing'); if (cl) { const fan = h('div', { class: 'mb-fan', 'aria-hidden': 'true' }, Array.from({ length: 25 }, (_, i) => { const m = h('i', { style: `--i:${i}` }); m.append(flame()); return m; })); cl.prepend(fan); }
  const fuse = h('div', { class: 'mb-fuse', 'aria-hidden': 'true' }, h('i', { class: 'mb-ash' }), h('span', { class: 'mb-at' }, flame())); root.append(fuse);
  root.classList.add('mb-on');
  if (still) { boxes.forEach(([, s]) => s.style.setProperty('--o', 1)); root.querySelectorAll('.mb-line,.mb-fan').forEach(x => x.classList.add('is-lit')); fuse.remove(); return; }
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-lit'); io.unobserve(e.target); } }), { threshold: .9, rootMargin: '0px 0px -12% 0px' }); root.querySelectorAll('.mb-line,.mb-fan').forEach(x => io.observe(x)); cleanups?.push(() => io.disconnect());
  onScroll(root, w => { const H = w.innerHeight, d = root.ownerDocument.documentElement, all = Math.max(1, d.scrollHeight - H), p = Math.min(1, w.scrollY / all); fuse.style.setProperty('--b', p.toFixed(4)); fuse.classList.toggle('is-on', w.scrollY > H * .5);
    for (const [sl, sec] of boxes) { const t = sl.getBoundingClientRect().top; if (t < H * 1.2 && t > -H * 3) sec.style.setProperty('--o', Math.max(0, Math.min(1, (H * .86 - t) / (H * .42))).toFixed(3)); } }, cleanups);
  root.ownerDocument.addEventListener('nyotly:replied', e => { if (e.detail !== 'yes' || !root.isConnected) return; const r = root.querySelector('.sec-rsvp'); for (let i = 0; i < 25; i++) { const f = flame(); f.classList.add('mb-fly'); r.append(f); const a = i / 25 * 6.28; f.animate([{ transform: 'translate(-50%,0) scale(.3)', opacity: 1 }, { transform: `translate(calc(-50% + ${Math.cos(a) * 170}px),${Math.sin(a) * 190}px) scale(1)`, opacity: 1, offset: .5 }, { transform: `translate(calc(-50% + ${Math.cos(a) * 200}px),${Math.sin(a) * 220 - 120}px) scale(.2)`, opacity: 0 }], { duration: 1500 + (i % 5) * 160, easing: 'cubic-bezier(.1,.7,.3,1)' }).onfinish = () => f.remove(); } });
}
