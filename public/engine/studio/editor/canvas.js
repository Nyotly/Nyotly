// NYOTLY Studio editor — the canvas. The invitation is drawn by the same renderer guests get, in its own page (an iframe), at phone width;
// a clear layer above it takes every tap, drag, resize and turn. The document (model.js) is the only truth: gestures change it, then it is redrawn.
import { rsvpSection } from '../../rsvp.js';
import { dress, fontsUsed, objNode, sectionNode, u } from '../render.js';
import { fontUrl } from '../fonts.js';
import { KINDS, LIMIT, W, uid } from '../model.js';
import { S, commit, curSec, doc, emit, findObj, imageOf, loadMedia, objs, on, refsIn, secOf, secWith, toast } from './core.js';
import { btn, h } from './ui.js';

const touchy = () => innerWidth < 900; let stage, wrap, frame, layer, box, guides, secbar, fdoc, root, zoom = 1, fit = true; const nodes = new Map(), fonts = new Set();
export const zoomLevel = () => zoom;
export async function mountCanvas(el) {
  stage = el; frame = h('iframe', { title: 'Your invitation', tabindex: '-1', 'aria-hidden': 'true', srcdoc: `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=390"><link rel="stylesheet" href="/engine/engine.css"><link rel="stylesheet" href="/engine/studio/studio.css"><style>html,body{margin:0;overflow:hidden!important;height:auto;background:none}.st-doc{--u:1px!important;--col:390px!important}.is-hidden{opacity:.35}.st-o[hidden]{display:block!important;opacity:.25!important}[contenteditable]{outline:0;cursor:text;user-select:text}</style></head><body data-theme="studio-edit"><article class="st-doc"></article></body></html>` });
  layer = h('div', { class: 'cv-layer', tabindex: '0', role: 'application', 'aria-label': 'Invitation canvas. Tab moves between objects, arrow keys move the chosen object.' }); box = h('div', { class: 'cv-box', hidden: true }); guides = h('div', { class: 'cv-guides', 'aria-hidden': 'true' }); secbar = h('div', { class: 'cv-sec', hidden: true });
  wrap = h('div', { class: 'cv-wrap' }, frame, layer, guides, secbar, box); stage.replaceChildren(wrap);
  await new Promise(r => { frame.addEventListener('load', r, { once: true }); }); fdoc = frame.contentDocument; root = fdoc.querySelector('.st-doc');
  new ResizeObserver(() => { size(); drawBox(); }).observe(root); new ResizeObserver(() => { if (fit) zoomFit(); }).observe(stage);
  layer.addEventListener('pointerdown', down); box.addEventListener('pointerdown', down); layer.addEventListener('dblclick', () => editText()); layer.addEventListener('contextmenu', e => { if (S.sel.length) e.preventDefault(); });
  on('change', draw); on('select', () => { drawBox(); }); on('media', draw); draw(); zoomFit(); stage.scrollTop = 0;
}
/* ───── drawing: only the sections that changed ───── */
function draw() {
  if (!root) return; const d = doc(), rest = JSON.stringify({ ...S.c, studio: 0 }), base = JSON.stringify([d.fonts, d.secs.filter(s => s.k === 'function' && !s.hide).map(s => s.ev)]);
  dress(root, d, S.c);
  for (const id of refsIn(d.secs)) if (!imageOf(`media:${id}`)) loadMedia(id).then(u => u && draw());
  for (const id of refsIn({ ...S.c, studio: 0 })) if (!imageOf(`media:${id}`)) loadMedia(id).then(u => u && draw());
  const need = fontsUsed(d, S.c).filter(f => !fonts.has(f.id)); need.forEach(f => { fonts.add(f.id); fdoc.head.append(Object.assign(fdoc.createElement('link'), { rel: 'stylesheet', href: fontUrl([f]) })); }); if (need.length) fdoc.fonts.ready.then(() => { size(); drawBox(); });
  const keep = new Set();
  d.secs.forEach((s, i) => {
    keep.add(s.id); const uses = KINDS[s.k]?.block || s.objs.some(o => o.bind || o.t === 'btn'), pics = refsIn([s, KINDS[s.k]?.block ? S.c[KINDS[s.k].block] : 0]).map(r => !!imageOf(`media:${r}`)).join(), key = JSON.stringify(s) + base + pics + (uses ? rest : ''); let n = nodes.get(s.id);
    if (!n || n.key !== key) { n?.clean.forEach(f => f()); const clean = [], el = fdoc.adoptNode(sectionNode(s, { edit: true, doc: d, content: S.c, config: S.config, image: imageOf, cleanups: clean, isDemo: false, shareUrl: `${location.origin}/i/${S.slug}`, rsvp: rsvpSection({ slug: S.slug, mode: 'preview' }) }, 0)); el.querySelectorAll('a,button,input,select,textarea').forEach(x => { x.tabIndex = -1; }); n?.el.replaceWith(el); n = { key, el, clean }; nodes.set(s.id, n); }
    if (root.children[i] !== n.el) root.insertBefore(n.el, root.children[i] || null);
  });
  for (const [id, n] of nodes) if (!keep.has(id)) { n.clean.forEach(f => f()); n.el.remove(); nodes.delete(id); }
  size(); drawBox();
}
function size() { if (!root) return; const H = Math.max(200, root.offsetHeight); frame.style.height = `${H}px`; frame.style.transform = `scale(${zoom})`; wrap.style.width = `${W * zoom}px`; wrap.style.height = `${H * zoom}px`; }
export function setZoom(z, auto = false) { fit = auto; const mid = (stage.scrollTop + stage.clientHeight / 2) / zoom; zoom = Math.max(.25, Math.min(3, z)); size(); drawBox(); stage.scrollTop = mid * zoom - stage.clientHeight / 2; emit('zoom', zoom); }
export const zoomFit = () => { if (stage.clientWidth) setZoom(Math.min(touchy() ? 1.4 : 1.15, (stage.clientWidth - (touchy() ? 20 : 150)) / W), true); };
const elOf = id => root?.querySelector(`[data-o="${id}"]`), secEl = id => nodes.get(id)?.el;
/** An object's place on the page, before turning, in page units. */
export function placeOf(id) { const e = elOf(id); if (!e) return null; const c = e.parentElement.getBoundingClientRect(); return { x: c.left + e.offsetLeft, y: c.top + e.offsetTop, w: e.offsetWidth, h: e.offsetHeight }; }
export function scrollToSec(id) { const e = secEl(id); if (e) stage.scrollTo({ top: Math.max(0, e.offsetTop * zoom - 40), behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); }
const show = r => { if (!r) return; const y = r.y * zoom + wrap.offsetTop, b = (r.y + r.h) * zoom + wrap.offsetTop; if (y < stage.scrollTop + 10) stage.scrollTop = y - 60; else if (b > stage.scrollTop + stage.clientHeight - 10) stage.scrollTop = b - stage.clientHeight + 80; };
export const showSel = () => show(union());
/** Where a new object should go: the middle of what is visible, in the section there. */
export function spot(w, hh) { const mid = (stage.scrollTop - wrap.offsetTop + stage.clientHeight * .42) / zoom, s = doc().secs.find(x => { const e = secEl(x.id); return e && e.offsetTop <= mid && e.offsetTop + e.offsetHeight > mid; }) || curSec(), e = secEl(s.id); return { sec: s, x: (W - w) / 2, y: Math.max(8, Math.min((e?.offsetHeight || s.h) - hh - 8, mid - (e?.offsetTop || 0) - hh / 2)) }; }

/* ───── choosing ───── */
const withGroup = ids => { const out = new Set(ids); for (const id of ids) { const g = findObj(id)?.g; if (g) secWith(id).objs.forEach(o => { if (o.g === g) out.add(o.id); }); } return [...out]; };
export function select(ids, sec) { S.sel = withGroup(ids); if (sec) S.sec = sec; else if (S.sel[0]) S.sec = secWith(S.sel[0])?.id || S.sec; emit('select'); }
function pt(e) { const r = wrap.getBoundingClientRect(); return { x: (e.clientX - r.left) / zoom, y: (e.clientY - r.top) / zoom }; }
let lastHit = { x: 0, y: 0, id: '' };
function hit(p) {
  const list = [...new Set(fdoc.elementsFromPoint(p.x, p.y).map(e => e.closest?.('.st-o')).filter(Boolean))]; const infos = list.map(e => ({ id: e.dataset.o, a: e.offsetWidth * e.offsetHeight, o: findObj(e.dataset.o) })).filter(x => x.o && !x.o.lock);
  if (!infos.length) return null; const again = Math.hypot(p.x - lastHit.x, p.y - lastHit.y) < 6 && infos.length > 1 && S.sel.length === 1 ? infos.findIndex(x => x.id === S.sel[0]) : -1;
  let t = infos[0]; if (infos.length > 1 && t.o.t !== 'text' && t.a > 60000) t = infos.find(x => x.a * 4 < t.a) || t;   // a frame around the page should not hide the words inside it
  if (again >= 0 && Date.now() - lastHit.at > 450) t = infos[(again + 1) % infos.length]; return t.id;
}
const secAt = p => doc().secs.find(s => { const e = secEl(s.id); return e && p.y >= e.offsetTop && p.y < e.offsetTop + e.offsetHeight; });

function union() { const r = S.sel.map(placeOf).filter(Boolean); if (!r.length) return null; const x = Math.min(...r.map(a => a.x)), y = Math.min(...r.map(a => a.y)); return { x, y, w: Math.max(...r.map(a => a.x + a.w)) - x, h: Math.max(...r.map(a => a.y + a.h)) - y }; }
function drawBox() {
  if (!root) return; const o = objs(), r = union(); box.hidden = !r;
  if (r) { const one = o.length === 1 ? o[0] : null, lock = o.every(x => x.lock), t = one?.t; box.className = `cv-box${lock ? ' is-locked' : ''}${one ? '' : ' is-many'}`; Object.assign(box.style, { left: `${r.x * zoom}px`, top: `${r.y * zoom}px`, width: `${r.w * zoom}px`, height: `${r.h * zoom}px`, transform: one?.r ? `rotate(${one.r}deg)` : '' });
    const hs = lock ? [] : ['nw', 'ne', 'se', 'sw', ...(one && ['text', 'btn', 'img', 'shape'].includes(t) ? ['e', 'w'] : []), ...(one && ['btn', 'img', 'shape'].includes(t) && one.m !== 'line' ? ['n', 's'] : []), ...(one ? ['rot'] : [])], small = r.w * zoom < 46 || r.h * zoom < 46;
    const want = hs.filter(x => !small || !['n', 's'].includes(x)).join(); if (box.dataset.h !== want) { box.dataset.h = want; box.replaceChildren(...want.split(',').filter(Boolean).map(x => h('i', { class: `cv-h cv-${x}`, 'data-h': x }))); } }
  const s = secOf(S.sec), e = s && secEl(s.id); secbar.hidden = !e || !!o.length;
  if (!secbar.hidden) { const i = doc().secs.indexOf(s); Object.assign(secbar.style, { top: `${e.offsetTop * zoom}px`, height: `${e.offsetHeight * zoom}px` });
    const key = `${s.id}${i}${s.n}${!!s.hide}${doc().secs.length}`; if (secbar.dataset.k !== key) { secbar.dataset.k = key; const a = (l, ic, f, off) => btn(l, f, { icon: ic, off });
      secbar.replaceChildren(h('div', { class: 'cv-tools' }, h('button', { type: 'button', class: 'cv-name', onclick: () => emit('inspect') }, s.n), a('Section settings', 'edit', () => emit('inspect')), a('Move section up', 'up', () => secAct('up'), !i), a('Move section down', 'down', () => secAct('down'), i === doc().secs.length - 1), a('Duplicate section', 'copy', () => secAct('copy')), a(s.hide ? 'Show section' : 'Hide section', s.hide ? 'off' : 'eye', () => secAct('hide')), a('Delete section', 'bin', () => secAct('del'))),
        h('i', { class: 'cv-grow', title: 'Drag to change the height', 'data-h': 'sec' }), h('button', { type: 'button', class: 'cv-more', onclick: () => emit('tool', 'sections') }, '+ Add a section')); secbar.querySelector('.cv-grow').addEventListener('pointerdown', down); } }
}
/* ───── sections ───── */
export function secAct(what, id = S.sec) {
  const l = doc().secs, i = l.findIndex(s => s.id === id), s = l[i]; if (!s) return;
  if (what === 'up' && i) [l[i - 1], l[i]] = [l[i], l[i - 1]]; if (what === 'down' && i < l.length - 1) [l[i + 1], l[i]] = [l[i], l[i + 1]]; if (what === 'hide') s.hide = !s.hide || undefined;
  if (what === 'copy') { if (l.length >= LIMIT.secs) return toast(`An invitation can have up to ${LIMIT.secs} sections.`); if (KINDS[s.k].one) return toast(`${KINDS[s.k].name} can be on the page only once. Everything else in it can be copied.`); const c = structuredClone(s); c.id = uid(); const gs = {}; c.objs.forEach(o => { o.id = uid(); if (o.g) o.g = gs[o.g] ||= uid(); }); l.splice(i + 1, 0, c); S.sec = c.id; }
  if (what === 'del') { if (l.length === 1) return toast('An invitation needs at least one section.'); l.splice(i, 1); S.sel = []; S.sec = (l[i] || l[i - 1]).id; toast(`${s.n} removed.`, '', ['Undo', () => import('./core.js').then(m => m.undo())]); }
  commit(); emit('select'); if (what !== 'hide') scrollToSec(S.sec);
}
export function addSection(sec) { const l = doc().secs; if (l.length >= LIMIT.secs) return toast(`An invitation can have up to ${LIMIT.secs} sections.`); const i = l.findIndex(s => s.id === S.sec); l.splice(i < 0 ? l.length : i + 1, 0, sec); S.sel = []; S.sec = sec.id; commit(); emit('select'); requestAnimationFrame(() => scrollToSec(sec.id)); }

/* ───── moving, sizing, turning ───── */
let act = null;
function down(e) {
  if (e.button > 0 || act || !e.isPrimary) return; const p = pt(e), han = e.target !== box && e.target.dataset?.h, inBox = e.currentTarget === box; stopText();
  if (han === 'sec') { const s = secOf(S.sec); return begin(e, { kind: 'sec', s, h0: s.h, pb0: s.pb, y0: p.y, block: !!KINDS[s.k].block && nodes.get(s.id).el.offsetHeight > s.h + 1 }); }
  if (inBox && han) return begin(e, { kind: han === 'rot' ? 'rot' : 'size', han, p0: p, r0: union(), o0: snap() });
  if (inBox) return begin(e, { kind: 'move', p0: p, o0: snap(), tap: true, inBox });
  const id = hit(p); layer.focus({ preventScroll: true });
  if (e.pointerType !== 'mouse') return begin(e, { kind: 'tap', p0: p, id, soft: true });          // a finger may be scrolling: choose on release
  if (!id) { if (!e.shiftKey) { const s = secAt(p); S.sel = []; if (s) S.sec = s.id; emit('select'); } return begin(e, { kind: 'marquee', p0: p }); }
  if (e.shiftKey) { const g = withGroup([id]); S.sel = S.sel.includes(id) ? S.sel.filter(x => !g.includes(x)) : [...S.sel, ...g]; emit('select'); return; }
  if (!S.sel.includes(id)) select([id]); lastHit = { ...p, id, at: Date.now() }; begin(e, { kind: 'move', p0: p, o0: snap() });
}
const snap = () => objs().map(o => ({ o, x: o.x, y: o.y, w: o.w, h: o.h, z: o.z, rad: o.rad, bw: o.bw, r: o.r || 0, p: placeOf(o.id) }));
function begin(e, a) { act = { ...a, id0: e.pointerId, moved: false, el: e.currentTarget }; if (!a.soft) { e.preventDefault(); try { act.el.setPointerCapture(e.pointerId); } catch { /* */ } } addEventListener('pointermove', move); addEventListener('pointerup', end); addEventListener('pointercancel', cancel); }
function move(e) {
  if (!act || e.pointerId !== act.id0) return; const p = pt(e); if (!act.moved && act.p0 && Math.hypot(p.x - act.p0.x, p.y - act.p0.y) * zoom < (e.pointerType === 'mouse' ? 3 : 7)) return; act.moved = true;
  if (act.kind === 'move') drag(p, e); else if (act.kind === 'size') resize(p, e); else if (act.kind === 'rot') turn(p, e);
  else if (act.kind === 'sec') { const d = p.y - act.y0, s = act.s, r = v => Math.round(v); if (act.block) s.pb = r(Math.max(0, act.pb0 + d)); else s.h = r(Math.max(60, act.h0 + d)); const el = secEl(s.id), c = el.querySelector('.st-col'); el.style.setProperty('--h', u(s.h)); if (KINDS[s.k].block) c.style.paddingBottom = u(s.pb); }
  else if (act.kind === 'marquee') { const a = act.p0, x = Math.min(a.x, p.x), y = Math.min(a.y, p.y), w = Math.abs(p.x - a.x), hh = Math.abs(p.y - a.y); act.area = { x, y, w, h: hh }; guides.replaceChildren(h('i', { class: 'cv-mar', style: `left:${x * zoom}px;top:${y * zoom}px;width:${w * zoom}px;height:${hh * zoom}px` })); }
  if (e.clientY < stage.getBoundingClientRect().top + 30) stage.scrollTop -= 12; else if (e.clientY > stage.getBoundingClientRect().bottom - 30 && act.kind !== 'tap') stage.scrollTop += 12;
}
const live = o => { const e = elOf(o.id); if (!e) return; Object.assign(e.style, { left: u(o.x), [o.b ? 'bottom' : 'top']: u(o.y), width: u(o.w), height: o.t === 'text' ? '' : u(o.h), transform: o.r ? `rotate(${o.r}deg)` : '' }); if (o.z) e.querySelector('.st-x')?.style.setProperty('font-size', u(o.z)); };
function drag(p, e) {
  if (act.o0.some(a => a.o.lock)) return; let dx = p.x - act.p0.x, dy = p.y - act.p0.y; const lines = [];
  act.r0 ||= union(); const r = act.r0, s = secWith(S.sel[0]), se = secEl(s.id), T = se.offsetTop;
  if (!e.altKey) { const near = 5 / zoom, tx = [0, W / 2, W, 20, W - 20], ty = [T, T + se.offsetHeight / 2, T + se.offsetHeight]; act.others ||= s.objs.filter(o => !S.sel.includes(o.id) && !o.hide && !o.r).map(o => placeOf(o.id)).filter(Boolean); act.others.forEach(o => { tx.push(o.x, o.x + o.w / 2, o.x + o.w); ty.push(o.y, o.y + o.h / 2, o.y + o.h); });
    const best = (list, edges, d) => { let b = null; for (const t of list) for (const a of edges) { const k = t - (a + d); if (Math.abs(k) < near && (!b || Math.abs(k) < Math.abs(b[0]))) b = [k, t]; } return b; };
    const bx = best(tx, [r.x, r.x + r.w / 2, r.x + r.w], dx), by = best(ty, [r.y, r.y + r.h / 2, r.y + r.h], dy); if (bx) { dx += bx[0]; lines.push(`left:${bx[1] * zoom}px;top:${T * zoom}px;width:1px;height:${se.offsetHeight * zoom}px`); } if (by) { dy += by[0]; lines.push(`top:${by[1] * zoom}px;left:0;height:1px;width:100%`); } }
  if (e.shiftKey) Math.abs(dx) > Math.abs(dy) ? dy = 0 : dx = 0;
  act.o0.forEach(a => { a.o.x = a.x + dx; a.o.y = a.y + (a.o.b ? -dy : dy); live(a.o); }); guides.replaceChildren(...lines.map(l => h('i', { style: l }))); drawBox();
}
function resize(p, e) {
  const k = act.han, r = act.r0;
  if (act.o0.length > 1) { const ax = k.includes('w') ? r.x + r.w : r.x, ay = k.includes('n') ? r.y + r.h : r.y, f = Math.max(.1, Math.abs(p.x - ax) / r.w); act.o0.forEach(a => { const nx = ax + (a.p.x - ax) * f, ny = ay + (a.p.y - ay) * f, hh = a.h * f; a.o.w = a.w * f; a.o.h = hh; if (a.z) a.o.z = a.z * f; a.o.x = a.x + nx - a.p.x; a.o.y = a.o.b ? a.y - (ny + a.p.h * f - a.p.y - a.p.h) : a.y + ny - a.p.y; live(a.o); }); return drawBox(); }
  const a = act.o0[0], o = a.o, t = (a.r * Math.PI) / 180, dx = (p.x - act.p0.x) * Math.cos(t) + (p.y - act.p0.y) * Math.sin(t), dy = -(p.x - act.p0.x) * Math.sin(t) + (p.y - act.p0.y) * Math.cos(t), sx = k.includes('e') ? 1 : k.includes('w') ? -1 : 0, sy = k.includes('s') ? 1 : k.includes('n') ? -1 : 0, H = a.p.h, corner = sx && sy;
  let w = Math.max(8, a.w + dx * sx), hh = Math.max(4, H + dy * sy);
  if (corner && !(e.shiftKey && ['shape', 'img'].includes(o.t))) { const f = Math.max(.05, Math.max(w / a.w, hh / H)); w = a.w * f; hh = H * f; if (a.z) o.z = Math.min(220, Math.max(6, a.z * f)); } else { if (!sx) w = a.w; if (!sy) hh = H; }
  o.w = w; if (o.t !== 'text') o.h = o.m === 'line' ? a.h : hh; else { live(o); hh = elOf(o.id).offsetHeight; o.h = hh; }
  const cx = ((w - a.w) / 2) * sx, cy = ((hh - H) / 2) * (sy || (o.t === 'text' ? 1 : 0)), gx = cx * Math.cos(t) - cy * Math.sin(t), gy = cx * Math.sin(t) + cy * Math.cos(t);   // the opposite side stays where it is, also when turned
  o.x = a.x + gx - (w - a.w) / 2; const top = gy - (hh - H) / 2; o.y = o.b ? a.y - (top + hh - H) : a.y + top; live(o); drawBox();
}
function turn(p, e) { const a = act.o0[0], cx = a.p.x + a.p.w / 2, cy = a.p.y + a.p.h / 2; let d = (Math.atan2(p.y - cy, p.x - cx) * 180) / Math.PI - 90; d = ((d + 540) % 360) - 180; for (const s of [0, 45, 90, 135, 180, -45, -90, -135, -180]) if (Math.abs(d - s) < 4) d = s; if (e.shiftKey) d = Math.round(d / 15) * 15; a.o.r = Math.round(d) || undefined; live(a.o); drawBox(); }
function off() { removeEventListener('pointermove', move); removeEventListener('pointerup', end); removeEventListener('pointercancel', cancel); guides.replaceChildren(); const a = act; act = null; return a; }
function cancel(e) { if (act && e.pointerId === act.id0) { const a = off(); if (a.moved && a.kind !== 'tap') commit(); } }
function end(e) {
  if (!act || e.pointerId !== act.id0) return; const a = off(), p = pt(e);
  if (a.kind === 'tap') { if (!a.moved) { if (a.id) { const twice = S.sel.includes(a.id) && lastHit.id === a.id; select([a.id]); lastHit = { ...p, id: a.id, at: Date.now() }; if (twice) editText(); } else { S.sel = []; const s = secAt(p); if (s) S.sec = s.id; emit('select'); } } return; }
  if (a.kind === 'marquee') { if (a.area && a.area.w + a.area.h > 8) { const m = a.area; S.sel = withGroup(doc().secs.flatMap(s => s.objs).filter(o => { if (o.lock || o.hide) return false; const r = placeOf(o.id); return r && r.x < m.x + m.w && r.x + r.w > m.x && r.y < m.y + m.h && r.y + r.h > m.y; }).map(o => o.id)); emit('select'); } return; }
  if (!a.moved) { if (a.kind === 'move' && a.inBox) { const id = hit(p); if (id && !S.sel.includes(id)) select([id]); else if (e.pointerType !== 'mouse' && id) { if (Date.now() - lastHit.at < 420) editText(); } lastHit = { ...p, id, at: Date.now() }; } return; }
  if (a.kind === 'move') settle(); objs().forEach(tidy); commit(); drawBox();
}
const tidy = o => { for (const k of ['x', 'y', 'w', 'h', 'z']) if (o[k] != null) o[k] = Math.round(o[k] * 10) / 10; };
/** After a move: an object belongs to the section it now lies in; below a working part (RSVP, map…) it stays with the bottom edge. */
export function settle() {
  for (const o of objs()) { const from = secWith(o.id), r = placeOf(o.id); if (!r) continue; const cy = r.y + r.h / 2, to = doc().secs.find(s => { const e = secEl(s.id); return cy >= e.offsetTop && cy < e.offsetTop + e.offsetHeight; }) || from, e = secEl(to.id);
    if (to !== from) { if (to.objs.length >= LIMIT.objs) continue; from.objs.splice(from.objs.indexOf(o), 1); to.objs.push(o); }
    const low = !!KINDS[to.k].block && cy > e.offsetTop + e.offsetHeight / 2; if (low) { o.b = true; o.y = e.offsetTop + e.offsetHeight - r.y - r.h; } else { delete o.b; o.y = r.y - e.offsetTop; } }
  if (S.sel[0]) S.sec = secWith(S.sel[0]).id;
}
/* ───── writing on the page (computer); on a phone the words are edited in the panel ───── */
let writing = null;
export function editText() {
  const o = objs()[0]; if (S.sel.length !== 1 || !o || !['text', 'btn'].includes(o.t) || o.lock) return; if (o.bind || touchy()) return emit('words');
  const x = elOf(o.id)?.querySelector('.st-x'); if (!x) return; writing = { o, x }; layer.style.pointerEvents = 'none'; box.style.pointerEvents = 'none'; frame.style.zIndex = 0; x.contentEditable = 'plaintext-only'; if (x.contentEditable !== 'plaintext-only') x.contentEditable = 'true';
  frame.contentWindow.focus(); x.focus(); const sel = frame.contentWindow.getSelection(); sel.selectAllChildren(x);
  x.addEventListener('input', () => { o.s = x.innerText.replace(/\n$/, ''); drawBox(); }); x.addEventListener('blur', stopText); x.addEventListener('keydown', e => { if (e.key === 'Escape') { e.preventDefault(); stopText(); } e.stopPropagation(); });
}
export function stopText() { if (!writing) return; const { o, x } = writing; writing = null; layer.style.pointerEvents = box.style.pointerEvents = ''; o.s = x.innerText.replace(/\n$/, ''); x.contentEditable = 'false'; frame.contentWindow.getSelection()?.removeAllRanges(); o.h = x.offsetHeight; if (!o.s.trim()) { const s = secWith(o.id); s.objs.splice(s.objs.indexOf(o), 1); S.sel = []; emit('select'); } commit(); }
export const isWriting = () => !!writing;
export const focusCanvas = () => layer?.focus({ preventScroll: true });
export { elOf, objNode, secEl };
