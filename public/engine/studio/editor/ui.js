// NYOTLY Studio editor — the small controls every panel is made of: sliders, switches, choices, the colour picker and the gradient builder.
import { h } from '../../render.js';
import { color, hexOf } from '../model.js';
import { palettesFor } from '../ideas.js';
import { fillCss } from '../render.js';
import { S, commit, doc, imageOf, objs, store } from './core.js';

export { h };
const I = {
  undo: 'M9 7L4 12l5 5M4 12h10a6 6 0 0 1 0 12', redo: 'M15 7l5 5-5 5M20 12H10a6 6 0 0 0 0 12', back: 'M15 5l-7 7 7 7', close: 'M6 6l12 12M18 6L6 18', plus: 'M12 5v14M5 12h14', minus: 'M5 12h14', eye: 'M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z', off: 'M3 3l18 18M10 5.300A9 9 0 0 1 12 5c6 0 10 7 10 7a17 17 0 0 1-3 3.600M6 7a17 17 0 0 0-4 5s4 7 10 7a9 9 0 0 0 4-1',
  up: 'M12 19V5M6 11l6-6 6 6', down: 'M12 5v14M6 13l6 6 6-6', copy: 'M9 9h11v11H9zM5 15H4V4h11v1', bin: 'M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v5M14 11v5', lock: 'M6 11h12v9H6zM8 11V8a4 4 0 0 1 8 0v3', open: 'M6 11h12v9H6zM8 11V8a4 4 0 0 1 7.500-2',
  looks: 'M8 3h8v14H8zM5 6l-2 1 3 12 2-.5M19 6l2 1-3 12-2-.5M9 21h6', opening: 'M3 6h18v13H3zM3 6l9 7.500L21 6M12 13.500a2.200 2.200 0 1 0 0 .1', sections: 'M4 4h16v5H4zM4 11h16v5H4zM4 18h16v2H4z', text: 'M5 6V4h14v2M12 4v16M9 20h6', art: 'M12 3c3 3 3 6 0 9-3-3-3-6 0-9zM12 12c4-1 7 1 8 5-4 1-7-1-8-5zM12 12c-4-1-7 1-8 5 4 1 7-1 8-5zM12 12v9', photo: 'M4 5h16v14H4zM4 16l5-5 4 4 3-3 4 4M15 9h.010', back2: 'M4 4h16v16H4zM4 12l8-8M4 20L20 4M12 20l8-8', style: 'M12 3a9 9 0 1 0 0 18c2 0 2-2 1-3s0-3 2-3h3a3 3 0 0 0 3-3c0-5-4-9-9-9zM7.500 11h.010M10 7.500h.010M14.500 7.500h.010', details: 'M5 3h14v18H5zM8 8h8M8 12h8M8 16h5', motion: 'M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2zM19 16l1 2 2 1-2 1-1 2-1-2-2-1 2-1z', layers: 'M12 3l9 5-9 5-9-5zM3 12l9 5 9-5M3 16l9 5 9-5',
  edit: 'M4 20l1-4L16 5l3 3L8 19zM14 7l3 3', align: 'M12 3v18M6 7h12M8 12h8M5 17h14', phone: 'M7 2h10v20H7zM11 18h2', tablet: 'M4 3h16v18H4zM11 18h2', desktop: 'M3 4h18v12H3zM9 20h6M12 16v4', full: 'M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5', more: 'M5 12h.010M12 12h.010M19 12h.010', group: 'M4 4h10v10H4zM10 10h10v10H10z', fx: 'M4 12c4-8 6 8 10 0s4-2 6-2', size: 'M4 14v6h6M20 10V4h-6M4 20L20 4', front: 'M4 4h11v11H4zM9 19h10V9', clock: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 7v5l3 2', check: 'M5 12l5 5 9-10', crop: 'M6 2v16h16M2 6h16v16'
};
export function icon(n) { const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); s.setAttribute('viewBox', n === 'undo' || n === 'redo' ? '0 2 24 24' : '0 0 24 24'); s.setAttribute('aria-hidden', 'true'); const p = document.createElementNS(s.namespaceURI, 'path'); p.setAttribute('d', I[n] || I.more); s.append(p); return s; }
export const btn = (label, fn, o = {}) => h('button', { type: 'button', class: `sx-b ${o.cls || ''}`, title: o.icon && !o.text ? label : null, 'aria-label': o.icon && !o.text ? label : null, 'aria-pressed': o.on == null ? null : String(!!o.on), disabled: !!o.off, onclick: fn }, o.icon ? icon(o.icon) : '', o.icon && !o.text ? '' : h('span', { text: label }));
export const row = (label, ...c) => h('div', { class: 'sx-row' }, label ? h('span', { class: 'sx-l', text: label }) : '', ...c);
export const head = t => h('h3', { class: 'sx-h', text: t });
export const note = (t, ...x) => h('p', { class: 'sx-note' }, t, ...x);
export const fold = (title, kids, open = false) => h('details', { class: 'sx-fold', open }, h('summary', { text: title }), h('div', {}, ...[kids].flat()));

let nid = 0;
/** A slider with a number box. set(value) is called while moving; one undo step per movement. */
export function slide(label, val, [min, max, step = 1], set, unit = '') {
  const id = `sx${++nid}`, r = h('input', { type: 'range', id, min, max, step, value: val, 'aria-label': label }), n = h('input', { type: 'number', class: 'sx-num', min, max, step, value: +(+val).toFixed(2), 'aria-label': `${label} ${unit}`.trim(), inputmode: 'decimal' });
  const go = (v, from) => { v = Math.min(max, Math.max(min, +v)); if (Number.isNaN(v)) return; if (from !== r) r.value = v; if (from !== n) n.value = v; set(v); commit(label); };
  r.addEventListener('input', () => go(r.value, r)); n.addEventListener('change', () => go(n.value, null));
  return h('div', { class: 'sx-row sx-slide' }, h('label', { class: 'sx-l', for: id, text: label }), r, n);
}
export function check(label, val, set, hint) { const i = h('input', { type: 'checkbox', role: 'switch' }); i.checked = !!val; i.addEventListener('change', () => { set(i.checked); commit(); }); return h('label', { class: 'sx-row sx-check' }, h('span', { class: 'sx-l' }, label, hint ? h('small', { text: hint }) : ''), i); }
export function choose(label, val, list, set) { const s = h('select', { 'aria-label': label }, list.map(x => { const [v, t] = Array.isArray(x) ? x : [x, nice(x)]; return h('option', { value: v, selected: v === val, text: t }); })); s.value = val; s.addEventListener('change', () => { set(s.value); commit(); }); return h('label', { class: 'sx-row' }, h('span', { class: 'sx-l', text: label }), s); }
/** Small picture or word buttons, one chosen. list: [value, label, node?] */
export function seg(label, val, list, set, cls = '') { const box = h('div', { class: `sx-seg ${cls}`, role: 'group', 'aria-label': label }); list.forEach(([v, t, pic]) => box.append(h('button', { type: 'button', 'aria-pressed': String(v === val), title: t, 'aria-label': t, onclick: e => { box.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', 'false')); e.currentTarget.setAttribute('aria-pressed', 'true'); set(v); commit(); } }, pic || t))); return row(label, box); }
export const nice = s => s === 'none' ? 'None' : s[0].toUpperCase() + s.slice(1).replace(/-/g, ' ');

/* ───── pop-up card (colour picker, menus): beside its button on a computer, a sheet on a phone ───── */
let popEl = null, popBack = null;
export function closePop() { if (!popEl) return; popEl.remove(); popEl = null; removeEventListener('pointerdown', outside, true); popBack?.isConnected && popBack.focus({ preventScroll: true }); }
const outside = e => { if (popEl && !popEl.contains(e.target) && !popBack?.contains(e.target)) closePop(); };
export function pop(from, title, ...kids) {
  closePop(); popBack = from; const small = innerWidth < 900;
  popEl = h('div', { class: 'sx-pop', role: 'dialog', 'aria-label': title }, h('div', { class: 'sx-pop-h' }, h('b', { text: title }), btn('Close', closePop, { icon: 'close' })), h('div', { class: 'sx-pop-b' }, ...kids));
  document.body.append(popEl); popEl.addEventListener('keydown', e => { if (e.key === 'Escape') { e.stopPropagation(); closePop(); } });
  if (!small) { const r = from.getBoundingClientRect(), w = popEl.offsetWidth, hh = popEl.offsetHeight; popEl.style.left = `${Math.max(10, Math.min(innerWidth - w - 10, r.left > innerWidth / 2 ? r.left - w - 12 : r.right + 12))}px`; popEl.style.top = `${Math.max(10, Math.min(innerHeight - hh - 10, r.top - 40))}px`; }
  addEventListener('pointerdown', outside, true); popEl.querySelector('button,input')?.focus({ preventScroll: true }); return popEl;
}

/* ───── colours ───── */
const RECENT = 'nyotly-studio-recent', PAL = ['Page', 'Card', 'Text', 'Main', 'Accent'];
const real = c => hexOf(c, doc().pal) || '#ffffff';
const rgb = x => [1, 3, 5].map(i => parseInt(x.slice(i, i + 2), 16)), hx = a => '#' + a.map(v => Math.max(0, Math.min(255, Math.round(v) || 0)).toString(16).padStart(2, '0')).join('');
const art = new Map();
/** The strongest colours of a picture, for "from your artwork". */
async function tonesOf(src) {
  if (art.has(src)) return art.get(src); let out = [];
  try {
    const im = new Image(); im.src = src; await im.decode(); const c = document.createElement('canvas'); c.width = c.height = 40; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0, 40, 40); const d = x.getImageData(0, 0, 40, 40).data, bins = new Map();
    for (let i = 0; i < d.length; i += 4) { if (d[i + 3] < 160) continue; const k = `${d[i] >> 5}${d[i + 1] >> 5}${d[i + 2] >> 5}`, b = bins.get(k) || [0, 0, 0, 0]; b[0]++; b[1] += d[i]; b[2] += d[i + 1]; b[3] += d[i + 2]; bins.set(k, b); }
    const all = [...bins.values()].sort((a, b) => b[0] - a[0]).map(b => [b[1] / b[0], b[2] / b[0], b[3] / b[0]]); for (const t of all) if (out.length < 6 && out.every(o => Math.hypot(o[0] - t[0], o[1] - t[1], o[2] - t[2]) > 46)) out.push(t); out = out.map(hx);
  } catch { /* picture not readable */ }
  art.set(src, out); return out;
}
function picker(val, set, { none } = {}) {
  let cur = val || ''; const box = h('div', { class: 'sx-pick' }), base = () => real(cur || '#ffffff').slice(0, 7), alpha = () => { const v = real(cur || '#ffffff'); return v.length === 9 ? parseInt(v.slice(7), 16) / 255 : 1; };
  const wheel = h('input', { type: 'color', 'aria-label': 'Choose any colour' }), hex = h('input', { class: 'sx-hex', 'aria-label': 'HEX colour', maxlength: 9, spellcheck: 'false' }), ch = ['R', 'G', 'B'].map(l => h('input', { type: 'number', min: 0, max: 255, 'aria-label': { R: 'Red', G: 'Green', B: 'Blue' }[l], class: 'sx-num' })), al = h('input', { type: 'range', min: 0, max: 100, 'aria-label': 'Opacity of the colour' });
  const show = () => { wheel.value = base(); hex.value = base().toUpperCase(); rgb(base()).forEach((v, i) => { ch[i].value = v; }); al.value = Math.round(alpha() * 100); box.querySelectorAll('.sx-sw').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.c === cur))); };
  const use = (c, keep) => { cur = c; set(c); show(); if (keep && c[0] === '#') { const r = [c, ...(store.get(RECENT) || []).filter(x => x !== c)].slice(0, 14); clearTimeout(picker.t); picker.t = setTimeout(() => store.set(RECENT, r), 400); } };
  const own = (c, a = alpha()) => use(c.slice(0, 7).toLowerCase() + (a < .995 ? Math.round(a * 255).toString(16).padStart(2, '0') : ''), true);
  const sw = (c, t) => h('button', { type: 'button', class: 'sx-sw', 'data-c': c, title: t || c, 'aria-label': t || c, style: `--c:${real(c)}`, onclick: () => use(c, c[0] === '#') }), line = (t, l) => l.length ? h('div', {}, h('p', { class: 'sx-cap', text: t }), h('div', { class: 'sx-sws' }, l)) : '';
  wheel.addEventListener('input', () => own(wheel.value)); hex.addEventListener('change', () => { const v = hex.value.trim().replace(/^#?/, '#').replace(/^#(.)(.)(.)$/, '#$1$1$2$2$3$3'); color(v) ? own(v, v.length === 9 ? parseInt(v.slice(7), 16) / 255 : alpha()) : show(); });
  ch.forEach(c => c.addEventListener('change', () => own(hx(ch.map(x => +x.value))))); al.addEventListener('input', () => own(base(), al.value / 100));
  const mine = h('div', {}), suggest = h('div', {}), saved = () => mine.replaceChildren(line('Saved with this invitation', [...doc().saved.map(c => sw(c)), h('button', { type: 'button', class: 'sx-sw sx-add', 'aria-label': 'Save this colour', title: 'Save this colour', onclick: () => { const c = real(cur || '#ffffff'); if (!doc().saved.includes(c)) { doc().saved = [c, ...doc().saved].slice(0, 24); commit(); saved(); show(); } } }, '+')]));
  saved(); const pics = objs().map(o => o.src?.startsWith('media:') ? imageOf(o.src)?.src : o.t === 'art' && !o.c ? o.src : null).filter(Boolean); if (pics[0]) tonesOf(pics[0]).then(t => { suggest.replaceChildren(line('From your picture', t.map(c => sw(c)))); });
  box.append(...[none ? h('button', { type: 'button', class: 'sx-link', onclick: () => use('') }, none) : '', line('Palette of this invitation', PAL.map((t, i) => sw(`@${i}`, `${t} colour`))), h('div', { class: 'sx-mix' }, wheel, h('label', {}, 'HEX', hex), ...ch.map((c, i) => h('label', {}, 'RGB'[i], c))), h('label', { class: 'sx-row' }, h('span', { class: 'sx-l', text: 'Opacity' }), al), suggest, mine, line('Recent', (store.get(RECENT) || []).slice(0, 14).map(c => sw(c))), line('Suggested for this occasion', [...new Set(palettesFor(doc().occ).slice(0, 6).flatMap(p => p.c))].slice(0, 28).map(c => sw(c)))].filter(Boolean));
  show(); return box;
}
const chip = v => h('i', { class: `sx-chip${v ? '' : ' is-none'}`, style: v ? `background:${typeof v === 'string' ? real(v) : resolved(v)}` : '' });
const resolved = f => fillCss({ ...f, s: f.s.map(([c, p]) => [real(c), p]) });
/** A colour (and, with grad, a gradient). set('') means none. */
export function colour(label, val, set, { grad, none } = {}) {
  let cur = val; const b = h('button', { type: 'button', class: 'sx-colour', 'aria-label': `${label}: change colour` }, chip(cur));
  const put = v => { cur = v; set(v); b.replaceChildren(chip(v)); commit(`c-${label}`); };
  b.addEventListener('click', () => { const body = h('div', {}); const draw = mode => {
    const tabs = grad ? h('div', { class: 'sx-seg' }, [['one', 'Colour'], ['mix', 'Gradient']].map(([k, t]) => h('button', { type: 'button', 'aria-pressed': String(k === mode), onclick: () => { if (k === 'mix' && typeof cur !== 'object') { const c = cur || '@3'; put({ k: 'l', a: 180, s: [[c, 0], [c === '@4' ? '@3' : '@4', 100]] }); } else if (k === 'one' && typeof cur === 'object') put(cur.s[0][0]); draw(k); } }, t))) : '';
    body.replaceChildren(tabs, mode === 'mix' ? mixer(() => cur, put) : picker(typeof cur === 'string' ? cur : '', put, { none })); }; draw(cur && typeof cur === 'object' ? 'mix' : 'one'); pop(b, label, body); });
  return row(label, b);
}
function mixer(get, put) {
  const box = h('div', { class: 'sx-mixer' }); let at = 0; const g = () => structuredClone(get());
  const draw = () => { const v = g(); at = Math.min(at, v.s.length - 1); const set = f => { const n = g(); f(n); put(n); bar.style.background = resolved({ ...n, k: 'l', a: 90 }); };
    const bar = h('div', { class: 'sx-bar', style: `background:${resolved({ ...v, k: 'l', a: 90 })}` });
    box.replaceChildren(seg('Kind', v.k, [['l', 'Straight'], ['r', 'Round']], k => { set(n => { n.k = k; }); draw(); }), v.k === 'l' ? slide('Angle', v.a, [0, 360, 5], a => set(n => { n.a = a; })) : '', bar,
      h('div', { class: 'sx-sws' }, v.s.map(([c], i) => h('button', { type: 'button', class: 'sx-sw', 'aria-pressed': String(i === at), 'aria-label': `Colour ${i + 1}`, style: `--c:${real(c)}`, onclick: () => { at = i; draw(); } })), v.s.length < 5 ? h('button', { type: 'button', class: 'sx-sw sx-add', 'aria-label': 'Add a colour', onclick: () => { set(n => { n.s.push(['@1', 100]); n.s.forEach((s, i) => { s[1] = Math.round(100 * i / (n.s.length - 1)); }); }); at = 9; draw(); } }, '+') : '', v.s.length > 2 ? btn('Remove this colour', () => { set(n => { n.s.splice(at, 1); }); draw(); }, { icon: 'bin' }) : ''),
      slide('Place', v.s[at][1], [0, 100], p => set(n => { n.s[at][1] = p; })), picker(v.s[at][0], c => set(n => { if (c) n.s[at][0] = c; }))); };
  draw(); return box;
}
export { real };
