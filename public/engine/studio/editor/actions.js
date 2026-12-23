// NYOTLY Studio editor — what can be done with chosen objects: add, copy, order, group, align. And the keyboard.
import { LIMIT, W, uid } from '../model.js';
import { S, commit, curSec, doc, emit, findObj, full, objs, redo, secOf, secWith, store, toast, undo, flush } from './core.js';
import { editText, focusCanvas, isWriting, placeOf, secEl, select, showSel, spot } from './canvas.js';

const CLIP = 'nyotly-studio-clip';
export function add(o, at) {
  if (full() || curSec().objs.length >= LIMIT.objs) { toast('This section is full. Please remove something first, or add a section.'); return null; }
  const p = at || spot(o.w, o.h);
  if (!at && ['text', 'btn'].includes(o.t)) for (let i = 0; i < 12; i++) {   // words never land on top of other words
    const e = secEl(p.sec.id), hit = e && p.sec.objs.filter(x => ['text', 'btn'].includes(x.t) && !x.hide).map(x => placeOf(x.id)).find(r => r && r.y - e.offsetTop < p.y + o.h && r.y - e.offsetTop + r.h > p.y); if (!hit) break; p.y = hit.y - e.offsetTop + hit.h + 10;
    if (p.y + o.h > p.sec.h) p.sec.h = Math.ceil(p.y + o.h + 40); }
  const n = { id: uid(), ...(o.z ? { wt: 400 } : {}), ...o, x: Math.round(at?.x ?? o.x ?? p.x), y: Math.round(p.y) }; p.sec.objs.push(n); commit(); select([n.id], p.sec.id); showSel(); return n;
}
export const remove = () => { const n = S.sel.length; S.sel.forEach(id => { const s = secWith(id), o = findObj(id); if (s && !o.lock) s.objs.splice(s.objs.indexOf(o), 1); }); S.sel = S.sel.filter(findObj); if (S.sel.length === n) return toast('This is locked. Unlock it first.'); commit(); emit('select'); };
function clones(list, dx, dy, sec) { const gs = {}, out = []; for (const o of list) { const s = sec || secWith(o.id); if (full() || s.objs.length >= LIMIT.objs) { toast('There is no more room in this section.'); break; } const c = structuredClone(o); c.id = uid(); if (c.g) c.g = gs[c.g] ||= uid(); c.x += dx; c.y += c.b ? -dy : dy; delete c.lock; s.objs.push(c); out.push(c.id); } commit(); select(out); return out; }
export const duplicate = () => clones(objs(), 14, 14);
export const copy = () => { if (S.sel.length) { store.set(CLIP, objs()); toast('Copied.'); } };
export const cut = () => { copy(); remove(); };
export const paste = () => { const l = store.get(CLIP); if (Array.isArray(l) && l.length) { const same = l.every(o => findObj(o.id)) && l.every(o => secWith(o.id)?.id === S.sec); clones(l, same ? 14 : 0, same ? 14 : 0, secOf(S.sec) || curSec()); } };
/** dir: 1 forward, -1 back, 9 to the front, -9 to the back. */
export function order(dir) { for (const s of doc().secs) { const mine = s.objs.filter(o => S.sel.includes(o.id)); if (!mine.length) continue; const rest = s.objs.filter(o => !mine.includes(o)), i = s.objs.indexOf(dir > 0 ? mine.at(-1) : mine[0]), below = s.objs.slice(0, i).filter(o => !mine.includes(o)).length; const at = dir === 9 ? rest.length : dir === -9 ? 0 : Math.max(0, Math.min(rest.length, below + dir)); rest.splice(at, 0, ...mine); s.objs = rest; } commit(); }
export const group = () => { const g = uid(), s = secWith(S.sel[0]); if (objs().some(o => secWith(o.id) !== s)) return toast('Only objects of the same section can be grouped.'); objs().forEach(o => { o.g = g; }); commit(); emit('select'); };
export const ungroup = () => { objs().forEach(o => { delete o.g; }); commit(); emit('select'); };
export const flag = k => { const all = objs().every(o => o[k]); objs().forEach(o => { if (all) delete o[k]; else o[k] = true; }); commit(); emit('select'); };
/** One object lines up with the page; several line up with each other. */
export function align(how) {
  const l = objs().map(o => ({ o, r: placeOf(o.id) })), many = l.length > 1, x0 = many ? Math.min(...l.map(a => a.r.x)) : 0, x1 = many ? Math.max(...l.map(a => a.r.x + a.r.w)) : W, y0 = Math.min(...l.map(a => a.r.y)), y1 = Math.max(...l.map(a => a.r.y + a.r.h));
  for (const { o, r } of l) { let dx = 0, dy = 0; if (how === 'left') dx = x0 - r.x; if (how === 'centre') dx = (x0 + x1) / 2 - r.x - r.w / 2; if (how === 'right') dx = x1 - r.x - r.w;
    if (many) { if (how === 'top') dy = y0 - r.y; if (how === 'middle') dy = (y0 + y1) / 2 - r.y - r.h / 2; if (how === 'bottom') dy = y1 - r.y - r.h; } else { const s = secWith(o.id), H = s.h; if (!o.b) { if (how === 'top') dy = -o.y; if (how === 'middle') dy = (H - r.h) / 2 - o.y; if (how === 'bottom') dy = H - r.h - o.y; } }
    o.x = Math.round(o.x + dx); o.y = Math.round(o.y + (o.b ? -dy : dy)); } commit();
}
export function distribute(ax) { const k = ax === 'x' ? 'w' : 'h', l = objs().map(o => ({ o, r: placeOf(o.id) })).sort((a, b) => a.r[ax] - b.r[ax]); if (l.length < 3) return toast('Choose three or more objects to space them evenly.'); const total = l.reduce((n, a) => n + a.r[k], 0), a = l[0].r[ax], b = l.at(-1).r[ax] + l.at(-1).r[k], gap = (b - a - total) / (l.length - 1); let p = a; for (const { o, r } of l) { const d = p - r[ax]; if (ax === 'x') o.x = Math.round(o.x + d); else o.y = Math.round(o.y + (o.b ? -d : d)); p += r[k] + gap; } commit(); }
export function nudge(dx, dy) { objs().forEach(o => { if (!o.lock) { o.x += dx; o.y += o.b ? -dy : dy; } }); commit('nudge'); }

export function keys() {
  addEventListener('keydown', e => {
    const f = document.activeElement, typing = f && (/^(TEXTAREA|SELECT)$/.test(f.tagName) || f.tagName === 'INPUT' && !['range', 'checkbox', 'button', 'color'].includes(f.type)), m = e.metaKey || e.ctrlKey, k = e.key.toLowerCase();
    if (document.querySelector('dialog[open]') || isWriting()) return;
    if (m && k === 's') { e.preventDefault(); emit('save-now'); flush(); return; } if (typing) return;
    const go = fn => { e.preventDefault(); fn(); };
    if (m && k === 'z') return go(e.shiftKey ? redo : undo); if (m && k === 'y') return go(redo); if (m && k === 'v') return go(paste); if (m && k === 'a') return go(() => select(curSec().objs.filter(o => !o.lock && !o.hide).map(o => o.id), S.sec));
    const canvas = f?.classList?.contains('cv-layer');
    if (k === 'tab' && canvas) { const l = doc().secs.flatMap(s => s.objs).filter(o => !o.hide), i = l.findIndex(o => o.id === S.sel[0]), n = l[i + (e.shiftKey ? -1 : 1)]; if (n) go(() => { S.sel = [n.id]; S.sec = secWith(n.id).id; emit('select'); showSel(); const t = document.getElementById('sx-say'); if (t) t.textContent = `${n.s || n.n || n.t}`; }); else { S.sel = []; emit('select'); } return; }
    if (!S.sel.length) return;
    if (k === 'escape') return go(() => { S.sel = []; emit('select'); }); if (m && k === 'c') return go(copy); if (m && k === 'x') return go(cut); if (m && k === 'd') return go(duplicate); if (m && k === 'g') return go(e.shiftKey ? ungroup : group);
    if (m && (k === ']' || k === '[')) return go(() => order((k === ']' ? 1 : -1) * (e.shiftKey ? 9 : 1))); if (f && f.tagName === 'INPUT') return;
    if (k === 'delete' || k === 'backspace') return go(remove); if (k === 'enter' && canvas) return go(editText);
    const step = e.shiftKey ? 10 : 1, d = { arrowleft: [-step, 0], arrowright: [step, 0], arrowup: [0, -step], arrowdown: [0, step] }[k]; if (d && (canvas || f === document.body)) go(() => nudge(...d));
  });
}
export { focusCanvas };
