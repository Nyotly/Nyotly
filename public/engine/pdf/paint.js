// NYOTLY PDF — draws an invitation on canvas pages, using the Studio's looks, artwork and lettering. Everything happens on the owner's device.
import { eventInstant } from '../schema.js';
import { fmtDate, longDate, timeOf } from '../render.js';
import { boundText, functionArt } from '../studio/render.js';
import { familiesFor, fontUrl, scriptsIn, stackOf } from '../studio/fonts.js';
import { PAIRS, startDoc } from '../studio/ideas.js';
import { applyLook, LOOK } from '../studio/looks.js';
import { contrast, uid } from '../studio/model.js';
import { kitFor, NOTE, shift } from './kits.js';

export const W = 390, BAND = 66;
const TEX = '/engine/studio/tex/', ART = '/engine/studio/art/', TZ = '+05:30', INK = '#650D25', IVORY = '#FCF8F1', GOLD = '#B78A42', UI = '"Manrope",system-ui,sans-serif';

/* ───── things that load: pictures and lettering are asked for while drawing; drawing repeats once they are here ───── */
const pics = new Map(), fonts = new Set(), sheets = new Set(); let wait = [];
async function load(src) {
  let url = src;
  if (/\.svg$/.test(src)) { const t = await (await fetch(src)).text(), w = +t.match(/<svg[^>]*? width="([\d.]+)/)?.[1] || 100, k = Math.max(1, 1400 / w);   // vector art is prepared large, so it stays sharp in print
    url = URL.createObjectURL(new Blob([t.replace(/(<svg[^>]*?) width="([\d.]+)"/, (m, a, b) => `${a} width="${b * k}"`).replace(/(<svg[^>]*?) height="([\d.]+)"/, (m, a, b) => `${a} height="${b * k}"`)], { type: 'image/svg+xml' })); }
  const im = new Image(); im.src = url; await im.decode(); return im;
}
function pic(src) { const p = pics.get(src); if (p) { if (p.then) wait.push(p); return p.then ? null : p; } const q = load(src).then(im => { pics.set(src, im); }, () => { pics.set(src, { naturalWidth: 0 }); }); pics.set(src, q); wait.push(q); return null; }
export const forget = src => pics.delete(src);
function face(fams, wt, z, it, txt) {
  const f = `${it ? 'italic ' : ''}${wt || 400} ${z}px ${stackOf(fams)}`, own = fams.filter(x => x.name !== 'Manrope');
  for (const x of own) if (!sheets.has(x.id)) { sheets.add(x.id); const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = fontUrl([x]); const p = new Promise(r => { l.onload = l.onerror = r; }); document.head.append(l); sheets[x.id] = p.then(() => { delete sheets[x.id]; }); }
  for (const x of own) if (sheets[x.id]) { wait.push(sheets[x.id]); return f; }
  const key = `${it}${wt}${fams.map(x => x.id)}${txt}`; if (!fonts.has(key)) { fonts.add(key); wait.push(Promise.race([Promise.all(fams.map(x => document.fonts.load(`${it ? 'italic ' : ''}${wt || 400} 20px "${x.name}"`, txt))), new Promise(r => setTimeout(r, 7000))]).catch(() => 0)); } return f;
}
/** Paint a page on a canvas, `px` pixels wide. Returns the page's links. */
export async function paint(cv, page, px) {
  const k = px / W; let links = [];
  for (let i = 0; i < 5; i++) { wait = []; const own = wait, off = document.createElement('canvas'); off.width = Math.round(px); off.height = Math.round(page.H * k); const c = off.getContext('2d'); c.scale(k, k); c.imageSmoothingQuality = 'high'; links = []; page.draw(c, links, k); if (!own.length || i === 4) { cv.width = off.width; cv.height = off.height; cv.getContext('2d').drawImage(off, 0, 0); break; } await Promise.all(own); }
  return links;
}

/* ───── small drawing tools ───── */
const rgb = c => { const n = c.slice(1); return n.length === 3 ? [...n].map(x => parseInt(x + x, 16)) : [0, 2, 4].map(i => parseInt(n.slice(i, i + 2), 16)); };
const mix = (a, b, p) => { const x = rgb(a), y = rgb(b); return `rgb(${x.map((v, i) => Math.round(v * p + y[i] * (1 - p))).join(',')})`; };
const tone = (c, pal) => !c ? 'transparent' : c[0] === '@' ? pal[+c[1]] : c;
function fill(c, f, pal, x, y, w, h) {
  if (!f || typeof f === 'string') return tone(f, pal); let g;
  if (f.k === 'r') g = c.createRadialGradient(x + w / 2, y + h / 2, 0, x + w / 2, y + h / 2, Math.hypot(w, h) / 2);
  else { const a = (f.a || 0) * Math.PI / 180, s = Math.sin(a), o = -Math.cos(a), l = Math.abs(w * s) + Math.abs(h * o); g = c.createLinearGradient(x + w / 2 - s * l / 2, y + h / 2 - o * l / 2, x + w / 2 + s * l / 2, y + h / 2 + o * l / 2); }
  f.s.forEach(([q, p]) => g.addColorStop(p / 100, tone(q, pal))); return g;
}
/** One colour in the shape of a picture (line artwork, patterns). */
function tinted(im, w, h, k, color) { const o = document.createElement('canvas'); o.width = Math.max(1, Math.round(w * k)); o.height = Math.max(1, Math.round(h * k)); const c = o.getContext('2d'); c.drawImage(im, 0, 0, o.width, o.height); c.globalCompositeOperation = 'source-in'; c.fillStyle = color(c, o.width, o.height); c.fillRect(0, 0, o.width, o.height); return o; }
function contain(c, im, x, y, w, h, k, color) { if (!im?.naturalWidth) return; const r = Math.min(w / im.naturalWidth, h / im.naturalHeight), a = im.naturalWidth * r, b = im.naturalHeight * r; c.drawImage(color ? tinted(im, a, b, k, color) : im, x + (w - a) / 2, y + (h - b) / 2, a, b); }
function cover(c, im, x, y, w, h, fy = .5) { if (!im?.naturalWidth) return; const r = Math.max(w / im.naturalWidth, h / im.naturalHeight), a = im.naturalWidth * r, b = im.naturalHeight * r; c.drawImage(im, x + (w - a) / 2, y + (h - b) * fy, a, b); }
function tiles(c, im, size, H, k, color) { if (!im?.naturalWidth) return; const h = size * im.naturalHeight / im.naturalWidth, t = color ? tinted(im, size, h, k, color) : im, n = Math.ceil(W / size), x0 = (W - (n % 2 ? n : n + 1) * size) / 2; for (let y = 0; y < H; y += h) for (let x = x0; x < W; x += size) c.drawImage(t, x, y, size + .3, h + .3); }
function arch(c, x, y, w, h, r = 12) { const q = w / 2; c.beginPath(); c.moveTo(x, y + q); c.arc(x + q, y + q, q, Math.PI, 0); c.lineTo(x + w, y + h - r); c.quadraticCurveTo(x + w, y + h, x + w - r, y + h); c.lineTo(x + r, y + h); c.quadraticCurveTo(x, y + h, x, y + h - r); c.closePath(); }
function pill(c, x, y, w, h, r = h / 2) { c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }

/** Words in a box: wraps, keeps every script's shaping, and gives back the height used. o: { s, f, z, wt, lh, ls, up, it, al, c } */
export function words(c, doc, o, x, y, w, { dry, max } = {}) {
  let s = String(o.s || '').trim(); if (!s) return 0; if (o.up) s = s.toUpperCase(); const other = scriptsIn(s).length > 0, fams = familiesFor(o.f === 'h' || o.f === 'b' || !o.f ? doc.fonts[o.f || 'b'] : o.f, s);
  let z = o.z * (!o.f && fams[0].id === 'cormorant' ? 1.15 : 1), lines, ls; const width = t => c.measureText(t).width + (ls ? [...t].length * ls : 0);
  const wrap = () => { ls = other ? 0 : (o.ls || 0) * z; c.font = face(fams, o.wt, z, o.it, s); lines = []; for (const para of s.split('\n')) { let l = ''; for (const t of para.split(/\s+/)) { const n = l ? `${l} ${t}` : t; if (l && width(n) > w) { lines.push(l); l = t; } else l = n; } lines.push(l); } return lines.some(l => width(l) > w + 1) || (max && lines.length > max); };
  for (let i = 0; wrap() && i < 24 && z > 7; i++) z *= .94;
  const m = c.measureText('Hgक'), a = m.fontBoundingBoxAscent ?? z * .9, d = m.fontBoundingBoxDescent ?? z * .25, lh = z * Math.max(o.lh || 1.3, other ? 1.45 : 0); if (dry) return lines.length * lh;
  c.save(); c.textBaseline = 'alphabetic'; c.fillStyle = o.gl ? fill(c, o.gl, doc.pal, x, y, w, lines.length * lh) : tone(o.c || '@2', doc.pal); c.textAlign = 'left'; if (/[\u0600-\u06FF]/.test(s)) c.direction = 'rtl';
  if (o.sh && !o.gl) { const q = c.getTransform().a; c.shadowColor = tone(o.sh.c, doc.pal); c.shadowBlur = o.sh.b * q; c.shadowOffsetX = o.sh.x * q; c.shadowOffsetY = o.sh.y * q; }
  lines.forEach((l, i) => { const t = width(l) - ls, al = o.al || 'center', by = y + i * lh + (lh - a - d) / 2 + a; let bx = x + (al === 'left' ? 0 : al === 'right' ? w - t : (w - t) / 2); if (ls) for (const ch of l) { c.fillText(ch, bx, by); bx += c.measureText(ch).width + ls; } else if (c.direction === 'rtl') { c.textAlign = 'right'; c.fillText(l, bx + t, by); } else c.fillText(l, bx, by); });
  c.restore(); return lines.length * lh;
}

/* ───── parts shared by every page ───── */
function paper(c, doc, H, k) {
  const g = doc.secs[0].bg || {}; c.fillStyle = doc.pal[0]; c.fillRect(0, 0, W, H); if (g.f) { c.fillStyle = fill(c, g.f, doc.pal, 0, 0, W, H); c.fillRect(0, 0, W, H); }
  if (g.t) { c.save(); c.globalAlpha = g.t.o; if (g.t.m && g.t.m !== 'normal') c.globalCompositeOperation = g.t.m; const im = pic(`${TEX}${g.t.id}.webp`); cover(c, im, 0, 0, W, H); c.restore(); }
  if (g.p) { c.save(); c.globalAlpha = g.p.o; tiles(c, pic(`${TEX}p-${g.p.id}.svg`), g.p.s, H, k, () => tone(g.p.c, doc.pal)); c.restore(); }
}
function objects(c, doc, sec, content, H, k) {
  for (let o of sec.objs) {
    if (['names', 'nameA', 'nameB'].includes(o.bind)) { const w = Math.min(o.w, LOOK[doc.look]?.wide || 300); o = { ...o, x: o.x + (o.w - w) / 2, w }; }   // names stay clear of the artwork on both sides
    const y = o.b ? H - o.y - o.h : o.y; c.save(); c.globalAlpha = o.o ?? 1; if (o.mix && o.mix !== 'normal') c.globalCompositeOperation = o.mix;
    c.translate(o.x + o.w / 2, y + o.h / 2); if (o.r) c.rotate(o.r * Math.PI / 180); c.scale(o.fx ? -1 : 1, o.fy ? -1 : 1); c.translate(-o.w / 2, -o.h / 2);
    if (o.t === 'art') contain(c, pic(o.src), 0, 0, o.w, o.h, k, o.c ? (x, w, h) => fill(x, o.c, doc.pal, 0, 0, w, h) : null);
    else if (o.t === 'text') words(c, doc, { ...o, s: o.bind ? boundText(o.bind, content, TZ) : o.s }, 0, 0, o.w);
    c.restore();
  }
}
const small = { f: 'manrope', wt: 600 };
/** NYOTLY's signature: a small seal on every page, and the full mark on the last one. */
function mark(c, doc, H, links, quiet) {
  const t = quiet ? 'Made with NYOTLY.com' : 'Made free with NYOTLY.com', w = 158, x = (W - w) / 2, y = H - 27; c.save(); c.fillStyle = 'rgba(252,248,241,.94)'; pill(c, x, y, w, 19); c.fill(); c.lineWidth = .7; c.strokeStyle = GOLD; c.stroke(); c.restore();
  contain(c, pic('/seal.webp'), x + 7, y + 3, 13, 13, 1); words(c, doc, { ...small, s: t, z: 8.6, c: INK, lh: 1.2 }, x + 20, y + 4.4, w - 26); links.push({ x, y: y - 4, w, h: 27, url: 'https://nyotly.com/free-pdf-invitation?from=pdf' });
}
function band(c, doc, H, links, quiet) {
  const y = H - BAND; c.fillStyle = IVORY; c.fillRect(0, y, W, BAND); c.fillStyle = GOLD; c.fillRect(0, y, W, 1.2); contain(c, pic('/logo-t.webp'), 22, y + 9, 146, 49, 1);
  if (!quiet) words(c, doc, { ...small, s: 'Make your own invitation free', z: 11, c: INK, al: 'right', lh: 1.3 }, 176, y + 18, 192); words(c, doc, { ...small, s: 'nyotly.com', z: 13, wt: 700, c: INK, al: 'right', lh: 1.3 }, 176, y + (quiet ? 26 : 33), 192); links.push({ x: 0, y, w: W, h: BAND, url: 'https://nyotly.com/free-pdf-invitation?from=pdf' });
}
function inside(c, doc, H, k, foot) { paper(c, doc, H, k); c.save(); c.strokeStyle = doc.pal[4]; c.lineWidth = 1.1; const b = foot + 12; pill(c, 12, 12, W - 24, H - 12 - b, 14); c.stroke(); c.lineWidth = .5; pill(c, 16.5, 16.5, W - 33, H - 21 - b, 10); c.stroke(); c.restore(); }
function heading(c, doc, s, y) { const h = words(c, doc, { s, f: 'h', z: 31, lh: 1.15, c: '@3' }, 40, y, W - 80, { max: 1 }); contain(c, pic(`${ART}divider-1.svg`), W / 2 - 74, y + h + 4, 148, 15, 3, () => doc.pal[4]); return h + 26; }
function framed(c, doc, x, y, w, h, inner) { const [, card, , , line] = doc.pal; c.save(); arch(c, x - 5, y - 5, w + 10, h + 10, 15); c.fillStyle = card; c.fill(); c.lineWidth = .9; c.strokeStyle = line; c.stroke(); arch(c, x, y, w, h); c.stroke(); c.clip(); const g = c.createRadialGradient(x + w / 2, y + h * .42, 0, x + w / 2, y + h * .42, h * .7); g.addColorStop(0, card); g.addColorStop(1, mix(line, card, .34)); c.fillStyle = g; c.fillRect(x, y, w, h); inner(); c.restore(); }

/* ───── the pages ───── */
const nice = d => { const at = eventInstant(d, '12:00', TZ); return at ? fmtDate(at, { weekday: 'long', day: 'numeric', month: 'long' }) : ''; }, clock = (d, t) => { const at = t && eventInstant(d || '2027-01-01', t, TZ); return at ? timeOf(at) : ''; };
/** The address with its city, once. */
const whole = d => [d.address, d.city && !(d.address || '').toLowerCase().includes(d.city.split(',')[0].trim().toLowerCase()) ? d.city : ''].filter(Boolean).join(', ');
const mapOf = d => /^https:\/\/(maps\.app\.goo\.gl|goo\.gl|(www\.|maps\.)?google\.[a-z.]+)\//.test(d.map || '') ? d.map : d.place || d.address ? `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent([d.place, whole(d)].filter(Boolean).join(', '))}` : '';
export const phoneOf = p => { const n = String(p || '').replace(/[^\d+]/g, '').replace(/^\+/, '').replace(/^0?([6-9]\d{9})$/, '91$1'); return /^\d{8,15}$/.test(n) ? n : ''; };
const other = s => /[^\u0000-\u024F\u2000-\u206F]/.test(s || '');
const dayOf = (f, d) => f.date || shift(d.date, f.off || 0);

/* the cover: the occasion's own lines around the names, in the clear space of the design */
const known = new Map();
function designed(d) {
  const kit = kitFor(d.kit), names = [d.a, d.b].filter(Boolean).join(' & ') || 'Your names', own = typeof d.line === 'string', lead = own ? d.lead || '' : kit.lead, sub = (own ? d.line : kit.sub(d)) || '', first = !own && kit.subFirst, key = JSON.stringify([kit.id, d.look, names, d.top, lead, sub]); if (known.has(key)) return known.get(key);
  const L = LOOK[d.look] ? LOOK[d.look] : LOOK[kit.looks[0]], font = PAIRS.find(p => p[0] === L.pair)?.[1], each = { cinzel: .78, limelight: .74, bodoni: .62, fredoka: .6 }[font] || .58, lines = (t, z, w = 300) => Math.min(3, Math.max(1, Math.ceil([...t].length * z * each / w)));
  let doc = startDoc('short', kit.occ), y = 0; const objs = [], put = (s, o, gap = 10) => { if (!s && !o.bind) return; const n = String(s || '').split('\n').length, h = o.h || Math.round(o.z * (o.lh || 1.3) * Math.max(n, o.rows || 1)); objs.push({ id: uid(), t: 'text', x: 35, y, w: 320, h, s: s || o.s, c: '@2', ...o }); y += h + gap; };
  if (d.top) put(d.top, other(d.top) ? { f: 'h', z: 17, lh: 1.5, c: '@3' } : { f: 'b', z: 12, wt: 600, ls: .16, up: true, lh: 1.6, c: '@3' }, 16);
  put(lead, { f: 'b', z: 14.5, lh: 1.45, c: '@2', rows: lead.length > 42 ? 2 : 1 }, 12);
  const big = { f: 'h', z: 24, lh: 1.25, c: '@3' };
  if (first) put(sub, { ...big, rows: lines(sub, 24, 320) }, 8);
  const nz = d.b ? 50 : 46, longest = Math.max(...names.split(/\s+/).map(w => [...w].length)), fz = Math.min(nz, Math.max(22, Math.floor(Math.min(320, L.wide || 320) / (longest * ({ cinzel: .74, limelight: .74, bodoni: .62, fredoka: .6 }[font] || .57))))); put('', { s: 'Your names', bind: 'names', f: 'h', z: nz, lh: 1.08, h: Math.round(fz * 1.08 * lines(names, fz, Math.min(300, L.wide || 300))) + 8, c: '@3', tag: 'h1' }, 10);
  if (!first) { const z = sub.length > 26 ? 19 : 22; put(sub, { ...big, z, c: '@2', rows: sub.split('\n').length > 1 ? 1 : lines(sub, z, 320) }, 8); }
  objs.push({ id: uid(), t: 'art', src: `${ART}divider-1.svg`, x: 95, y: y + 4, w: 200, h: 20, c: '@4' }); y += 36;
  put('', { s: 'Your date', bind: 'date', f: 'h', z: 21, c: '@2' }, 4); put('', { s: 'Your time', bind: 'time', f: 'b', z: 15, c: '@2' }, 2); put('', { s: 'Your city', bind: 'city', f: 'b', z: 15, c: '@2' }, 0);
  doc.secs[0].objs = objs; doc = applyLook(doc, LOOK[d.look] ? d.look : kit.looks[0], names); if (known.size > 90) known.clear(); known.set(key, doc); return doc;
}
export function coverPage(d) { const kit = kitFor(d.kit), doc = designed(d), H = doc.secs[0].h, content = { cover: { partnerA: d.a || (d.b ? '' : 'Your names'), partnerB: d.b, date: d.date, time: d.time, city: d.city } }; return { H, name: 'Cover', draw: (c, links, k) => { paper(c, doc, H, k); objects(c, doc, doc.secs[0], content, H, k); mark(c, doc, H, links, kit.quiet || !!d.web); } }; }

/* blocks: measured first, then drawn one under the other */
const lab = s => ({ s, z: 11, wt: 700, ls: .18, up: true, c: '@3', lh: 1.5 });
function stackDraw(c, doc, items, top, room) {   // items: [{ h, draw(y) }]; centred in the room
  const need = items.reduce((s, i) => s + i.h, 0); let y = top + Math.max(0, (room - need) / 2); items.forEach(i => { i.draw(y); y += i.h; });
}
const textItem = (c, doc, o, x = 46, w = W - 92, gap = 0, max) => { const h = words(c, doc, o, 0, 0, w, { dry: 1, max }); return h ? { h: h + gap, draw: y => words(c, doc, o, x, y, w, { max }) } : null; };
const artItem = (c, doc, k, a, h, w = 150) => ({ h, draw: y => { const line = a.endsWith('!'); contain(c, pic(`${ART}${a.replace('!', '')}.svg`), (W - w) / 2, y, w, h - 8, k, line ? () => doc.pal[4] : null); } });

/** The families or hosts. */
function peoplePage(d, kit, doc, H) {
  const P = kit.people, v = d.ppl || {}, filled = P.rows.filter(r => v[r[0]]);
  return { H, name: P.title, draw: (c, links, k) => {
    inside(c, doc, H, k, 22); const top = 42 + heading(c, doc, P.title, 42), name = r => d.lab?.[r[0]] || r[1], items = [], add = x => x && items.push(x), gapArt = () => add(artItem(c, doc, k, 'divider-4', 30, 110));
    if (!P.photo || !d.photo) add(artItem(c, doc, k, kit.people.art || kit.fns.map(f => f[1]).filter(x => !x.startsWith('icon-')).at(-1) || 'kalash', 96, 120));
    if (P.photo && d.photo) add({ h: 214, draw: y => { const w = 150; framed(c, doc, (W - w) / 2, y + 4, w, 190, () => cover(c, pic(d.photo), (W - w) / 2, y + 4, w, 190, .3)); } });
    if (P.photo) { add(textItem(c, doc, { s: d.a, f: 'h', z: 26, lh: 1.2, c: '@3' }, 46, W - 92, 2, 2)); add(textItem(c, doc, { s: d.x?.years, z: 13, lh: 1.5, c: '@2' }, 46, W - 92, 14, 1)); }
    const pair = v.aOf || v.bOf;
    if (pair && kit.names.length > 1) {
      for (const [n, key, i] of [[d.a, 'aOf', 0], [d.b, 'bOf', 1]]) { if (i) add(textItem(c, doc, { s: kit.id === 'nikah' ? '&' : 'weds', f: 'h', z: 22, c: '@4', lh: 1.4, it: true }, 46, W - 92, 2));
        add(textItem(c, doc, { s: n, f: 'h', z: 28, lh: 1.15, c: '@3' }, 46, W - 92, 2, 1)); if (v[key]) { add(textItem(c, doc, lab(name(P.rows.find(r => r[0] === key))), 46, W - 92, 0)); add(textItem(c, doc, { s: v[key], z: 14, lh: 1.45, c: '@2' }, 46, W - 92, 4, d.src ? 4 : 2)); } }
      if (filled.some(r => !['aOf', 'bOf'].includes(r[0]))) gapArt();
    }
    for (const r of P.rows) { const [key] = r, label = name(r), long = r[3] || (v[key] || '').length > 46; if (!v[key] || (pair && ['aOf', 'bOf'].includes(key))) continue;
      if (key === 'kids') { add(textItem(c, doc, lab(label), 46, W - 92, 2)); add(textItem(c, doc, { s: `“${v[key]}”`, f: 'h', z: 19, lh: 1.35, it: true, c: '@3' }, 46, W - 92, 12, 3)); continue; }
      add(textItem(c, doc, lab(label), 46, W - 92, 1)); add(textItem(c, doc, long ? { s: v[key], z: 14.5, lh: 1.5, c: '@2' } : { s: v[key], f: 'h', z: 23, lh: 1.25, c: '@2' }, 46, W - 92, 20, long ? 4 : 2)); }
    if ((!P.photo || !d.photo) && items.reduce((s, i) => s + i.h, 0) > H - 52 - top) items.shift();   // many names: the words come before the drawing
    stackDraw(c, doc, items, top, H - 52 - top); mark(c, doc, H, links, kit.quiet || !!d.web); } };
}

/** The notes, with their small drawings. */
function noteRows(d, kit) { return Object.keys(NOTE).filter(key => d.notes?.[key] && (key in kit.notes || d.src)).map(key => [key, ...NOTE[key], d.notes[key]]); }
function notesItems(c, doc, k, rows, links) {
  return rows.map(([key, icon, label, val]) => { const w = W - 128, h = Math.max(42, 18 + words(c, doc, { s: val, z: 13, lh: 1.45 }, 0, 0, w, { dry: 1, max: 3 })) + 10;
    return { h, draw: y => { const tel = key === 'help' && phoneOf(val.match(/[+\d][\d\s-]{8,}/)?.[0]); c.save(); c.beginPath(); c.arc(64, y + 17, 17, 0, Math.PI * 2); c.fillStyle = doc.pal[1]; c.fill(); c.lineWidth = .8; c.strokeStyle = doc.pal[4]; c.stroke(); c.restore();
      contain(c, pic(`${ART}${icon.replace('!', '')}.svg`), 53, y + 6, 22, 22, k, () => doc.pal[3]); words(c, doc, { ...lab(label), al: 'left' }, 92, y, w); words(c, doc, { s: val, z: 13, lh: 1.45, c: '@2', al: 'left' }, 92, y + 17, w, { max: 3 }); if (tel) links.push({ x: 40, y: y - 4, w: W - 80, h, url: `tel:+${tel}` }); } }; });
}
function notesPage(d, kit, doc, H) {
  return { H, name: 'Good to know', draw: (c, links, k) => { inside(c, doc, H, k, 22); const top = 42 + heading(c, doc, 'Good to know', 42); stackDraw(c, doc, [artItem(c, doc, k, kit.fns[0]?.[1] || 'divider-4', 100, 130), { h: 14, draw: () => {} }, ...notesItems(c, doc, k, noteRows(d, kit), links)], top, H - 52 - top); mark(c, doc, H, links, kit.quiet || !!d.web); } };
}

/** One day, hour by hour: a line of small drawings, and the notes below when there is room. */
function programmePage(d, kit, doc, H, withNotes) {
  const fns = d.fns.filter(f => f.name);
  return { H, name: 'Programme', draw: (c, links, k) => {
    inside(c, doc, H, k, 22); let top = 42 + heading(c, doc, kit.progTitle || 'Programme', 42); const day = nice(d.date); if (day) { words(c, doc, { s: day, z: 13, wt: 600, c: '@2' }, 46, top - 6, W - 92); top += 18; }
    const notes = withNotes ? notesItems(c, doc, k, noteRows(d, kit), links) : [], nh = notes.reduce((s, n) => s + n.h, 0) + (notes.length ? 30 : 0), room = H - 52 - top - nh, row = Math.min(92, room / Math.max(1, fns.length)), y0 = top + Math.max(0, (room - row * fns.length) / 2) * (notes.length ? .4 : 1);
    c.save(); c.strokeStyle = doc.pal[4]; c.lineWidth = 1; c.setLineDash([2, 4]); if (fns.length > 1) { c.beginPath(); c.moveTo(70, y0 + row / 2); c.lineTo(70, y0 + row * (fns.length - .5)); c.stroke(); } c.restore();
    fns.forEach((f, i) => { const y = y0 + i * row, cy = y + row / 2, r = Math.min(25, row / 2 - 6), a = f.art || functionArt(f.name, i, kit.rest || kit.occ), line = a.endsWith('!');
      c.save(); c.beginPath(); c.arc(70, cy, r, 0, Math.PI * 2); c.fillStyle = doc.pal[1]; c.fill(); c.lineWidth = 1; c.strokeStyle = doc.pal[4]; c.stroke(); c.restore();
      contain(c, pic(`${ART}${a.replace('!', '')}.svg`), 70 - r * .66, cy - r * .66, r * 1.32, r * 1.32, k, line ? () => doc.pal[3] : null);
      const tx = 110, tw = W - tx - 40, when = [clock(d.date, f.time), f.place, f.note].filter(Boolean).join(' · '), nh1 = words(c, doc, { s: f.name, f: 'h', z: 20, lh: 1.18 }, 0, 0, tw, { dry: 1, max: 2 }), nh2 = when ? words(c, doc, { s: when, z: 12.5, lh: 1.4 }, 0, 0, tw, { dry: 1, max: 2 }) : 0, ty = cy - (nh1 + nh2) / 2;
      words(c, doc, { s: f.name, f: 'h', z: 20, lh: 1.18, c: '@2', al: 'left' }, tx, ty, tw, { max: 2 }); if (when) words(c, doc, { s: when, z: 12.5, wt: f.time ? 600 : 400, lh: 1.4, c: '@3', al: 'left' }, tx, ty + nh1, tw, { max: 2 }); });
    if (notes.length) { const y = y0 + row * fns.length + 14; contain(c, pic(`${ART}divider-1.svg`), W / 2 - 60, y, 120, 12, k, () => doc.pal[4]); let ny = y + 26; notes.forEach(n => { n.draw(ny); ny += n.h; }); }
    mark(c, doc, H, links, kit.quiet || !!d.web); } };
}

/** Several days: each function with its own drawing in an arch. */
function functionPages(d, kit, doc, H) {
  const out = [], fns = d.fns.filter(f => f.name), per = fns.length <= 4 ? 4 : fns.length <= 6 ? 3 : 4;
  for (let i = 0; i < fns.length; i += per) { const group = fns.slice(i, i + per); out.push({ H, name: 'Functions', draw: (c, links, k) => {
    inside(c, doc, H, k, 22); const top = 42 + heading(c, doc, 'The Celebrations', 42), slot = Math.min(196, (H - top - 52) / group.length), y0 = top + (H - 52 - top - slot * group.length) / 2;
    group.forEach((f, j) => { const n = i + j, left = n % 2 === 0, h = Math.min(158, slot - 26), w = h * .76, y = y0 + j * slot + (slot - h) / 2, x = left ? 38 : W - 38 - w, a = f.art || functionArt(f.name, n, kit.rest || kit.occ), line = a.endsWith('!'), day = dayOf(f, d);
      framed(c, doc, x, y, w, h, () => contain(c, pic(`${ART}${a.replace('!', '')}.svg`), x + w * .1, y + h * .2, w * .8, h * .62, k, line ? () => doc.pal[3] : null));
      const tx = left ? x + w + 20 : 34, tw = W - 72 - w - 16, al = left ? 'left' : 'right', rows = [{ s: f.name, f: 'h', z: 23, lh: 1.16, c: '@2', mx: 2 }, { s: nice(day), z: 12.6, lh: 1.5, c: '@2', mx: 1 }, { s: clock(day, f.time), z: 14, wt: 700, lh: 1.5, c: '@3', mx: 1 }, { s: f.place, z: 12, lh: 1.4, c: '@2', mx: 2 }, { s: f.note, z: 11.5, lh: 1.4, it: true, c: '@2', mx: 2 }].map(r => ({ ...r, al, h: words(c, doc, { ...r, al }, 0, 0, tw, { dry: 1, max: r.mx }) }));
      let ty = y + (h - rows.reduce((s, r) => s + r.h, 0)) / 2; rows.forEach(r => { words(c, doc, r, tx, ty, tw, { max: r.mx }); ty += r.h; }); });
    mark(c, doc, H, links, kit.quiet || !!d.web); } }); }
  return out;
}

/** Every page of the invitation, from the owner's details. */
export function pagesOf(d) {
  const kit = kitFor(d.kit), first = coverPage(d), doc = designed(d), H = first.H, out = [first], fns = (d.fns || []).filter(f => f.name), notes = noteRows(d, kit);
  const said = Object.values(d.ppl || {}).filter(Boolean), once = d.src && said.length === 1 && said[0] === d.sign && !d.photo;   // one name, already signed on the last page: no page of its own
  if (kit.people && !once && (kit.people.rows.some(r => d.ppl?.[r[0]]) || (kit.people.photo && d.photo))) out.push(peoplePage(d, kit, doc, H));
  let notesDone = !notes.length;
  if (fns.length && (kit.multi || d.multi)) out.push(...functionPages(d, kit, doc, H));
  else if (fns.length) { const fit = fns.length + notes.length * 1.1 <= 7.5; out.push(programmePage(d, kit, doc, H, fit && notes.length)); notesDone ||= fit; }
  const few = !notesDone && notes.length <= 2; if (!notesDone && !few) out.push(notesPage(d, kit, doc, H));
  out.push({ H, name: 'Details', draw: (c, links, k) => {
    inside(c, doc, H, k, BAND); const at = eventInstant(d.date, d.time || '12:00', TZ), map = mapOf(d), tel = phoneOf(d.phone), iw = W - 92, rows = [], add = (h, fn) => h && rows.push([h, fn]), text = (o, gap = 0) => { const h = words(c, doc, o, 0, 0, iw, { dry: 1, max: o.mx }); add(h && h + gap, y => words(c, doc, o, 46, y, iw, { max: o.mx })); };
    const btn = (label, url, main) => add(46, y => { c.save(); pill(c, W / 2 - 104, y, 208, 37); c.fillStyle = main ? doc.pal[3] : doc.pal[1]; c.fill(); c.lineWidth = 1; c.strokeStyle = main ? doc.pal[3] : doc.pal[4]; c.stroke(); c.restore(); words(c, doc, { s: label, z: 13.4, wt: 700, c: main ? on(doc.pal[3]) : on(doc.pal[1], doc.pal[3]), lh: 1.2 }, W / 2 - 96, y + 10.6, 192, { max: 1 }); links.push({ x: W / 2 - 104, y: y - 3, w: 208, h: 43, url }); });
    if (d.msg) { text({ s: d.title || kit.msgTitle, f: 'h', z: 27, lh: 1.2, c: '@3', mx: 1 }, 5); text({ s: d.msg, z: 14, lh: 1.55, c: '@2', mx: 7 }, 16); }
    if (at) { text(lab(kit.when || 'When'), 3); text({ s: longDate(at), f: 'h', z: 20, lh: 1.25, c: '@2', mx: 2 }, 0); if (d.time) text({ s: timeOf(at), z: 14, wt: 600, c: '@2' }, 0); add(14, () => {}); }
    if (d.place || d.address) { text(lab(kit.where || 'Where'), 3); text({ s: d.place, f: 'h', z: 20, lh: 1.25, c: '@2', mx: 2 }, 2); text({ s: whole(d), z: 13, lh: 1.45, c: '@2', mx: 3 }, 0); add(14, () => {}); }
    if (few) { notesItems(c, doc, k, notes, links).forEach(n => add(n.h, n.draw)); add(8, () => {}); }
    const names = [d.a, d.b].filter(Boolean).join(' & ');
    if (d.web) btn(d.rsvp ? 'Open our website & reply' : 'Open our invitation', d.web, true); if (map) btn('Open in Google Maps', map, !d.web); if (tel && kit.reply && !d.web) btn('Reply on WhatsApp', `https://wa.me/${tel}?text=${encodeURIComponent(kit.reply.replace('{names}', names))}`, !map); if (d.sign) text({ s: d.sign, f: 'h', z: 17, it: true, lh: 1.4, c: '@3', mx: 2 }, 0);
    let need = rows.reduce((s, r) => s + r[0], 0); const top = 34, room = H - BAND - 46 - top, own = d.photo && !kit.people?.photo, ph = own ? Math.min(230, room - need - 26) : Math.min(104, room - need - 16); let y = top;
    if (own && ph > 90) { y += Math.max(0, (room - need - ph - 26) / 2); const w = ph * .8; framed(c, doc, (W - w) / 2, y + 5, w, ph, () => cover(c, pic(d.photo), (W - w) / 2, y + 5, w, ph, .35)); y += ph + 26; }
    else { const h = ph > 50 ? ph : 0; y += Math.max(0, (room - need - h - (h ? 14 : 0)) / 2); if (h) { const a = kit.art || fns[0]?.art || functionArt(kit.occ, 1, kit.rest || kit.occ), line = a.endsWith('!'); contain(c, pic(`${ART}${a.replace('!', '')}.svg`), W / 2 - 120, y, 240, h, k, line ? () => doc.pal[3] : null); y += h + 14; } }
    rows.forEach(([h, fn]) => { fn(y); y += h; }); band(c, doc, H, links, kit.quiet); } });
  return out;
}
const on = (bg, want) => want && contrast(bg, want) > 4.5 ? want : contrast(bg, '#ffffff') >= contrast(bg, '#241a1c') ? '#ffffff' : '#241a1c';
