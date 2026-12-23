// NYOTLY Studio — starting points: colour palettes, lettering pairs, text styles, section layouts and the four simple starting layouts.
// They are structure, not finished designs: plain headings and places for the owner's own words, all made of ordinary objects that can be changed.
import { cleanDoc, KINDS, newSection, uid } from './model.js';

/* page · card · ink · main · accent */
export const PALETTES = [
  ['Ivory & antique gold', ['#fbf6ec', '#ffffff', '#3a2c2a', '#8d233d', '#b78a42'], 'wedding puja housewarming'], ['Champagne', ['#f6ecdb', '#fffaf1', '#46382b', '#9a6b2f', '#c9a25c'], 'wedding parties'], ['Blush & rose', ['#fbeeea', '#ffffff', '#4a2f33', '#b0566a', '#d3a49a'], 'wedding baby'], ['Sage garden', ['#f3f5ec', '#ffffff', '#2f3b30', '#5c7355', '#b79a5b'], 'wedding housewarming baby'],
  ['Burgundy night', ['#4a0f20', '#5e1a2d', '#fff3e2', '#e4c98e', '#c99a48'], 'wedding'], ['Emerald & gold', ['#0f3a2e', '#184c3d', '#f8f1e0', '#e4c98e', '#c99a48'], 'wedding parties'], ['Midnight blue', ['#141c3a', '#1f2950', '#f4efe2', '#e8cd92', '#9fb4dd'], 'wedding parties corporate'], ['Dusty blue', ['#eef3f7', '#ffffff', '#27384a', '#4d6f91', '#bfa574'], 'wedding baby corporate'],
  ['Haldi yellow', ['#fff6d9', '#fffdf4', '#4a3210', '#b0641a', '#e2a32b'], 'wedding puja festivals'], ['Mehendi green', ['#f1f3dc', '#fdfdf3', '#33401d', '#5d7426', '#c08a2d'], 'wedding'], ['Mithila red', ['#fff4e4', '#fffaf2', '#3d1c12', '#b3261e', '#d9962a'], 'wedding puja festivals'], ['Saffron morning', ['#fff1dc', '#fffaf1', '#4b2411', '#b84a12', '#dc9628'], 'puja festivals housewarming'],
  ['Temple stone', ['#f1eadf', '#fbf7f0', '#3b332b', '#7d4a2d', '#b48a56'], 'puja housewarming'], ['Diwali glow', ['#2a1238', '#3c1c4e', '#fff0d8', '#f4b942', '#e2773b'], 'festivals parties'], ['Nikah green', ['#f4f3e8', '#ffffff', '#1f3a33', '#1f6b58', '#b99448'], 'wedding festivals'],
  ['Birthday pop', ['#fff7ee', '#ffffff', '#2c2447', '#d43d6b', '#f0a828'], 'birthday parties'], ['Balloon sky', ['#e9f5fb', '#ffffff', '#1f3a52', '#2276a8', '#f08a3c'], 'birthday baby education'], ['Candy', ['#fdeaf3', '#ffffff', '#472240', '#a83b86', '#ff9f6b'], 'birthday baby'], ['Jungle party', ['#eef6e4', '#ffffff', '#22391f', '#3e7d35', '#e88b2f'], 'birthday'], ['Neon evening', ['#17112b', '#251c43', '#f6f0ff', '#ff6fae', '#58d6e8'], 'birthday parties entertainment'],
  ['Baby peach', ['#fff3ea', '#ffffff', '#54382f', '#b5633f', '#e9b48c'], 'baby'], ['Lavender hush', ['#f4effa', '#ffffff', '#3a2f4d', '#7454a3', '#c8a9dd'], 'baby birthday'], ['School bright', ['#fffbea', '#ffffff', '#1f2f55', '#1f5fb0', '#f0a51f'], 'education'], ['Chalkboard', ['#23382f', '#2d463b', '#f6f4e8', '#f4d35e', '#8fc7a9'], 'education'],
  ['Office white', ['#f7f8fa', '#ffffff', '#1c2430', '#1e4f8a', '#8a97a8'], 'corporate'], ['Graphite', ['#1b1e24', '#282c35', '#f2f3f5', '#d7b26a', '#8b94a3'], 'corporate parties'], ['Terracotta', ['#fbf1ea', '#ffffff', '#3d2820', '#ad5130', '#d29a62'], 'housewarming corporate'], ['Christmas pine', ['#f7f3ea', '#ffffff', '#20342b', '#9e1f2d', '#2f6b4b'], 'christmas seasonal']
].map(([n, c, o]) => ({ n, c, o: o.split(' ') }));
export const PAIRS = [['Classic', 'cormorant', 'manrope'], ['Royal', 'cinzel', 'cormorant'], ['Romantic', 'greatvibes', 'cormorant'], ['Editorial', 'playfair', 'jost'], ['Calligraphy', 'pinyon', 'ebgaramond'], ['Modern', 'marcellus', 'jost'], ['Fashion', 'bodoni', 'montserrat'], ['Art deco', 'limelight', 'josefin'], ['Friendly', 'fredoka', 'nunito'], ['Party', 'baloo', 'poppins'], ['Handmade', 'caveat', 'nunito'], ['Office', 'fraunces', 'manrope'], ['हिन्दी · शुभ', 'rozha', 'hind'], ['हिन्दी · Classic', 'tirohindi', 'mukta'], ['বাংলা', 'tirobangla', 'notobengali'], ['தமிழ்', 'tirotamil', 'notatamil'], ['ગુજરાતી', 'notogujarati', 'notogujarati'], ['اردو', 'nastaliq', 'nastaliq']];
export const TEXTS = [
  ['Names', { s: 'Your names', f: 'h', z: 46, lh: 1.08, c: '@3', bind: 'names', tag: 'h1' }], ['Big heading', { s: 'Big heading', f: 'h', z: 34, lh: 1.12, c: '@3', tag: 'h2' }], ['Heading', { s: 'Heading', f: 'h', z: 24, lh: 1.2, c: '@2', tag: 'h2' }], ['Small capitals', { s: 'Together with their families', f: 'b', z: 12.5, wt: 600, ls: .18, up: true, lh: 1.6, c: '@3' }],
  ['Paragraph', { s: 'Write your message here', f: 'b', z: 16, lh: 1.6, c: '@2' }], ['Date', { s: 'Your date', f: 'h', z: 22, c: '@2', bind: 'date' }], ['City', { s: 'Your city', f: 'b', z: 16, wt: 500, c: '@2', bind: 'city' }], ['Script line', { s: 'You are invited', f: 'greatvibes', z: 38, lh: 1.15, c: '@4' }], ['शुभ आरंभ', { s: '॥ श्री गणेशाय नमः ॥', f: 'tirohindi', z: 22, c: '@3' }]
];
export const text = (y, o) => ({ id: uid(), t: 'text', x: 35, y, w: 320, h: Math.round((o.z || 16) * (o.lh || 1.3)), ...o });
const art = (id, x, y, w, h, o = {}) => ({ id: uid(), t: 'art', src: `/engine/studio/art/${id}.svg`, x, y, w, h, ...o });
const cap = (y, s, o) => text(y, { s, f: 'b', z: 12.5, wt: 600, ls: .16, up: true, lh: 1.6, c: '@3', ...o }), line = y => art('divider-1', 95, y, 200, 20, { c: '@4' });
const up = l => ({ i: 'up', d: .9, l, p: 'none', s: .6 }), WED = o => o === 'wedding';

/** A new section, laid out simply. `plain`: only the section itself (blank canvas). */
export function sectionPreset(k, occ = 'other', more = {}) {
  const w = WED(occ), o = {
    cover: () => ({ h: 720, objs: [cap(150, w ? 'Together with their families' : 'You are invited to celebrate', { a: up(.1) }), text(214, { s: 'Your names', bind: 'names', f: 'h', z: w ? 50 : 46, lh: 1.08, h: w ? 162 : 100, c: '@3', tag: 'h1', a: up(.3) }), line(w ? 400 : 350), text(w ? 444 : 394, { s: 'Your date', bind: 'date', f: 'h', z: 22, c: '@2', a: up(.5) }), text(w ? 482 : 432, { s: 'Your time', bind: 'time', f: 'b', z: 16, c: '@2' }), text(w ? 508 : 458, { s: 'Your city', bind: 'city', f: 'b', z: 16, c: '@2' })] }),
    message: () => ({ h: 340, objs: [text(56, { s: w ? 'With joy in our hearts' : 'Come, celebrate with us', f: 'h', z: 30, lh: 1.15, c: '@3', tag: 'h2', a: up(0) }), text(116, { s: w ? 'We invite you to join us and bless us as we begin our new life together.' : 'We would be so happy to have you with us on this special day.', f: 'b', z: 16.5, lh: 1.65, h: 90, c: '@2', a: up(.15) }), line(268)] }),
    free: () => ({ h: 420 })
  }[k]?.() || {};
  return newSection(k, { ...o, ...more });
}
const S = (k, occ, more) => sectionPreset(k, occ, more), CARD = { bg: { f: '@1' } }, SIDE = { st: { cards: 'photo' } };
/** The simple starting layouts: structure only, in the owner's palette. */
export const LAYOUTS = [
  { id: 'classic', name: 'Classic', text: 'Cover, message, countdown, functions, venue, RSVP', make: o => [S('cover', o), S('message', o, CARD), S('countdown', o), S('events', o, { ...CARD, ...SIDE }), S('venue', o), S('rsvp', o, CARD), S('closing', o)] },
  { id: 'photo', name: 'Photo story', text: 'A place for your photos, story, gallery, RSVP', make: o => [S('cover', o), S(WED(o) ? 'couple' : 'message', o, CARD), S('story', o), S('gallery', o, CARD), S('events', o, SIDE), S('venue', o, CARD), S('rsvp', o), S('closing', o, CARD)] },
  { id: 'functions', name: 'Many functions', text: 'Hosts, every function, travel, dress code, RSVP', make: o => [S('cover', o), S('family', o, CARD), S('events', o, SIDE), S('venue', o, CARD), S('info', o), S('stay', o, CARD), S('contacts', o), S('rsvp', o, CARD), S('closing', o)] },
  { id: 'short', name: 'Short & simple', text: 'One cover, the venue and an RSVP', make: o => [S('cover', o), S('venue', o, CARD), S('rsvp', o)] }
];
export const palettesFor = occ => [...PALETTES].sort((a, b) => b.o.includes(occ) - a.o.includes(occ));
/** A new document. how: 'blank' (truly empty), a layout id, or 'image' (the owner's own picture as the first page). */
export function startDoc(how, occ, image) {
  const pal = palettesFor(occ)[0].c, fonts = { birthday: ['fredoka', 'nunito'], baby: ['fraunces', 'nunito'], education: ['fredoka', 'nunito'], corporate: ['marcellus', 'manrope'], parties: ['playfair', 'jost'] }[occ] || ['cormorant', 'manrope'], base = { occ, fonts: { h: fonts[0], b: fonts[1] } };
  if (how === 'blank') return cleanDoc({ ...base, pal: ['#ffffff', '#ffffff', '#2b2426', '#8d233d', '#b78a42'], secs: [{ k: 'free', n: 'Section 1', h: 720 }] });
  if (how === 'image') return cleanDoc({ ...base, pal, secs: [{ k: 'cover', n: 'Cover', h: Math.round(Math.min(1400, Math.max(320, 390 * (image?.r || 1.78)))), bg: image ? { f: '@0', i: { src: image.ref, fit: 'cover', x: 50, y: 50, z: 1, o: 1 } } : {} }] });
  return cleanDoc({ ...base, pal, secs: (LAYOUTS.find(l => l.id === how) || LAYOUTS[0]).make(occ) });
}
/** Functions people usually have, offered as one-tap choices. */
export const FUNCTIONS = { wedding: ['Roka', 'Engagement', 'Haldi', 'Mehendi', 'Sangeet', 'Wedding Ceremony', 'Reception'], birthday: ['Party', 'Cake cutting', 'Dinner', 'Games'], puja: ['Sthapana', 'Puja', 'Aarti', 'Prasad'], festivals: ['Puja', 'Celebration', 'Dinner'], housewarming: ['Griha Pravesh', 'Havan', 'Lunch'], baby: ['Ceremony', 'Lunch', 'Games'], corporate: ['Registration', 'Keynote', 'Panel', 'Networking dinner'], education: ['Welcome', 'Performances', 'Prize giving'], other: ['Ceremony', 'Lunch', 'Dinner', 'Party'] };
export { KINDS };
