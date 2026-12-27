// Rajwada · राजवाड़ा — a complete wedding website, entered through an envelope.
// Opening: ivory light and drifting gold; a tall ivory envelope with four gold-bordered flaps under a gold wax seal with the
// couple's initials. Touch the seal: it splits, the four flaps open in 3D one after another, the invitation lifts out and
// fills the screen, and becomes the website.
// Page: five wings behind a bottom bar (Home · Events · Families · Gallery · More), each with its own art direction.
// Everything is built from the couple's content with textContent; empty parts hide themselves. The engine's RSVP form and the
// guest extras (wishes, guest photos) are moved in, never copied, so they keep talking to the real backend.
import { h, img, longDate, timeOf, fmtDate, safeLink, calendarLinks } from '../../render.js';
import { ownOpening, svg, loop } from '../../openings/shell.js';

const clean = n => String(n || '').trim();
const plain = n => clean(n).replace(/^(smt|shri|sri|dr|mr|mrs|ms)\.?\s+/i, '');
const initials = names => names.map(n => [...plain(n)][0] || '').filter(Boolean);
const monogramOf = content => clean(content?.closing?.monogram) || initials([content?.cover?.partnerA, content?.cover?.partnerB]).join(' & ');
const pad2 = n => String(n).padStart(2, '0');
const at = (d, t) => d ? new Date(`${d}T${/^\d{2}:\d{2}$/.test(t || '') ? t : '12:00'}:00+05:30`) : null;
const tel = p => String(p || '').replace(/[^\d+]/g, '');
const wa = p => { const d = String(p || '').replace(/\D/g, ''); return d.length === 10 ? '91' + d : d; };
const mapsQ = (...p) => encodeURIComponent(p.filter(Boolean).join(', '));
const ext = { target: '_blank', rel: 'noopener noreferrer' };

/* ───── drawn ornament (only lines and shapes; never a face) ───── */
const G = '#C5A15B';
const LOTUS = `<path d="M12 18c-3-2-4-5.5 0-11 4 5.5 3 9 0 11z"/><path d="M12 18c-3.5 0-6.5-2-7.5-5.5 3.5 0 6 1.6 7.5 5.5zM12 18c3.5 0 6.5-2 7.5-5.5-3.5 0-6 1.6-7.5 5.5z"/><path d="M7 20.5h10"/>`;
const IC = {
  home: '<path d="M4 20.5V11a8 8 0 0 1 16 0v9.5"/><path d="M9 20.5v-6a3 3 0 0 1 6 0v6"/><path d="M12 3v-.5M3 20.5h18"/>',
  wheel: '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="2.5"/><path d="M12 3.5v6M12 14.5v6M3.5 12h6M14.5 12h6M6 6l4.2 4.2M13.8 13.8 18 18M18 6l-4.2 4.2M10.2 13.8 6 18"/>',
  family: '<circle cx="8" cy="7.5" r="2.6"/><circle cx="16" cy="7.5" r="2.6"/><path d="M3.5 19c0-3.3 2-5.5 4.5-5.5s4 1.6 4 3.5c0-1.9 1.5-3.5 4-3.5s4.5 2.2 4.5 5.5"/>',
  frame: '<rect x="4" y="6" width="16" height="14" rx="1"/><path d="M8 6l4-3.5L16 6"/><path d="M4 16.5l4.5-4 3.5 3 3-2.5 5 4"/><circle cx="15.5" cy="10" r="1.3"/>',
  more: LOTUS,
  heart: '<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.3a4.3 4.3 0 0 1 7.5 2.5C19.5 15.4 12 20 12 20z"/>',
  book: '<path d="M5 4.5h11a2 2 0 0 1 2 2V20H7a2 2 0 0 1-2-2z"/><path d="M5 18a2 2 0 0 1 2-2h11"/><path d="M9 8h6M9 11h4"/>',
  pin: '<path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
  letter: '<rect x="3.5" y="6" width="17" height="12.5" rx="1.2"/><path d="m4 7 8 6.2L20 7"/>',
  live: '<circle cx="12" cy="12" r="2.4"/><path d="M7.8 7.8a6 6 0 0 0 0 8.4M16.2 7.8a6 6 0 0 1 0 8.4M5 5a10 10 0 0 0 0 14M19 5a10 10 0 0 1 0 14"/>',
  quill: '<path d="M19.5 4.5c-6 .5-10.5 5-11.5 11L6.5 19.5"/><path d="M8.5 13.5c3 0 6-1.5 8-4.5"/><path d="M5 20.5h6"/>',
  phone: '<path d="M5 4.5h3.5l1.5 4-2 1.3a11 11 0 0 0 6.2 6.2l1.3-2 4 1.5V19a1.5 1.5 0 0 1-1.6 1.5C10.4 20 4 13.6 3.5 6.1A1.5 1.5 0 0 1 5 4.5z"/>',
  chat: '<path d="M4 19.5l1.4-4A7.5 7.5 0 1 1 8.6 18.5z"/><path d="M9 10.5h6M9 13.5h4"/>',
  question: '<circle cx="12" cy="12" r="8.5"/><path d="M9.6 9.5a2.5 2.5 0 0 1 4.8.9c0 1.7-2.4 2-2.4 3.6"/><circle cx="12" cy="17" r=".6" fill="currentColor"/>',
  star: '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.8z"/>',
  clock: '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3 2"/>',
  dress: '<path d="M9 3.5h6l-1 4 4 12.5H6l4-12.5z"/><path d="M10 7.5h4"/>',
  car: '<path d="M4 16.5V12l2-4.5h12l2 4.5v4.5"/><path d="M4 12h16"/><circle cx="7.5" cy="16.5" r="1.8"/><circle cx="16.5" cy="16.5" r="1.8"/>',
  bed: '<path d="M3.5 18V7M3.5 14h17v4M20.5 14v-2.5a2.5 2.5 0 0 0-2.5-2.5h-7v5"/><circle cx="7" cy="11" r="1.8"/>',
  plane: '<path d="M3.5 13.5l17-6-3 12-5-4-3 3v-4.5z"/><path d="M9.5 14l8-5.5"/>',
  food: '<circle cx="12.5" cy="12" r="5.5"/><path d="M3.5 4.5v5a1.5 1.5 0 0 0 3 0v-5M5 9.5v10"/><path d="M20.5 4.5c-1.5 0-2.5 2-2.5 5h2.5v10"/>',
  gift: '<rect x="4" y="9" width="16" height="11" rx="1"/><path d="M4 13h16M12 9v11"/><path d="M12 9c-1.5-3.5-5-4-5-1.5S10.5 9 12 9zM12 9c1.5-3.5 5-4 5-1.5S13.5 9 12 9z"/>',
  hand: '<path d="M8 20v-5.5L5.8 11.4a1.3 1.3 0 0 1 2.1-1.5l1.1 1.3V5a1.2 1.2 0 0 1 2.4 0v5V4.2a1.2 1.2 0 0 1 2.4 0V10V5a1.2 1.2 0 0 1 2.4 0v8c0 3.9-2.2 7-6 7z"/>',
  roots: '<path d="M12 20.5V10"/><path d="M12 12c0-3.4-2.4-5.6-6-5.6 0 3.4 2.4 5.6 6 5.6z"/><path d="M12 10c0-3.4 2.4-5.6 6-5.6 0 3.4-2.4 5.6-6 5.6z"/><path d="M8 20.5h8"/>',
  path: '<path d="M5 20c0-5 4-6 7-8s6-3 6-8"/><circle cx="5" cy="20" r="1.4"/><path d="M15.5 4H18v2.5"/>',
  globe: '<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c2.4 2.2 3.5 5 3.5 8s-1.1 5.8-3.5 8c-2.4-2.2-3.5-5-3.5-8S9.6 4 12 4z"/>',
  key: '<circle cx="8" cy="15" r="3.5"/><path d="M10.5 12.5 19 4M16 7l2 2M14 9l1.5 1.5"/>',
  left: '<path d="M15 5l-7 7 7 7"/>', right: '<path d="M9 5l7 7-7 7"/>', close: '<path d="M6 6l12 12M18 6 6 18"/>', back: '<path d="M19 12H5M11 6l-6 6 6 6"/>', up: '<path d="M12 19V5M6 11l6-6 6 6"/>',
  camera: '<path d="M4 8h3.5l1.5-2.5h6L16.5 8H20v11H4z"/><circle cx="12" cy="13.5" r="3.5"/>',
  // celebrations
  rings: '<circle cx="9" cy="13" r="5.2"/><circle cx="15" cy="13" r="5.2"/><path d="M10.4 5.2 12 3.5l1.6 1.7L12 7z"/>',
  haldi: '<path d="M4 12h16c-.5 4-3.8 7-8 7s-7.5-3-8-7z"/><path d="M8.5 12c.4-2 1.8-3.2 3.5-3.2s3.1 1.2 3.5 3.2"/><path d="M12 3.5c1 1.2 1.5 2.1 1.5 2.8a1.5 1.5 0 0 1-3 0c0-.7.5-1.6 1.5-2.8z"/>',
  mehendi: '<path d="M8.2 20.5v-6L6 11.4a1.3 1.3 0 0 1 2.1-1.5l1 1.2V5.2a1.2 1.2 0 0 1 2.4 0V10V4.2a1.2 1.2 0 0 1 2.4 0V10V5.2a1.2 1.2 0 0 1 2.4 0v6V8.4a1.2 1.2 0 0 1 2.4 0V14c0 3.6-2.5 6.5-6 6.5z"/><circle cx="13.2" cy="15" r="1.4"/>',
  music: '<path d="M9 17.5V6l10-2v11.5"/><circle cx="6.7" cy="17.5" r="2.3"/><circle cx="16.7" cy="15.5" r="2.3"/><path d="M9 9.5l10-2"/>',
  dhol: '<ellipse cx="12" cy="7.5" rx="7" ry="2.6"/><path d="M5 7.5v8.5c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V7.5"/><path d="M5.5 9.5 18.5 16M18.5 9.5 5.5 16"/>',
  garland: '<path d="M5 4c0 8.5 3.2 13.5 7 13.5S19 12.5 19 4"/><circle cx="6.3" cy="9.5" r="1.3"/><circle cx="8.6" cy="13.8" r="1.3"/><circle cx="12" cy="15.6" r="1.3"/><circle cx="15.4" cy="13.8" r="1.3"/><circle cx="17.7" cy="9.5" r="1.3"/><path d="M12 17.5v3"/>',
  fire: '<path d="M5 17h14l-1.6 3.5H6.6z"/><path d="M12 4c2.5 2.6 3.8 4.8 3.8 7a3.8 3.8 0 0 1-7.6 0c0-1.4.6-2.6 1.6-3.6.3 1.4 1 2.1 1.8 2.3C11.3 8 11.4 6 12 4z"/>',
  doli: '<path d="M3 9h18"/><path d="M6.5 9 8 6h8l1.5 3"/><rect x="7" y="9" width="10" height="7" rx="1"/><path d="M12 9v7M9 16l-1 3.5M15 16l1 3.5"/>',
  glasses: '<path d="M6.5 4h5l-.5 5a2 2 0 0 1-4 0z"/><path d="M9 11v7M7 18h4"/><path d="M13 6h5l-.5 5a2 2 0 0 1-4 0z"/><path d="M15.5 13v6M13.5 19h4"/>',
  lotus: LOTUS
};
const icon = (k, cls = 'rw-ic') => svg(`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${IC[k] || LOTUS}</svg>`, cls);
const EV = [[/roka|tilak|sagai|mangni|engage|ring/i, 'rings'], [/haldi|pithi|ubtan/i, 'haldi'], [/mehendi|mehndi|henna/i, 'mehendi'], [/sangeet|music|cocktail|dance/i, 'music'], [/baraat|barat/i, 'dhol'],
  [/jaimala|varmala|jaymala|garland/i, 'garland'], [/phera|vivah|wedding|shaadi|shadi|lagan|mandap|saat/i, 'fire'], [/vidaai|vidai|bidai|doli/i, 'doli'], [/reception|party|walima/i, 'glasses'], [/dinner|lunch|bhoj|feast/i, 'food']];
const evIcon = n => (EV.find(([re]) => re.test(n)) || [0, 'lotus'])[1];
const TONE = { rings: '#A3304F', haldi: '#B07A0A', mehendi: '#55713A', music: '#6A2C78', dhol: '#B5541C', garland: '#74182B', fire: '#74182B', doli: '#A9566F', glasses: '#2D3A64', food: '#7A4A1E', lotus: '#74182B' };

/** a palace skyline in gold lines: domes, chhatris and arches (the owner's palace art replaces it) */
const palaceSVG = () => svg(`<svg class="rw-palace-line" viewBox="0 0 600 220" preserveAspectRatio="xMidYMax meet" aria-hidden="true" focusable="false"><g fill="none" stroke="${G}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">
  <path d="M0 214h600"/><path d="M40 214V120h70v94M60 120c0-18 8-28 15-32 7 4 15 14 15 32M75 88v-10"/><path d="M490 214V120h70v94M510 120c0-18 8-28 15-32 7 4 15 14 15 32M525 88v-10"/>
  <path d="M110 214V140h380v74"/><path d="M110 140h380M120 132h360"/>
  <path d="M230 140V96h140v44M230 96c0-38 30-62 70-70 40 8 70 32 70 70"/><path d="M300 26V10M296 14h8"/><path d="M246 96c0-26 22-46 54-52 32 6 54 26 54 52"/>
  ${[150, 190, 410, 450].map(x => `<path d="M${x - 14} 140v-22h28v22M${x - 14} 118c0-10 6-16 14-19 8 3 14 9 14 19M${x} 99v-6"/>`).join('')}
  ${[130, 170, 210, 390, 430, 470].map(x => `<path d="M${x - 11} 214v-34c0-8 5-14 11-16 6 2 11 8 11 16v34"/>`).join('')}
  <path d="M270 214v-48c0-16 13-28 30-32 17 4 30 16 30 32v48"/><path d="M280 214v-44c0-12 9-21 20-24 11 3 20 12 20 24v44"/>
  ${[60, 75, 90, 510, 525, 540].map(x => `<path d="M${x - 5} 150v-10a5 5 0 0 1 10 0v10z"/><path d="M${x - 5} 185v-10a5 5 0 0 1 10 0v10z"/>`).join('')}
</g></svg>`);
/** a toran: marigold strands with mango leaves (the owner's toran art replaces it) */
const toranSVG = () => svg(`<svg class="rw-toran-line" viewBox="0 0 400 60" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M0 4h400" stroke="${G}" stroke-width="1.2"/>
  ${Array.from({ length: 11 }, (_, i) => { const x = 18 + i * 36.4; return `<path d="M${x} 4q-6 14 0 26q6-12 0-26z" fill="#7C8B4E" opacity=".9"/><g fill="#E39B2D">${[10, 17, 24].map(y => `<circle cx="${x}" cy="${y + (i % 2 ? 6 : 0)}" r="3.2"/>`).join('')}</g><circle cx="${x}" cy="${36 + (i % 2 ? 6 : 0)}" r="2.2" fill="${G}"/>`; }).join('')}
  ${Array.from({ length: 10 }, (_, i) => { const x = 36 + i * 36.4; return `<path d="M${x - 18} 4Q${x} 22 ${x + 18} 4" fill="none" stroke="#D9802A" stroke-width="2.2" stroke-dasharray="1 3.2" stroke-linecap="round"/>`; }).join('')}</svg>`);
/** a lotus vine for the corners (the owner's floral art replaces it) */
const vineSVG = cls => svg(`<svg class="${cls}" viewBox="0 0 120 260" aria-hidden="true" focusable="false"><g fill="none" stroke="${G}" stroke-width="1.2" stroke-linecap="round">
  <path d="M8 258C10 190 40 150 30 96S60 30 96 8"/><path d="M26 180c-16-6-22-18-20-30 12 4 20 14 20 30zM34 128c14-8 28-6 36 2-10 8-24 8-36-2zM44 64c-4-14 2-26 12-32 4 12-2 24-12 32z"/>
  <path d="M96 8c-4 8-14 12-22 10 4-8 12-12 22-10z"/></g><g fill="${G}" opacity=".85"><circle cx="30" cy="96" r="2.4"/><circle cx="56" cy="40" r="2"/><circle cx="18" cy="210" r="2"/></g>
  <g transform="translate(16 74) scale(1.15)" fill="none" stroke="#B9475E" stroke-width="1.2">${LOTUS}</g></svg>`);
/** an arched window frame */
const archSVG = cls => svg(`<svg class="${cls}" viewBox="0 0 200 260" preserveAspectRatio="none" aria-hidden="true" focusable="false"><g fill="none" stroke="${G}" vector-effect="non-scaling-stroke">
  <path d="M6 256V96C6 46 50 12 100 4c50 8 94 42 94 92v160Z" stroke-width="1.6" vector-effect="non-scaling-stroke"/><path d="M14 256V98c0-44 40-76 86-84 46 8 86 40 86 84v158" stroke-width=".8" opacity=".7" vector-effect="non-scaling-stroke"/></g></svg>`);
/** a small mandala used for medallions and the chakra hub */
const mandala = (n, cls) => svg(`<svg class="${cls}" viewBox="-100 -100 200 200" aria-hidden="true" focusable="false"><g fill="none" stroke="${G}" stroke-width="1.1">
  <circle r="96"/><circle r="88" stroke-dasharray="2 4"/><circle r="40"/><circle r="22"/>
  ${Array.from({ length: n }, (_, i) => `<path transform="rotate(${i * 360 / n})" d="M0 -40C10 -58 10 -72 0 -86C-10 -72 -10 -58 0 -40z"/>`).join('')}
  ${Array.from({ length: n * 2 }, (_, i) => `<circle transform="rotate(${i * 180 / n})" cx="0" cy="-30" r="2.2" fill="${G}"/>`).join('')}</g></svg>`);

/* ═════════════════════ opening ═════════════════════ */
export const opening = args => ownOpening(args, 'rw', s => {
  const cover = args.content?.cover || {}, art = args.config.rajwada?.art || {}, monoTxt = monogramOf(args.content);
  const defs = svg(`<svg class="rw-defs" width="0" height="0" aria-hidden="true" focusable="false"><defs>
    <linearGradient id="rw-paper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FBF7EE"/><stop offset=".55" stop-color="#F3EAD7"/><stop offset="1" stop-color="#E9DCC0"/></linearGradient>
    <linearGradient id="rw-paper2" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#F7F0E2"/><stop offset="1" stop-color="#ECE0C6"/></linearGradient>
    <pattern id="rw-lining" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#74182B"/><path d="M7 2l2 5-2 5-2-5z" fill="#A6343F" opacity=".55"/><circle cx="0" cy="0" r="1.1" fill="${G}"/><circle cx="14" cy="14" r="1.1" fill="${G}"/></pattern></defs></svg>`);
  // a flap: a paper face (gold border, an engraved lotus near its point) and a maroon lining behind it
  const face = (pts, inner, tip, fill) => `<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" focusable="false"><polygon points="${pts}" fill="url(#${fill})"/><polygon points="${pts}" fill="none" stroke="${G}" stroke-width="1.6" vector-effect="non-scaling-stroke"/><polygon points="${inner}" fill="none" stroke="${G}" stroke-width=".7" opacity=".75" vector-effect="non-scaling-stroke"/>${tip}</svg>`;
  const lining = pts => `<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" focusable="false"><polygon points="${pts}" fill="url(#rw-lining)"/><polygon points="${pts}" fill="none" stroke="${G}" stroke-width="1.4" vector-effect="non-scaling-stroke"/></svg>`;
  const F = {
    t: ['0,0 100,0 50,56', '7,3 93,3 50,50', 'rw-paper'], b: ['0,100 50,44 100,100', '8,97 50,51 92,97', 'rw-paper2'],
    l: ['0,0 56,50 0,100', '3,8 48,50 3,92', 'rw-paper2'], r: ['100,0 44,50 100,100', '97,8 52,50 97,92', 'rw-paper2'] };
  const flap = k => { const [p, q, f] = F[k]; const tip = k === 'b' ? `<g transform="translate(50 66) scale(.28 .2)"><g transform="translate(-12 -12)" fill="none" stroke="${G}" stroke-width="2.4">${LOTUS}</g></g>` : '';
    // the lining is drawn mirrored, because the back face is turned over before the flap turns
    const mir = p.split(' ').map(xy => { const [x, y] = xy.split(',').map(Number); return k === 't' || k === 'b' ? `${x},${100 - y}` : `${100 - x},${y}`; }).join(' ');
    return h('div', { class: `rw-flap rw-flap-${k}` }, svg(face(p, q, tip, f), 'rw-fl-front'), svg(lining(mir), 'rw-fl-back')); };
  const cardWords = h('div', { class: 'rw-card-words' });
  const card = h('div', { class: 'rw-card' }, h('i', { class: 'rw-card-frame' }), art.ganesha ? h('img', { class: 'rw-card-ganesha', src: art.ganesha, alt: '', decoding: 'async' }) : null, cardWords);
  const half = side => h('i', { class: `rw-seal-half rw-seal-${side}` }, h('b', { class: 'rw-seal-mono', text: monoTxt }));
  const seal = h('button', { type: 'button', class: 'rw-seal', 'aria-label': args.config.opening.prompt || 'Open your invitation' }, half('l'), half('r'), h('i', { class: 'rw-seal-shine' }));
  const env = h('div', { class: 'rw-env' }, h('div', { class: 'rw-env-3d' },
    h('i', { class: 'rw-env-back' }), card, flap('l'), flap('r'), flap('b'), flap('t'),
    art.envelope ? h('img', { class: 'rw-env-art', src: art.envelope, alt: '', decoding: 'async' }) : null, seal), h('i', { class: 'rw-env-shadow' }));
  const kick = h('div', { class: 'rw-kick' }, h('span', { lang: 'hi', text: 'शुभ विवाह' }), h('b', { text: 'Open your invitation' }), h('small', { text: 'Tap the gold seal' }));
  const sky = h('div', { class: 'rw-sky' }, h('i', { class: 'rw-sky-jaali' }), h('i', { class: 'rw-sky-glow' }),
    art.floralL ? h('img', { class: 'rw-sky-fl rw-sky-fl-l', src: art.floralL, alt: '', decoding: 'async' }) : vineSVG('rw-sky-fl rw-sky-fl-l'),
    art.floralR ? h('img', { class: 'rw-sky-fl rw-sky-fl-r', src: art.floralR, alt: '', decoding: 'async' }) : vineSVG('rw-sky-fl rw-sky-fl-r'));
  const cv = h('canvas', { class: 'rw-dust', 'aria-hidden': 'true' }), flood = h('i', { class: 'rw-flood' });
  s.stage.append(defs, sky, cv, kick, env, flood);
  const words = () => {   // the names only appear once the guest has touched the seal
    if (cardWords.childElementCount) return; const who = s.names, d = at(cover.date, cover.time);
    cardWords.append(h('p', { class: 'rw-cw-k', lang: 'hi', text: '॥ शुभ विवाह ॥' }), h('p', { class: 'rw-cw-h', text: cover.heading || 'Two souls. One beautiful journey.' }),
      h('p', { class: 'rw-cw-n' }, h('span', { text: who[0] || '' }), who[1] ? h('i', { text: '&' }) : null, who[1] ? h('span', { text: who[1] }) : null),
      d ? h('p', { class: 'rw-cw-d', text: fmtDate(d, { day: 'numeric', month: 'long', year: 'numeric' }) }) : null, cover.city ? h('p', { class: 'rw-cw-c', text: cover.city }) : null);
  };
  if (s.still) {   // less motion: the same tap opens it, the card simply appears
    let opened = false; const calm = () => { if (opened) return; opened = true; s.begin(); words(); s.set('is-open'); s.set('is-flaps'); s.set('is-rise'); s.after(1400, () => s.finish(300)); };
    seal.addEventListener('click', e => { e.stopPropagation(); calm(); }); s.stage.addEventListener('click', calm); return { auto: calm }; }

  // drifting gold: soft points, capped pixel ratio, stops with the opening
  const c = cv.getContext('2d'); let W = 0, H = 0, burst = 0; const motes = [], dpr = Math.min(2, devicePixelRatio || 1);
  const size = () => { W = s.stage.clientWidth; H = s.stage.clientHeight; cv.width = W * dpr; cv.height = H * dpr; cv.style.width = W + 'px'; cv.style.height = H + 'px'; c.setTransform(dpr, 0, 0, dpr, 0, 0); };
  size(); addEventListener('resize', size); s.onEnd(() => removeEventListener('resize', size));
  const mote = (x, y, fast) => ({ x: x ?? Math.random() * W, y: y ?? Math.random() * H, r: .7 + Math.random() * 1.8, vx: (Math.random() - .5) * (fast ? .45 : .05), vy: fast ? -(.12 + Math.random() * .5) : -(.015 + Math.random() * .05), p: Math.random() * 6.3, life: fast ? 1 : 0 });
  for (let i = 0; i < Math.min(60, Math.round(W * H / 10000)); i++) motes.push(mote());
  let tx = 0, ty = 0, rx = 0, ry = 0;
  loop(s, (dt, t) => {
    c.clearRect(0, 0, W, H);
    for (let i = motes.length - 1; i >= 0; i--) { const m = motes[i]; m.x += m.vx * dt; m.y += m.vy * dt; if (m.life) { m.life -= dt / 2400; if (m.life <= 0) { motes.splice(i, 1); continue; } } if (m.y < -10) { m.y = H + 10; m.x = Math.random() * W; }
      const a = (m.life || 1) * (.3 + .45 * Math.sin(t / 900 + m.p) ** 2); const g = c.createRadialGradient(m.x, m.y, 0, m.x, m.y, m.r * 4); g.addColorStop(0, `rgba(214,170,80,${a.toFixed(3)})`); g.addColorStop(1, 'rgba(197,161,91,0)'); c.fillStyle = g; c.beginPath(); c.arc(m.x, m.y, m.r * 4, 0, 6.2832); c.fill(); }
    if (burst > 0) { burst--; const r = seal.getBoundingClientRect(), o = s.stage.getBoundingClientRect(); for (let k = 0; k < 3; k++) motes.push(mote(r.left - o.left + r.width * Math.random(), r.top - o.top + r.height * .5, true)); }
    rx += (tx - rx) * Math.min(1, dt / 240); ry += (ty - ry) * Math.min(1, dt / 240); env.style.setProperty('--rx', `${rx.toFixed(2)}deg`); env.style.setProperty('--ry', `${ry.toFixed(2)}deg`);
  });
  // the envelope leans toward the finger (or the phone's tilt, where the browser gives it without asking)
  s.stage.addEventListener('pointermove', e => { const r = s.stage.getBoundingClientRect(); ty = ((e.clientX - r.left) / r.width - .5) * 14; tx = -((e.clientY - r.top) / r.height - .5) * 10; });
  const tilt = e => { if (e.gamma == null) return; ty = Math.max(-9, Math.min(9, e.gamma / 4)); tx = Math.max(-7, Math.min(7, (e.beta - 45) / 6)); };
  addEventListener('deviceorientation', tilt); s.onEnd(() => removeEventListener('deviceorientation', tilt));

  let done = false;
  const open = () => {
    if (done) return; done = true; s.begin(); words(); s.set('is-open'); navigator.vibrate?.(10); tx = ty = 0;
    s.after(60, () => { s.set('is-crack'); burst = 16; });
    s.after(480, () => s.set('is-top'));       // the top flap turns back on its maroon lining
    s.after(1050, () => s.set('is-sides'));    // the side flaps open outward
    s.after(1400, () => s.set('is-bottom'));   // the bottom flap falls open
    s.after(1850, () => s.set('is-rise'));     // the invitation lifts out
    s.after(3200, () => s.set('is-zoom'));     // and fills the screen
    s.after(3900, () => s.leave(700));
  };
  seal.addEventListener('click', e => { e.stopPropagation(); open(); });
  s.stage.addEventListener('click', () => { if (!done) { s.begin(); seal.classList.add('is-nudge'); s.prompt('Tap the gold seal'); setTimeout(() => seal.classList.remove('is-nudge'), 700); } });
  return { auto: open };
});

/* ═════════════════════ the website ═════════════════════ */
const PAGES = [['home', 'Home', 'home'], ['events', 'Events', 'wheel'], ['families', 'Families', 'family'], ['gallery', 'Gallery', 'frame'], ['more', 'More', 'more']];

export function page(root, { config, content, image, cleanups, still }) {
  const doc = root.ownerDocument, win = doc.defaultView || window, art = config.rajwada?.art || {};
  const cover = content.cover || {}, A = clean(cover.partnerA), B = clean(cover.partnerB), monoTxt = monogramOf(content);
  const isLive = /^\/i\//.test(win.location.pathname);
  const sec = k => root.querySelector(`.sec[data-section="${k}"]`);
  const on = k => content[k] && content[k].show !== false;
  const realPhoto = ref => typeof ref === 'string' && ref.startsWith('media:') ? image(ref) : null;   // painted sample scenes never stand in for people
  const pic = (src, cls, alt = '') => src ? h('img', { class: cls, src, alt, loading: 'lazy', decoding: 'async' }) : null;
  const reveal = (el, cls = 'is-in') => { if (!el) return; if (still || !('IntersectionObserver' in win)) { el.classList.add(cls); return; }
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { el.classList.add(cls); io.unobserve(el); } }), { rootMargin: '0px 0px -12% 0px' }); io.observe(el); cleanups.push(() => io.disconnect()); };

  // what the engine built that keeps working as it is: the RSVP form, the closing (sharing), the guest greeting and the guest extras
  const rsvpSec = sec('rsvp'), closingSec = sec('closing'), customSec = sec('custom'), greet = root.querySelector('.guest-greet'), demoBadge = root.querySelector('.demo-badge');
  const keep = new Set([rsvpSec, closingSec, customSec].filter(Boolean));
  root.querySelectorAll(':scope > .sec').forEach(s => { if (!keep.has(s)) s.remove(); });
  keep.forEach(s => s.classList.add('in'));
  root.classList.add('rw-on');

  /* ── the shell: pages + bottom bar ── */
  const pages = {}, main = h('main', { class: 'rw-pages' });
  const mk = (k, title, { sub } = {}) => { const head = h('h1', { class: 'rw-ph-t', tabindex: '-1', text: title });
    const p = h('section', { class: `rw-page rw-p-${k}${sub ? ' rw-sub' : ''}`, 'data-page': k, 'aria-label': title, hidden: true },
      sub ? h('a', { class: 'rw-back', href: '#rw-more' }, icon('back'), h('span', { text: 'More' })) : null); p._head = head; pages[k] = p; main.append(p); return p; };
  const pageHead = (p, eyebrow, title, line) => { p._head.textContent = title; p.append(h('header', { class: 'rw-ph' }, h('p', { class: 'rw-eyebrow', text: eyebrow }), p._head, line ? h('p', { class: 'rw-ph-l', text: line }) : null, h('i', { class: 'rw-hl', 'aria-hidden': 'true' }))); };
  const nav = h('nav', { class: 'rw-nav', 'aria-label': 'Wedding website' }, PAGES.map(([k, label, ic]) => h('a', { class: 'rw-nav-a', href: `#rw-${k}`, 'data-k': k }, icon(ic), h('span', { text: label }))));
  const top = h('header', { class: 'rw-top' }, h('a', { class: 'rw-top-mono', href: '#rw-home', 'aria-label': 'Home' }, h('span', { text: monoTxt })), h('p', { class: 'rw-top-n', text: [A, B].filter(Boolean).join(' & ') }));
  const app = h('div', { class: 'rw-app' }, top, main, nav);
  root.append(app); if (demoBadge) top.append(demoBadge);

  /* ═════ HOME ═════ */
  const home = mk('home', 'Home'); home._head.className = 'rw-sr';
  const d0 = at(cover.date, cover.time), gal = (on('gallery') && content.gallery.items) || [];
  const couplePhoto = realPhoto((gal.find(g => /forever|together|engage/i.test(g.album || '')) || {}).photo) || realPhoto((gal[0] || {}).photo);
  const coupleArt = art.couple ? h('img', { class: 'rw-hero-couple', src: art.couple, alt: [A, B].filter(Boolean).join(' and '), decoding: 'async', fetchpriority: 'high' })
    : couplePhoto ? h('figure', { class: 'rw-hero-photo' }, archSVG('rw-hero-photo-arch'), img(couplePhoto, '(min-width: 800px) 360px, 62vw', 'rw-hero-photo-img', [A, B].filter(Boolean).join(' and ')))
      : h('div', { class: 'rw-hero-medal', 'aria-hidden': 'true' }, mandala(16, 'rw-hero-mandala'), h('b', { text: monoTxt }));
  const hero = h('div', { class: 'rw-hero' },
    h('div', { class: 'rw-hero-bg', 'aria-hidden': 'true' }, h('i', { class: 'rw-sky-jaali' }), h('i', { class: 'rw-hero-sun' }),
      art.palace ? h('img', { class: 'rw-hero-palace', src: art.palace, alt: '', decoding: 'async' }) : palaceSVG(),
      art.toran ? h('img', { class: 'rw-hero-toran', src: art.toran, alt: '', decoding: 'async' }) : toranSVG(),
      art.floralL ? h('img', { class: 'rw-hero-fl rw-hero-fl-l', src: art.floralL, alt: '', decoding: 'async' }) : vineSVG('rw-hero-fl rw-hero-fl-l'),
      art.floralR ? h('img', { class: 'rw-hero-fl rw-hero-fl-r', src: art.floralR, alt: '', decoding: 'async' }) : vineSVG('rw-hero-fl rw-hero-fl-r'),
      h('i', { class: 'rw-hero-petals' }, Array.from({ length: 9 }, (_, i) => h('b', { style: `--x:${8 + i * 10.5}%;--d:${(i * 1.3) % 7}s;--s:${.7 + (i % 3) * .2}` })))),
    h('div', { class: 'rw-hero-in' },
      greet ? greet : null,
      art.ganesha ? h('img', { class: 'rw-hero-ganesha', src: art.ganesha, alt: 'Shri Ganesh', decoding: 'async' }) : (content.invite?.blessing ? h('p', { class: 'rw-hero-bless', lang: 'hi', text: content.invite.blessing }) : null),
      h('div', { class: 'rw-hero-stage' }, coupleArt),
      h('p', { class: 'rw-hero-k', text: cover.heading || 'Two souls. One beautiful journey.' }),
      h('h2', { class: 'rw-hero-n' }, h('span', { class: 'rw-hn-a', text: A }), B ? h('i', { text: '&' }) : null, B ? h('span', { class: 'rw-hn-b', text: B }) : null),
      cover.message ? h('p', { class: 'rw-hero-m', text: cover.message }) : null,
      h('p', { class: 'rw-hero-d' }, d0 ? h('time', { datetime: cover.date, text: longDate(d0) }) : null, cover.city ? h('span', { text: cover.city }) : null),
      h('div', { class: 'rw-hero-acts' }, rsvpSec ? h('a', { class: 'rw-btn rw-btn-m', href: '#rw-rsvp' }, 'RSVP') : null, h('a', { class: 'rw-btn rw-btn-l', href: '#rw-events' }, 'The celebrations'))));
  home.append(hero);
  // welcome: the invitation, on a scroll that unrolls
  const inv = on('invite') ? content.invite : null;
  if (inv && (inv.hosts || inv.request || inv.message || inv.verse)) {
    const scroll = h('div', { class: 'rw-scroll' }, h('i', { class: 'rw-roll rw-roll-t' }), h('div', { class: 'rw-scroll-p' },
      inv.blessing ? h('p', { class: 'rw-sc-b', lang: 'hi', text: inv.blessing }) : null, inv.verse ? h('p', { class: 'rw-sc-v', lang: 'sa', text: inv.verse }) : null,
      inv.greeting ? h('p', { class: 'rw-sc-g', text: inv.greeting }) : null, inv.hosts ? h('p', { class: 'rw-sc-h', text: inv.hosts }) : null, inv.request ? h('p', { class: 'rw-sc-r', text: inv.request }) : null,
      h('p', { class: 'rw-sc-n' }, h('span', { text: A }), B ? h('i', { text: inv.connector || '&' }) : null, B ? h('span', { text: B }) : null),
      inv.message ? h('p', { class: 'rw-sc-m', text: inv.message }) : null), h('i', { class: 'rw-roll rw-roll-b' }));
    const w = h('div', { class: 'rw-band rw-welcome' }, h('p', { class: 'rw-eyebrow', text: 'With the blessings of our families' }), scroll); home.append(w); reveal(w);
  }
  // countdown: four palace windows
  if (d0 && on('countdown')) {
    const cells = ['Days', 'Hours', 'Minutes', 'Seconds'].map(l => { const v = h('b', { text: '00' }); return { v, el: h('div', { class: 'rw-cd-w' }, archSVG('rw-cd-arch'), v, h('small', { text: l })) }; });
    const msg = h('p', { class: 'rw-cd-done', hidden: true }), row = h('div', { class: 'rw-cd-row', role: 'timer', 'aria-live': 'off' }, cells.map(c => c.el));
    const cd = h('div', { class: 'rw-band rw-cd' }, h('p', { class: 'rw-eyebrow', text: 'The countdown' }), h('h2', { class: 'rw-h2', text: content.countdown?.title || 'Until we say forever' }), row, msg,
      calendarLinks({ title: `Wedding of ${[A, B].filter(Boolean).join(' & ')}`, start: d0, location: [content.venue?.name, content.venue?.address].filter(Boolean).join(', ') }));
    home.append(cd); reveal(cd);
    const tick = () => { const ms = d0 - Date.now();
      if (ms <= 0) { row.hidden = true; msg.hidden = false; const days = Math.floor(-ms / 864e5); msg.textContent = days < 2 ? 'The celebration has begun. Thank you for being with us.' : `Married on ${longDate(d0)}. Thank you for your blessings.`; return false; }
      const s = Math.floor(ms / 1000); [Math.floor(s / 86400), Math.floor(s / 3600) % 24, Math.floor(s / 60) % 60, s % 60].forEach((n, i) => { const t = i ? pad2(n) : String(n).padStart(2, '0'); if (cells[i].v.textContent !== t) { cells[i].v.textContent = t; if (!still) { cells[i].el.classList.remove('is-tick'); void cells[i].el.offsetWidth; cells[i].el.classList.add('is-tick'); } } }); return true; };
    if (tick()) { const id = setInterval(() => { if (!root.isConnected || !tick()) clearInterval(id); }, 1000); cleanups.push(() => clearInterval(id)); }
  }

  /* ═════ EVENTS: the chakra ═════ */
  const evs = ((on('events') && content.events.items) || []).map((e, i) => ({ ...e, i, at: at(e.date, e.start), end: e.end ? at(e.date, e.end) : null })).filter(e => e.name && e.at).sort((a, b) => a.at - b.at);
  if (evs.length) {
    const p = mk('events', 'Events'); pageHead(p, 'Our wedding celebrations', content.events.title || 'Our wedding celebrations', evs.length > 1 ? 'Turn the wheel, or tap a celebration' : '');
    // next up on Home
    const next = evs.find(e => (e.end || new Date(+e.at + 3 * 36e5)) > Date.now()) || evs[evs.length - 1];
    const nx = h('a', { class: 'rw-band rw-next', href: '#rw-events', style: `--ev:${TONE[evIcon(next.name)]}` }, h('span', { class: 'rw-next-ic' }, icon(evIcon(next.name))),
      h('span', { class: 'rw-next-t' }, h('small', { text: next.at > Date.now() ? 'Next celebration' : 'The celebrations' }), h('b', { text: next.name }), h('span', { text: `${fmtDate(next.at, { weekday: 'short', day: 'numeric', month: 'short' })} · ${timeOf(next.at)}` })), icon('right', 'rw-ic rw-next-go'));
    home.append(nx); reveal(nx);
    const N = evs.length, STEP = 360 / N;
    const ring = h('div', { class: 'rw-ch-ring' }), disc = h('div', { class: 'rw-ch-disc', 'aria-hidden': 'true' });
    const segs = svg(`<svg class="rw-ch-segs" viewBox="-110 -110 220 220" aria-hidden="true" focusable="false">${evs.map((e, i) => { const a0 = (i * STEP - STEP / 2 + 1.2 - 90) * Math.PI / 180, a1 = (i * STEP + STEP / 2 - 1.2 - 90) * Math.PI / 180, R = 104, r = 62, L = STEP > 180 ? 1 : 0;
      const p = [[R * Math.cos(a0), R * Math.sin(a0)], [R * Math.cos(a1), R * Math.sin(a1)], [r * Math.cos(a1), r * Math.sin(a1)], [r * Math.cos(a0), r * Math.sin(a0)]].map(x => x.map(v => v.toFixed(2)));
      return `<path class="rw-ch-seg" data-i="${i}" style="--ev:${TONE[evIcon(e.name)]}" d="M${p[0]}A${R} ${R} 0 ${L} 1 ${p[1]}L${p[2]}A${r} ${r} 0 ${L} 0 ${p[3]}Z"/>`; }).join('')}</svg>`);
    disc.append(segs, mandala(Math.max(8, N * 2), 'rw-ch-mandala'));
    const tabs = evs.map((e, i) => { const b = h('button', { type: 'button', role: 'tab', class: 'rw-ch-m', id: `rw-ev-t${i}`, 'aria-controls': 'rw-ev-detail', style: `--a:${i * STEP}deg;--ev:${TONE[evIcon(e.name)]}` },
      h('span', { class: 'rw-ch-coin' }, e.name.match(/baraat|barat/i) && art.baraat ? h('img', { src: art.baraat, alt: '', loading: 'lazy' }) : icon(evIcon(e.name))), h('b', { text: e.name }), h('small', { text: fmtDate(e.at, { day: 'numeric', month: 'short' }) }));
      ring.append(b); return b; });
    const stage = h('div', { class: `rw-chakra${N > 8 ? ' is-many' : ''}`, role: 'tablist', 'aria-label': 'Celebrations' }, disc, ring);
    const prev = h('button', { type: 'button', class: 'rw-round', 'aria-label': 'Previous celebration' }, icon('left')), nextB = h('button', { type: 'button', class: 'rw-round', 'aria-label': 'Next celebration' }, icon('right'));
    const count = h('span', { class: 'rw-ch-count' });
    const detail = h('article', { class: 'rw-ticket', id: 'rw-ev-detail', role: 'tabpanel', 'aria-live': 'polite' });
    p.append(h('div', { class: 'rw-ch-wrap' }, stage, h('div', { class: 'rw-ch-ctrl' }, prev, count, nextB)), detail);
    const list = h('ol', { class: 'rw-ev-list' }, evs.map((e, i) => h('li', {}, h('button', { type: 'button', style: `--ev:${TONE[evIcon(e.name)]}`, onclick: () => { select(i); stage.scrollIntoView({ behavior: still ? 'auto' : 'smooth', block: 'center' }); } },
      h('time', { datetime: e.date, text: fmtDate(e.at, { day: 'numeric', month: 'short' }) }), h('b', { text: e.name }), h('span', { text: timeOf(e.at) })))));
    p.append(h('div', { class: 'rw-ev-all' }, h('h2', { class: 'rw-h3', text: 'All celebrations at a glance' }), list));
    let cur = 0, turn = 0;
    const fill = e => { const ic = evIcon(e.name), venue = clean(e.venue), q = mapsQ(venue, venue === clean(content.venue?.name) ? content.venue?.address : '');
      const photo = realPhoto(e.photo);
      detail.style.setProperty('--ev', TONE[ic]);
      detail.replaceChildren(
        h('div', { class: 'rw-tk-date' }, h('b', { text: fmtDate(e.at, { day: 'numeric' }) }), h('span', { text: fmtDate(e.at, { month: 'long' }) }), h('small', { text: fmtDate(e.at, { weekday: 'long' }) })),
        h('div', { class: 'rw-tk-body' },
          h('p', { class: 'rw-tk-k', text: `Celebration ${pad2(e.idx + 1)} of ${pad2(N)}` }), h('h2', { class: 'rw-tk-n', text: e.name }),
          h('p', { class: 'rw-tk-row' }, icon('clock'), h('span', { text: e.end ? `${timeOf(e.at)} – ${timeOf(e.end)}` : timeOf(e.at) })),
          venue ? h('p', { class: 'rw-tk-row' }, icon('pin'), h('span', { text: venue })) : null,
          e.dressCode ? h('p', { class: 'rw-tk-row rw-tk-dress' }, icon('dress'), h('span', {}, h('small', { text: 'Dress code' }), h('b', { text: e.dressCode }))) : null,
          e.description ? h('p', { class: 'rw-tk-desc', text: e.description }) : null,
          photo ? img(photo, '(min-width: 800px) 420px, 86vw', 'rw-tk-photo', e.name) : null,
          h('div', { class: 'rw-tk-acts' },
            venue ? h('a', { class: 'rw-btn rw-btn-s', href: `https://www.google.com/maps/dir/?api=1&destination=${q}`, ...ext }, icon('pin'), 'Directions') : null,
            calendarLinks({ title: `${e.name} · ${[A, B].filter(Boolean).join(' & ')}`, start: e.at, end: e.end, location: venue }, true))),
        h('span', { class: 'rw-tk-wm', 'aria-hidden': 'true' }, icon(ic)));
      if (!still) { detail.classList.remove('is-swap'); void detail.offsetWidth; detail.classList.add('is-swap'); } };
    evs.forEach((e, i) => { e.idx = i; });
    const select = (k, focus) => { const n = ((k % N) + N) % N; turn += ((((n - cur) % N) + N + Math.floor(N / 2)) % N - Math.floor(N / 2)) * STEP; cur = n;
      stage.style.setProperty('--turn', `${-turn}deg`);
      tabs.forEach((t, j) => { const sel = j === n; t.setAttribute('aria-selected', String(sel)); t.tabIndex = sel ? 0 : -1; t.classList.toggle('on', sel); });
      segs.querySelectorAll('.rw-ch-seg').forEach((s2, j) => s2.classList.toggle('on', j === n));
      count.textContent = `${pad2(n + 1)} / ${pad2(N)}`; detail.setAttribute('aria-labelledby', tabs[n].id); fill(evs[n]); if (focus) tabs[n].focus({ preventScroll: true }); };
    tabs.forEach((t, i) => t.addEventListener('click', () => select(i)));
    segs.querySelectorAll('.rw-ch-seg').forEach((s2, i) => s2.addEventListener('click', () => select(i)));
    prev.addEventListener('click', () => select(cur - 1)); nextB.addEventListener('click', () => select(cur + 1));
    stage.addEventListener('keydown', e => { const m = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (m) { e.preventDefault(); select(cur + m, true); } else if (e.key === 'Home') { e.preventDefault(); select(0, true); } else if (e.key === 'End') { e.preventDefault(); select(N - 1, true); } });
    swipe(stage, d => select(cur + d));
    select(Math.max(0, evs.indexOf(next)));
    nx.addEventListener('click', () => select(evs.indexOf(next)));
  }

  /* ═════ FAMILIES: each side on its own revolving gallery, then together ═════ */
  const fam = on('family') ? content.family : null, members = (fam?.members || []).filter(m => m.name);
  if (fam && (members.length || fam.brideFamily || fam.groomFamily)) {
    const p = mk('families', 'Families'); pageHead(p, 'Meet our families', fam.title || 'Two families, one celebration', fam.intro);
    const sides = [['bride', fam.brideTitle || 'The bride’s family', fam.brideFamily, art.brideFamily, A], ['groom', fam.groomTitle || 'The groom’s family', fam.groomFamily, art.groomFamily, B]]
      .filter(([k, , line]) => line || members.some(m => m.side === k));
    const sheet = makeSheet(app);
    const switcher = h('div', { class: 'rw-fam-sw', role: 'tablist', 'aria-label': 'Families' });
    const panels = sides.map(([k, title, line, artSrc, who], si) => {
      const list = members.filter(m => m.side === k);
      const tab = h('button', { type: 'button', role: 'tab', class: 'rw-fam-tab', id: `rw-fam-t${si}`, 'aria-controls': `rw-fam-p${si}` }, h('small', { text: who ? `${who}’s side` : (k === 'bride' ? 'Bride’s side' : 'Groom’s side') }), h('b', { text: title }));
      switcher.append(tab);
      const intro = h('div', { class: 'rw-fam-intro' }, artSrc ? h('img', { class: 'rw-fam-art', src: artSrc, alt: title, loading: 'lazy', decoding: 'async' }) : h('div', { class: 'rw-fam-crest', 'aria-hidden': 'true' }, mandala(12, 'rw-fam-mandala'), h('b', { text: initials([who]).join('') || (k === 'bride' ? 'B' : 'G') })),
        h('h2', { class: 'rw-h2', text: title }), line ? h('p', { class: 'rw-fam-line', text: line }) : null);
      const panel = h('div', { class: 'rw-fam-p', id: `rw-fam-p${si}`, role: 'tabpanel', 'aria-labelledby': `rw-fam-t${si}`, hidden: true }, intro);
      if (list.length) panel.append(revolve(list, { realPhoto, sheet, still, side: k }));
      tab.addEventListener('click', () => pick(si));
      return { tab, panel };
    });
    const pick = i => panels.forEach((x, j) => { x.panel.hidden = j !== i; x.tab.setAttribute('aria-selected', String(j === i)); x.tab.tabIndex = j === i ? 0 : -1; if (j === i && !still) { x.panel.classList.remove('is-in'); void x.panel.offsetWidth; x.panel.classList.add('is-in'); } });
    switcher.addEventListener('keydown', e => { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { const j = (panels.findIndex(x => !x.panel.hidden) + 1) % panels.length; pick(j); panels[j].tab.focus(); } });
    if (panels.length > 1) p.append(switcher); panels.forEach(x => p.append(x.panel)); if (panels.length) pick(0);
    // together
    const both = members.filter(m => m.side === 'both');
    const tog = h('div', { class: 'rw-together' },
      art.bothFamilies ? h('img', { class: 'rw-tog-art', src: art.bothFamilies, alt: 'Both families together', loading: 'lazy', decoding: 'async' }) : null,
      h('div', { class: 'rw-tog-knot', 'aria-hidden': 'true' }, h('span', { class: 'rw-tog-a', text: initials([A]).join('') }), svg(`<svg viewBox="0 0 120 40"><path d="M4 20C30 4 44 36 60 20S90 4 116 20" fill="none" stroke="${G}" stroke-width="1.6" pathLength="1"/><circle cx="60" cy="20" r="5" fill="none" stroke="${G}" stroke-width="1.6"/></svg>`, 'rw-tog-thread'), h('span', { class: 'rw-tog-b', text: initials([B]).join('') })),
      h('p', { class: 'rw-tog-t', text: 'Two families. One beautiful bond.' }),
      fam.message && !/two families\.? one beautiful bond/i.test(fam.message) ? h('p', { class: 'rw-tog-m', text: fam.message }) : null,
      fam.hosts ? h('p', { class: 'rw-tog-m', text: `Hosted by ${fam.hosts}` }) : null,
      both.length ? h('ul', { class: 'rw-tog-list' }, both.map(m => h('li', {}, h('b', { text: m.name }), m.relation ? h('span', { text: m.relation }) : null))) : null);
    p.append(tog); reveal(tog);
  }

  /* ═════ GALLERY: an exhibition wall, then the celebration in real time ═════ */
  const photos = gal.map(g => ({ ...g, res: image(g.photo) })).filter(g => g.res);
  const gp = mk('gallery', 'Gallery'); let hasGallery = false;
  if (photos.length) {
    hasGallery = true; pageHead(gp, 'Our memories', content.gallery.title || 'Our memories', 'Swipe through the frames, tap one to see it whole');
    const albums = [...new Set(photos.map(x => clean(x.album)).filter(Boolean))];
    const lb = lightbox(app);
    const wall = h('div', { class: 'rw-wall', tabindex: '0', 'aria-label': 'Photographs' }), rail = h('div', { class: 'rw-wall-rail' });
    const draw = list => { rail.replaceChildren(...list.map((x, i) => h('figure', { class: 'rw-frame' }, h('i', { class: 'rw-frame-str', 'aria-hidden': 'true' }),
      h('button', { type: 'button', class: 'rw-frame-b', 'aria-label': `See photo ${i + 1} of ${list.length}${x.caption ? ': ' + x.caption : ''}`, onclick: () => lb.open(list, i) }, img(x.res, '(min-width: 800px) 300px, 64vw', 'rw-frame-img', x.caption || x.res.alt)),
      x.caption ? h('figcaption', { text: x.caption }) : null))); wall.scrollLeft = 0; flow(); };
    const chips = albums.length > 1 ? h('div', { class: 'rw-chips', role: 'group', 'aria-label': 'Albums' }, ['All', ...albums].map((a, i) => h('button', { type: 'button', class: 'rw-chip', 'aria-pressed': String(!i), onclick: e => {
      chips.querySelectorAll('.rw-chip').forEach(c => c.setAttribute('aria-pressed', String(c === e.currentTarget))); draw(i ? photos.filter(x => clean(x.album) === a) : photos); } }, a))) : null;
    // frames turn toward the middle like a coverflow and swing with the speed of the swipe, then settle
    let last = 0, vel = 0, raf = 0;
    const flow = () => { const r = wall.getBoundingClientRect(), mid = r.left + r.width / 2; rail.querySelectorAll('.rw-frame').forEach(f => { const b = f.getBoundingClientRect(), d = Math.max(-1, Math.min(1, (b.left + b.width / 2 - mid) / (r.width * .6)));
      f.style.setProperty('--d', d.toFixed(3)); f.style.setProperty('--sw', `${Math.max(-7, Math.min(7, vel * 6)).toFixed(2)}deg`); }); };
    const settle = () => { vel *= .86; flow(); raf = Math.abs(vel) > .02 ? requestAnimationFrame(settle) : 0; };
    wall.addEventListener('scroll', () => { const x = wall.scrollLeft; vel = (x - last) / 40; last = x; if (!still && !raf) raf = requestAnimationFrame(settle); else if (still) flow(); }, { passive: true });
    wall.addEventListener('keydown', e => { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { e.preventDefault(); wall.scrollBy({ left: (e.key === 'ArrowRight' ? 1 : -1) * wall.clientWidth * .6, behavior: still ? 'auto' : 'smooth' }); } });
    wall.append(rail); if (chips) gp.append(chips); gp.append(h('div', { class: 'rw-wall-wrap' }, wall)); draw(photos); win.addEventListener('resize', flow); cleanups.push(() => win.removeEventListener('resize', flow));
    gp._show = flow;
  } else pageHead(gp, 'Our memories', 'Gallery');
  // the celebration in real time: guests' photos (engine guest extras), shown after the hosts approve them
  const rt = h('div', { class: 'rw-live-gal' }, h('p', { class: 'rw-eyebrow', text: 'From our guests' }), h('h2', { class: 'rw-h2', text: 'The celebration in real time' }));
  const rtBody = h('div', { class: 'rw-rt-body' }); rt.append(rtBody);
  gp.append(rt);

  /* ═════ MORE ═════ */
  const more = mk('more', 'More'); pageHead(more, 'Everything else', 'More', '');
  const doors = h('div', { class: 'rw-doors' }); more.append(doors);
  const door = (k, title, line, ic) => doors.append(h('a', { class: 'rw-door', href: `#rw-${k}` }, h('span', { class: 'rw-door-ic' }, icon(ic)), h('b', { text: title }), line ? h('small', { text: line }) : null));

  // Our story: the bride and the groom
  const cp = on('couple') ? content.couple : null;
  if (cp && (cp.nameA || cp.bioA || cp.rootsA || cp.nameB)) { const p = mk('story', 'Our story', { sub: true }); pageHead(p, 'Meet the couple', cp.title || 'Meet the couple'); storyPage(p, cp, { A, B, art, realPhoto, still, reveal }); door('story', 'Our story', 'The bride, the groom and the little things', 'heart'); }
  // Guest information: a spiral-bound journal
  const guide = guidePages(content, { evs, A, B });
  if (guide.length) { const p = mk('guide', 'Good to know', { sub: true }); pageHead(p, 'Guest information', content.info?.title || 'Good to know', content.info?.intro); p.append(journal(guide, { still })); door('guide', 'Guest information', 'Dress code, travel, stay, food and more', 'book'); }
  // Venue
  const vn = on('venue') ? content.venue : null;
  if (vn && (vn.name || vn.address || (vn.locations || []).length)) { const p = mk('venue', 'Venue', { sub: true }); pageHead(p, 'Where to find us', vn.title || 'Venue & location'); venuePage(p, vn, content, { still }); door('venue', 'Venue', clean(vn.name) || 'Map and directions', 'pin'); }
  // RSVP: the engine's own form, in a palace card
  if (rsvpSec) { const p = mk('rsvp', 'RSVP', { sub: true }); pageHead(p, 'Kindly respond', content.rsvp?.title || 'Will you join us?', content.rsvp?.note); p.append(h('div', { class: 'rw-rsvp-card' }, archSVG('rw-rsvp-arch'), rsvpSec)); door('rsvp', 'RSVP', 'Tell us you are coming', 'letter');
    const band = h('a', { class: 'rw-band rw-rsvp-band', href: '#rw-rsvp' }, h('span', {}, h('small', { text: 'Kindly respond' }), h('b', { text: content.rsvp?.title || 'Will you join us?' }), content.rsvp?.note ? h('span', { text: content.rsvp.note }) : null), h('i', { class: 'rw-btn rw-btn-m', text: 'RSVP' })); home.append(band); reveal(band); }
  // Live updates (from the family's dashboard: switched on with the live-updates release)
  const lp = mk('live', 'Live updates', { sub: true }); pageHead(lp, 'On the wedding day', 'Live updates');
  lp.append(h('div', { class: 'rw-live-empty' }, h('span', { class: 'rw-live-dot', 'aria-hidden': 'true' }), h('p', { text: isLive ? 'The family will post what is happening now, what comes next and any changes here on the wedding day.' : 'On the wedding day, the family posts what is happening now, what comes next and any changes here, from their dashboard.' })));
  door('live', 'Live updates', 'What is happening now', 'live');
  // Wishes
  const wp = mk('wishes', 'Wishes', { sub: true }); pageHead(wp, 'The guestbook', 'Wedding wishes', 'Leave your blessings for the couple');
  const wall2 = h('div', { class: 'rw-notes' }), wishSlot = h('div', { class: 'rw-wish-slot' }); wp.append(wishSlot, wall2);
  door('wishes', 'Wedding wishes', 'Leave your blessings', 'quill');
  // Contact
  const ct = (on('contacts') && content.contacts.items || []).filter(x => x.name && x.phone);
  if (ct.length) { const p = mk('contact', 'Contact', { sub: true }); pageHead(p, 'For any help', content.contacts.title || 'Contact the family', content.contacts.intro);
    p.append(h('ul', { class: 'rw-contacts' }, ct.map(x => h('li', { class: 'rw-contact' }, h('span', { class: 'rw-ct-ini', 'aria-hidden': 'true', text: initials([x.name]).join('') }), h('div', {}, h('b', { text: x.name }), x.role ? h('small', { text: x.role }) : null),
      h('div', { class: 'rw-ct-acts' }, h('a', { class: 'rw-round', href: `tel:${tel(x.phone)}`, 'aria-label': `Call ${x.name}` }, icon('phone')), x.whatsapp !== false ? h('a', { class: 'rw-round', href: `https://wa.me/${wa(x.phone)}`, ...ext, 'aria-label': `WhatsApp ${x.name}` }, icon('chat')) : null)))));
    door('contact', 'Contact', 'Call or message the family', 'phone'); }
  // FAQs
  const fq = (on('faq') && content.faq.items || []).filter(x => x.q);
  if (fq.length) { const p = mk('faq', 'FAQs', { sub: true }); pageHead(p, 'Questions', content.faq.title || 'Questions');
    p.append(h('div', { class: 'rw-faq' }, fq.map(x => h('details', { class: 'rw-faq-i' }, h('summary', {}, h('span', { text: x.q }), h('i', { 'aria-hidden': 'true' })), x.a ? h('p', { text: x.a }) : null)))); door('faq', 'FAQs', 'Answers to common questions', 'question'); }
  // the couple's own sections
  if (customSec) { const p = mk('extra', clean(content.custom?.title) || 'From us', { sub: true }); pageHead(p, 'From the couple', clean(content.custom?.title) || 'From us'); p.append(customSec); door('extra', clean(content.custom?.title) || 'From us', '', 'star'); }

  // closing on Home
  if (closingSec) { const cl = h('div', { class: 'rw-band rw-closing' },
      h('div', { class: 'rw-cl-medal', 'aria-hidden': 'true' }, mandala(12, 'rw-cl-mandala'), h('b', { text: monoTxt })),
      h('p', { class: 'rw-cl-q', text: clean(content.closing?.message) || 'Some celebrations last a day. Beautiful memories last forever.' }), closingSec);
    closingSec.querySelector('.closing-msg, .sec-head')?.remove?.();
    home.append(cl); reveal(cl); }

  /* ── guest extras (live invitations only): wishes form, guest photo upload, approved photos and wishes ── */
  const adopt = () => {
    const m = root.querySelector(':scope > .sec-memories'); if (!m) return false;
    const form = m.querySelector('.wish-form'), up = m.querySelector('.mem-up'), feed = m.querySelector('.mem-feed'), ann = m.querySelector('.mem-ann'), thanks = m.querySelector('.mem-thanks');
    if (form) wishSlot.append(h('div', { class: 'rw-wish-card' }, form));
    if (up) rtBody.append(up); if (feed) rtBody.append(feed);
    if (ann) lp.querySelector('.rw-live-empty')?.replaceWith(h('div', { class: 'rw-live-now' }, h('span', { class: 'rw-live-dot', 'aria-hidden': 'true' }), h('p', { text: ann.textContent })));
    if (thanks) home.querySelector('.rw-closing')?.prepend(h('p', { class: 'rw-cl-thanks', text: thanks.textContent }));
    if (feed) new MutationObserver(() => { const w = feed.querySelector('.mem-wishes'); if (w) { wall2.append(...[...w.children].map((li, i) => { li.className = 'rw-note'; li.style.setProperty('--r', `${((i * 37) % 7) - 3}deg`); return li; })); w.remove(); } }).observe(feed, { childList: true });
    m.remove(); return true;
  };
  if (!adopt()) { if (isLive) { const mo = new MutationObserver(() => { if (adopt()) mo.disconnect(); }); mo.observe(root, { childList: true }); cleanups.push(() => mo.disconnect()); } }
  if (!isLive) {   // preview: say honestly what happens on a real invitation
    rtBody.append(h('div', { class: 'rw-rt-demo' }, icon('camera', 'rw-ic rw-rt-ic'), h('p', { text: 'On the wedding day, guests add their photos here from their personal link. Each photo appears only after the couple approves it, and approved photos can be downloaded.' })));
    const status = h('p', { class: 'rw-status', role: 'status', 'aria-live': 'polite' }), nm = h('input', { id: 'rw-wish-n', maxlength: '80', autocomplete: 'name' }), tx = h('textarea', { id: 'rw-wish-m', rows: '3', maxlength: '500' });
    const f = h('form', { class: 'rw-wish-form', novalidate: true }, h('label', { for: 'rw-wish-n', text: 'Your name' }), nm, h('label', { for: 'rw-wish-m', text: 'Your wishes for the couple' }), tx, h('button', { type: 'submit', class: 'rw-btn rw-btn-m' }, 'Send my wishes'), status);
    f.addEventListener('submit', e => { e.preventDefault(); if (!nm.value.trim() || !tx.value.trim()) { status.textContent = 'Please write your name and your wishes.'; return; } status.textContent = 'Preview only: this wish was not sent. On a real invitation it reaches the couple, who approve it before others see it.'; });
    wishSlot.append(h('div', { class: 'rw-wish-card' }, f));
  } else if (!wishSlot.childElementCount) { wishSlot.append(h('p', { class: 'rw-muted', text: 'The couple has not opened wishes yet.' })); }

  /* ── routing: #rw-<page>; the bar shows where the guest is; Back works ── */
  const parentOf = k => pages[k]?.classList.contains('rw-sub') ? 'more' : k;
  if (!hasGallery && !photos.length && !isLive) { /* the gallery page still explains guest photos */ }
  nav.querySelectorAll('.rw-nav-a').forEach(a => { if (!pages[a.dataset.k]) a.remove(); });
  nav.style.setProperty('--n', String(nav.children.length));
  let current = null;
  const show = (k, { focus = true } = {}) => {
    if (!pages[k]) k = 'home'; if (k === current) return; const was = current; current = k;
    Object.entries(pages).forEach(([kk, p]) => { p.hidden = kk !== k; });
    const pk = parentOf(k); nav.querySelectorAll('.rw-nav-a').forEach(a => { if (a.dataset.k === pk) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
    const p = pages[k]; root.dataset.page = k;
    if (!still && was) { p.classList.remove('rw-enter'); void p.offsetWidth; p.classList.add('rw-enter'); }
    win.scrollTo({ top: 0, behavior: 'auto' });
    p._show?.();
    if (focus && was) p._head.focus({ preventScroll: true });
    doc.dispatchEvent(new CustomEvent('nyotly:ev', { detail: { k: 'section', d: k } }));
  };
  const route = () => { win.document.querySelectorAll('dialog.rw-lb[open], dialog.rw-sheet[open]').forEach(d => d.close()); const m = /^#rw-([a-z]+)$/.exec(win.location.hash); show(m ? m[1] : 'home'); };
  win.addEventListener('hashchange', route); cleanups.push(() => win.removeEventListener('hashchange', route));
  // links to pages inside the site (RSVP buttons etc.) also work when the hash is already there
  app.addEventListener('click', e => { const a = e.target.closest('a[href^="#rw-"]'); if (a && a.getAttribute('href') === win.location.hash) { e.preventDefault(); show(a.getAttribute('href').slice(4)); } });
  // the top bar shows once the guest scrolls past the hero
  const onTop = () => top.classList.toggle('is-on', current !== 'home' || win.scrollY > win.innerHeight * .55); win.addEventListener('scroll', onTop, { passive: true }); cleanups.push(() => win.removeEventListener('scroll', onTop));
  const first = /^#rw-([a-z]+)$/.exec(win.location.hash); current = null; show(first ? first[1] : 'home', { focus: false }); onTop();
  doc.addEventListener('nyotly:opened', () => root.classList.add('rw-entered'), { once: true });
  if (still || new URLSearchParams(win.location.search).has('open')) root.classList.add('rw-entered');
  doc.addEventListener('nyotly:replied', e => { if (e.detail === 'yes' && root.isConnected && !still) { const r = h('div', { class: 'rw-rain', 'aria-hidden': 'true' }, Array.from({ length: 30 }, () => h('i', { style: `--x:${Math.random() * 100}%;--d:${Math.random() * 1.5}s;--r:${Math.random() * 360}deg` }))); app.append(r); setTimeout(() => r.remove(), 5000); } });
}

/* swipe left/right on an element: f(+1 | -1) */
function swipe(el, f) {
  let x0 = null, y0 = 0, id = null;
  el.addEventListener('pointerdown', e => { x0 = e.clientX; y0 = e.clientY; id = e.pointerId; });
  el.addEventListener('pointerup', e => { if (x0 == null || e.pointerId !== id) return; const dx = e.clientX - x0, dy = e.clientY - y0; x0 = null; if (Math.abs(dx) > 36 && Math.abs(dx) > Math.abs(dy) * 1.2) f(dx < 0 ? 1 : -1); });
  el.addEventListener('pointercancel', () => { x0 = null; });
}

/* a family on a revolving 3D ring: swipe, arrows or tap; the front portrait opens large */
function revolve(list, { realPhoto, sheet, still, side }) {
  const N = list.length, STEP = 360 / Math.max(N, 8);
  const ring = h('div', { class: 'rw-rev-ring', style: `--n:${Math.max(N, 8)}` });
  const cards = list.map((m, i) => { const ph = realPhoto(m.photo);
    const c = h('button', { type: 'button', class: 'rw-rev-c', style: `--a:${i * STEP}deg`, 'aria-label': `${m.relation ? m.relation + ': ' : ''}${m.name}` },
      h('span', { class: 'rw-rev-pic' }, ph ? img(ph, '220px', 'rw-rev-img', m.name) : h('span', { class: 'rw-rev-ini', 'aria-hidden': 'true' }, mandala(10, 'rw-rev-mandala'), h('b', { text: initials(m.name.split(/\s*&\s*/)).slice(0, 2).join('') }))),
      m.relation ? h('small', { text: m.relation }) : null, h('b', { text: m.name }));
    ring.append(c); return { c, m, ph }; });
  const stage = h('div', { class: `rw-rev rw-rev-${side}` }, ring);
  const prev = h('button', { type: 'button', class: 'rw-round', 'aria-label': 'Previous' }, icon('left')), next = h('button', { type: 'button', class: 'rw-round', 'aria-label': 'Next' }, icon('right'));
  const label = h('p', { class: 'rw-rev-label', 'aria-live': 'polite' });
  let cur = 0, turn = 0;
  const go = k => { const n = ((k % N) + N) % N; turn = N < 8 ? n * STEP : turn + ((((n - cur) % N) + N + Math.floor(N / 2)) % N - Math.floor(N / 2)) * STEP; cur = n; ring.style.setProperty('--turn', `${-turn}deg`);
    cards.forEach((x, j) => { x.c.classList.toggle('on', j === n); x.c.tabIndex = j === n ? 0 : -1; x.c.setAttribute('aria-hidden', String(j !== n)); });
    label.textContent = `${pad2(n + 1)} / ${pad2(N)}`; };
  cards.forEach((x, j) => x.c.addEventListener('click', () => { if (j !== cur) return go(j);
    sheet.open(x.m.relation || 'Family', [x.ph ? img(x.ph, '(min-width: 700px) 480px, 86vw', 'rw-sheet-img', x.m.name) : h('span', { class: 'rw-sheet-ini', 'aria-hidden': 'true', text: initials(x.m.name.split(/\s*&\s*/)).slice(0, 2).join('') }), h('p', { class: 'rw-sheet-n', text: x.m.name })]); }));
  prev.addEventListener('click', () => go(cur - 1)); next.addEventListener('click', () => go(cur + 1));
  stage.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { e.preventDefault(); go(cur + 1); cards[cur].c.focus({ preventScroll: true }); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(cur - 1); cards[cur].c.focus({ preventScroll: true }); } });
  swipe(stage, d => go(cur + d)); go(0);
  return h('div', { class: 'rw-rev-wrap' }, stage, N > 1 ? h('div', { class: 'rw-ch-ctrl' }, prev, label, next) : null, h('p', { class: 'rw-hint', text: N > 1 ? 'Swipe to turn · tap the front portrait to see it large' : 'Tap the portrait to see it large' }));
}

/* Our story: the bride and the groom come in from either side; each opens four notes */
function storyPage(p, c, { A, B, art, realPhoto, still, reveal }) {
  const NOTES = [['roots', 'Roots', 'roots'], ['journey', 'Journey', 'path'], ['world', 'World', 'globe'], ['secrets', 'Little Secrets', 'key']];
  const person = (k, first, who, artSrc) => {
    const name = clean(c['name' + k]) || first, ph = realPhoto(c['photo' + k]), pos = k === 'A' ? 'Her' : 'His';
    const notes = NOTES.map(([f, label, ic]) => [f, `${who === 'bride' ? 'Her' : who === 'groom' ? 'His' : pos} ${label}`, ic, clean(c[f + k]) || (f === 'journey' ? [c['edu' + k], c['work' + k]].filter(Boolean).join(' · ') : f === 'world' ? clean(c['hobbies' + k]) : '')]).filter(n => n[3]);
    const text = h('div', { class: 'rw-note-open', 'aria-live': 'polite' });
    const btns = notes.map(([f, label, ic, t], i) => { const b = h('button', { type: 'button', class: 'rw-pn', 'aria-expanded': 'false', style: `--i:${i}` }, icon(ic), h('span', { text: label }));
      b.addEventListener('click', () => { const open = b.getAttribute('aria-expanded') !== 'true'; btns.forEach(x => x.setAttribute('aria-expanded', 'false')); b.setAttribute('aria-expanded', String(open));
        text.replaceChildren(...(open ? [h('b', { text: label }), h('p', { text: t })] : [])); text.classList.toggle('is-open', open); if (open && !still) { text.classList.remove('is-swap'); void text.offsetWidth; text.classList.add('is-swap'); } }); return b; });
    const card = h('article', { class: `rw-person rw-person-${who}` },
      h('p', { class: 'rw-person-k', text: who === 'bride' ? 'The bride' : who === 'groom' ? 'The groom' : '' }),
      h('div', { class: 'rw-person-pic' }, artSrc ? h('img', { class: 'rw-person-art', src: artSrc, alt: name, loading: 'lazy', decoding: 'async' }) : ph ? img(ph, '(min-width: 800px) 300px, 70vw', 'rw-person-img', name) : h('span', { class: 'rw-person-ini', 'aria-hidden': 'true' }, mandala(14, 'rw-person-mandala'), h('b', { text: initials([name]).join('') })), archSVG('rw-person-arch')),
      h('h2', { class: 'rw-person-n', text: name }), c['nickname' + k] ? h('p', { class: 'rw-person-nick', text: `Fondly called ${c['nickname' + k]}` }) : null,
      c['bio' + k] ? h('p', { class: 'rw-person-bio', text: c['bio' + k] }) : null,
      notes.length ? h('div', { class: 'rw-pnotes' }, btns) : null, text,
      c['message' + k] ? h('blockquote', { class: 'rw-person-q', text: c['message' + k] }) : null);
    reveal(card); return card;
  };
  const sideA = c.sideA === 'groom' ? 'groom' : 'bride', sideB = sideA === 'bride' ? 'groom' : 'bride';
  p.append(h('div', { class: 'rw-pair' }, person('A', A, sideA, art[sideA]), person('B', B, sideB, art[sideB])));
  const lt = (c.littleThings || []).filter(x => x.label && (x.a || x.b));
  if (lt.length) { const t = h('div', { class: 'rw-little' }, h('p', { class: 'rw-eyebrow', text: 'Favourites, habits and dreams' }), h('h2', { class: 'rw-h2', text: 'The little things that make us, us' }),
    h('div', { class: 'rw-lt-head', 'aria-hidden': 'true' }, h('b', { text: clean(c.nameA) || A }), h('i'), h('b', { text: clean(c.nameB) || B })),
    h('dl', { class: 'rw-lt' }, lt.map((x, i) => h('div', { class: 'rw-lt-row', style: `--i:${i}` }, h('dt', { text: x.label }), h('dd', { class: 'rw-lt-a' }, h('span', { class: 'rw-sr', text: `${clean(c.nameA) || A}: ` }), x.a || '—'), h('dd', { class: 'rw-lt-b' }, h('span', { class: 'rw-sr', text: `${clean(c.nameB) || B}: ` }), x.b || '—')))));
    p.append(t); reveal(t); }
  const tg = h('div', { class: 'rw-story-tog' }, h('div', { class: 'rw-st-pair', 'aria-hidden': 'true' }, h('span', { text: initials([A]).join('') }), h('i', { text: '&' }), h('span', { text: initials([B]).join('') })),
    c.story ? h('p', { class: 'rw-st-story', text: c.story }) : null, h('p', { class: 'rw-st-t', text: 'Two stories. One forever.' }));
  p.append(tg); reveal(tg);
}

/* the guest journal's pages, built only from what the couple filled in */
function guidePages(content, { evs }) {
  const on = k => content[k] && content[k].show !== false;
  const info = (on('info') && content.info.items || []).filter(i => i.title || i.text), used = new Set();
  const take = re => { const r = info.filter((x, i) => !used.has(i) && re.test(`${x.icon} ${x.title}`)); r.forEach(x => used.add(info.indexOf(x))); return r; };
  const txt = (...xs) => xs.flat().filter(Boolean);
  const vn = on('venue') ? content.venue : {}, st = on('stay') ? content.stay : {}, pages = [];
  const P = (k, title, ic, body) => { if (body.filter(Boolean).length) pages.push({ k, title, ic, body: body.filter(Boolean) }); };
  const blk = (t, b) => b ? h('div', { class: 'rw-jb' }, t ? h('h4', { text: t }) : null, h('p', { text: b })) : null;
  const infoBlocks = list => list.map(x => blk(x.title, x.text));
  const dress = evs.filter(e => e.dressCode);
  P('dress', 'Dress code', 'dress', [dress.length ? h('ul', { class: 'rw-jd' }, dress.map(e => h('li', { style: `--ev:${TONE[evIcon(e.name)]}` }, h('i', { 'aria-hidden': 'true' }), h('b', { text: e.name }), h('span', { text: e.dressCode })))) : null, ...infoBlocks(take(/dress|attire|wear/i))]);
  const q = mapsQ(vn.name, vn.address);
  P('venue', 'Venue', 'pin', [vn.name || vn.address ? h('div', { class: 'rw-jb' }, h('h4', { text: clean(vn.name) }), vn.address ? h('p', { text: vn.address }) : null, vn.landmark ? h('p', { class: 'rw-muted', text: `Landmark: ${vn.landmark}` }) : null,
    h('p', { class: 'rw-j-acts' }, h('a', { class: 'rw-btn rw-btn-s', href: vn.mapsUrl && safeLink(vn.mapsUrl) || `https://www.google.com/maps/search/?api=1&query=${q}`, ...ext }, 'Open in Google Maps'))) : null]);
  P('directions', 'Directions', 'path', [vn.name || vn.address ? h('p', { class: 'rw-j-acts' }, h('a', { class: 'rw-btn rw-btn-s', href: `https://www.google.com/maps/dir/?api=1&destination=${q}`, ...ext }, 'Get directions')) : null, blk('Nearby transport', vn.publicTransport), ...infoBlocks(take(/direction|route|how to reach/i))]);
  P('parking', 'Parking', 'car', [blk('', vn.parking), vn.valet ? blk('', 'Valet parking is available.') : null, ...infoBlocks(take(/park/i))]);
  const hotels = (st.hotels || []).filter(x => x.name);
  P('stay', 'Accommodation', 'bed', [st.intro ? h('p', { text: st.intro }) : null, ...hotels.map(x => h('div', { class: 'rw-jb' }, h('h4', { text: x.name }), x.address ? h('p', { text: x.address }) : null,
    x.checkIn || x.checkOut ? h('p', { class: 'rw-muted', text: txt(x.checkIn ? `Check-in ${timeOf(new Date(`2000-01-01T${x.checkIn}:00+05:30`))}` : '', x.checkOut ? `Check-out ${timeOf(new Date(`2000-01-01T${x.checkOut}:00+05:30`))}` : '').join(' · ') }) : null,
    x.note ? h('p', { text: x.note }) : null, h('p', { class: 'rw-j-acts' }, safeLink(x.bookingUrl) ? h('a', { class: 'rw-btn rw-btn-s', href: safeLink(x.bookingUrl), ...ext }, 'Book') : null, x.phone ? h('a', { class: 'rw-btn rw-btn-s', href: `tel:${tel(x.phone)}` }, 'Call') : null))), ...infoBlocks(take(/stay|hotel|accommod/i))]);
  P('travel', 'Travel', 'plane', [blk('Getting there', vn.transport), blk('Pickup & drop', st.pickup), (st.shuttles || []).filter(x => x.route).length ? h('ul', { class: 'rw-jl' }, st.shuttles.filter(x => x.route).map(x => h('li', {}, h('b', { text: x.route }), x.times ? h('span', { text: x.times }) : null))) : null, ...infoBlocks(take(/travel|weather|transport|flight|train/i))]);
  P('schedule', 'Event schedule', 'clock', [evs.length ? h('ol', { class: 'rw-jl' }, evs.map(e => h('li', {}, h('b', { text: e.name }), h('span', { text: `${fmtDate(e.at, { weekday: 'short', day: 'numeric', month: 'short' })} · ${timeOf(e.at)}${e.venue ? ' · ' + e.venue : ''}` })))) : null]);
  P('food', 'Food & dining', 'food', infoBlocks(take(/food|dining|menu|meal|cuisine/i)));
  P('requests', 'Special requests', 'hand', infoBlocks(take(/request|access|need/i)));
  P('gifts', 'Gifts', 'gift', infoBlocks(take(/gift|shagun|present/i)));
  const ct = (on('contacts') && content.contacts.items || []).filter(x => x.name && x.phone).concat((st.contacts || []).filter(x => x.name && x.phone));
  P('contacts', 'Family contacts', 'phone', [ct.length ? h('ul', { class: 'rw-jl' }, ct.map(x => h('li', {}, h('b', { text: x.name }), h('span', {}, x.role ? `${x.role} · ` : '', h('a', { href: `tel:${tel(x.phone)}`, text: x.phone }))))) : null]);
  const fq = (on('faq') && content.faq.items || []).filter(x => x.q);
  P('faqs', 'FAQs', 'question', [fq.length ? h('div', { class: 'rw-jl' }, fq.slice(0, 6).map(x => h('div', { class: 'rw-jb' }, h('h4', { text: x.q }), x.a ? h('p', { text: x.a }) : null))) : null]);
  info.forEach((x, i) => { if (!used.has(i)) P(`i${i}`, x.title || 'Good to know', 'star', [x.text ? h('p', { text: x.text }) : null]); });
  return pages;
}

/* a spiral-bound journal: tabs along the top, pages that turn from the rings */
function journal(pages, { still }) {
  const tabs = h('div', { class: 'rw-j-tabs', role: 'tablist', 'aria-label': 'Guest information' });
  const sheet = h('div', { class: 'rw-j-page', role: 'tabpanel', tabindex: '0' });
  const book = h('div', { class: 'rw-journal' }, h('i', { class: 'rw-j-rings', 'aria-hidden': 'true' }), sheet);
  const count = h('span', { class: 'rw-ch-count' }), prev = h('button', { type: 'button', class: 'rw-round', 'aria-label': 'Previous page' }, icon('left')), next = h('button', { type: 'button', class: 'rw-round', 'aria-label': 'Next page' }, icon('right'));
  let cur = -1;
  const btns = pages.map((pg, i) => { const b = h('button', { type: 'button', role: 'tab', class: 'rw-j-tab', id: `rw-jt-${pg.k}` }, icon(pg.ic), h('span', { text: pg.title })); b.addEventListener('click', () => go(i)); tabs.append(b); return b; });
  const go = (k, focus) => { const n = ((k % pages.length) + pages.length) % pages.length, dir = n > cur ? 1 : -1; cur = n; const pg = pages[n];
    btns.forEach((b, j) => { b.setAttribute('aria-selected', String(j === n)); b.tabIndex = j === n ? 0 : -1; });
    sheet.setAttribute('aria-labelledby', btns[n].id);
    sheet.replaceChildren(h('p', { class: 'rw-j-no', text: `${pad2(n + 1)} / ${pad2(pages.length)}` }), h('h3', { class: 'rw-j-t' }, icon(pg.ic), h('span', { text: pg.title })), h('div', { class: 'rw-j-body' }, pg.body));
    count.textContent = `Page ${n + 1} of ${pages.length}`;
    if (!still) { book.classList.remove('is-turn', 'is-back'); void book.offsetWidth; book.classList.add(dir > 0 ? 'is-turn' : 'is-back'); }
    if (focus) btns[n].focus({ preventScroll: true }); btns[n].scrollIntoView?.({ block: 'nearest', inline: 'center', behavior: 'auto' }); };
  tabs.addEventListener('keydown', e => { const m = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (m) { e.preventDefault(); go(cur + m, true); } });
  prev.addEventListener('click', () => go(cur - 1)); next.addEventListener('click', () => go(cur + 1)); swipe(sheet, d => go(cur + d));
  go(0);
  return h('div', { class: 'rw-j-wrap' }, tabs, book, h('div', { class: 'rw-ch-ctrl' }, prev, count, next));
}

/* Venue: an illustrated plan, the live map on request, and everything about getting there */
function venuePage(p, vn, content, { still }) {
  const locs = (vn.locations || []).filter(l => l.name || l.address);
  const places = locs.length ? locs : [{ name: vn.name, address: vn.address, landmark: vn.landmark, mapsUrl: vn.mapsUrl, label: '' }];
  places.forEach((l, i) => {
    const q = mapsQ(l.name, l.address), mapHolder = h('div', { class: 'rw-map' });
    const illus = svg(`<svg class="rw-map-svg" viewBox="0 0 320 200" aria-hidden="true" focusable="false"><rect width="320" height="200" fill="#F3EAD7"/>
      <path d="M-10 150C60 130 90 170 160 150S270 110 330 130" fill="none" stroke="#B9C6C9" stroke-width="16" opacity=".7"/>
      <g fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"><path d="M0 70h320M90 0v200M230 0v200M0 110C80 100 150 40 320 30"/></g>
      <g fill="none" stroke="#E2D3B4" stroke-width="1"><path d="M0 70h320M90 0v200M230 0v200"/></g>
      <path class="rw-map-route" d="M20 190C60 160 70 120 90 110S150 90 175 78" fill="none" stroke="#74182B" stroke-width="2.4" stroke-dasharray="5 5" pathLength="1"/>
      <g transform="translate(175 78)"><circle r="16" fill="#74182B" opacity=".14" class="rw-map-pulse"/><path d="M0 0c-7-8-11-13-11-19a11 11 0 0 1 22 0c0 6-4 11-11 19z" fill="#74182B" transform="translate(0 -4)"/><circle cy="-23" r="4" fill="#F8F3E8"/></g>
      ${[[30, 30], [130, 30], [260, 90], [40, 95], [270, 165]].map(([x, y]) => `<rect x="${x}" y="${y}" width="34" height="22" rx="2" fill="#E9DCC0"/>`).join('')}</svg>`);
    const liveBtn = h('button', { type: 'button', class: 'rw-btn rw-btn-l rw-map-live' }, 'Show the live map');
    liveBtn.addEventListener('click', () => { mapHolder.replaceChildren(h('iframe', { class: 'rw-map-frame', title: `Map: ${clean(l.name) || 'venue'}`, src: `https://maps.google.com/maps?q=${q}&z=15&output=embed`, loading: 'lazy', referrerpolicy: 'no-referrer-when-downgrade', allowfullscreen: true })); liveBtn.remove(); });
    mapHolder.append(illus, h('span', { class: 'rw-map-tag', text: 'Illustration' }));
    const card = h('div', { class: 'rw-venue' }, mapHolder, liveBtn,
      h('div', { class: 'rw-venue-t' }, l.label ? h('p', { class: 'rw-eyebrow', text: l.label }) : null, h('h2', { class: 'rw-h2', text: clean(l.name) || 'The venue' }), l.address ? h('p', { class: 'rw-venue-a', text: l.address }) : null, l.landmark ? h('p', { class: 'rw-muted', text: `Landmark: ${l.landmark}` }) : null),
      h('div', { class: 'rw-venue-acts' }, h('a', { class: 'rw-btn rw-btn-m', href: safeLink(l.mapsUrl) || `https://www.google.com/maps/search/?api=1&query=${q}`, ...ext }, 'Open in Google Maps'), h('a', { class: 'rw-btn rw-btn-l', href: `https://www.google.com/maps/dir/?api=1&destination=${q}`, ...ext }, 'Directions')));
    p.append(card); if (i === 0 && vn.note) p.append(h('p', { class: 'rw-muted rw-venue-note', text: vn.note }));
  });
  const st = content.stay?.show !== false ? content.stay || {} : {}, ct = (content.contacts?.show !== false && content.contacts?.items || []).find(x => x.name && x.phone);
  const tiles = [['car', 'Parking', [vn.parking, vn.valet ? 'Valet available' : ''].filter(Boolean).join(' ')], ['path', 'Getting there', vn.transport], ['plane', 'Nearby transport', vn.publicTransport], ['bed', 'Stay', (st.hotels || []).filter(x => x.name).map(x => x.name).join(' · ') || st.intro], ['hand', 'Accessibility', vn.accessibility], ['phone', 'Contact', ct ? `${ct.name}${ct.role ? ', ' + ct.role : ''}` : '']].filter(t => t[2]);
  if (tiles.length) p.append(h('ul', { class: 'rw-tiles' }, tiles.map(([ic, t, b]) => h('li', { class: 'rw-tile' }, icon(ic), h('b', { text: t }), h('span', { text: b }), t === 'Contact' && ct ? h('a', { class: 'rw-tile-a', href: `tel:${tel(ct.phone)}` }, 'Call') : t === 'Stay' ? h('a', { class: 'rw-tile-a', href: '#rw-guide' }, 'Details') : null))));
}

/* a page that opens over everything */
function makeSheet(root) {
  const title = h('h3', { class: 'rw-sheet-t', id: 'rw-sheet-t' }), body = h('div', { class: 'rw-sheet-b' }), close = h('button', { type: 'button', class: 'rw-sheet-x', 'aria-label': 'Close' }, icon('close'));
  const dlg = h('dialog', { class: 'rw-sheet', 'aria-labelledby': 'rw-sheet-t' }, h('div', { class: 'rw-sheet-p' }, close, title, body));
  close.addEventListener('click', () => dlg.close()); dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
  let back = null; dlg.addEventListener('close', () => { body.replaceChildren(); back?.focus?.({ preventScroll: true }); }); root.append(dlg);
  return { open(t, kids) { back = root.ownerDocument.activeElement; title.textContent = t; body.replaceChildren(...kids.filter(Boolean)); dlg.showModal(); close.focus({ preventScroll: true }); } };
}
/* full-screen photographs: swipe, arrows, Escape; the photograph is shown whole, never cropped */
function lightbox(root) {
  const im = h('img', { class: 'rw-lb-img', alt: '' }), cap = h('p', { class: 'rw-lb-cap' }), n = h('span', { class: 'rw-lb-n' });
  const close = h('button', { type: 'button', class: 'rw-lb-x', 'aria-label': 'Close' }, icon('close')), prev = h('button', { type: 'button', class: 'rw-lb-p', 'aria-label': 'Previous photo' }, icon('left')), next = h('button', { type: 'button', class: 'rw-lb-nx', 'aria-label': 'Next photo' }, icon('right'));
  const dlg = h('dialog', { class: 'rw-lb', 'aria-label': 'Photograph' }, im, prev, next, close, h('div', { class: 'rw-lb-foot' }, cap, n)); root.append(dlg);
  let list = [], i = 0, back = null;
  const draw = () => { const x = list[i]; im.src = x.res.src; im.srcset = x.res.srcset || ''; im.sizes = '100vw'; im.alt = x.caption || x.res.alt || ''; cap.textContent = x.caption || ''; n.textContent = `${i + 1} / ${list.length}`; prev.hidden = next.hidden = list.length < 2; };
  const go = d => { i = (i + d + list.length) % list.length; draw(); };
  prev.addEventListener('click', () => go(-1)); next.addEventListener('click', () => go(1)); close.addEventListener('click', () => dlg.close());
  dlg.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(-1); if (e.key === 'ArrowRight') go(1); });
  dlg.addEventListener('close', () => back?.focus?.({ preventScroll: true })); swipe(im, d => go(d));
  return { open(l, k) { back = root.ownerDocument.activeElement; list = l; i = k; draw(); dlg.showModal(); close.focus({ preventScroll: true }); } };
}
