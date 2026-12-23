// NYOTLY Studio editor — first impressions: the turning dial of ready designs (on the owner's own words) and of openings, a live phone,
// and colours and wax that can be dragged onto it.
import { rsvpSection } from '../../rsvp.js';
import { fontUrl, FONT } from '../fonts.js';
import { hexOf, EMBLEMS, PAPERS, SEALS } from '../model.js';
import { openingFace, wax } from '../opening.js';
import { ambient, dress, sectionNode } from '../render.js';
import { applyLook, looksFor } from '../looks.js';
import { S, commit, doc, emit, findObj, imageOf, on } from './core.js';
import { btn, check, colour, h, head, nice, note, real } from './ui.js';
import { textRow } from './panels.js';

const calm = () => matchMedia('(prefers-reduced-motion:reduce)').matches, W = 390, H = 700, phone = () => innerWidth < 900;
export const studioCss = () => document.querySelector('#so-css') || document.head.appendChild(h('link', { id: 'so-css', rel: 'stylesheet', href: '/engine/studio/studio.css' }));
const loaded = new Set();
function letters(d) { const c = S.c.cover, words = [...new Set(JSON.stringify([c.partnerA, c.partnerB, c.city, d.secs[0].objs.map(o => o.s), '0123456789 &,:APMJanuryFebchilgstpmOoNvDSWdTf']))].join(''); for (const id of new Set([d.fonts.h, d.fonts.b, ...d.secs[0].objs.filter(o => o.t === 'text').map(o => o.f)])) { const f = FONT[id], k = id + words; if (!f || loaded.has(k)) continue; loaded.add(k); document.head.append(h('link', { rel: 'stylesheet', href: fontUrl([f], words) })); } }
/** The first page of a document, small and still. */
function page(d) {
  letters(d); const s = structuredClone(d.secs[0]), el = h('div', { class: 'st-doc fi-page' }); s.objs.forEach(o => delete o.a); delete s.hide; dress(el, d, S.c);
  el.append(sectionNode(s, { edit: true, doc: d, content: S.c, config: S.config, image: imageOf, cleanups: [], isDemo: false, shareUrl: '', rsvp: rsvpSection({ slug: S.slug, mode: 'preview' }) }, 0)); el.querySelectorAll('a,button,input,select,textarea').forEach(x => { x.tabIndex = -1; }); return el;
}
const closed = d => { const { el } = openingFace(d, S.c.cover, null); dress(el, d, S.c); letters(d); el.classList.add('is-face', 'is-still'); el.querySelector('.so-hint').hidden = true; return el; };

/* ───── the dial: cards in a fan, turned by a finger, the mouse or the arrow keys ───── */
/** items: [{ id, n }]. face(item): what a card shows, 390 by 700. onTurn: while turning. onPick: when it rests. */
function dial({ label, items, at = 0, face, onTurn, onPick }) {
  const cw = phone() ? 88 : 138, k = cw / W, ch = H * k, R = phone() ? 300 : 340, step = phone() ? 19 : 25, box = h('div', { class: 'fi-dial', role: 'slider', tabindex: '0', 'aria-label': label, 'aria-valuemin': '1', 'aria-valuemax': String(items.length), style: `--cw:${cw}px;--ch:${ch}px;--r:${R}px` }), cards = new Map(), name = h('b'), sub = h('small');
  const ticks = h('i', { class: 'fi-ticks' }), disk = h('div', { class: 'fi-disk', 'aria-hidden': 'true' }, ticks, h('i', { class: 'fi-mark' }), h('span', {}, name, sub)); box.append(disk);
  let pos = at, raf = 0, rest = at, near = -1, vel = 0; const clamp = v => Math.max(0, Math.min(items.length - 1, v));
  const card = i => { let c = cards.get(i); if (!c) { const f = face(items[i]); f.inert = true; c = h('div', { class: 'fi-card', 'data-i': i }, h('div', { class: 'fi-in', style: `transform:scale(${k})` }, f)); cards.set(i, c); box.insertBefore(c, disk); } return c; };
  function draw() {
    const mid = clamp(Math.round(pos)); for (let i = Math.max(0, mid - 2); i <= Math.min(items.length - 1, mid + 2); i++) card(i);
    for (const [i, c] of cards) { const d = i - pos, far = Math.abs(d) > 2.4; c.hidden = far; if (!far) { c.style.transform = `rotate(${(d * step).toFixed(2)}deg)`; c.style.zIndex = 10 - Math.round(Math.abs(d) * 2); c.classList.toggle('is-on', i === mid); } }
    ticks.style.transform = `rotate(${(-pos * step).toFixed(2)}deg)`;
    if (mid !== near) { near = mid; name.textContent = items[mid].n; sub.textContent = `${mid + 1} of ${items.length}`; box.setAttribute('aria-valuenow', mid + 1); box.setAttribute('aria-valuetext', items[mid].n); onTurn?.(items[mid]); }
  }
  function to(i, ms = 420) { cancelAnimationFrame(raf); i = clamp(i); const from = pos, done = () => { pos = i; draw(); if (rest !== i) { rest = i; onPick(items[i]); } }; if (calm() || Math.abs(i - from) < .001) return done(); let t0 = 0; const f = now => { t0 ||= now; const t = Math.min(1, (now - t0) / ms); pos = from + (i - from) * (1 - (1 - t) ** 3); t < 1 ? (draw(), raf = requestAnimationFrame(f)) : done(); }; raf = requestAnimationFrame(f); }
  let g = null; box.addEventListener('pointerdown', e => { if (e.button || !e.isPrimary) return; cancelAnimationFrame(raf); g = { x: e.clientX, p: pos, on: false, id: e.pointerId, c: e.target.closest('.fi-card') }; vel = 0; });
  box.addEventListener('pointermove', e => { if (!g || g.id !== e.pointerId) return; const dx = e.clientX - g.x; if (!g.on) { if (Math.abs(dx) < 6) return; g.on = true; box.setPointerCapture(e.pointerId); } const p = g.p - dx / (cw * 1.02), q = p < 0 ? p * .3 : p > items.length - 1 ? items.length - 1 + (p - items.length + 1) * .3 : p; vel = vel * .6 + (q - pos) * .4; pos = q; draw(); });
  const up = e => { if (!g || g.id !== e.pointerId) return; const was = g; g = null; if (was.on) to(Math.round(pos + Math.max(-3, Math.min(3, vel * 7)))); else to(e.type === 'pointerup' && was.c ? +was.c.dataset.i : Math.round(pos)); }; box.addEventListener('pointerup', up); box.addEventListener('pointercancel', up);
  let acc = 0; box.addEventListener('wheel', e => { if (Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return; e.preventDefault(); acc += e.deltaX; if (Math.abs(acc) > 50) { to(Math.round(pos) + Math.sign(acc)); acc = 0; } }, { passive: false });
  box.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key]; if (!d && e.key !== 'Home' && e.key !== 'End') return; e.preventDefault(); e.stopPropagation(); to(e.key === 'Home' ? 0 : e.key === 'End' ? items.length - 1 : Math.round(pos) + d, 260); });
  draw(); box.refresh = () => { cards.forEach(c => c.remove()); cards.clear(); draw(); }; return box;
}

/* ───── designs ───── */
export function designs(p) {
  studioCss(); let base = structuredClone(doc()), last = JSON.stringify(base); const items = [{ id: '', n: 'Your page now' }, ...looksFor(base.occ)], made = new Map(), of = it => { if (!it.id) return base; if (!made.has(it.id)) made.set(it.id, applyLook(base, it.id, `${S.c.cover.partnerA || ''} ${S.c.cover.partnerB || ''}`)); return made.get(it.id); };
  const d = dial({ label: 'Designs', items, face: it => page(of(it)), onPick: it => {
    if (JSON.stringify(doc()) !== last) { base = structuredClone(doc()); made.clear(); }   // something was changed by hand since: keep it
    S.c.studio.doc = structuredClone(of(it)); last = JSON.stringify(doc()); S.sel = S.sel.filter(findObj); if (!doc().secs.some(s => s.id === S.sec)) S.sec = doc().secs[0].id; commit(); emit('select'); document.querySelector('.sx-stage')?.scrollTo({ top: 0, behavior: calm() ? 'auto' : 'smooth' }); } });
  p.append(note('Turn the dial. Every design is tried on your own words.'), d, h('div', { class: 'fi-next' }, btn('Colours & lettering', () => emit('tool', 'style'), { icon: 'style', text: 1 }), btn('Opening', () => emit('tool', 'opening'), { icon: 'opening', text: 1 })), h('p', { class: 'sx-note fi-pc', text: 'Your words, photos and anything you added stay. Only the colours, lettering and artwork of the design change. Undo brings back the last one.' }));
}

/* ───── openings ───── */
/* name, kind, paper, colour, seal, emblem, edge, made for */
const SETS = [
  ['Shahi letter', 'letter', 'buti', '#6d1229', '#c79a45', 'lotus', 'poured', 'wedding'], ['Garden letter', 'letter', 'leaves', '#a9b99a', '#a4482f', 'letters', 'bloom', 'wedding housewarming'], ['Emerald jaali', 'letter', 'jaali', '#0f4a3b', '#d2a855', 'letters', 'petal', 'wedding festivals'], ['Ivory letter', 'letter', 'plain', '#efe4cf', '#8d233d', 'letters', 'poured', 'wedding corporate'],
  ['Mithila letter', 'letter', 'mithila', '#b3261e', '#e2ae45', 'kalash', 'neat', 'wedding puja'], ['Rani paisley', 'letter', 'paisley', '#b32466', '#e3b04b', 'heart', 'bloom', 'wedding festivals'], ['Diwali letter', 'letter', 'bandhani', '#3a1650', '#f0a92f', 'diya', 'petal', 'festivals puja'], ['Starry letter', 'letter', 'stars', '#1b2750', '#c9ccd6', 'moon', 'neat', 'baby parties christmas'],
  ['Birthday gift', 'gift', 'dots', '#f3b3c4', '#c62f5c', 'cake', 'bloom', 'birthday'], ['Balloon gift', 'gift', 'stripes', '#9ccbe6', '#ef7f34', 'balloon', 'neat', 'birthday baby'], ['Golden gift', 'gift', 'plain', '#24402f', '#d3a64a', 'letters', 'poured', 'parties corporate christmas'], ['Little hearts', 'gift', 'hearts', '#d9cdf0', '#7454a3', 'heart', 'petal', 'baby birthday'],
  ['Classic envelope', 'envelope', 'plain', '@3', '@4', 'letters', 'poured', ''], ['Printed envelope', 'envelope', 'ditsy', '#c9b38f', '#7d1f36', 'flower', 'bloom', 'wedding baby'], ['Haveli doors', 'doors', 'plain', '#5b2417', '#d2a24c', 'letters', 'neat', 'wedding housewarming'], ['Jaali doors', 'doors', 'jaali', '#8a5a2b', '#ecd9a8', 'home', 'neat', 'housewarming puja'],
  ['Stage curtain', 'curtain', 'plain', '#7a1020', '#d8a94c', 'star', 'neat', 'education parties entertainment'], ['Royal scroll', 'scroll', 'scales', '#4a1d2a', '#c99a48', 'letters', 'poured', 'wedding puja'], ['Wax seal', 'seal', 'plain', '@0', '@3', 'letters', 'poured', ''], ['Bell & saffron', 'seal', 'buti', '#c8651b', '#f6d58a', 'bell', 'petal', 'puja festivals']
].map(([n, t, x, c, c2, e, sh, o]) => ({ id: `${t}-${x}`, n, o, v: { t, x, c, c2, e, sh } }));
const COLOURS = [['Rani pink', '#c2246e'], ['Gulab', '#e58ba0'], ['Blush', '#f0cfc8'], ['Sindoor', '#c4271f'], ['Burgundy', '#6d1229'], ['Plum', '#5a1f4c'], ['Kesar', '#e07a1f'], ['Haldi', '#e9b02f'], ['Champagne', '#dcc08d'], ['Ivory', '#efe4cf'], ['Pearl', '#f7f4ee'], ['Chandan', '#c9a27a'], ['Terracotta', '#ad5130'], ['Coffee', '#4b2c20'], ['Pista', '#c3d3a4'], ['Sage', '#94a88a'], ['Mehendi', '#5d7426'], ['Emerald', '#0f5a45'], ['Peacock', '#0f6f78'], ['Firozi', '#4fb3b5'], ['Sky', '#a9cfe8'], ['Neel', '#2f5fa8'], ['Midnight', '#17214a'], ['Lavender', '#b9a3dc'], ['Jamun', '#3a1650'], ['Slate', '#5b6572'], ['Charcoal', '#26262b'], ['Pine', '#1f4a37']];
const WAX = [['Antique gold', '#c79a45'], ['Champagne', '#dcc08d'], ['Silver', '#c4c8d0'], ['Copper', '#b0673a'], ['Ivory', '#ece0c8'], ['Rose', '#d3879a'], ['Rani pink', '#c2246e'], ['Sindoor', '#b3261e'], ['Burgundy', '#6d1229'], ['Terracotta', '#a4482f'], ['Haldi', '#e2a32b'], ['Sage', '#94a88a'], ['Emerald', '#0f5a45'], ['Peacock', '#0f6f78'], ['Neel', '#2f5fa8'], ['Midnight', '#17214a'], ['Plum', '#5a1f4c'], ['Charcoal', '#26262b']];

/** The phone on the stage: the opening over the owner's own first page. */
let st = null;
export function openingStage(show) {
  if (!show) { st?.el.remove(); st = null; return; } if (st) return st.draw(); studioCss();
  const under = h('div', { class: 'fi-under' }), over = h('div', { class: 'fi-over' }), scr = h('div', { class: 'fi-scr' }, under, over), ph = h('div', { class: 'fi-phone' }, scr), hint = h('p', { class: 'sx-note' }), el = h('div', { class: 'fi-stage' }, h('div', { class: 'sx-seg fi-tabs', role: 'group', 'aria-label': 'Show' }, h('button', { type: 'button', 'aria-pressed': 'true' }, 'Opening'), h('button', { type: 'button', 'aria-pressed': 'false', onclick: () => emit('tool', 'looks') }, 'Invitation')), h('div', { class: 'fi-hold' }, ph), hint);
  document.querySelector('.sx-main').append(el); const size = () => { const o = ph.parentNode, k = Math.min(1, (o.clientHeight - 20) / (H + 20), (o.clientWidth - 20) / (W + 20)); ph.style.setProperty('--k', k); }; new ResizeObserver(size).observe(ph.parentNode); size();
  let busy = 0, key = '', ukey = '';
  st = { el, scr, draw(at, d = doc()) {
    const u = JSON.stringify([d.secs[0], d.pal, d.fonts, S.c.cover]); if (u !== ukey) { ukey = u; under.replaceChildren(page(d)); const a = ambient(d); if (a) under.append(a); }
    const n = JSON.stringify([d.open, d.pal, d.fonts, S.c.cover]); if (n === key) return; key = n; clearTimeout(busy); hint.textContent = d.open.t === 'none' ? 'No opening: guests see your first page at once.' : 'Tap the phone to open it, as your guests will.';
    if (d.open.t === 'none') return over.replaceChildren(); const f = closed(d); f.classList.remove('is-still'); f.querySelector('.so-hint').hidden = false; f.querySelector('.so-seal').tabIndex = 0;
    if (!at || calm()) return over.replaceChildren(f);
    // the new colour spreads like ink from where it was dropped
    over.append(f); const a = f.animate([{ clipPath: `circle(0 at ${at.x}px ${at.y}px)` }, { clipPath: `circle(70px at ${at.x}px ${at.y}px)`, offset: .25 }, { clipPath: `circle(${Math.ceil(Math.hypot(Math.max(at.x, W - at.x), Math.max(at.y, H - at.y)))}px at ${at.x}px ${at.y}px)` }], { duration: 850, easing: 'cubic-bezier(.45,.05,.35,1)' }); a.onfinish = () => { while (over.firstChild && over.firstChild !== f) over.firstChild.remove(); };
  } };
  scr.addEventListener('click', () => { const f = over.lastElementChild; if (!f || f.classList.contains('is-open')) return; f.classList.add('is-open'); busy = setTimeout(() => { f.classList.add('is-done'); busy = setTimeout(() => { key = ''; st?.draw(); }, 2200); }, doc().open.t === 'seal' ? 950 : 1900); });
  st.draw();
}
const middle = { x: W / 2, y: H / 2 };
on('change', () => st?.draw());

/** A swatch: tap it, or drag it onto the phone. */
function drag(b, label, use) {
  let g = null; b.title = `${label}: tap, or drag onto the phone`; b.setAttribute('aria-label', label); const spot = e => { const r = st?.scr.getBoundingClientRect(); return r && e.clientX > r.left && e.clientX < r.right && e.clientY > r.top && e.clientY < r.bottom ? { x: (e.clientX - r.left) * W / r.width, y: (e.clientY - r.top) * H / r.height } : null; };
  b.addEventListener('pointerdown', e => { if (!e.button && e.isPrimary) g = { x: e.clientX, y: e.clientY, id: e.pointerId, el: null }; if (g?.id === e.pointerId) b.setPointerCapture(e.pointerId); });
  b.addEventListener('pointermove', e => { if (!g || g.id !== e.pointerId) return; if (!g.el) { if (Math.hypot(e.clientX - g.x, e.clientY - g.y) < 7) return; const r = b.getBoundingClientRect(); g.el = b.cloneNode(true); g.el.className += ' fi-ghost'; g.el.style.width = `${r.width}px`; g.el.style.height = `${r.height}px`; document.body.append(g.el); } g.el.style.transform = `translate(${e.clientX}px,${e.clientY}px) translate(-50%,-50%) scale(1.25)`; st?.el.classList.toggle('is-over', !!spot(e)); });
  const end = e => { if (!g || g.id !== e.pointerId) return; const was = g; g = null; if (!was.el) return; was.el.remove(); st?.el.classList.remove('is-over'); b.dataset.moved = '1'; setTimeout(() => { delete b.dataset.moved; }, 60); const at = e.type === 'pointerup' && spot(e); if (at) use(at); };
  b.addEventListener('pointerup', end); b.addEventListener('pointercancel', end); b.addEventListener('dragstart', e => e.preventDefault()); b.addEventListener('click', () => { if (!b.dataset.moved) use(middle); }); return b;
}
let part = 'kind';
export function opening(p, again) {
  const turn = k => { part = k; document.querySelector('.sx-panel .sx-scroll').firstChild?.classList.add('was'); again(); }, op = doc().open, tab = (k, t) => h('button', { type: 'button', 'aria-pressed': String(part === k), onclick: () => { turn(k); } }, t); if (op.t === 'none' && part !== 'kind') part = 'kind';
  if (op.t !== 'none') p.append(h('div', { class: 'sx-seg', role: 'group', 'aria-label': 'Opening' }, tab('kind', 'Style'), tab('colour', 'Colour'), tab('seal', op.t === 'gift' ? 'Ribbon' : 'Seal'), tab('words', 'Words')));
  const put = (k, v, at) => { op[k] = v; commit(); st?.draw(at); marks(); }, rows = [], marks = () => rows.forEach(f => f());
  const swatches = (k, list) => { return h('div', { class: `fi-sws${list === own ? ' is-own' : ''}` }, list.map(([n, c]) => { const b = drag(h('button', { type: 'button', style: `--c:${real(c)}` }, h('i'), h('small', { text: n })), n, at => put(k, c, k === 'c2' ? middle : at)); rows.push(() => b.setAttribute('aria-pressed', String(op[k] === c))); return b; })); }, own = ['Page', 'Card', 'Text', 'Main', 'Accent'].map((n, i) => [n, `@${i}`]);
  const waxes = (k, list) => h('div', { class: 'fi-sws is-wax' }, list.map(v => { const b = drag(h('button', { type: 'button' }), nice(v === 'letters' ? 'Your letters' : v), () => put(k, v, middle)); const f = () => { const o = { ...op, [k]: v }, w = wax(o, op.m || [S.c.cover.partnerA, S.c.cover.partnerB].filter(Boolean).map(x => [...x.trim()][0]).join('') || '✦'), { el } = openingFace({ ...doc(), open: o }, S.c.cover, null); b.style.cssText = el.style.cssText; b.replaceChildren(w, h('small', { text: v === 'letters' ? 'Letters' : nice(v) })); b.setAttribute('aria-pressed', String(op[k] === v)); }; rows.push(f); return b; }));
  if (part === 'kind') {
    const list = [{ id: 'none', n: 'No opening', v: { t: 'none' } }, ...[...SETS].sort((a, b) => b.o.includes(doc().occ) - a.o.includes(doc().occ))], cur = list.findIndex(s => s.v.t === op.t && (op.t === 'none' || s.v.x === op.x)), items = cur < 0 ? [{ id: 'own', n: 'Yours now', v: { ...op } }, ...list] : list, at = Math.max(0, cur);
    if (cur > 0) items[cur] = { ...items[cur], v: { ...op } };   // the colours already chosen stay on their card
    const as = it => ({ ...doc(), open: { ...op, ...it.v } }); let had = op.t; const d = dial({ label: 'Openings', items, at, face: it => it.v.t === 'none' ? page(doc()) : closed(as(it)), onTurn: it => st?.draw(null, as(it)), onPick: it => { Object.assign(op, it.v); commit(); if ((had === 'none') !== (op.t === 'none')) { had = op.t; again(); } } });
    p.append(h('p', { class: 'sx-note fi-pc', text: 'What your guests see first. Turn the dial to choose.' }), d); if (op.t !== 'none') p.append(h('div', { class: 'fi-next' }, btn('Colour', () => { turn('colour'); }, { icon: 'style', text: 1 }), btn(op.t === 'gift' ? 'Ribbon & seal' : 'Wax seal', () => { turn('seal'); }, { icon: 'opening', text: 1 })));
  } else if (part === 'colour') p.append(note('Drag a colour onto the phone, or tap it.'), swatches('c', COLOURS), head('From your invitation'), swatches('c', own), head('Pressed into the paper'), h('div', { class: 'sx-seg is-wrap' }, PAPERS.map(x => { const b = h('button', { type: 'button', onclick: () => put('x', x, middle) }, { bandhani: 'Bandhani', plain: 'Plain' }[x] || nice(x)); rows.push(() => b.setAttribute('aria-pressed', String(op.x === x))); return b; })), colour('Any other colour', op.c, v => { op.c = v || '@3'; }));
  else if (part === 'seal') p.append(note('Drag any of these onto the seal, or tap.'), head(op.t === 'gift' ? 'Ribbon & wax' : 'Wax'), swatches('c2', WAX), head('From your invitation'), swatches('c2', own), head('Pressed into the wax'), waxes('e', EMBLEMS), head('Edge'), waxes('sh', SEALS), colour('Any other colour', op.c2, v => { op.c2 = v || '@4'; }));
  else p.append(textRow('Letters on the seal', op.m, 8, v => { op.m = v; if (v) op.e = 'letters'; }, 'Your initials'), textRow('Words under it', op.s, 40, v => { op.s = v; }, 'Tap to open'), check('Background music', S.c.music?.enabled, v => { (S.c.music ||= {}).enabled = v; }, 'Starts when a guest taps to open. Choose the track in Motion.'));
  marks();
}
