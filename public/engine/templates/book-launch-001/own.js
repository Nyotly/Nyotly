// The Last Key. The opening is a typewriter that works: whatever key the guest strikes, on the glass or on a real keyboard, the next letters
// of the invitation appear on the sheet, the carriage steps along, and at the end the sheet is pulled out. Inside, the page is the manuscript
// itself: typed leaves, clipped and stacked, and as each one arrives an editor's red pencil goes over it.
import { h } from '../../render.js';
import { ownOpening, svg as likha, loop, onScroll } from '../../openings/shell.js';
import { paint } from '../../party-kit/paint.js';
import CHITRA from './paint.js';
const svg = paint(likha, CHITRA);
const ROWS = ['QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM'];
export const opening = args => ownOpening(args, 'tw', s => {
  const text = h('div', { class: 'tw-text', 'aria-hidden': 'true' }), sheet = h('div', { class: 'tw-sheet' }, text), car = h('div', { class: 'tw-car' }, sheet, h('i', { class: 'tw-roll' }), h('i', { class: 'tw-knob' }), h('i', { class: 'tw-knob is-r' })), arms = h('div', { class: 'tw-arms' }), keys = h('div', { class: 'tw-keys', 'aria-hidden': 'true' }), K = {};
  ROWS.forEach((r, i) => keys.append(h('div', { style: `--r:${i}` }, ...[...r].map(c => K[c] = h('i', { class: 'tw-k', text: c }))))); keys.append(h('i', { class: 'tw-space' })); const ALL = Object.values(K);
  s.stage.append(car, h('div', { class: 'tw-body' }, h('i', { class: 'tw-mouth' }), arms, keys), h('i', { class: 'tw-ding', text: 'ding!', 'aria-hidden': 'true' }));
  const kick = args.config.opening.kicker || ''; let L = [], n = 0, i = 0, done = false, auto = 0, cols = 1;
  const prep = () => { if (L.length) return; const nm = s.names.join(' & '), ws = nm.split(/\s+/), rows = []; let l = ''; for (const w of ws) { if (l && (l + ' ' + w).length > 12) { rows.push(l); l = w; } else l = l ? `${l} ${w}` : w; } rows.push(l); cols = Math.max(9, ...rows.map(r => [...r].length)); sheet.style.setProperty('--n', cols); text.replaceChildren(h('p', { class: 'tw-k0', text: args.config.opening.sayKick || '' })); rows.forEach(r => { const p = h('p', { class: 'tw-t' }); text.append(p); [...r].forEach((c, q) => L.push([p, c, q, [...r].length])); }); };
  text.append(h('p', { class: 'tw-k0', text: kick }));
  if (s.still) return { auto: () => { s.begin(); prep(); L.forEach(([p, c]) => p.append(c)); text.append(h('p', { class: 'tw-l', text: s.line })); s.set('is-open'); s.after(2400, () => s.finish()); } };
  const type = () => { if (i >= L.length) return; const [p, c, q, m] = L[i++]; p.append(h('b', { text: c, style: `--r:${((i * 31) % 5 - 2) * .7}deg;--y:${((i * 17) % 3 - 1)}px` })); const pw = Math.min(s.stage.clientWidth, 520) * .3; car.style.transform = `translateX(${(((m - 1) / 2 - q) / Math.max(6, m) * pw).toFixed(1)}px)`; if (i >= L.length) end(); };
  const end = () => { if (done) return; done = true; s.set('is-open'); s.after(320, () => { s.set('is-ding'); navigator.vibrate?.([10, 40, 10]); car.style.transform = 'none'; }); s.after(700, () => { text.append(h('p', { class: 'tw-l', text: s.line })); s.set('is-out'); }); s.after(4500, () => s.leave(1000)); };
  const strike = k => { if (done) return; s.begin(); prep(); n++; const e = k || ALL[(i * 7 + 3) % ALL.length]; e.classList.add('is-dn'); s.after(110, () => e.classList.remove('is-dn')); const a = h('i', { class: 'tw-arm', style: `--a:${((ALL.indexOf(e) % 9) - 4) * 9}deg` }); arms.append(a); s.after(170, () => a.remove()); navigator.vibrate?.(8); const by = Math.max(1, Math.ceil(L.length / 9)); for (let q = 0; q < by; q++) s.after(q * 60, type); if (n === 3) s.prompt('Keep going, it is a good story'); };
  const go = () => { if (done || auto) return; auto = 1; const t = () => { if (done) return; strike(); s.after(230, t); }; t(); };
  s.stage.addEventListener('pointerdown', e => { if (done || auto) return; const k = e.target.closest('.tw-k'); if (k || e.target.closest('.tw-keys')) strike(k); else if (++idle > 1) strike(); }); let idle = 0;
  const kd = e => { if (e.key?.length === 1 && /[a-z0-9]/i.test(e.key) && !e.ctrlKey && !e.metaKey && !e.altKey) strike(K[e.key.toUpperCase()]); }; document.addEventListener('keydown', kd); s.onEnd(() => document.removeEventListener('keydown', kd)); void loop;
  return { auto: go };
});

const MARK = { under: '<path d="M4 12C60 4 130 14 196 6"/><path d="M20 20C80 13 130 20 178 15"/>', ring: '<path d="M176 14C130-6 20-4 8 32 0 62 60 76 118 70 176 64 204 40 186 20 172 4 130 2 96 6"/>', tick: '<path d="M8 40 30 64 78 6"/>', arrow: '<path d="M6 14C60 0 120 10 150 52"/><path d="M128 44 152 56 158 28"/>' };
const NOTE = { invite: 'Lovely. Keep this!', countdown: 'Hurry up, printer', events: 'Good order', venue: 'Smells of tea and paper', info: 'True. It will pour', rsvp: 'Say yes here', closing: 'More, please' };
const mark = (k, vb) => svg(`<svg viewBox="${vb}" preserveAspectRatio="none" aria-hidden="true"><g fill="none" stroke="#D2331F" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" pathLength="1">${MARK[k].replace(/<path /g, '<path pathLength="1" ')}</g></svg>`, 'ms-pen');
export function page(root, { still, cleanups }) {
  const first = root.querySelector('.sec:not(.sec-cover)'); if (!first) return; root.classList.add('ms-on'); const M = h('div', { class: 'ms' }); first.before(M); M.append(...[...root.children].filter(e => e !== M && !e.matches('.sec-cover,.demo-badge')));
  const w = root.ownerDocument.defaultView || window, S = [...M.querySelectorAll('.sec')]; S.forEach((sec, i) => { sec.classList.add('ms-s'); sec.style.setProperty('--t', `${[-.7, .6, -.4, .8, -.6, .4, -.3][i % 7]}deg`); sec.append(h('span', { class: 'ms-no', 'aria-hidden': 'true', text: `- ${i + 1} -` })); if (i % 3 === 0) sec.append(h('i', { class: 'ms-clip', 'aria-hidden': 'true' })); if (i === 2 || i === 5) sec.append(h('i', { class: 'ms-cup', 'aria-hidden': 'true' })); const k = Object.keys(NOTE).find(c => sec.classList.contains(`sec-${c}`)), t = sec.querySelector('.sec-title,.closing-title,.invite-names'); if (t) { const b = h('i', { class: 'ms-u', 'aria-hidden': 'true' }); b.append(mark('under', '0 0 200 24')); t.after(b); } if (k) sec.append(h('span', { class: 'ms-note', 'aria-hidden': 'true', text: NOTE[k] })); });
  const cd = root.querySelector('.cd-cell'); if (cd) { const r = h('i', { class: 'ms-ring', 'aria-hidden': 'true' }); r.append(mark('ring', '-4 -8 204 88')); cd.append(r); } root.querySelectorAll('.evs').forEach((e, i) => e.prepend(h('i', { class: 'ms-ch', 'aria-hidden': 'true', text: `Chapter ${i + 1}` }))); root.querySelectorAll('.info-item').forEach(e => { const t = h('i', { class: 'ms-tick', 'aria-hidden': 'true' }); t.append(mark('tick', '0 0 86 70')); e.append(t); });
  const P = [...M.querySelectorAll('.ms-u,.ms-ring,.ms-tick,.ms-note')]; if (still) { P.forEach(e => e.classList.add('is-in')); return; }
  onScroll(root, () => { const H = w.innerHeight; for (let i = P.length - 1; i >= 0; i--) if (P[i].getBoundingClientRect().top < H * .72) { P[i].classList.add('is-in'); P.splice(i, 1); } }, cleanups);
}
