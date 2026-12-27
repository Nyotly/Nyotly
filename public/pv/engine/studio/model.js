// NYOTLY Studio — the design document. One structured description of a from-scratch invitation, shared by the editor, the
// guest page and the server. Pure functions: no DOM, no network. Everything a browser sends passes through cleanDoc() on the
// server, which rebuilds the document from known keys and allowed values only: no markup, scripts, styles or addresses get through.
//
// lk: true marks what a ready look brought (looks.js), so that the next look can take it away again.
// doc = { v, occ, w:390, pal:[5 colours], fonts:{h,b}, saved:[colours], open:{…}, amb:{…}, secs:[section] }
// section = { id, k:kind, n:name, h:height, y,pb: space above/below its functional part, bg:{…}, st:{…look of the functional part}, hide, ev, link, objs:[object] }
// object = { id, t:type, x,y,w,h (in units: the page is 390 wide), r:rotation, o:opacity, … , a:{motion} }     All rules: docs/STUDIO.md
import { FONT } from './fonts.js';

export const DOC_V = 1, W = 390, LIMIT = { secs: 30, objs: 80, total: 450, text: 1200 };
export const uid = () => { const a = crypto.getRandomValues(new Uint8Array(8)); return [...a].map(x => (x % 36).toString(36)).join(''); };

/** Kinds of section. block: which part of the engine it shows (real RSVP, maps, countdown…). one: only one per invitation. */
export const KINDS = {
  free: { name: 'Blank section', h: 420 },
  cover: { name: 'Cover', h: 760 },
  message: { name: 'Invitation message', h: 420 },
  countdown: { name: 'Countdown', block: 'countdown', one: 1, h: 120 },
  events: { name: 'Functions', block: 'events', one: 1, h: 120 },
  function: { name: 'One function', block: 'events', h: 120 },
  venue: { name: 'Venue & map', block: 'venue', one: 1, h: 120 },
  family: { name: 'Hosts & family', block: 'family', one: 1, h: 120 },
  couple: { name: 'The couple', block: 'couple', one: 1, h: 120 },
  story: { name: 'Our story', block: 'story', one: 1, h: 120 },
  gallery: { name: 'Photo gallery', block: 'gallery', one: 1, h: 120 },
  video: { name: 'Video', block: 'video', h: 120 },
  info: { name: 'Dress code & good to know', block: 'info', one: 1, h: 120 },
  stay: { name: 'Travel & stay', block: 'stay', one: 1, h: 120 },
  contacts: { name: 'Contact', block: 'contacts', one: 1, h: 120 },
  faq: { name: 'Questions & answers', block: 'faq', one: 1, h: 120 },
  rsvp: { name: 'RSVP', block: 'rsvp', one: 1, h: 120 },
  closing: { name: 'Thank you', block: 'closing', one: 1, h: 120 }
};
export const LOOKS = {
  cards: ['plain', 'ticket', 'path', 'list', 'panel', 'tag', 'photo'], shot: ['arch', 'soft', 'oval', 'petal'], count: ['tiles', 'line', 'round', 'strip', 'big'], info: ['grid', 'list', 'notes', 'chips'], head: ['center', 'left', 'badge'], timer: ['classic', 'flip', 'rings', 'minimal', 'flap']
};
export const FX = ['none', 'fade', 'up', 'down', 'left', 'right', 'zoom', 'drop', 'reveal', 'blur', 'turn', 'write'];
export const LOOPS = ['none', 'float', 'sway', 'pulse', 'twinkle', 'spin', 'drift', 'swing'];
export const AMBIENT = ['none', 'petals', 'marigold', 'leaves', 'sparkle', 'snow', 'confetti', 'hearts', 'lanterns', 'bubbles'];
export const OPENS = ['none', 'letter', 'envelope', 'gift', 'seal', 'curtain', 'doors', 'scroll'];
/** The opening's paper (pressed pattern), and the wax seal: what is pressed into it and its edge. */
export const PAPERS = ['plain', 'buti', 'jaali', 'paisley', 'leaves', 'ditsy', 'stripes', 'dots', 'stars', 'hearts', 'mithila', 'bandhani', 'scales'];
export const EMBLEMS = ['letters', 'heart', 'lotus', 'diya', 'rings', 'kalash', 'flower', 'modak', 'bell', 'moon', 'star', 'cake', 'balloon', 'leaf', 'home'];
export const SEALS = ['poured', 'neat', 'bloom', 'petal'];
export const EDGES = ['none', 'curve', 'wave', 'scallop', 'arch', 'torn', 'slant', 'fade'];
export const MASKS = ['rect', 'round', 'circle', 'arch', 'jharokha', 'oval', 'hexagon', 'diamond', 'heart', 'scallop', 'petal', 'ticket'];
export const SHAPES = ['rect', 'circle', 'arch', 'jharokha', 'oval', 'hexagon', 'diamond', 'heart', 'scallop', 'petal', 'ticket', 'triangle', 'star', 'line'];
export const DASHES = ['solid', 'dashed', 'dotted', 'double'];
export const BLEND = ['normal', 'multiply', 'screen', 'overlay', 'soft-light'];
export const BGMOVE = ['none', 'pan', 'zoom'];
export const BINDS = { names: 'Names', nameA: 'First name', nameB: 'Second name', date: 'Date', dateShort: 'Date (short)', time: 'Time', city: 'City' };
export const ACTS = { link: 'Open a link', rsvp: 'Go to the RSVP', venue: 'Go to the venue', events: 'Go to the functions', map: 'Open in Google Maps', cal: 'Add to calendar', call: 'Call a number', wa: 'WhatsApp a number' };

const ART = /^\/(engine\/studio\/art|library|img\/occasions\/motif)\/[a-z0-9][a-z0-9\/-]{0,90}\.(svg|webp)$/;
const MEDIA = /^media:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
const ID = /^[a-z0-9]{4,16}$/;
export const isArt = s => typeof s === 'string' && ART.test(s);
export const isMedia = s => typeof s === 'string' && MEDIA.test(s);

const num = (v, a, b, d) => { const n = Number(v); return v === null || v === '' || !Number.isFinite(n) ? d : Math.round(Math.min(b, Math.max(a, n)) * 100) / 100; };
const one = (v, list, d) => list.includes(v) ? v : d;
const str = (v, max, lines) => typeof v === 'string' ? v.replace(lines ? /[\u0000-\u0009\u000B-\u001F\u007F]/g : /[\u0000-\u001F\u007F]/g, '').slice(0, max) : '';
const id = (v, seen) => { let x = typeof v === 'string' && ID.test(v) ? v : uid(); while (seen.has(x)) x = uid(); seen.add(x); return x; };
/** A colour: #rrggbb, #rrggbbaa, or @0…@4 (a place in the palette, so a new palette recolours the whole invitation). '' = none. */
export const color = (v, d = '') => typeof v === 'string' && (/^@[0-4]$/.test(v) || /^#([0-9a-f]{6}|[0-9a-f]{8})$/i.test(v)) ? v.toLowerCase() : v === '' ? '' : d;
/** A fill: a colour, or a gradient { k:'l'|'r', a:angle, s:[[colour, place], …] }. */
export function fill(v, d = '') {
  if (v && typeof v === 'object' && Array.isArray(v.s)) {
    const s = v.s.slice(0, 5).map(x => Array.isArray(x) ? [color(x[0]), num(x[1], 0, 100, 0)] : null).filter(x => x && x[0]);
    return s.length > 1 ? { k: one(v.k, ['l', 'r'], 'l'), a: num(v.a, 0, 360, 180), s } : s[0]?.[0] ?? d;
  }
  return color(v, d);
}
export function safeUrl(v) { if (typeof v !== 'string' || v.length > 500) return ''; try { const u = new URL(v.trim()); return u.protocol === 'https:' && !u.username && u.hostname.includes('.') ? u.href : ''; } catch { return ''; } }
/** A YouTube or Vimeo link → what the player needs. Anything else opens in a new tab. */
export function videoOf(v) {
  const u = safeUrl(v); if (!u) return null; const x = new URL(u), host = x.hostname.replace(/^(www|m)\./, '');
  const yt = host === 'youtu.be' ? x.pathname.slice(1) : host === 'youtube.com' ? x.searchParams.get('v') || /^\/(?:shorts|embed|live)\/([\w-]+)/.exec(x.pathname)?.[1] : null;
  if (yt && /^[\w-]{6,20}$/.test(yt)) return { src: `https://www.youtube-nocookie.com/embed/${yt}`, name: 'YouTube' };
  const vm = host === 'vimeo.com' ? /^\/(\d{5,12})/.exec(x.pathname)?.[1] : null;
  return vm ? { src: `https://player.vimeo.com/video/${vm}?dnt=1`, name: 'Vimeo' } : { href: u, name: host };
}

function motion(a) {
  if (!a || typeof a !== 'object') return undefined;
  const o = { i: one(a.i, FX, 'none'), d: num(a.d, .2, 4, .9), l: num(a.l, 0, 6, 0), p: one(a.p, LOOPS, 'none'), s: num(a.s, .2, 2, 1) };
  return o.i === 'none' && o.p === 'none' ? undefined : o;
}
function shadow(s) { return s && typeof s === 'object' ? { x: num(s.x, -40, 40, 0), y: num(s.y, -40, 40, 4), b: num(s.b, 0, 80, 12), c: color(s.c, '#00000040') || '#00000040' } : undefined; }

function cleanObj(o, seen, refs) {
  if (!o || typeof o !== 'object' || !['text', 'art', 'img', 'shape', 'btn'].includes(o.t)) return null;
  const b = { id: id(o.id, seen), t: o.t, x: num(o.x, -600, 990, 95), y: num(o.y, -600, 4000, 40), w: num(o.w, 4, 1200, 200), h: num(o.h, 1, 2400, 60) };
  const put = (k, v, none) => { if (v !== undefined && v !== none && v !== '') b[k] = v; };
  put('r', num(o.r, -360, 360, 0), 0); put('o', num(o.o, 0, 1, 1), 1); if (o.lock === true) b.lock = true; if (o.hide === true) b.hide = true;
  if (typeof o.g === 'string' && ID.test(o.g)) b.g = o.g; if (o.b === true) b.b = true; if (o.lk === true) b.lk = true; if (o.fx === true) b.fx = true; if (o.fy === true) b.fy = true;
  put('n', str(o.n, 40)); put('a', motion(o.a)); put('mix', one(o.mix, BLEND, 'normal'), 'normal'); put('sh', shadow(o.sh));
  const border = () => { put('bw', num(o.bw, 0, 40, 0), 0); put('bc', color(o.bc)); put('bs', one(o.bs, DASHES, 'solid'), 'solid'); };
  if (o.t === 'text' || o.t === 'btn') {
    b.s = str(o.s, LIMIT.text, true); b.f = FONT[o.f] || ['h', 'b'].includes(o.f) ? o.f : 'b'; b.z = num(o.z, 6, 220, 18); b.wt = num(o.wt, 100, 900, 400); b.c = color(o.c, '@2') || '@2';
    put('ls', num(o.ls, -.2, 1, 0), 0); put('lh', num(o.lh, .7, 3, 1.3), 1.3); put('al', one(o.al, ['left', 'center', 'right'], 'center'), 'center');
    if (o.it === true) b.it = true; if (o.up === true) b.up = true; if (o.ud === true) b.ud = true; put('ol', num(o.ol, 0, 8, 0), 0); put('oc', color(o.oc));
    put('gl', fill(o.gl)); if (Object.hasOwn(BINDS, o.bind)) b.bind = o.bind; put('tag', one(o.tag, ['h1', 'h2', 'p'], 'p'), 'p');
  }
  if (o.t === 'btn') { put('fl', fill(o.fl, '@3')); put('rad', num(o.rad, 0, 200, 99)); border(); b.act = Object.hasOwn(ACTS, o.act) ? o.act : 'rsvp'; if (['link', 'map'].includes(b.act)) put('url', safeUrl(o.url)); if (['call', 'wa'].includes(b.act)) put('tel', str(o.tel, 20).replace(/[^\d+ -]/g, '')); }
  if (o.t === 'art') { if (!isArt(o.src)) return null; b.src = o.src; put('c', fill(o.c)); }
  if (o.t === 'img') { if (!isMedia(o.src)) return null; b.src = o.src; refs?.add(o.src); b.m = one(o.m, MASKS, 'rect'); put('rad', num(o.rad, 0, 200, 0), 0); border(); put('cx', num(o.cx, 0, 100, 50), 50); put('cy', num(o.cy, 0, 100, 50), 50); put('cz', num(o.cz, 1, 5, 1), 1); put('alt', str(o.alt, 140)); }
  if (o.t === 'shape') { b.m = one(o.m, SHAPES, 'rect'); put('fl', fill(o.fl)); put('rad', num(o.rad, 0, 200, 0), 0); border(); }
  return b;
}
function cleanBg(g, refs) {
  if (!g || typeof g !== 'object') return {};
  const b = {}, f = fill(g.f); if (f) b.f = f;
  if (g.p && typeof g.p === 'object' && /^[a-z0-9-]{2,24}$/.test(g.p.id || '')) b.p = { id: g.p.id, c: color(g.p.c, '@3') || '@3', s: num(g.p.s, 10, 400, 80), o: num(g.p.o, 0, 1, .25) };
  if (g.t && typeof g.t === 'object' && /^[a-z0-9-]{2,24}$/.test(g.t.id || '')) b.t = { id: g.t.id, o: num(g.t.o, 0, 1, 1), s: num(g.t.s, 60, 800, 390), m: one(g.t.m, BLEND, 'normal') };
  if (g.i && typeof g.i === 'object' && (isMedia(g.i.src) || isArt(g.i.src))) { b.i = { src: g.i.src, x: num(g.i.x, 0, 100, 50), y: num(g.i.y, 0, 100, 50), z: num(g.i.z, .2, 4, 1), o: num(g.i.o, 0, 1, 1), fit: one(g.i.fit, ['cover', 'contain', 'repeat'], 'cover'), mv: one(g.i.mv, BGMOVE, 'none') }; if (isMedia(g.i.src)) refs?.add(g.i.src); }
  const ov = fill(g.ov); if (ov) { b.ov = ov; b.oo = num(g.oo, 0, 1, .4); }
  if (EDGES.includes(g.e) && g.e !== 'none') b.e = g.e; if (g.lk === true) b.lk = true;
  return b;
}
export const PALETTE = ['#fbf6ec', '#ffffff', '#3a2c2a', '#8d233d', '#b78a42'];   // page · card · ink · main · accent

/** Rebuild a document from what was sent. Unknown keys disappear, numbers are limited, only library art and own photos are accepted. */
export function cleanDoc(raw, out) {
  const d = raw && typeof raw === 'object' ? raw : {}, seen = new Set(), refs = out?.imageRefs, ones = new Set(); let total = 0;
  const secs = (Array.isArray(d.secs) ? d.secs : []).slice(0, LIMIT.secs).map(s => {
    if (!s || typeof s !== 'object') return null;
    let k = Object.hasOwn(KINDS, s.k) ? s.k : 'free'; if (KINDS[k].one) { if (ones.has(k)) k = 'free'; else ones.add(k); }
    const st = s.st && typeof s.st === 'object' ? s.st : {}, look = {};
    for (const x in LOOKS) if (LOOKS[x].includes(st[x])) look[x] = st[x];
    for (const x of ['ink', 'main', 'on', 'card', 'title', 'line']) { const c = color(st[x]); if (c) look[x] = c; }
    for (const x of ['fh', 'fb']) if (FONT[st[x]]) look[x] = st[x];
    if (st.rad !== undefined) look.rad = num(st.rad, 0, 60, 14); if (st.z !== undefined) look.z = num(st.z, .7, 1.5, 1); if (st.nohead === true) look.nohead = true;
    const r = { id: id(s.id, seen), k, n: str(s.n, 40) || KINDS[k].name, h: num(s.h, 60, 3000, KINDS[k].h), bg: cleanBg(s.bg, refs), objs: [] };
    if (KINDS[k].block) { r.y = num(s.y, 0, 2000, 48); r.pb = num(s.pb, 0, 2000, 48); r.st = look; }
    if (s.hide === true) r.hide = true; const a = motion(s.a); if (a) r.a = a;
    if (k === 'function' && typeof s.ev === 'string' && ID.test(s.ev)) r.ev = s.ev;
    if (k === 'video') { const u = safeUrl(s.link); if (u) r.link = u; }
    for (const o of (Array.isArray(s.objs) ? s.objs : []).slice(0, LIMIT.objs)) { if (total >= LIMIT.total) break; const c = cleanObj(o, seen, refs); if (c) { r.objs.push(c); total++; } }
    return r;
  }).filter(Boolean);
  const pal = PALETTE.map((c, i) => { const v = color(d.pal?.[i]); return v && v[0] === '#' ? v.slice(0, 7) : c; });
  const op = d.open && typeof d.open === 'object' ? d.open : {}, am = d.amb && typeof d.amb === 'object' ? d.amb : {}, fo = d.fonts && typeof d.fonts === 'object' ? d.fonts : {};
  return {
    v: DOC_V, occ: str(d.occ, 24).replace(/[^a-z0-9-]/g, '') || 'other', ...(d.gp === true ? { gp: true } : {}), pal, fonts: { h: FONT[fo.h] ? fo.h : 'cormorant', b: FONT[fo.b] ? fo.b : 'manrope' },
    ...(typeof d.look === 'string' && /^[a-z0-9-]{2,24}$/.test(d.look) ? { look: d.look } : {}),
    saved: (Array.isArray(d.saved) ? d.saved : []).map(c => color(c)).filter(c => c && c[0] === '#').slice(0, 24),
    open: { t: one(op.t, OPENS, 'none'), c: color(op.c, '@3') || '@3', c2: color(op.c2, '@4') || '@4', s: str(op.s, 40), m: str(op.m, 8), x: one(op.x, PAPERS, 'plain'), e: one(op.e, EMBLEMS, 'letters'), sh: one(op.sh, SEALS, 'poured') },
    amb: { t: one(am.t, AMBIENT, 'none'), n: num(am.n, .3, 2, 1), c: color(am.c) },
    secs
  };
}

/** What guests can reply to, and what the rest of NYOTLY reads, follows the page: a functional part that is not on the page is off. */
export function syncContent(content) {
  const doc = content?.studio?.doc; if (!doc) return content;
  const on = new Set(doc.secs.filter(s => !s.hide).map(s => KINDS[s.k]?.block).filter(Boolean));
  for (const k of ['countdown', 'events', 'venue', 'family', 'couple', 'story', 'gallery', 'info', 'stay', 'contacts', 'faq', 'rsvp', 'closing']) if (content[k]) content[k].show = on.has(k);
  return content;
}
export const newSection = (k = 'free', more = {}) => cleanDoc({ secs: [{ k, ...more }] }).secs[0];
export const blankDoc = (occ, more = {}) => cleanDoc({ occ, pal: ['#ffffff', '#ffffff', '#2b2426', '#8d233d', '#b78a42'], secs: [{ k: 'free', n: 'Section 1', h: 720 }], ...more });

/** Colours, for contrast help. */
export const hexOf = (c, pal) => { const v = c?.[0] === '@' ? pal[+c[1]] : c; return typeof v === 'string' && v[0] === '#' ? v : null; };
const lum = h => { const [r, g, b] = [1, 3, 5].map(i => { const v = parseInt(h.slice(i, i + 2), 16) / 255; return v <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * g + .0722 * b; };
export const contrast = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
