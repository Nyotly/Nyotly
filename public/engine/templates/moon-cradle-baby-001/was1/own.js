// Moon Cradle — the guest rocks the baby to sleep. The cradle is a real pendulum: push it with a finger and it swings; with every swing a
// window in the town goes dark and a star comes out. Inside there are no boxes: the page is one night sky from bedtime to dawn, a line
// of light joins a small constellation for every part, and the count is a moon that grows full by the day itself.
import { h } from '../../../render.js';
import { ownOpening, svg, loop, onScroll } from '../../../openings/shell.js';
const A = '/engine/templates/moon-cradle-baby-001/assets/';

export const opening = args => ownOpening(args, 'mn', s => {
  const pic = h('div', { class: 'mn-pic' }), stars = h('div', { class: 'mn-stars' }), town = h('div', { class: 'mn-town' }), name = h('b', { class: 'mn-name' }), line = h('span', { class: 'mn-line' }), hush = h('p', { class: 'mn-hush', text: args.config.opening.kicker || '' });
  s.stage.append(pic, stars, town, hush, h('p', { class: 'mn-say', 'aria-hidden': 'true' }, h('span', { text: args.config.opening.sayKick || '' }), name, line));
  const rnd = i => { const x = Math.sin(i * 91.7) * 4371.3; return x - Math.floor(x); }; for (let i = 0; i < 42; i++) stars.append(h('i', { style: `left:${rnd(i) * 100}%;top:${rnd(i + 50) * 58}%;--s:${(.5 + rnd(i + 99) * 1.1).toFixed(2)};--n:${i % 7};--d:${(rnd(i + 7) * .5).toFixed(2)}s` }));
  let crad = null, moon = null; fetch(A + 'scene.svg').then(r => r.text()).then(t => { const e = document.importNode(new DOMParser().parseFromString(t, 'image/svg+xml').documentElement, true); e.setAttribute('preserveAspectRatio', 'xMidYMax slice'); pic.append(e); crad = e.querySelector('.crad'); moon = e.querySelector('.halo'); }).catch(() => {});
  const words = () => { let n = 0; name.replaceChildren(...s.names.join(' & ').split(/\s+/).map(w => h('span', {}, [...w].map(c => h('i', { style: `--n:${n++}`, text: c }))))); name.style.setProperty('--n', String(Math.max(5, ...s.names.join(' & ').split(/\s+/).map(w => [...w].length)))); line.textContent = s.line; };
  const sleep = k => { s.el.style.setProperty('--hush', String(k)); [...stars.children].forEach((x, i) => x.classList.toggle('is-on', i % 7 < k)); };
  if (s.still) return { auto: () => { s.begin(); words(); sleep(7); s.set('is-open'); s.set('is-name'); s.after(2400, () => s.finish()); } };
  let a = 0, v = 0, swings = 0, side = 0, held = false, last = 0, done = false, auto = false, t0 = 0; const NEED = 6;
  const finish = () => { if (done) return; done = true; held = false; sleep(7); s.set('is-open'); s.after(700, () => { words(); s.set('is-name'); }); s.after(5600, () => s.leave(1400)); };
  loop(s, (dt, t) => { const k = dt / 1000; let f = -a * 13; if (!held) f -= v * (done ? .16 : .42); if (auto || done) f += Math.sign(v || 1) * (Math.abs(a) < 9 ? 9 : 0); if (!held && !auto && !done && t - t0 > 2600) { v += 16; t0 = t; } v += f * k; a += v * k; a = Math.max(-19, Math.min(19, a));
    if (crad) crad.style.transform = `rotate(${a.toFixed(2)}deg)`; const now = a > 4.2 ? 1 : a < -4.2 ? -1 : 0; if (now && now !== side) { if (side && (held || auto || swings)) { swings++; if (!done) { sleep(Math.min(6, swings)); s.prompt(swings < 3 ? 'Keep rocking, gently' : 'Almost asleep'); if (swings >= NEED) finish(); } } side = now; } });
  s.stage.addEventListener('pointerdown', e => { if (done) return; s.begin(); held = true; last = e.clientX; s.stage.setPointerCapture?.(e.pointerId); if (!v) v = 2; });
  let moved = 0; s.stage.addEventListener('pointermove', e => { if (!held || done) return; const d = e.clientX - last; last = e.clientX; moved += Math.abs(d); v += d * 1.05; });
  const up = () => { if (!held) return; held = false; if (moved < 8) { auto = true; v += 46; } moved = 0; swings = Math.max(swings, 1); }; s.stage.addEventListener('pointerup', up); s.stage.addEventListener('pointercancel', up);
  return { auto: () => { if (done || auto) return; s.begin(); auto = true; swings = Math.max(swings, 1); v += 46; } };
});

/* a constellation for every part: stars as x,y and the lines between them, 100 × 100 */
const C = {
  invite: [[[50, 88], [16, 52], [18, 26], [36, 18], [50, 34], [64, 18], [82, 26], [84, 52]], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 0]]],   // a heart
  events: [[[28, 28], [50, 12], [72, 28], [66, 50], [34, 50], [50, 50], [50, 72], [40, 90], [60, 90]], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0], [5, 6], [6, 7], [6, 8], [7, 8]]],   // a rattle
  venue: [[[14, 48], [50, 14], [86, 48], [76, 48], [76, 88], [24, 88], [24, 48], [44, 88], [44, 64], [58, 64], [58, 88]], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 0], [7, 8], [8, 9], [9, 10]]],   // a home
  info: [[[26, 20], [40, 30], [60, 30], [74, 20], [76, 40], [66, 58], [34, 58], [24, 40], [28, 88], [72, 88]], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 0], [6, 8], [8, 9], [9, 5]]],   // a teddy
  rsvp: [[[12, 26], [88, 26], [88, 78], [12, 78], [50, 54]], [[0, 1], [1, 2], [2, 3], [3, 0], [0, 4], [4, 1]]],   // a letter
  gallery: [[[14, 30], [36, 30], [42, 18], [58, 18], [64, 30], [86, 30], [86, 80], [14, 80], [50, 54]], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 0]]],
  other: [[[50, 10], [60, 40], [90, 42], [66, 60], [76, 90], [50, 72], [24, 90], [34, 60], [10, 42], [40, 40]], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 0]]]
};
const draw = k => { const [p, l] = C[k] || C.other; return svg(`<svg viewBox="0 0 100 100" aria-hidden="true" class="mn-con">${l.map(([a, b], i) => `<path pathLength="1" style="--i:${i}" d="M${p[a]}L${p[b]}"/>`).join('')}${p.map(([x, y], i) => `<g transform="translate(${x} ${y})"><path class="mn-st" style="--i:${i}" d="M0-${i % 3 ? 4.4 : 6.4}Q.8-.8 ${i % 3 ? 4.4 : 6.4} 0 .8.8 0 ${i % 3 ? 4.4 : 6.4}-.8.8-${i % 3 ? 4.4 : 6.4} 0-.8-.8 0-${i % 3 ? 4.4 : 6.4}Z"/></g>`).join('')}</svg>`); };
export function page(root, { still, cleanups, content }) {
  root.classList.add('mn-on'); const first = root.querySelector('.sec:not(.sec-cover)'); if (!first) return;
  const sky = h('div', { class: 'mn-sky' }); first.before(sky); sky.append(...[...root.children].filter(e => e !== sky && !e.matches('.sec-cover,.demo-badge')));
  const field = h('div', { class: 'mn-field', 'aria-hidden': 'true' }), NS = 'http://www.w3.org/2000/svg', way = document.createElementNS(NS, 'svg'), wp = document.createElementNS(NS, 'path'); way.setAttribute('class', 'mn-way'); way.append(wp); way.setAttribute('aria-hidden', 'true'); sky.prepend(field, way);
  const secs = [...sky.querySelectorAll('.sec')], marks = []; let side = 0;
  secs.forEach(sec => { const k = sec.dataset.section; if (k === 'closing') return; const cd = k === 'countdown', m = h('div', { class: `mn-mark${cd ? ' mn-moon' : ''}`, 'aria-hidden': 'true' }); sec.classList.add('mn-sec', side++ % 2 ? 'mn-r' : 'mn-l');
    if (cd) { const day = Date.parse(`${content.cover?.date}T${content.cover?.time || '12:00'}:00+05:30`), left = (day - Date.now()) / 864e5, lit = left <= 0 ? 1 : Math.max(.13, 1 - left / 30); m.append(svg(`<svg viewBox="-60 -60 120 120"><defs><radialGradient id="mnG" cx=".38" cy=".34"><stop offset="0" stop-color="#FFFBE8"/><stop offset="1" stop-color="#FFDF8A"/></radialGradient></defs><circle r="50" fill="#2B356F"/><path fill="url(#mnG)" d="M0-50A50 50 0 0 1 0 50A${Math.max(.1, Math.abs(1 - 2 * lit) * 50).toFixed(1)} 50 0 0 ${lit > .5 ? 1 : 0} 0-50Z"/><g fill="#C9A85C" opacity=".32"><circle cx="24" cy="-16" r="7"/><circle cx="33" cy="12" r="4.5"/><circle cx="16" cy="26" r="6"/></g></svg>`)); }
    else m.append(draw(k)); sec.prepend(m); marks.push(m); });
  for (let i = 0; i < 90; i++) { const x = Math.sin(i * 91.7) * 4371.3, y = Math.sin(i * 37.1) * 9173.1; field.append(h('i', { style: `left:${(i % 3 ? (i % 2 ? (x - Math.floor(x)) * 5 : 95 + (x - Math.floor(x)) * 5) : (x - Math.floor(x)) * 100).toFixed(1)}%;${i % 3 ? '' : 'opacity:.3;'}top:${((y - Math.floor(y)) * 86).toFixed(1)}%;--s:${.4 + (i % 5) * .22};--n:${i % 9}` })); }
  const cl = sky.querySelector('.sec-closing'); if (cl) cl.prepend(h('div', { class: 'mn-sun', 'aria-hidden': 'true' }, h('i')));
  if (still) { marks.forEach(m => m.classList.add('is-on')); cl?.classList.add('is-up'); way.remove(); return; }
  const lay = () => { const b = sky.getBoundingClientRect(); if (!b.width) return; way.setAttribute('viewBox', `0 0 ${b.width} ${b.height}`); let d = ''; const p = marks.filter(m => m.offsetParent).map(m => { const r = m.getBoundingClientRect(); return [r.left - b.left + r.width / 2, r.top - b.top + r.height / 2]; }); if (cl) { const r = cl.getBoundingClientRect(); p.push([b.width / 2, r.top - b.top + 120]); }
    const E = x => x < b.width / 2 ? 9 : b.width - 9; p.forEach(([x, y], i) => { if (!i) { d = `M${b.width / 2} -20C${b.width / 2} ${y * .4} ${x} ${y * .5} ${x} ${y}`; return; } const [q, w] = p[i - 1], e = E(q); d += `C${(q + e) / 2} ${w + 6} ${e} ${w + 10} ${e} ${w + 90}V${Math.max(w + 91, y - 170)}C${e} ${y - 70} ${x} ${y - 130} ${x} ${y}`; }); wp.setAttribute('d', d); };
  let tall = 0; onScroll(root, w => { const b = sky.getBoundingClientRect(), H = w.innerHeight; if (Math.abs(b.height - tall) > 2) { tall = b.height; lay(); } way.style.clipPath = `inset(0 0 ${Math.max(0, b.height - Math.max(0, H * .66 - b.top)).toFixed(0)}px 0)`; for (const m of marks) if (!m.classList.contains('is-on') && m.getBoundingClientRect().top < H * .72) m.classList.add('is-on'); if (cl && cl.getBoundingClientRect().top < H * .62) cl.classList.add('is-up'); }, cleanups);
  const ro = new ResizeObserver(() => { lay(); }); ro.observe(sky); cleanups?.push(() => ro.disconnect());
  sky.addEventListener('pointerdown', e => { if (e.target.closest('a,button,input,textarea,select,label,iframe,summary')) return; const b = sky.getBoundingClientRect(), s = h('i', { class: 'mn-wish', 'aria-hidden': 'true', style: `left:${e.clientX - b.left}px;top:${e.clientY - b.top}px` }); sky.append(s); setTimeout(() => s.remove(), 1300); });   // a touch on the sky leaves a falling star
  root.ownerDocument.addEventListener('nyotly:replied', e => { if (e.detail !== 'yes' || !root.isConnected) return; const r = sky.querySelector('.sec-rsvp'), b = sky.getBoundingClientRect(), t = r.getBoundingClientRect(); for (let i = 0; i < 14; i++) setTimeout(() => { const s = h('i', { class: 'mn-wish', style: `left:${30 + Math.random() * (b.width - 60)}px;top:${t.top - b.top + Math.random() * 300}px` }); sky.append(s); setTimeout(() => s.remove(), 1300); }, i * 130); });
}
