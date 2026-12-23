// NYOTLY Studio — ready looks: colours, lettering, artwork around the first page and paper, put on the owner's own words.
// A look never touches words, photos or anything the owner added. What it brings is marked lk, so the next look can take it away again.
import { cleanDoc, KINDS, uid } from './model.js';
import { PAIRS, PALETTES, sectionPreset } from './ideas.js';

const A = '/engine/studio/art/', G = '/library/royal-mirror-garden/', M = '/library/mithila-wedding/', X = G + 'extras/rmg-x';
const src = s => s.startsWith('/') ? s : `${A}${s}.svg`, fade = (l = 0, p = 'none', s = .6) => ({ i: 'fade', d: 1.3, l, p, s });
/* artwork: [picture, x, y, w, h, more]; y counts from the bottom when more.b is set */
const tall = (id, c = '@4') => H => { const h = H - 28, w = Math.min(362, h / 2); return [[id, 195 - w / 2, 14, w, h, { c, a: fade() }]]; };

/* id, name, for, palette, lettering, first page (paper t, pattern p, colour f), artwork, clear space [top, bottom], in the air, parts */
export const READY = [
  { id: 'rajwada', n: 'Rajwada', o: 'wedding', pal: 'Ivory & antique gold', pair: 'Royal', bg: { t: ['paper-ivory', 1] }, art: [[X + '39-toran-jasmine-v1.webp', 15, -6, 360, 184, { a: fade() }], [X + '33-elephants-chhatri-v1.webp', 70, 6, 250, 186, { b: true, a: fade(.3) }]], room: [192, 200], amb: 'petals', st: { cards: 'panel', timer: 'classic' } },
  { id: 'phoolwari', n: 'Phoolwari', o: 'wedding baby', pal: 'Blush & rose', pair: 'Romantic', bg: { t: ['watercolour-blush', .6] }, art: [['corner-blush', -14, -14, 230, 230, { a: fade() }], ['corner-blush', 174, -14, 230, 230, { b: true, fx: true, fy: true, a: fade(.3) }]], room: [206, 178], amb: 'petals', st: { cards: 'plain', timer: 'minimal' } },
  { id: 'burgundy-raat', n: 'Burgundy Raat', o: 'wedding', pal: 'Burgundy night', pair: 'Classic', bg: { t: ['velvet-burgundy', .9] }, art: H => [...tall('frame-arch-scallop-tall')(H), ['lotus-pond-blush', 75, 34, 240, 82, { b: true, a: fade(.3) }]], room: [176, 126], wide: 280, amb: 'sparkle', st: { cards: 'ticket', timer: 'rings' } },
  { id: 'mithila', n: 'Mithila Aangan', o: 'wedding puja festivals', pal: 'Mithila red', pair: 'Editorial', bg: { t: ['paper-ivory', .7] }, art: [[M + 'borders-frames/mithila-corner-v1.webp', 0, 0, 178, 122, { fx: true, a: fade() }], [M + 'borders-frames/mithila-corner-v1.webp', 212, 0, 178, 122, { a: fade() }], [M + 'motifs/mithila-fish-pair-v1.webp', 95, 14, 200, 134, { b: true, a: fade(.3) }]], room: [132, 158], st: { cards: 'panel', timer: 'classic' } },
  { id: 'genda-subah', n: 'Genda Subah', o: 'wedding puja festivals', pal: 'Haldi yellow', pair: 'Royal', bg: { f: { k: 'l', a: 180, s: [['@1', 0], ['@0', 100]] } }, art: [[G + 'gate/rmg-048-toran-marigold-v1.webp', 0, -4, 390, 156, { a: fade() }], [G + 'florals/rmg-009-spray-marigold-v1.webp', 75, 0, 240, 158, { b: true, a: fade(.3) }]], room: [150, 160], amb: 'marigold', st: { cards: 'tag', timer: 'flip' } },
  { id: 'chandni', n: 'Chandni Mahal', o: 'wedding parties', pal: 'Midnight blue', pair: 'Classic', bg: { t: ['night-sky', .85] }, art: H => [...tall('frame-arch-mughal-tall')(H), [G + 'hero/rmg-018-lantern-01-v1.webp', 34, -10, 66, 134, { a: fade(.2, 'sway') }], [G + 'hero/rmg-018-lantern-01-v1.webp', 290, -10, 66, 134, { a: fade(.2, 'sway') }]], room: [186, 90], wide: 280, amb: 'lanterns', st: { cards: 'ticket', timer: 'minimal' } },
  { id: 'baagh', n: 'Baagh', o: 'wedding housewarming baby', pal: 'Sage garden', pair: 'Editorial', bg: { t: ['watercolour-sage', .6] }, art: [['corner-ivory', -16, -16, 210, 210, { a: fade() }], ['corner-ivory', 196, -16, 210, 210, { fx: true, a: fade(.1) }], ['swag-ivory', 5, 12, 380, 140, { b: true, a: fade(.3) }]], room: [168, 158], amb: 'leaves', st: { cards: 'plain', timer: 'minimal' } },
  { id: 'art-deco', n: 'Emerald Deco', o: 'wedding parties', pal: 'Emerald & gold', pair: 'Art deco', bg: { t: ['velvet-emerald', .8] }, art: tall('frame-deco-tall'), room: [90, 90], wide: 270, amb: 'sparkle', st: { cards: 'ticket', timer: 'flap' } },
  { id: 'neel', n: 'Neel', o: 'wedding baby corporate', pal: 'Dusty blue', pair: 'Classic', bg: { t: ['watercolour-blue', .55] }, art: [['corner-blue', 176, -16, 230, 230, { fx: true, a: fade() }], ['corner-blue', -16, -16, 230, 230, { b: true, fy: true, a: fade(.3) }]], room: [206, 178], st: { cards: 'plain', timer: 'classic' } },
  { id: 'mor', n: 'Mor Pankh', o: 'wedding festivals', pal: 'Nikah green', pair: 'Romantic', bg: { p: ['buti', '@4', .16, 70] }, art: H => [...tall('frame-arch-pointed-tall')(H), ['peacock-feathers', 85, 26, 220, 152, { b: true, a: fade(.3) }]], room: [168, 190], wide: 280, st: { cards: 'panel', timer: 'rings' } },
  { id: 'seedha', n: 'Black Tie', o: 'wedding corporate parties other', pal: ['#ffffff', '#f6f4f1', '#1b1a1a', '#1b1a1a', '#8a6420'], pair: 'Fashion', bg: {}, art: tall('frame-corners-tall', '@3'), room: [110, 110], st: { cards: 'list', timer: 'minimal' } },
  { id: 'mehendi-raat', n: 'Mehendi Raat', o: 'wedding', pal: 'Mehendi green', pair: 'Romantic', bg: { p: ['paisley', '@3', .12, 110] }, art: [['mango-toran', 0, 0, 390, 88, { a: fade(.1) }], ['mandala-half-2', 25, -8, 340, 172, { c: '@4', b: true, fy: true, a: fade(.3) }]], room: [116, 176], amb: 'leaves', st: { cards: 'tag', timer: 'classic' } },
  { id: 'diya-raat', n: 'Diyon Ki Raat', o: 'festivals puja', pal: 'Diwali glow', pair: 'Editorial', bg: { p: ['twinkle', '@4', .3, 120] }, art: [['mandala-half-1', 25, -6, 340, 172, { c: '@4', a: fade() }], [X + '21-diya-gold-v1.webp', 115, 22, 160, 147, { b: true, a: fade(.2, 'pulse') }]], room: [176, 180], amb: 'sparkle', st: { cards: 'ticket', timer: 'rings' } },
  { id: 'mandir', n: 'Mandir Subah', o: 'puja housewarming', pal: 'Saffron morning', pair: 'Royal', bg: { t: ['paper-ivory', .5] }, art: [[X + '40-bell-large-v1.webp', 26, -14, 62, 148, { a: fade(.1, 'sway') }], [X + '40-bell-large-v1.webp', 302, -14, 62, 148, { a: fade(.1, 'sway') }], ['mandala-half-5', 85, -6, 220, 111, { c: '@4', a: fade() }], ['lotus-pond-marigold', 25, 14, 340, 116, { b: true, a: fade(.3) }]], room: [142, 142], amb: 'marigold', st: { cards: 'panel', timer: 'classic' } },
  { id: 'gubbare', n: 'Balloon Party', o: 'birthday parties', pal: 'Birthday pop', pair: 'Party', bg: { p: ['confetti', '@3', .14, 150] }, art: [['bunting', 0, 0, 390, 78, { a: fade() }], ['balloons', -8, 44, 130, 162, { a: fade(.1, 'float') }], ['balloons', 268, 44, 130, 162, { fx: true, a: fade(.2, 'float') }], ['cake', 116, 16, 158, 167, { b: true, a: fade(.3) }]], room: [212, 192], amb: 'confetti', st: { cards: 'tag', timer: 'flip' } },
  { id: 'aasman', n: 'Balloon Sky', o: 'birthday baby education', pal: 'Balloon sky', pair: 'Friendly', bg: { t: ['soft-clouds', 1] }, art: [['stork', 22, 26, 104, 141, { a: fade(0, 'float') }], ['stork', 292, 64, 74, 100, { fx: true, a: fade(.2, 'float') }], ['arc-stack', 45, 0, 300, 162, { b: true, a: fade(.3) }]], room: [172, 172], amb: 'bubbles', st: { cards: 'tag', timer: 'flip' } },
  { id: 'lori', n: 'Moon & Stars', o: 'baby birthday', pal: 'Lavender hush', pair: 'Handmade', bg: { f: { k: 'l', a: 180, s: [['@1', 0], ['@0', 100]] } }, art: [['stars-string', 20, 0, 350, 175, { a: fade() }], ['moon-cloud', 105, 20, 180, 144, { b: true, a: fade(.3, 'float') }]], room: [176, 176], amb: 'sparkle', st: { cards: 'plain', timer: 'minimal' } },
  { id: 'teddy', n: 'Teddy & Peach', o: 'baby birthday', pal: 'Baby peach', pair: 'Friendly', bg: { p: ['hearts', '@4', .2, 90] }, art: H => [...tall('frame-round-tall')(H), ['swag-blush', 35, 24, 320, 118, { a: fade() }], ['teddy', 128, 32, 134, 152, { b: true, a: fade(.3) }]], room: [150, 194], wide: 290, amb: 'hearts', st: { cards: 'plain', timer: 'flip' } },
  { id: 'neon-party', n: 'Neon Evening', o: 'parties birthday', pal: 'Neon evening', pair: 'Fashion', bg: {}, art: [['geo-rays', 25, -170, 340, 340, { c: '@4', o: .5, a: fade() }], ['confetti', 0, -30, 390, 240, { b: true, a: fade(.3) }]], room: [170, 212], amb: 'confetti', st: { cards: 'ticket', timer: 'flap' } },
  { id: 'school', n: 'School Bright', o: 'education', pal: 'School bright', pair: 'Friendly', bg: { p: ['grid', '@3', .1, 60] }, art: [['bunting', 0, 0, 390, 78, { a: fade() }], ['grad-cap', 120, 84, 150, 100, { a: fade(.1, 'float') }], ['books', 112, 18, 166, 125, { b: true, a: fade(.3) }]], room: [194, 154], amb: 'confetti', st: { cards: 'list', timer: 'flip' } },
  { id: 'chalk', n: 'Chalkboard', o: 'education', pal: 'Chalkboard', pair: 'Handmade', bg: { p: ['ditsy', '@2', .1, 110] }, art: H => [...tall('frame-round-tall', '@2')(H), ['trophy', 135, 34, 120, 146, { b: true, a: fade(.3) }]], room: [90, 192], wide: 270, amb: 'sparkle', st: { cards: 'list', timer: 'minimal' } },
  { id: 'skyline', n: 'Skyline', o: 'corporate', pal: 'Office white', pair: 'Modern', bg: { p: ['dots', '@4', .14, 60] }, art: [['skyline', 0, 0, 390, 130, { c: '@3', b: true, a: fade() }], ['corner-line-2', 18, 18, 90, 90, { c: '@3' }], ['corner-line-2', 282, 18, 90, 90, { c: '@3', fx: true }]], room: [110, 146], st: { cards: 'list', timer: 'flap' } },
  { id: 'gala', n: 'Awards Night', o: 'corporate parties', pal: 'Graphite', pair: 'Art deco', bg: { t: ['marble-black', .55] }, art: H => [...tall('frame-deco-tall')(H), ['gold-splash', 0, -76, 390, 240, { o: .8, a: fade() }]], room: [150, 90], wide: 290, amb: 'sparkle', st: { cards: 'ticket', timer: 'flap' } },
  { id: 'naya-ghar', n: 'Naya Ghar', o: 'housewarming puja', pal: 'Terracotta', pair: 'Editorial', bg: { t: ['plaster', .6] }, art: [['mango-toran', 0, -2, 390, 88, { a: fade() }], ['kalash', 135, 92, 120, 170, { a: fade(.1) }], ['tulsi', 14, 12, 104, 130, { b: true, a: fade(.2) }], ['tulsi', 272, 12, 104, 130, { b: true, fx: true, a: fade(.2) }]], room: [270, 146], amb: 'leaves', st: { cards: 'panel', timer: 'classic' } },
  { id: 'pine', n: 'Winter Pine', o: 'christmas seasonal parties', pal: 'Christmas pine', pair: 'Classic', bg: { p: ['stars', '@4', .1, 100] }, art: H => [...tall('frame-leafy-tall', '@4')(H), ['corner-burgundy', -12, -12, 190, 190, { a: fade() }], ['corner-burgundy', 212, -12, 190, 190, { b: true, fx: true, fy: true, a: fade(.2) }]], room: [160, 160], amb: 'snow', st: { cards: 'plain', timer: 'rings' } }
];
export const LOOK = Object.fromEntries(READY.map(l => [l.id, l]));
/** The looks made for this celebration first, then the others. */
export const looksFor = occ => [...READY].sort((a, b) => b.o.split(' ').includes(occ) - a.o.split(' ').includes(occ));

const own = s => s.objs.filter(o => !o.lk);
/** The same invitation in another look: a new document. */
export function applyLook(doc, id, names = '') {
  const L = LOOK[id], d = structuredClone(doc), old = LOOK[d.look], pair = PAIRS.find(p => p[0] === L.pair), art = ([s, x, y, w, h, o]) => ({ id: uid(), t: 'art', src: src(s), x, y, w, h, lk: true, ...o });
  d.look = id; d.pal = Array.isArray(L.pal) ? [...L.pal] : [...PALETTES.find(p => p.n === L.pal).c]; d.fonts = { h: pair[1], b: pair[2] };
  if (d.amb.t === 'none' || d.amb.t === old?.amb) d.amb = { t: L.amb || 'none', n: 1, c: '' };
  const paper = b => ({ ...(b.f ? { f: b.f } : {}), ...(b.t ? { t: { id: b.t[0], o: b.t[1], s: 390, m: 'normal' } } : {}), ...(b.p ? { p: { id: b.p[0], c: b.p[1], o: b.p[2], s: b.p[3] } } : {}), lk: true });
  d.secs.forEach((s, i) => {
    s.objs = own(s); const free = s.bg?.lk || !(s.bg?.t || s.bg?.p || s.bg?.i || s.bg?.ov), edge = s.bg?.e ? { e: s.bg.e } : {};
    if (KINDS[s.k]?.block) { s.st ||= {}; for (const k in L.st) if (!s.st[k] || s.st[k] === old?.st[k]) s.st[k] = L.st[k]; }
    if (i) { if (s.bg?.lk) { const f = s.bg.f; s.bg = { ...(f ? { f } : {}), ...edge }; } return; }
    if (s.bg?.i?.src?.startsWith('media:') || KINDS[s.k]?.block) return;   // the owner's own picture is the design
    if (!s.objs.length) { const c = sectionPreset('cover', d.occ); s.objs = c.objs; s.h = c.h; if (s.n === 'Section 1') s.n = 'Cover'; }
    if (free) s.bg = { ...paper(L.bg), ...edge };
    // a long name must never be cut in the middle: its size follows its longest word and the width of the lettering
    const long = Math.max(1, ...names.split(/\s+/).map(w => [...w].length)), each = { cinzel: .74, limelight: .74, bodoni: .62, fredoka: .6 }[pair[1]] || .57;
    s.objs.forEach(o => { if (['names', 'nameA', 'nameB'].includes(o.bind) && o.f === 'h') o.z = Math.min(o.z, Math.max(22, Math.floor(Math.min(o.w, L.wide || 320) / (long * each))));  if (o.bind === 'date' && o.f === 'h' && pair[1] === 'limelight') o.z = Math.min(o.z, 19); });
    // the words move together into the clear space between the artwork
    const tops = s.objs.filter(o => !o.b), y0 = Math.min(...tops.map(o => o.y)), y1 = Math.max(...tops.map(o => o.y + o.h)), need = y1 - y0, [t, b] = L.room;
    s.h = Math.max(s.h, 720, Math.round(need + t + b)); if (tops.length) { const dy = Math.round(t + (s.h - t - b - need) / 2 - y0); tops.forEach(o => { o.y += dy; }); }
    s.objs = [...(typeof L.art === 'function' ? L.art(s.h) : L.art).map(art), ...s.objs];
  });
  return cleanDoc(d);
}
