// NYOTLY Studio editor — gentle help: words that are hard to read, too small, off the page or covering each other. It never blocks.
import { boundText } from '../render.js';
import { contrast, hexOf, KINDS } from '../model.js';
import { doc, S, secWith } from './core.js';
import { placeOf } from './canvas.js';

const mix = (a, b, k) => '#' + [1, 3, 5].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - k) + parseInt(b.slice(i, i + 2), 16) * k).toString(16).padStart(2, '0')).join('');
/** The colours behind a point of a section, or null when a photo or texture decides it. */
function behind(s, o) {
  const pal = doc().pal, g = s.bg || {}, i = s.objs.indexOf(o), r = placeOf(o.id), cover = s.objs.slice(0, i).reverse().find(x => { if (x.t !== 'shape' || !x.fl || (x.o ?? 1) < .85 || !r) return false; const p = placeOf(x.id); return p && p.x <= r.x + 6 && p.y <= r.y + 6 && p.x + p.w >= r.x + r.w - 6 && p.y + p.h >= r.y + r.h - 6; });
  if (!cover && (g.i || g.t && g.t.o > .5 && g.t.m === 'normal')) return null; const f = cover ? cover.fl : g.f || '@0', all = (typeof f === 'object' ? f.s.map(x => x[0]) : [f]).map(c => hexOf(c, pal)?.slice(0, 7)).filter(Boolean); if (!cover && g.ov && typeof g.ov === 'string') return all.map(c => mix(c, hexOf(g.ov, pal).slice(0, 7), g.oo ?? .4)); return all;
}
const words = o => o.bind ? boundText(o.bind, S.c) : o.s;
export function tips(o) {
  if (!['text', 'btn'].includes(o.t) || o.hide) return []; const s = secWith(o.id), out = [], pal = doc().pal, r = placeOf(o.id); if (!s || !r) return out;
  const back = o.t === 'btn' && typeof o.fl === 'string' && o.fl ? [hexOf(o.fl, pal)?.slice(0, 7)] : behind(s, o), ink = hexOf(typeof o.gl === 'object' ? o.gl.s[0][0] : o.c, pal)?.slice(0, 7);
  if (back?.length && ink) { const c = Math.min(...back.map(b => contrast(ink, b))); if (c < (o.z >= 24 ? 2.6 : 3.8)) out.push('Hard to read: the words and the background are too close in colour.'); }
  if (o.z < 11) out.push('Very small on a phone. 12 or more is easier to read.'); if (r.x < -4 || r.x + r.w > 394) out.push('Part of these words is outside the page and will be cut off.'); if (r.w && words(o) && Math.max(...words(o).split(/\s+/).map(w => w.length)) * o.z * .42 > o.w) out.push('A long word may break in two. Make the box wider or the letters smaller.');
  return out;
}
const where = p => { const [k, , i] = p.split('.'), it = S.c[k]?.items?.[i], n = it?.name || it?.title || it?.q; return n ? `${n}: ` : k === 'cover' ? '' : KINDS[k] ? `${KINDS[k].name}: ` : ''; };
/** Everything worth a look before publishing: [{ text, id?, sec?, must? }] */
export function review(errors = []) {
  const d = doc(), out = errors.slice(0, 8).map(e => ({ must: true, text: `${where(e.path)}${e.message}`, path: e.path }));
  for (const s of d.secs) { if (s.hide) continue; const list = s.objs.filter(o => !o.hide);
    for (const o of list) for (const t of tips(o)) out.push({ text: `“${(words(o) || 'Text').slice(0, 24)}”: ${t}`, id: o.id });
    const tx = list.filter(o => o.t === 'text' && words(o)).map(o => ({ o, r: placeOf(o.id) })).filter(x => x.r); tx.forEach((a, i) => tx.slice(i + 1).forEach(b => { const w = Math.min(a.r.x + a.r.w, b.r.x + b.r.w) - Math.max(a.r.x, b.r.x), hh = Math.min(a.r.y + a.r.h, b.r.y + b.r.h) - Math.max(a.r.y, b.r.y); if (w > 20 && hh > Math.min(a.r.h, b.r.h) * .3) out.push({ text: `“${words(a.o).slice(0, 18)}” and “${words(b.o).slice(0, 18)}” cover each other.`, id: b.o.id }); }));
    if (!list.length && !KINDS[s.k].block) out.push({ text: `${s.n} is empty.`, sec: s.id });
    if (s.k === 'venue' && !S.c.venue?.name && !S.c.venue?.address) out.push({ text: 'Venue: the place is not filled in, so guests will not see this section.', sec: s.id }); if (s.k === 'events' && !(S.c.events?.items || []).length) out.push({ text: 'Functions: none added yet, so guests will not see this section.', sec: s.id }); if (s.k === 'gallery' && !(S.c.gallery?.items || []).length) out.push({ text: 'Gallery: no photos yet, so guests will not see this section.', sec: s.id }); if (s.k === 'video' && !s.link) out.push({ text: 'Video: no link yet.', sec: s.id }); if (s.k === 'function' && !s.ev) out.push({ text: `${s.n}: choose which function it shows.`, sec: s.id });
  }
  if (!d.secs.some(s => s.k === 'rsvp' && !s.hide)) out.push({ text: 'There is no RSVP, so guests cannot reply on the page.' });
  return out;
}
