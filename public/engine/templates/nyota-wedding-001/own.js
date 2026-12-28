// Nyota Wedding · न्योता — a complete wedding website, entered with Ganesh ji's blessing.
// Opening: a dark shrine. The guest rings the temple bell: Shri Ganesh is drawn in gold light, lamps catch one after another, petals
// and rice fall, two garlands are threaded flower by flower and tie together over the couple's names, and the palace appears.
// Page: one long website. Announcement bar, sticky name bar, satin ribbon, a palace at dusk whose door opens as the guest
// scrolls, then every chapter in turn and a footer. A palace-door menu and a bottom bar jump to any chapter.
// Everything is built from the couple's content with textContent; empty parts hide themselves. The engine's RSVP form and the
// guest extras (wishes, guest photos) are moved in, never copied, so they keep talking to the real backend.
import { mixedSides, sideOf } from '../../library/host.js';
import { pageOrder } from '../../library/details.js';
import { inviteLetter } from '../../library/letter.js';
import { DressCodeIllustration, getWeddingAsset } from '/engine/wedding-assets/components.js';
import { h, img, longDate, timeOf, fmtDate, safeLink, calendarLinks } from '../../render.js';
import { ownOpening, svg, loop } from '../../openings/shell.js';
import { ganeshSVG } from './ganesh.js';
import { utsav } from './utsav.js';

const clean = n => String(n || '').trim();
const plain = n => clean(n).replace(/^(smt|shri|sri|dr|mr|mrs|ms)\.?\s+/i, '');
const initials = names => names.map(n => [...plain(n)][0] || '').filter(Boolean);
const monogramOf = content => clean(content?.closing?.monogram) || initials([content?.cover?.partnerA, content?.cover?.partnerB]).join(' & ');
const pad2 = n => String(n).padStart(2, '0');
const at = (d, t) => d ? new Date(`${d}T${/^\d{2}:\d{2}$/.test(t || '') ? t : '12:00'}:00+05:30`) : null;
const tel = p => String(p || '').replace(/[^\d+]/g, '');
const wa = p => { const d = String(p || '').replace(/\D/g, ''); return d.length === 10 ? '91' + d : d; };
const mapsQ = (...p) => encodeURIComponent(p.filter(Boolean).join(', '));
// "At Janaki’s home" is a name for guests, not one a map knows: a home is found by its address alone
const HOME = /^(at|from)\s|(\bhome|\bhouse|\bresidence|\bghar|घर|निवास)$/i, bare = n => clean(n).replace(/^(at|from)\s+/i, ''), placeQ = (n, a) => mapsQ(...(clean(a) && HOME.test(clean(n)) ? [a] : [bare(n), a]));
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
// rituals a family names in a celebration get their picture from the shared wedding library
const RITUALS = [[/jai ?mala|var ?mala/i, 'Jaimala', 'jaimala-rose-mogra'], [/kanya ?daan/i, 'Kanyadaan', 'ritual-kanyadaan-b'], [/gath ?bandhan/i, 'Gathbandhan', 'ritual-gathbandhan-b'], [/phera|sapta ?padi/i, 'Seven pheras', 'ritual-pheras-back'], [/sind(oo|u)r/i, 'Sindoor daan', 'kalash-pooja-thali'],
  [/ha(va|wa)n\b/i, 'Havan', 'havan-kund-square'], [/\bkohbar/i, 'Kohbar', 'kohbar-fish-lotus'], [/vida+i|bidaa?i/i, 'Vidaai', 'ritual-vidaai-rice-b'], [/gr(i|u)ha? ?pravesh/i, 'Griha pravesh', 'griha-pravesh-footprints'], [/sehra/i, 'Sehra', 'sehra-floral'], [/kal(ee|i)re/i, 'Kalire', 'ritual-kalire-b'],
  [/\bdhol\b/i, 'Dhol', 'dhol-tassels'], [/shehnai/i, 'Shehnai', 'shehnai-pair'], [/ring ceremony|engagement|sagai/i, 'Rings', 'wedding-rings-blossom']];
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
/** the palace at dusk: two filled skylines with lamps in the windows (the owner's palace art replaces it) */
const duskPalace = () => {
  const n = v => v.toFixed(1), dome = (x, y, w, H) => `M${n(x - w / 2)} ${y}C${n(x - w * .66)} ${n(y - H * .42)} ${n(x - w * .2)} ${n(y - H * .66)} ${x} ${n(y - H)}C${n(x + w * .2)} ${n(y - H * .66)} ${n(x + w * .66)} ${n(y - H * .42)} ${n(x + w / 2)} ${y}Z`;
  const fin = (x, y, s) => `M${x - 1.2 * s} ${y}h${2.4 * s}v${-10 * s}h${-2.4 * s}zM${x - 3 * s} ${y - 6 * s}a${3 * s} ${3 * s} 0 1 1 ${6 * s} 0a${3 * s} ${3 * s} 0 1 1 ${-6 * s} 0z`;
  const chh = (x, y, s) => `M${x - 26 * s} ${y}h${52 * s}v${-5 * s}h${-52 * s}z` + [-20, -7, 7, 20].map(k => `M${x + k * s - 1.8 * s} ${y - 4 * s}h${3.6 * s}v${-26 * s}h${-3.6 * s}z`).join('') + `M${x - 28 * s} ${y - 28 * s}l${6 * s} ${-6 * s}h${44 * s}l${6 * s} ${6 * s}z` + dome(x, y - 33 * s, 38 * s, 32 * s) + fin(x, y - 62 * s, .8 * s);
  const arch = (x, y, w, H) => `M${n(x - w / 2)} ${y}v${n(-H * .6)}C${n(x - w / 2)} ${n(y - H * .82)} ${n(x - w * .14)} ${n(y - H * .88)} ${x} ${n(y - H)}C${n(x + w * .14)} ${n(y - H * .88)} ${n(x + w / 2)} ${n(y - H * .82)} ${n(x + w / 2)} ${n(y - H * .6)}V${y}Z`;
  const row = (x0, x1, k, y, w, H) => Array.from({ length: k }, (_, i) => arch(+n(x0 + (x1 - x0) * (i + .5) / k), y, w, H)).join('');
  return svg(`<svg viewBox="0 0 1200 420" preserveAspectRatio="xMidYMax meet" aria-hidden="true" focusable="false"><defs>
    <linearGradient id="rw-dp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5E1B2C"/><stop offset=".55" stop-color="#3A0C19"/><stop offset="1" stop-color="#22060E"/></linearGradient>
    <linearGradient id="rw-dw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6C56B"/><stop offset="1" stop-color="#FFE9B4"/></linearGradient></defs>
    <g class="rw-dp-far" fill="#8E3A45" opacity=".62"><path d="M0 420V300h210v-40h180v-50h420v50h180v40h210v120z"/><path d="${dome(300, 262, 110, 92)}${dome(900, 262, 110, 92)}${dome(480, 212, 96, 84)}${dome(720, 212, 96, 84)}${chh(60, 300, 1.1)}${chh(1140, 300, 1.1)}${chh(180, 300, .8)}${chh(1020, 300, .8)}"/></g>
    <g class="rw-dp-near"><path fill="url(#rw-dp)" d="M0 420V338h90V232h84v56h206v-62h440v62h206v-56h84v106h90v82z"/>
      <path fill="url(#rw-dp)" d="M508 228h184v-26H508z${dome(600, 204, 178, 150)}${fin(600, 58, 1.9)}${dome(432, 228, 84, 72)}${fin(432, 158, 1.1)}${dome(768, 228, 84, 72)}${fin(768, 158, 1.1)}${chh(132, 234, 1.35)}${chh(1068, 234, 1.35)}${chh(240, 290, .95)}${chh(318, 290, .95)}${chh(882, 290, .95)}${chh(960, 290, .95)}"/>
      <g fill="none" stroke="${G}"><path d="M0 336h90M90 230h84M174 286h206M380 224h440M820 286h206M1026 230h84M1110 336h90" stroke-width="7" stroke-dasharray="7 5" opacity=".5"/><path d="M0 344h90M90 240h84M174 296h206M380 236h440M820 296h206M1026 240h84M1110 344h90M508 214h184" stroke-width="1.4" opacity=".85"/><path d="${dome(600, 204, 178, 150)}${dome(432, 228, 84, 72)}${dome(768, 228, 84, 72)}" stroke-width="1.3" opacity=".7"/></g>
      <g fill="url(#rw-dw)" class="rw-dp-win"><path d="${row(184, 374, 6, 402, 18, 42)}${row(826, 1016, 6, 402, 18, 42)}${row(396, 520, 4, 300, 17, 38)}${row(680, 804, 4, 300, 17, 38)}${row(10, 84, 3, 402, 14, 32)}${row(1116, 1190, 3, 402, 14, 32)}${row(98, 166, 2, 300, 18, 40)}${row(1034, 1102, 2, 300, 18, 40)}${row(98, 166, 2, 390, 18, 40)}${row(1034, 1102, 2, 390, 18, 40)}${row(396, 510, 3, 398, 24, 60)}${row(690, 804, 3, 398, 24, 60)}"/></g>
      <path d="${arch(600, 420, 128, 176)}" fill="#22060E" stroke="${G}" stroke-width="2"/><path d="${arch(600, 420, 96, 146)}" fill="url(#rw-dw)"/></g></svg>`, 'rw-dusk'); };
/** the outline of a pointed palace arch, in pixels */
const archPath = (cx, base, w, H) => { const l = cx - w / 2, r = cx + w / 2, t = base - H, sh = base - H * .58; return `path("M${l} ${base}V${sh}C${l} ${base - H * .84} ${cx - w * .16} ${base - H * .88} ${cx} ${t}C${cx + w * .16} ${base - H * .88} ${r} ${base - H * .84} ${r} ${sh}V${base}Z")`; };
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

/* ═════════════════════ opening: the bell, the blessing, the garlands ═════════════════════ */
/** three flowers of the garland, drawn once and used many times */
const petals = (n, r, w, l, f) => Array.from({ length: n }, (_, i) => `<ellipse cx="0" cy="${-r}" rx="${w}" ry="${l}" fill="${f}" transform="rotate(${(i * 360 / n).toFixed(1)})"/>`).join('');
const FLOWERS = `<g id="rw-f0">${petals(14, 7.4, 2.7, 3.4, '#C9680F')}${petals(12, 5.2, 2.5, 3, '#EE9420')}${petals(9, 3, 2.2, 2.6, '#FFBE45')}<circle r="2" fill="#FFDD86"/></g>
  <g id="rw-f1">${petals(7, 5.6, 4.2, 4.4, '#7E1129')}${petals(6, 3.7, 3.4, 3.6, '#B3213F')}${petals(5, 1.9, 2.4, 2.6, '#DA4A62')}<circle r="1.3" fill="#8E1530"/></g>
  <g id="rw-f2">${petals(6, 4.2, 2.1, 3.4, '#FFF9EA')}<circle r="1.6" fill="#F0D48C"/></g>`;
const bellSVG = `<svg viewBox="0 0 120 220" aria-hidden="true" focusable="false"><defs><linearGradient id="rw-bl" x1="0" x2="1"><stop offset="0" stop-color="#6E4413"/><stop offset=".22" stop-color="#E8BC62"/><stop offset=".36" stop-color="#FFF2C4"/><stop offset=".55" stop-color="#C98F35"/><stop offset=".85" stop-color="#7C4D16"/><stop offset="1" stop-color="#B98235"/></linearGradient></defs>
  <g fill="none" stroke="url(#rw-bl)" stroke-width="3.4">${Array.from({ length: 6 }, (_, i) => `<ellipse cx="60" cy="${8 + i * 15}" rx="${i % 2 ? 2.4 : 5}" ry="9"/>`).join('')}</g>
  <g class="rw-bl-t"><path d="M60 178v18" stroke="#8A5A1C" stroke-width="4"/><circle cx="60" cy="200" r="8" fill="url(#rw-bl)"/></g>
  <path d="M52 96a8 8 0 1 1 16 0z" fill="url(#rw-bl)"/><path d="M60 98C40 100 36 118 34 142C32 162 24 172 14 182H106C96 172 88 162 86 142C84 118 80 100 60 98Z" fill="url(#rw-bl)"/>
  <path d="M35.4 132Q60 140 84.6 132M33.6 146Q60 154 86.4 146M24 172Q60 182 96 172" fill="none" stroke="#6E4413" stroke-width="1.6" opacity=".75"/><path d="M35.6 134.500Q60 142.500 84.400 134.500M24.500 174.500Q60 184.500 95.500 174.500" fill="none" stroke="#FFF2C4" stroke-width=".8" opacity=".7"/><ellipse cx="60" cy="182" rx="46.500" ry="7" fill="url(#rw-bl)"/><ellipse cx="60" cy="182.600" rx="38" ry="4.200" fill="#4A2A0A"/></svg>`;
const diyaSVG = `<svg viewBox="0 0 60 62" aria-hidden="true" focusable="false"><path class="rw-dy-f" d="M30 8C37 19 38.500 25 36 30A7 7 0 0 1 24 30C21.500 25 23 19 30 8Z" fill="#FFB63D"/><path class="rw-dy-f" d="M30 19C33.500 25 34 28 32.500 31A3.600 3.600 0 0 1 27.500 31C26 28 26.500 25 30 19Z" fill="#FFF6CF"/><path d="M4 36C14 40 46 40 56 36C54 50 44 58 30 58S6 50 4 36Z" fill="url(#rw-bl)"/><ellipse cx="30" cy="36.500" rx="26" ry="4.400" fill="#5B320C"/><path d="M12 47Q30 54 48 47" fill="none" stroke="#6E4413" stroke-width="1.200"/></svg>`;

export const opening = args => ownOpening(args, 'rw', s => {
  const cover = args.content?.cover || {}, art = args.config.rajwada?.art || {};
  const bell = h('button', { type: 'button', class: 'rw-bell', 'aria-label': 'Ring the bell to open the invitation' }, h('i', { class: 'rw-bell-sw' }, svg(bellSVG)));
  const rings = h('i', { class: 'rw-rings', 'aria-hidden': 'true' }, h('b'), h('b'), h('b'));
  const shrine = h('div', { class: 'rw-shrine' }, h('i', { class: 'rw-rays' }), mandala(24, 'rw-halo'), svg(ganeshSVG('', 'rwo'), 'rw-gn'), art.ganesha ? h('img', { class: 'rw-gn-art', src: art.ganesha, alt: 'Shri Ganesh', decoding: 'async', fetchpriority: 'high' }) : null);
  const lamps = h('div', { class: 'rw-lamps', 'aria-hidden': 'true' }, Array.from({ length: 7 }, (_, i) => h('i', { style: `--k:${Math.abs(i - 3)}` }, svg(diyaSVG))));
  const kick = h('div', { class: 'rw-kick' }, h('b', { text: 'Ring the bell' }), h('span', { text: 'and begin with Ganesh ji’s blessing' }));
  const blessing = h('p', { class: 'rw-bless', lang: 'hi', 'aria-live': 'polite' }), words = h('div', { class: 'rw-words', 'aria-live': 'polite' });
  const mala = h('div', { class: 'rw-mala', 'aria-hidden': 'true' }), cv = h('canvas', { class: 'rw-dust', 'aria-hidden': 'true' });
  if (art.ganesha) shrine.classList.add('has-art');
  s.stage.append(h('div', { class: 'rw-night', 'aria-hidden': 'true' }), shrine, lamps, mala, cv, rings, bell, kick, blessing, words);

  const speak = () => { blessing.textContent = '॥ श्री गणेशाय नमः ॥'; };
  const reveal = () => { if (words.childElementCount) return; const who = s.names, d = at(cover.date, cover.time);   // the names only appear once the guest has rung the bell
    words.append(h('p', { class: 'rw-w-n' }, h('span', { text: who[0] || '' }), who[1] ? h('i', { text: '&' }) : null, who[1] ? h('span', { text: who[1] }) : null), h('p', { class: 'rw-w-d', text: [d && fmtDate(d, { day: 'numeric', month: 'long', year: 'numeric' }), cover.city].filter(Boolean).join(' · ') })); };
  // two garlands, threaded flower by flower from the top corners, meeting in a knot under Ganesh ji (the varmala)
  const thread = () => { const W = s.stage.clientWidth, H = s.stage.clientHeight, half = Math.min(W / 2 + 12, 430), cx = W / 2, sr = shrine.getBoundingClientRect(), y1 = Math.min(H * .8, sr.bottom - s.stage.getBoundingClientRect().top + 26), y0 = H * .02, k = Math.max(.8, Math.min(1.15, W / 420)); let out = '';
    for (const dir of [-1, 1]) { const p = t => { const x0 = cx + dir * half, qx = cx + dir * half * .92, u = 1 - t; return [u * u * x0 + 2 * u * t * qx + t * t * cx, u * u * y0 + 2 * u * t * (y1 * 1.04) + t * t * y1]; };
      let len = 0, a = p(0); const pts = [[0, a]]; for (let t = .004; t <= 1.0001; t += .004) { const b = p(t); len += Math.hypot(b[0] - a[0], b[1] - a[1]); a = b; pts.push([len, b]); }
      const n = Math.round(len / (13.5 * k)); let j = 0; for (let i = 0; i <= n; i++) { while (j < pts.length - 1 && pts[j][0] < i * len / n) j++; const [x, y] = pts[j][1], f = [0, 2, 1, 2][i % 4], z = k * [1.02, 1.05, 1.18, 1.05][i % 4]; out += `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${z.toFixed(2)}) rotate(${(i * 47) % 360})"><use href="#rw-f${f}" style="--i:${i}"/></g>`; } }
    out += `<g transform="translate(${cx} ${y1})"><g class="rw-knot">${Array.from({ length: 9 }, (_, i) => { const r = i ? 17 * k : 0, a = i * Math.PI / 4; return `<use href="#rw-f${i ? i % 2 : 1}" transform="translate(${(Math.cos(a) * r).toFixed(1)} ${(Math.sin(a) * r).toFixed(1)}) scale(${(i ? 1.15 : 1.9) * k})"/>`; }).join('')}<path d="M-5 ${22 * k}C-12 ${40 * k} -10 ${52 * k} -14 ${64 * k}M5 ${22 * k}C12 ${40 * k} 10 ${52 * k} 14 ${64 * k}" fill="none" stroke="${G}" stroke-width="2"/><circle cx="-14" cy="${66 * k}" r="4" fill="${G}"/><circle cx="14" cy="${66 * k}" r="4" fill="${G}"/></g></g>`;
    mala.replaceChildren(svg(`<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" aria-hidden="true" focusable="false"><defs>${FLOWERS}</defs>${out}</svg>`)); };

  if (s.still) {   // less motion: one tap shows the blessing and the names, without movement
    let opened = false; const calm = () => { if (opened) return; opened = true; s.begin(); speak(); reveal(); thread(); ['is-rung', 'is-lit', 'is-form', 'is-mala', 'is-names'].forEach(s.set); s.after(2400, () => s.finish(300)); };
    bell.addEventListener('click', e => { e.stopPropagation(); calm(); }); return { auto: calm }; }

  // a temple bell, synthesised (no recording): a few inharmonic partials that ring down. Silent when the guest has turned music off.
  const chime = () => { if (s.el.querySelector('.ow-ctrls [aria-pressed]')?.getAttribute('aria-pressed') === 'false') return; const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
    try { const ac = new AC(), out = ac.createGain(); out.gain.value = .16; out.connect(ac.destination); [0, .62].forEach((dt, q) => [[523, 1, 3.4], [1046, .5, 2.4], [1318, .42, 2], [1864, .26, 1.3], [2637, .16, .8]].forEach(([f, v, len]) => { const o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime + dt; o.frequency.value = f; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v * (q ? .55 : 1), t + .006); g.gain.exponentialRampToValueAtTime(.0001, t + len); o.connect(g).connect(out); o.start(t); o.stop(t + len); })); setTimeout(() => ac.close(), 5200); } catch { /* no sound on this device */ } };

  // gold motes before the bell; petals and rice after it
  const c = cv.getContext('2d'), dpr = Math.min(2, devicePixelRatio || 1), P = []; let W = 0, H = 0, rain = 0, done = false;
  const size = () => { W = s.stage.clientWidth; H = s.stage.clientHeight; cv.width = W * dpr; cv.height = H * dpr; c.setTransform(dpr, 0, 0, dpr, 0, 0); if (done && mala.childElementCount) thread(); };
  size(); addEventListener('resize', size); s.onEnd(() => removeEventListener('resize', size));
  for (let i = 0; i < 34; i++) P.push({ k: 0, x: Math.random() * W, y: Math.random() * H, r: .6 + Math.random() * 1.5, vx: (Math.random() - .5) * .01, vy: -.006 - Math.random() * .016, p: Math.random() * 6 });
  const leaf = art.petals ? Object.assign(new Image(), { src: art.petals }) : null;   // eight painted petals in a row, 64px each
  const PET = ['#D9465F', '#F08FA0', '#B3213F', '#FFB347', '#FFE3A8'];
  loop(s, (dt, t) => { c.clearRect(0, 0, W, H); if (rain > 0) { rain -= dt; const n = Math.ceil(W / 420); for (let i = 0; i < n; i++) if (Math.random() < .5) P.push({ k: Math.random() < .3 ? 2 : 1, x: Math.random() * W, y: -14, r: 4 + Math.random() * 5, vx: (Math.random() - .5) * .05, vy: .11 + Math.random() * .13, p: Math.random() * 6, f: PET[Math.random() * PET.length | 0] }); }
    for (let i = P.length - 1; i >= 0; i--) { const m = P[i]; m.x += m.vx * dt + (m.k ? Math.sin(t / 500 + m.p) * .3 : 0); m.y += m.vy * dt; if (m.k && m.y > H + 20) { P.splice(i, 1); continue; } if (!m.k && m.y < -6) m.y = H + 6;
      if (!m.k) { c.globalAlpha = .25 + .55 * Math.sin(t / 800 + m.p) ** 2; c.fillStyle = '#F3CE84'; c.beginPath(); c.arc(m.x, m.y, m.r, 0, 6.3); c.fill(); continue; }
      c.save(); c.translate(m.x, m.y); c.rotate(m.p + t / 700); c.globalAlpha = .95; if (m.k === 2) { c.fillStyle = '#FFF4D8'; c.beginPath(); c.ellipse(0, 0, 3.4, 1.1, 0, 0, 6.3); c.fill(); } else { c.scale(1, .45 + .55 * Math.abs(Math.sin(t / 420 + m.p))); if (leaf?.naturalWidth) { const z = m.r * 3.6; c.drawImage(leaf, (Math.floor(m.p * 1.3) % 8) * 64, 0, 64, 64, -z / 2, -z / 2, z, z); c.restore(); continue; } c.fillStyle = m.f; c.beginPath(); c.moveTo(0, -m.r); c.bezierCurveTo(m.r, -m.r * .8, m.r * .9, m.r * .7, 0, m.r); c.bezierCurveTo(-m.r * .9, m.r * .7, -m.r, -m.r * .8, 0, -m.r); c.fill(); } c.restore(); }
    c.globalAlpha = 1; });

  const open = () => { if (done) return; done = true; s.begin(); chime(); navigator.vibrate?.([14, 60, 10]); s.set('is-rung');
    s.after(520, () => { s.set('is-lit'); speak(); }); s.after(1900, () => s.set('is-form')); s.after(1500, () => { rain = 3400; });
    s.after(2900, () => { thread(); s.set('is-mala'); }); s.after(4100, () => { reveal(); s.set('is-names'); });
    s.after(7300, () => { s.set('is-through'); s.leave(1000); }); };
  bell.addEventListener('click', e => { e.stopPropagation(); open(); });
  s.stage.addEventListener('click', open);   // a tap anywhere rings it: nobody is left waiting
  return { auto: open };
});

/* ═════════════════════ the website ═════════════════════ */
const PAGES = [['home', 'Home', 'home'], ['events', 'Events', 'wheel'], ['families', 'Families', 'family'], ['gallery', 'Gallery', 'frame'], ['venue', 'Venue', 'pin'], ['more', 'More', 'more']];
// the chapters in reading order, with their name in the menu
const CHAPTERS = ['home', 'story', 'events', 'families', 'gallery', 'guide', 'venue', 'rsvp', 'live', 'wishes', 'details', 'extra', 'faq', 'contact'];

export function page(root, { config, content, image, cleanups, still }) {
  const doc = root.ownerDocument, win = doc.defaultView || window, art = config.rajwada?.art || {};
  const cover = content.cover || {}, A = clean(cover.partnerA), B = clean(cover.partnerB);
  const isLive = /^\/i\//.test(win.location.pathname);
  // on the groom's family's own card his name comes first; "bride" and "groom" stay with the right person
  const groomFirst = content.couple?.sideA === 'groom', nameOf = { bride: groomFirst ? B : A, groom: groomFirst ? A : B }, host = sideOf({ side: cover.hostSide });
  const sideName = k => nameOf[k] ? `${nameOf[k]}’s side` : k === 'bride' ? 'Bride’s side' : 'Groom’s side';
  const sec = k => root.querySelector(`.sec[data-section="${k}"]`);
  const on = k => content[k] && content[k].show !== false;
  const realPhoto = ref => typeof ref === 'string' && ref.startsWith('media:') ? image(ref) : null;   // painted sample scenes never stand in for people
  const pic = (src, cls, alt = '') => src ? h('img', { class: cls, src, alt, loading: 'lazy', decoding: 'async' }) : null;
  const reveal = (el, cls = 'is-in') => { if (!el) return; if (still || !('IntersectionObserver' in win)) { el.classList.add(cls); return; }
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { el.classList.add(cls); io.unobserve(el); } }), { rootMargin: '0px 0px -12% 0px' }); io.observe(el); cleanups.push(() => io.disconnect()); };

  // what the engine built that keeps working as it is: the RSVP form, the closing (sharing), the guest greeting and the guest extras
  const rsvpSec = sec('rsvp'), closingSec = sec('closing'), customSec = root.querySelector('[data-section="custom"]'), greet = root.querySelector('.guest-greet'), demoBadge = root.querySelector('.demo-badge');
  if (demoBadge) demoBadge.textContent = 'Sample invitation';
  if (demoBadge && /^\/preview\//.test(win.location.pathname)) {   // the three versions of the sample
    const to = k => { const u = new URL(win.location.href); u.hash = ''; u.searchParams.delete('from'); if (k !== 'both') u.searchParams.set('from', k); u.searchParams.set('open', ''); return u.pathname + u.search; };
    demoBadge.replaceChildren(h('span', { text: 'Sample invitation. See the card made by:' }), h('span', { class: 'rw-ver' }, [['bride', 'Bride'], ['groom', 'Groom'], ['both', 'Both']].map(([k, t]) => h('a', { href: to(k), 'aria-current': k === host ? 'true' : null, text: t }))));
  }
  // the parts a family may add in the editor (muhurat, menu, dress code, gifts …): the engine draws them, this design gives them a chapter
  const added = [...root.querySelectorAll(':scope > .sec')].filter(s => ['star', 'journey', 'muhurat', 'people', 'dress', 'menu', 'activities', 'gifts', 'live', 'tickets', 'social'].includes(s.dataset.section || [...s.classList].find(c => c.startsWith('sec-'))?.slice(4)));
  const keep = new Set([...added, rsvpSec, closingSec, customSec, root.querySelector(':scope > .sec-memories')].filter(Boolean))   /* guest extras wait here until their pages exist */;
  root.querySelectorAll(':scope > .sec').forEach(s => { if (!keep.has(s)) s.remove(); });
  keep.forEach(s => s.classList.add('in'));
  root.classList.add('rw-on');

  const ORDER = [...CHAPTERS];
  /* ── the shell: announcement · name bar · ribbon · chapters · footer · bottom bar ── */
  const names = [A, B].filter(Boolean).join(' & ');
  const pages = {}, titles = {}, main = h('main', { class: 'rw-pages' });
  const mk = (k, title) => { const p = h('section', { class: `rw-page rw-p-${k}`, id: `rw-${k}`, 'data-page': k, 'aria-label': title }); pages[k] = p; titles[k] = title; return p; };
  const turning = [];   // the mandala behind each heading turns as the page moves
  const libArt = id => { const a = getWeddingAsset(id); return a ? h('img', { class: 'rw-lib-art', src: a.src, width: a.width, height: a.height, alt: '', loading: 'lazy', decoding: 'async' }) : ''; };   // one picture from the shared wedding library
  const pageHead = (p, hindi, title, line) => {
    const em = art.emblem?.[p.id.slice(3)], hd = h('header', { class: `rw-ph${em ? ' has-em' : ''}` }, em ? h('img', { class: 'rw-ph-em', src: em, alt: '', loading: 'lazy', decoding: 'async' }) : null, h('p', { class: 'rw-ph-hi', lang: 'hi', text: hindi }), h('h2', { class: 'rw-ph-t' }, h('span', { text: title })), line ? h('p', { class: 'rw-ph-l', text: line }) : null, h('i', { class: 'rw-hl', 'aria-hidden': 'true' })); p.append(hd); reveal(hd); };
  const corners = () => art.floral ? h('div', { class: 'rw-corners', 'aria-hidden': 'true' }, h('img', { src: art.floral, alt: '', loading: 'lazy', decoding: 'async' }), h('img', { src: art.floral, alt: '', loading: 'lazy', decoding: 'async' })) : null;
  const rsvpHref = rsvpSec ? '#rw-rsvp' : null;
  const menuBtn = (cls, ...kids) => h('button', { type: 'button', class: cls, 'aria-haspopup': 'dialog', 'aria-expanded': 'false', onclick: () => openMenu() }, kids);
  const burger = menuBtn('rw-burger', h('i', { 'aria-hidden': 'true' }), h('span', { class: 'rw-sr', text: 'Open the menu' }));
  // the masthead: who is marrying and when, from this invitation; the names glide up between the buttons as the page moves
  const wed = at(cover.date, cover.time), barLinks = [h('nav', { class: 'rw-bar-links rw-bar-l', 'aria-label': 'The wedding' }), h('nav', { class: 'rw-bar-links rw-bar-r', 'aria-label': 'For guests' })];
  const barNames = h('span', { class: 'rw-bar-nn' }, h('span', { text: A }), B ? h('i', { text: '&' }) : null, B ? h('span', { text: B }) : null);
  const bar = h('header', { class: `rw-bar${wed ? '' : ' no-date'}` }, burger, names ? h('p', { class: 'rw-bar-eb' }, h('span', { text: 'The wedding' }), ' ', h('span', { text: 'celebration of' })) : null, names ? h('a', { class: 'rw-bar-n', href: '#rw-home', 'aria-label': names }, barNames) : null,
    wed ? h('p', { class: 'rw-bar-d' }, h('i', { 'aria-hidden': 'true' }), h('time', { datetime: cover.date, text: longDate(wed) }), h('i', { 'aria-hidden': 'true' })) : null, barLinks,
    rsvpHref ? h('a', { class: 'rw-bar-rsvp', href: rsvpHref }, 'RSVP') : null, h('i', { class: 'rw-bar-line', 'aria-hidden': 'true' }));
  const annBar = h('div', { class: 'rw-ann', role: 'region', 'aria-label': 'Announcements' }), ribbon = h('section', { class: 'rw-ribbon', 'aria-label': 'Wedding events' });
  const nav = h('nav', { class: 'rw-nav', 'aria-label': 'Wedding website' }, (rsvpHref ? [...PAGES.slice(0, 2), ['rsvp', 'RSVP', 'letter'], ...PAGES.slice(2)] : PAGES).map(([k, label, ic]) => k === 'more' ? Object.assign(menuBtn('rw-nav-a', icon(ic), h('span', { text: label })), { }) : h('a', { class: `rw-nav-a${k === 'rsvp' ? ' rw-nav-r' : ''}`, href: `#rw-${k}`, 'data-k': k }, icon(ic), h('span', { text: label }))));
  nav.lastElementChild.dataset.k = 'more';
  const foot = h('footer', { class: 'rw-foot' });
  const app = h('div', { class: 'rw-app' }, annBar, bar, ribbon, main, foot, nav);
  root.append(app);

  /* ═════ HOME ═════ */
  const home = mk('home', 'Home');
  const d0 = at(cover.date, cover.time), gal = (on('gallery') && content.gallery.items) || [];
  const couplePhoto = realPhoto((gal.find(g => /forever|together|engage/i.test(g.album || '')) || {}).photo) || realPhoto((gal[0] || {}).photo);
  // the family's own photograph always comes before the design's couple
  const coupleArt = couplePhoto ? h('figure', { class: 'rw-hero-photo' }, archSVG('rw-hero-photo-arch'), img(couplePhoto, '(min-width: 800px) 360px, 62vw', 'rw-hero-photo-img', [A, B].filter(Boolean).join(' and ')))
    : art.couple ? h('img', { class: 'rw-hero-couple', src: art.couple, alt: demoBadge ? 'Sample couple in wedding dress, hands joined in welcome' : '', decoding: 'async', fetchpriority: 'high' }) : null;
  const wrap = h('div', { class: `rw-hero-wrap${art.palace ? ' has-palace' : ''}${coupleArt ? ' has-couple' : ''}${couplePhoto ? ' has-photo' : ''}` });
  const L = (cls, ...k) => h('div', { class: `rw-hl-${cls}`, 'aria-hidden': 'true' }, ...k);
  const sky = L('sky', h('i', { class: 'rw-stars' }), h('i', { class: 'rw-stars rw-stars-b' })), sun = L('sun', mandala(24, 'rw-sun-man')), pal = L('palace', art.palace ? h('img', { src: art.palace, alt: '', decoding: 'async' }) : duskPalace());
  const lamps = L('lamps', Array.from({ length: 9 }, (_, i) => h('i', { style: `--x:${[6, 88, 20, 74, 40, 94, 60, 12, 82][i]}%;--d:${-i * 2.9}s;--s:${[.9, .7, .55, 1, .45, .5, .6, .4, .5][i]};--t:${17 + (i % 4) * 4}s` })));
  const gateG = L('gate rw-gate-g'), gate = L('gate rw-gate-i');
  const inner = h('div', { class: 'rw-hero-in' },
    !coupleArt && (content.invite?.blessing ? h('div', { class: 'rw-hero-gn' }, svg(ganeshSVG('', 'rwh')), h('p', { class: 'rw-hero-bless', lang: 'hi', text: content.invite.blessing })) : null),
    coupleArt ? h('div', { class: 'rw-hero-stage' }, coupleArt, !couplePhoto && art.flowers ? h('img', { class: 'rw-hero-rose', src: art.flowers, alt: '', decoding: 'async' }) : null) : null,
    greet || null,
    h('p', { class: 'rw-hero-k' }, (cover.heading || 'Two souls. One beautiful journey.').split(/(?<=[.!?।]) +/).flatMap((x, i) => [i ? ' ' : null, h('span', { text: x })])),
    h('h1', { class: `rw-hero-n${Math.max(A.length, B.length) > 14 ? ' is-long' : ''}` }, h('span', { class: 'rw-hn rw-hn-a', text: A }), B ? h('i', { text: '&' }) : null, B ? h('span', { class: 'rw-hn rw-hn-b', text: B }) : null),
    h('p', { class: 'rw-hero-d' }, d0 ? h('time', { datetime: cover.date, text: longDate(d0) }) : null, cover.city ? h('span', { text: cover.city }) : null),
    h('div', { class: 'rw-hero-acts' }, on('events') && (content.events.items || []).some(e => e.name && e.date) ? h('a', { class: 'rw-btn rw-btn-g', href: '#rw-events' }, 'Celebrations') : null), demoBadge || null);
  const hang = art.lantern ? h('div', { class: 'rw-hang', 'aria-hidden': 'true' }, h('img', { src: art.lantern, alt: '', decoding: 'async' }), h('img', { src: art.lantern, alt: '', decoding: 'async' })) : null;
  const toranEl = L('toran', art.toran ? h('img', { src: art.toran, alt: '', decoding: 'async' }) : toranSVG());
  const hero = h('div', { class: 'rw-hero' }, sky, sun, lamps, pal, hang, toranEl, inner, gateG, gate);
  wrap.append(hero); home.append(wrap);
  // welcome: the invitation, on a scroll that unrolls
  const inv = on('invite') ? content.invite : null;
  if (inv && (inv.hosts || inv.request || inv.message || inv.verse)) {
    // both families on lines of their own; anything else stays as the family wrote it
    const hosts = clean(inv.hosts), two = /^(.{8,}?)\s+(and|&|और|एवं|तथा)\s+((?:smt|shri|sh|mr|mrs|dr|श्री|श्रीमती)\b.{6,}|(?:श्री|श्रीमती).{6,})$/i.exec(hosts);
    const ink = (el, i) => { if (el) el.style.setProperty('--i', i); return el; };
    const lines = [inv.blessing ? h('p', { class: 'rw-sc-b', lang: 'hi', text: inv.blessing }) : null, inv.verse ? h('p', { class: 'rw-sc-v', lang: 'sa', text: inv.verse }) : null,
      inv.blessing || inv.verse ? h('div', { class: 'rw-sc-line', 'aria-hidden': 'true' }, libArt('rmg-x04-divider-lotus-gold-v1')) : null,
      inv.greeting ? h('p', { class: 'rw-sc-g', text: inv.greeting }) : null,
      hosts ? h('p', { class: 'rw-sc-h' }, two ? [h('span', { text: two[1] }), ' ', h('i', { text: two[2] }), ' ', h('span', { text: two[3] })] : h('span', { text: hosts })) : null, inv.request ? h('p', { class: 'rw-sc-r', text: inv.request }) : null,
      h('p', { class: 'rw-sc-n', style: `--w:${Math.max(4, ...`${A} ${B || ''}`.split(/\s+/).map(x => x.length))}` }, h('span', { text: A }), B ? h('i', { text: inv.connector || '&' }) : null, B ? h('span', { text: B }) : null),
      inv.message ? h('p', { class: 'rw-sc-m', text: inv.message }) : null].filter(Boolean).map(ink);
    const scroll = h('div', { class: 'rw-scroll' }, h('i', { class: 'rw-roll rw-roll-t', 'aria-hidden': 'true' }),
      h('div', { class: 'rw-scroll-p' }, h('div', { class: 'rw-sc-paper' }, h('div', { class: 'rw-sc-toran', 'aria-hidden': 'true' }, libArt('rmg-x39-toran-jasmine-v1')), lines)),
      h('i', { class: 'rw-roll rw-roll-b', 'aria-hidden': 'true' }, h('b'), h('b')), h('span', { class: 'rw-sc-seal', 'aria-hidden': 'true', text: monogramOf(content) }));
    // the lower rod travels down with the cloth, so it needs to know how long the cloth is
    const long = () => scroll.style.setProperty('--H', `${scroll.querySelector('.rw-scroll-p').offsetHeight}px`);
    if (!still && 'ResizeObserver' in win) { const ro = new ResizeObserver(long); ro.observe(scroll.querySelector('.rw-scroll-p')); cleanups.push(() => ro.disconnect()); }
    // Shri Ganesh between two lamps; a tap offers flowers
    let shrine = null;
    if (art.ganesha) {
      const fall = h('div', { class: 'rw-of', 'aria-hidden': 'true' }), said = h('span', { class: 'rw-pj-say', 'aria-live': 'polite' }), lamp = () => h('span', { class: 'rw-pj-dp', 'aria-hidden': 'true' }, libArt('rmg-x22-diya-lotus-v1'));
      const offer = h('button', { type: 'button', class: 'rw-pj-btn' }, h('span', { lang: 'hi', text: 'पुष्प अर्पण' }), h('span', { text: 'Offer flowers' }));
      shrine = h('div', { class: 'rw-pj' }, h('div', { class: 'rw-pj-st' }, lamp(), h('img', { class: 'rw-wl-gn', src: art.ganesha, alt: 'Shri Ganesh', loading: 'lazy', decoding: 'async' }), lamp(), fall), offer, said);
      const give = () => {
        fall.replaceChildren(...Array.from({ length: 26 }, (_, i) => h('i', { style: `--x:${(i * 37 + Math.random() * 14) % 100}%;--p:${i % 8};--d:${(i % 9) * .13 + Math.random() * .2}s;--t:${1.7 + Math.random() * .9}s;--y:${Math.random() * 16}px;--r:${Math.round(Math.random() * 500 - 250)}deg` })));
        shrine.classList.remove('is-lit'); void shrine.offsetWidth; shrine.classList.add('is-lit'); said.textContent = ''; said.append(h('span', { lang: 'hi', text: 'शुभं भवतु' }), ' · May all be well');
      };
      offer.addEventListener('click', give); shrine.querySelector('.rw-wl-gn').addEventListener('click', give);
    }
    const w = h('div', { class: 'rw-band rw-welcome' }, corners(), shrine, h('p', { class: 'rw-ph-hi', lang: 'hi', text: 'शुभ विवाह' }), h('h2', { class: 'rw-h2', text: 'With the blessings of our families' }), cover.message ? h('p', { class: 'rw-lead', text: cover.message }) : null, scroll); home.append(w); reveal(w); reveal(scroll);
  }
  if (art.cloudPalace) { const cl = h('div', { class: 'rw-cloud', 'aria-hidden': 'true' }, h('img', { src: art.cloudPalace, alt: '', loading: 'lazy', decoding: 'async' })); home.append(cl); reveal(cl); }
  // the scratch: gold foil lies over the three tiles; a finger, a mouse or the button lifts it
  const foiled = (cd, row, tilesEl) => {
    const key = `nyotly-rw-foil:${win.location.pathname}`; let seen = false; try { seen = !demoBadge && win.localStorage.getItem(key) === '1'; } catch { /* private window */ }
    if (seen || still) return null;
    const cv = h('canvas', { class: 'rw-foil', 'aria-hidden': 'true' }), say = h('p', { class: 'rw-foil-say', 'aria-live': 'polite', text: 'Scratch the gold to see how close we are' });
    const btn = h('button', { type: 'button', class: 'rw-foil-btn', onclick: () => lift() }, 'Reveal it for me'), note = h('div', { class: 'rw-foil-note' }, say, btn);
    let g = null, W = 0, last = null, moved = 0, open = false; const im = new Image();
    const box = () => { const o = tilesEl.getBoundingClientRect(); return [...tilesEl.querySelectorAll('.rw-cd-w')].map(t => { const b = t.getBoundingClientRect(); return [b.left - o.left, b.top - o.top, b.width, b.height]; }); };
    const paint = () => { const o = tilesEl.getBoundingClientRect(); if (open || !o.width || Math.round(o.width) === W) return; W = Math.round(o.width); const k = Math.min(2, win.devicePixelRatio || 1); cv.width = o.width * k; cv.height = o.height * k; g = cv.getContext('2d', { willReadFrequently: true }); g.scale(k, k); moved = 0;
      box().forEach(([x, y, w, t]) => { g.save(); g.beginPath(); g.roundRect(x, y, w, t, w * .1); g.clip(); const f = g.createLinearGradient(x, y, x + w, y + t); [[0, '#C28B33'], [.3, '#F3D68C'], [.5, '#FFF2C6'], [.7, '#DDB055'], [1, '#B47A28']].forEach(c => f.addColorStop(...c)); g.fillStyle = f; g.fillRect(x, y, w, t);
        if (im.complete && im.naturalWidth) { g.globalAlpha = .55; g.drawImage(im, x, y, w, t); g.globalAlpha = 1; }
        const cx = x + w / 2, cy = y + t / 2, R = Math.min(w, t) * .3; g.strokeStyle = 'rgba(104,38,20,.62)'; g.lineWidth = Math.max(1, w / 80); g.translate(cx, cy);   // a small mandala on each tile
        for (let i = 0; i < 12; i++) { g.rotate(Math.PI / 6); g.beginPath(); g.moveTo(0, -R * .38); g.quadraticCurveTo(R * .3, -R * .72, 0, -R); g.quadraticCurveTo(-R * .3, -R * .72, 0, -R * .38); g.stroke(); }
        [R * .3, R * 1.16].forEach(q => { g.beginPath(); g.arc(0, 0, q, 0, 7); g.stroke(); }); g.restore(); });
      g.globalCompositeOperation = 'destination-out'; g.lineCap = g.lineJoin = 'round'; g.lineWidth = Math.max(24, o.height * .34); };
    const left = () => { const d = g.getImageData(0, 0, cv.width, cv.height).data; let n = 0, all = 0; const k = cv.width / W; box().forEach(([x, y, w, t]) => { for (let j = 4; j < t - 4; j += 5) for (let i = 4; i < w - 4; i += 5) { all++; if (d[(Math.floor((y + j) * k) * cv.width + Math.floor((x + i) * k)) * 4 + 3] > 40) n++; } }); return n / all; };
    const rub = e => { if (!g || open) return; const b = cv.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top; g.beginPath(); g.moveTo(...(last || [x - .1, y])); g.lineTo(x, y); g.stroke(); last = [x, y]; if (++moved % 5 === 0 && left() < .5) lift(); };
    function lift() { if (open) return; const had = doc.activeElement === btn; open = true; cd.classList.add('is-open'); cd.classList.remove('is-foiled'); try { if (!demoBadge) win.localStorage.setItem(key, '1'); } catch { /* private window */ }
      say.textContent = daysLine() || 'The celebration is near'; btn.remove(); if (had) { say.tabIndex = -1; say.focus({ preventScroll: true }); } setTimeout(() => cv.remove(), 900); onFoil();
      if (art.petals && cd.animate) { const o = h('div', { class: 'rw-burst', 'aria-hidden': 'true', style: `--pt:url(${art.petals})` }, Array.from({ length: 18 }, (_, i) => h('i', { style: `--k:${i % 8}` }))); tilesEl.parentNode.append(o);
        [...o.children].forEach((p, i) => { const a = (i / 18) * Math.PI * 2, d = 90 + (i * 47) % 110; p.animate([{ transform: 'translate(-50%,-50%) scale(.15)', opacity: 0 }, { transform: `translate(calc(-50% + ${Math.cos(a) * d}px),calc(-50% + ${Math.sin(a) * d * .7 - 40}px)) rotate(${i * 50}deg) scale(.55)`, opacity: 1, offset: .35 }, { transform: `translate(calc(-50% + ${Math.cos(a) * d * 1.35}px),calc(-50% + ${Math.sin(a) * d * .7 + 190}px)) rotate(${i * 50 + 260}deg) scale(.4)`, opacity: 0 }], { duration: 2300 + (i % 5) * 180, easing: 'cubic-bezier(.2,.6,.4,1)', fill: 'both' }); }); setTimeout(() => o.remove(), 3300); } }
    cv.addEventListener('pointerdown', e => { cv.setPointerCapture?.(e.pointerId); last = null; rub(e); }); cv.addEventListener('pointermove', e => { if (e.buttons) rub(e); }); ['pointerup', 'pointercancel'].forEach(k => cv.addEventListener(k, () => { last = null; if (g && !open && moved && left() < .5) lift(); }));
    cd.classList.add('is-foiled'); tilesEl.append(cv); const ro = new ResizeObserver(paint); ro.observe(tilesEl); cleanups.push(() => ro.disconnect()); im.onload = () => { if (!moved) { W = 0; paint(); } }; im.src = '/library/ivory-floral-wedding/textures/ivory-gold-foil-v1-800.webp';
    return note; };
  let foilOn = false, onFoil = () => {}; const daysLine = () => { const n = d0 ? Math.floor((d0 - Date.now()) / 864e5) : 0; return n > 1 ? `${n} days until we say forever` : n === 1 ? 'One day until we say forever' : n === 0 && d0 > Date.now() ? 'Today, we say forever' : ''; };
  // countdown: the royal arch board from the shared wedding library, with real numbers on its three tiles
  if (d0 && on('countdown')) {
    const cells = ['Days', 'Hours', 'Minutes', 'Seconds'].map(l => { const v = h('b', { text: '00' }); return { v, el: h('div', { class: 'rw-cd-w' }, v, h('small', { text: l })) }; });
    const board = getWeddingAsset('countdown-board-e-blank');
    const msg = h('p', { class: 'rw-cd-done', hidden: true }), row = h('div', { class: 'rw-cd-row', role: 'timer', 'aria-live': 'off' }, h('div', { class: 'rw-cd-board' }, h('img', { src: board.src, width: board.width, height: board.height, alt: '', loading: 'lazy', decoding: 'async' }), h('div', { class: 'rw-cd-tiles' }, cells.slice(0, 3).map(c => c.el))), cells[3].el);
    const cd = h('div', { class: 'rw-band rw-cd', id: 'rw-countdown' }, h('h2', { class: 'rw-h2', text: content.countdown?.title || 'Until we say forever' }), row, msg,
      calendarLinks({ title: `Wedding of ${[A, B].filter(Boolean).join(' & ')}`, start: d0, location: [content.venue?.name, content.venue?.address].filter(Boolean).join(', ') }));
    home.append(cd); reveal(cd);
    if (config.countdownReveal === 'scratch' && d0 > Date.now()) { const note = foiled(cd, row, row.querySelector('.rw-cd-tiles')); if (note) { foilOn = true; row.after(note); } }
    const tick = () => { const ms = d0 - Date.now();
      if (ms <= 0) { row.hidden = true; msg.hidden = false; const days = Math.floor(-ms / 864e5); msg.textContent = days < 2 ? 'The celebration has begun. Thank you for being with us.' : `Married on ${longDate(d0)}. Thank you for your blessings.`; return false; }
      const s = Math.floor(ms / 1000); [Math.floor(s / 86400), Math.floor(s / 3600) % 24, Math.floor(s / 60) % 60, s % 60].forEach((n, i) => { const t = i ? pad2(n) : String(n).padStart(2, '0'); if (cells[i].v.textContent !== t) { cells[i].v.textContent = t; if (!still) { cells[i].el.classList.remove('is-tick'); void cells[i].el.offsetWidth; cells[i].el.classList.add('is-tick'); } } }); return true; };
    if (tick()) { const id = setInterval(() => { if (!root.isConnected || !tick()) clearInterval(id); }, 1000); cleanups.push(() => clearInterval(id)); }
  }

  /* ═════ EVENTS: a page of its own, one arched card for each celebration ═════ */
  const evs = ((on('events') && content.events.items) || []).map((e, i) => ({ ...e, i, at: at(e.date, e.start), end: e.end ? at(e.date, e.end) : null })).filter(e => e.name && e.at).sort((a, b) => a.at - b.at);
  if (evs.length) {
    const p = mk('events', 'Events'), dm = d => fmtDate(d, { day: 'numeric', month: 'long' }); pageHead(p, 'शुभ अवसर', content.events.title || 'Our wedding celebrations', evs.length > 1 ? `${evs.length} celebrations, ${dm(evs[0].at) === dm(evs[evs.length - 1].at) ? `on ${dm(evs[0].at)}` : `${dm(evs[0].at)} to ${dm(evs[evs.length - 1].at)}`}` : '');
    // next up on Home
    const next = evs.find(e => (e.end || new Date(+e.at + 3 * 36e5)) > Date.now()) || evs[evs.length - 1];
    const nx = h('a', { class: 'rw-band rw-next', href: `#rw-event-${evs.indexOf(next) + 1}`, style: `--ev:${TONE[evIcon(next.name)]}` }, h('span', { class: 'rw-next-ic' }, icon(evIcon(next.name))),
      h('span', { class: 'rw-next-t' }, h('small', { text: next.at > Date.now() ? 'Next celebration' : 'The celebrations' }), h('b', { text: next.name }), h('span', { text: `${fmtDate(next.at, { weekday: 'short', day: 'numeric', month: 'short' })} · ${timeOf(next.at)}` })), icon('right', 'rw-ic rw-next-go'));
    home.append(nx); reveal(nx);
    if (evs.length > 1) home.append(h('p', { class: 'rw-next-all' }, h('a', { class: 'rw-btn rw-btn-s', href: '#rw-events' }, `See all ${evs.length} celebrations`)));
    const mixed = mixedSides(evs), venueOf = e => clean(e.address) || (clean(e.venue) && clean(e.venue) === clean(content.venue?.name) ? clean(content.venue?.address) : '');
    const ut = utsav(evs, { icon, evIcon, sideOf, sideName, mixed, hostSide: host, still, reveal, realPhoto, getAsset: getWeddingAsset, art, mandala, names, tel, clean, venueOf,
      rituals: e => RITUALS.filter(([re]) => re.test(`${e.name} ${e.description || ''}`)).slice(0, 4).map(([, n, id]) => [getWeddingAsset(id), n]).filter(([a, n]) => a && n.toLowerCase() !== clean(e.name).toLowerCase()),
      directions: e => safeLink(e.mapsUrl) || (clean(e.venue) || venueOf(e) ? `https://www.google.com/maps/dir/?api=1&destination=${placeQ(e.venue, venueOf(e))}` : '') });
    if (mixed) {   // each family holds some functions at its own home: guests can look at one side at a time
      const tabs = [['all', 'All'], ...['bride', 'groom'].filter(k => evs.some(e => sideOf(e) === k)).map(k => [k, sideName(k)])].map(([k, label], i) => h('button', { type: 'button', class: 'rw-side', 'data-side': k, 'aria-pressed': String(!i) }, label));
      tabs.forEach(b => b.addEventListener('click', () => { tabs.forEach(x => x.setAttribute('aria-pressed', String(x === b))); ut.show(b.dataset.side); ask(); }));
      p.append(h('div', { class: 'rw-sides', role: 'group', 'aria-label': 'Show celebrations of' }, tabs)); p._all = () => tabs[0].click(); }
    p.append(...[ut.nav, ut.list].filter(Boolean)); p._move = ut.move;
  }

  /* ═════ FAMILIES: each side on its own revolving gallery, then together ═════ */
  const fam = on('family') ? content.family : null, members = (fam?.members || []).filter(m => m.name);
  if (fam && (members.length || fam.brideFamily || fam.groomFamily || realPhoto(fam.bridePhoto) || realPhoto(fam.groomPhoto))) {
    const sides0 = ['bride', 'groom'].filter(k => fam[`${k}Family`] || realPhoto(fam[`${k}Photo`]) || members.some(m => m.side === k)).length;
    const p = mk('families', sides0 > 1 ? 'Families' : 'Our family'); if (sides0 < 2) { const t = nav.querySelector('[data-k="families"] span:last-child'); if (t) t.textContent = 'Family'; } pageHead(p, 'हमारा परिवार', (host === 'both' || !/two families/i.test(fam.title || '')) && fam.title || (host === 'both' ? 'Two families, one celebration' : 'With our family’s blessings'), fam.intro);
    const sides = [['bride', fam.brideTitle || 'The bride’s family', fam.brideFamily, demoBadge && art.brideFamily, nameOf.bride], ['groom', fam.groomTitle || 'The groom’s family', fam.groomFamily, demoBadge && art.groomFamily, nameOf.groom]]
      .filter(([k, , line]) => line || realPhoto(fam[`${k}Photo`]) || members.some(m => m.side === k)).sort((a, b) => (b[0] === host) - (a[0] === host));   // the family sending the card comes first
    const sheet = makeSheet(app);
    const switcher = h('div', { class: 'rw-fam-sw', role: 'tablist', 'aria-label': 'Families' });
    const panels = sides.map(([k, title, line, artSrc, who], si) => {
      const list = members.filter(m => m.side === k), own = realPhoto(fam[`${k}Photo`]);
      const tab = h('button', { type: 'button', role: 'tab', class: 'rw-fam-tab', id: `rw-fam-t${si}`, 'aria-controls': `rw-fam-p${si}` }, host === 'both' ? h('small', { text: sideName(k) }) : null, h('b', { text: title }));
      switcher.append(tab);
      const intro = h('div', { class: 'rw-fam-intro' }, own ? h('figure', { class: 'rw-fam-photo' }, img(own, '(min-width: 800px) 720px, 90vw', '', title)) : artSrc ? h('img', { class: 'rw-fam-art', src: artSrc, alt: title, loading: 'lazy', decoding: 'async' }) : h('div', { class: 'rw-fam-crest', 'aria-hidden': 'true' }, mandala(12, 'rw-fam-mandala'), h('b', { text: initials([who]).join('') || (k === 'bride' ? 'B' : 'G') })),
        h('h2', { class: 'rw-h2', text: title }), line ? h('p', { class: 'rw-fam-line', text: line }) : null);
      const panel = h('div', { class: 'rw-fam-p', id: `rw-fam-p${si}`, role: 'tabpanel', 'aria-labelledby': `rw-fam-t${si}`, hidden: true }, intro);
      if (list.length) panel.append(revolve(list, { realPhoto, sheet, still, side: k, faces: demoBadge ? art.people?.[k] : null }));
      tab.addEventListener('click', () => pick(si));
      return { tab, panel };
    });
    const pick = i => panels.forEach((x, j) => { x.panel.hidden = j !== i; x.tab.setAttribute('aria-selected', String(j === i)); x.tab.tabIndex = j === i ? 0 : -1; if (j === i && !still) { x.panel.classList.remove('is-in'); void x.panel.offsetWidth; x.panel.classList.add('is-in'); } });
    switcher.addEventListener('keydown', e => { if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { const j = (panels.findIndex(x => !x.panel.hidden) + 1) % panels.length; pick(j); panels[j].tab.focus(); } });
    if (panels.length > 1) p.append(switcher); panels.forEach(x => p.append(x.panel)); if (panels.length) pick(0);
    // together
    const both = members.filter(m => m.side === 'both');
    const tog = h('div', { class: 'rw-together' }, art.farewellArch && !art.bothFamilies ? h('img', { class: 'rw-tog-arch', src: art.farewellArch, alt: '', loading: 'lazy', decoding: 'async' }) : null,
      art.bothFamilies ? h('img', { class: 'rw-tog-art', src: art.bothFamilies, alt: 'Both families together', loading: 'lazy', decoding: 'async' }) : null,
      h('div', { class: 'rw-tog-knot', 'aria-hidden': 'true' }, h('span', { class: 'rw-tog-a', text: initials([A]).join('') }), svg(`<svg viewBox="0 0 120 40"><path d="M4 20C30 4 44 36 60 20S90 4 116 20" fill="none" stroke="${G}" stroke-width="1.6" pathLength="1"/><circle cx="60" cy="20" r="5" fill="none" stroke="${G}" stroke-width="1.6"/></svg>`, 'rw-tog-thread'), h('span', { class: 'rw-tog-b', text: initials([B]).join('') })),
      h('p', { class: 'rw-tog-t', text: 'Two families. One beautiful bond.' }),
      fam.message && !/two families\.? one beautiful bond/i.test(fam.message) ? h('p', { class: 'rw-tog-m', text: fam.message }) : null,
      fam.hosts ? h('p', { class: 'rw-tog-m', text: `Hosted by ${fam.hosts}` }) : null,
      both.length ? h('ul', { class: 'rw-tog-list' }, both.map(m => h('li', {}, h('b', { text: m.name }), m.relation ? h('span', { text: m.relation }) : null))) : null);
    if (sides.length > 1 || both.length || fam.message || fam.hosts) { p.append(tog); reveal(tog); }   // one family's card needs no "two families" panel
  }

  /* ═════ GALLERY: an exhibition wall, then the celebration in real time ═════ */
  const photos = gal.map(g => ({ ...g, res: image(g.photo) })).filter(g => g.res);
  const gp = mk('gallery', 'Gallery'); let hasGallery = false;
  if (photos.length) {
    hasGallery = true; pageHead(gp, 'सुनहरी यादें', content.gallery.title || 'Our memories', 'Swipe through the frames, tap one to see it whole');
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
    gp._show = () => { flow(); const f = rail.children[1]; if (!gp._seen && f && wall.clientWidth > 800) { gp._seen = 1; wall.scrollLeft = f.offsetLeft + f.offsetWidth / 2 - wall.clientWidth / 2; } };   // on a wide screen the wall opens with frames on both sides
  } else pageHead(gp, 'सुनहरी यादें', 'Gallery');
  // the celebration in real time: guests' photos (engine guest extras), shown after the hosts approve them
  const rt = h('div', { class: 'rw-live-gal' }, h('p', { class: 'rw-eyebrow', text: 'From our guests' }), h('h2', { class: 'rw-h2', text: 'The celebration in real time' }), libArt('photo-prints-e'));
  const rtBody = h('div', { class: 'rw-rt-body' }); rt.append(rtBody);
  gp.append(rt);

  /* ═════ MORE ═════ */
  const doorInfo = {}, door = (k, title, line, ic) => { titles[k] = title; doorInfo[k] = { line, ic }; };

  // Our story: the bride and the groom
  const cp = on('couple') ? content.couple : null;
  if (cp && (cp.nameA || cp.bioA || cp.rootsA || cp.nameB)) { const p = mk('story', 'Our story'); pageHead(p, 'हमारी कहानी', cp.title || 'Meet the couple'); storyPage(p, cp, { A, B, art: demoBadge ? art : {}, realPhoto, still, reveal }); door('story', 'Our story', 'The bride, the groom and the little things', 'heart'); }
  // Guest information: a spiral-bound journal
  const guide = guidePages(content, { evs, A, B });
  if (guide.length) { const p = mk('guide', 'Good to know'); pageHead(p, 'अतिथि देवो भव', content.info?.title || 'Good to know', content.info?.intro); p.append(journal(guide, { still })); door('guide', 'Guest information', 'Dress code, travel, stay, food and more', 'book'); }
  // Venue
  const vn = on('venue') ? content.venue : null;
  if (vn && (vn.name || vn.address || (vn.locations || []).length)) { const p = mk('venue', 'Venue'); pageHead(p, 'विवाह स्थल', vn.title || 'Venue & location'); venuePage(p, vn, content, { still, evs, art, realPhoto, reveal }); door('venue', 'Venue', clean(vn.name) || 'Map and directions', 'pin'); }
  // RSVP: the engine's own form, in a palace card
  if (rsvpSec) { const p = mk('rsvp', 'RSVP'), panel = rsvpSec.querySelector('.rsvp-panel');
    if (panel) { panel.hidden = false; rsvpSec.querySelectorAll('.rsvp-seal, .rsvp-hint').forEach(x => { x.hidden = true; }); panel.addEventListener('focusin', () => doc.dispatchEvent(new CustomEvent('nyotly:ev', { detail: { k: 'rsvp_open' } })), { once: true }); }
    pageHead(p, 'सादर आमंत्रण', content.rsvp?.title || 'Will you join us?');
    rsvpSec.querySelector('.rsvp-letter')?.remove();   // here the message is a letter of its own, always there
    const who = isLive ? rsvpSec._guest : { name: clean(new URLSearchParams(win.location.search).get('guest')).replace(/[<>]/g, '').slice(0, 60) }, letter = inviteLetter({ content, guest: who?.name ? who : null, auto: true });
    if (letter) { letter.classList.add('rw-letter'); letter.prepend(h('i', { class: 'rw-lt-c', 'aria-hidden': 'true' })); if (!isLive && !who.name) letter.append(h('p', { class: 'rl-demo', text: 'Sample: on a personal link, each guest sees their own name here.' })); p.append(letter); reveal(letter); }
    if (content.rsvp?.note) p.append(h('p', { class: 'rw-ph-l rw-lt-note', text: content.rsvp.note }));
    p.append(h('div', { class: 'rw-rsvp-card' }, archSVG('rw-rsvp-arch'), rsvpSec)); door('rsvp', 'RSVP', 'Tell us you are coming', 'letter');
  }
  // Live updates (from the family's dashboard: switched on with the live-updates release)
  const lp = mk('live', 'Live updates'), shell = art.emblem?.live, liveSay = h('p', { class: 'rw-lv-p', text: isLive ? 'The family will post what is happening now and what comes next here.' : 'On the wedding day, the family posts what is happening now and what comes next, right here.' });
  const liveCard = h('div', { class: 'rw-lv' }, h('span', { class: 'rw-lv-shell', 'aria-hidden': 'true' }, h('i'), h('i'), h('i'), shell ? h('img', { src: shell, width: 290, height: 269, alt: '', loading: 'lazy', decoding: 'async' }) : null),
    h('div', { class: 'rw-lv-t' }, h('p', { class: 'rw-lv-hi', lang: 'hi', text: 'आज का उत्सव' }), h('h2', { class: 'rw-lv-h', text: 'Live updates' }), liveSay)); lp.append(liveCard); reveal(liveCard);
  door('live', 'Live updates', 'What is happening now', 'live'); if (isLive) lp.hidden = true;   // appears when the family posts an announcement
  // Wishes
  const wp = mk('wishes', 'Wishes'), night = h('div', { class: 'rw-ws-sky', 'aria-hidden': 'true' }, Array.from({ length: 7 }, (_, i) => h('i', { style: `--x:${[8, 84, 26, 68, 46, 94, 15][i]}%;--s:${[1, .8, .6, .95, .5, .6, .7][i]};--d:${-i * 3.7}s;--t:${[19, 23, 29, 21, 31, 26, 24][i]}s` }))); wp.append(night);
  pageHead(wp, 'आशीर्वाद', 'Wedding wishes', 'Write in our wedding book, and your blessing rises like a lantern');
  const wall2 = h('div', { class: 'rw-notes' }), wishSlot = h('div', { class: 'rw-wish-slot' }); wp.append(wishSlot, wall2);
  // the open book: a few ready blessings to begin with; the form itself is the engine's own
  const wishBook = form => { const says = h('div', { class: 'rw-ws-chips', role: 'group', 'aria-label': 'Begin with a blessing' }, [['सदा सुखी रहो', 'hi'], ['Stay happy, always'], ['Congratulations to you both!']].map(([t, lang]) => h('button', { type: 'button', ...(lang ? { lang } : {}), text: t, onclick: () => { const x = form.querySelector('textarea'); if (!x || x.value.includes(t)) return; x.value = `${x.value.trim()}${x.value.trim() ? ' ' : ''}${t}`.slice(0, 500); x.focus({ preventScroll: true }); } })));
    const book = h('div', { class: 'rw-wish-card' }, h('i', { class: 'rw-ws-mark', 'aria-hidden': 'true' }), h('p', { class: 'rw-ws-k', text: 'Begin with a blessing' }), says, form); reveal(book); return book; };
  const lanternsUp = () => { if (still) return; const up = h('div', { class: 'rw-ws-up', 'aria-hidden': 'true' }, Array.from({ length: 9 }, (_, i) => h('i', { style: `--x:${8 + i * 10.5}%;--s:${(.7 + (i * 7 % 5) / 8).toFixed(2)};--d:${(i * 5 % 9) * .16}s` }))); wp.append(up); setTimeout(() => up.remove(), 7500); };
  const onWish = e => { if (e.detail?.d === 'wish') { wishSlot.querySelectorAll('.rw-ws-chips,.rw-ws-k').forEach(x => x.remove()); lanternsUp(); } }; doc.addEventListener('nyotly:ev', onWish); cleanups.push(() => doc.removeEventListener('nyotly:ev', onWish));
  door('wishes', 'Wedding wishes', 'Leave your blessings', 'quill');
  // Contact
  const ct = (on('contacts') && content.contacts.items || []).filter(x => x.name && x.phone);
  if (ct.length) { const p = mk('contact', 'Contact'); pageHead(p, 'संपर्क', content.contacts.title || 'Contact the family', content.contacts.intro);
    const ring = () => { const b = p.querySelector('.rw-ph-em'); if (!b || still) return; b.classList.remove('is-rung'); void b.offsetWidth; b.classList.add('is-rung'); };
    const face = role => { if (!demoBadge) return null; const m = /^(bride|groom).*?(father|mother|brother|sister)$/i.exec(role); return m && art.people?.[m[1].toLowerCase()]?.[m[2].toLowerCase()]; };   // painted people only on the sample; a family's card shows initials
    p.append(h('ul', { class: `rw-contacts${ct.length > 1 ? '' : ' is-one'}` }, ct.map((x, i) => { const f = face(clean(x.role)), li = h('li', { class: 'rw-contact', style: `--i:${i}` },
      h('span', { class: 'rw-ct-pic', 'aria-hidden': 'true' }, f ? h('img', { src: f, alt: '', loading: 'lazy', decoding: 'async' }) : [mandala(12, 'rw-ct-man'), h('b', { text: initials([x.name]).join('') })]),
      h('div', { class: 'rw-ct-t' }, h('h3', { text: x.name }), x.role ? h('p', { text: x.role }) : null),
      h('div', { class: 'rw-ct-acts' }, h('a', { class: 'rw-ct-call', href: `tel:${tel(x.phone)}`, 'aria-label': `Call ${x.name}`, onclick: ring }, icon('phone'), 'Call'), x.whatsapp !== false ? h('a', { class: 'rw-ct-wa', href: `https://wa.me/${wa(x.phone)}`, ...ext, 'aria-label': `WhatsApp ${x.name}`, onclick: ring }, icon('chat'), 'WhatsApp') : null)); reveal(li); return li; })));
    door('contact', 'Contact', 'Call or message the family', 'phone'); }
  // FAQs
  const fq = (on('faq') && content.faq.items || []).filter(x => x.q);
  if (fq.length) { const p = mk('faq', 'FAQs'); pageHead(p, 'आपके प्रश्न', content.faq.title || 'Questions');
    // each question gets a picture that fits it, and a button when another page answers it better
    const TOPIC = [[/child|kids|bachch|baby/i, 'outfit-kids-group', 'rsvp'], [/dress|wear|outfit|colou?r|attire/i, 'info-dress-code', 'events'], [/photo|picture|camera|video/i, 'photo-camera', 'gallery'], [/food|meal|dinner|lunch|veg|diet|jain/i, 'info-dining-thali'], [/gift|shagun|registry/i, 'info-gift', 'guide'], [/park|valet/i, 'info-parking', 'venue'], [/stay|hotel|room/i, 'info-hotel', 'guide'], [/\btime\b|arrive|when|late|early|schedule/i, 'hourglass-a', 'events'], [/where|venue|home|address|reach|location|direction/i, 'info-venue', 'events'], [/rsvp|coming|attend|reply|confirm|guests?\b/i, 'card-rsvp', 'rsvp'], [/call|contact|phone/i, 'info-phone']];
    const GO = { rsvp: 'Open the RSVP', events: 'See the events', venue: 'See the venue', guide: 'Guest information', gallery: 'Open the gallery' };
    const list = h('div', { class: 'rw-faq' }, fq.map((x, i) => { const [, id, to] = TOPIC.find(([re]) => re.test(x.q)) || [0, 'rmg-x22-diya-lotus-v1'], a = getWeddingAsset(id), can = to && pages[to] && !(to === 'gallery' && !hasGallery && !isLive);
      const d = h('details', { class: 'rw-faq-i', name: 'rw-faq', style: `--i:${i % 6}`, ...(i ? {} : { open: true }) }, h('summary', {}, h('span', { class: `rw-faq-p${id === 'card-rsvp' || id === 'outfit-kids-group' || id === 'hourglass-a' ? ' is-tall' : ''}`, 'aria-hidden': 'true' }, a ? h('img', { src: a.src, alt: '', loading: 'lazy', decoding: 'async' }) : icon('question')), h('span', { class: 'rw-faq-q', text: x.q }), h('i', { 'aria-hidden': 'true' })),
        h('div', { class: 'rw-faq-a' }, x.a ? h('p', { text: x.a }) : null, can ? h('a', { href: `#rw-${to}` }, GO[to], icon('right')) : null)); reveal(d); return d; })); p.append(list); door('faq', 'FAQs', 'Answers to common questions', 'question'); }
  if (added.length) { const nameOf = s => clean(s.querySelector('.sec-title')?.textContent), one = added.length === 1 && nameOf(added[0]) || 'Good to know', p = mk('details', one); added.forEach(s => { p.append(h('div', { class: 'rw-add' }, s)); }); door('details', one, added.map(nameOf).filter(Boolean).slice(0, 3).join(' · '), 'star'); }
  // the couple's own sections
  if (customSec) { const p = mk('extra', clean(content.custom?.title) || 'From us'); pageHead(p, 'हमारी ओर से', clean(content.custom?.title) || 'From us'); p.append(customSec);
    customSec.querySelectorAll('.sec-custom').forEach(x => { if (!x.querySelector('.custom-photo') && /live.?stream|watch.{0,24}\blive|\blive (video|telecast|webcast)/i.test(x.textContent)) x.prepend(libArt('live-stream-player-f')); });   // the family's own live-stream section gets the player picture
    door('extra', clean(content.custom?.title) || 'From us', '', 'star'); }

  /* ═════ FOOTER ═════ */
  if (closingSec) { closingSec.querySelector('.closing-msg')?.remove(); closingSec.querySelector('.closing-sig')?.remove();
    const ti = closingSec.querySelector('.closing-title'); if (ti && !ti.textContent.trim()) ti.textContent = 'With love and gratitude';   // the card is never empty
    if (!closingSec.querySelector('.closing-mono')) closingSec.prepend(h('p', { class: 'closing-mono', 'aria-hidden': 'true', text: initials([A, B].filter(Boolean)).join(' & ') })); reveal(closingSec); }
  const cols = h('div', { class: 'rw-ft-cols' }), gateArt = getWeddingAsset('rmg-x07-arch-peacock-frame-v1');
  const stars = () => svg(`<svg class="rw-ft-stars" viewBox="0 0 400 300" preserveAspectRatio="xMidYMin slice" aria-hidden="true" focusable="false">${Array.from({ length: 34 }, (_, i) => `<circle cx="${(i * 97) % 400}" cy="${(i * 53) % 290}" r="${(.5 + (i % 4) * .28).toFixed(2)}" style="--d:${(i % 7) * .6}s"/>`).join('')}</svg>`);
  const burst = n => svg(`<svg class="rw-ft-fire rw-ft-f${n}" viewBox="-50 -50 100 100" aria-hidden="true" focusable="false">${Array.from({ length: 18 }, (_, i) => `<path d="M0 -6V${i % 2 ? -34 : -47}" pathLength="1" transform="rotate(${i * 20})"/>`).join('')}</svg>`);
  foot.append(h('div', { class: 'rw-ft-sky', 'aria-hidden': 'true' }, palaceSVG(), stars(), art.farewell ? [burst(0), burst(1), burst(2), h('div', { class: 'rw-ft-art' }, h('i', { class: 'rw-ft-glow' }), gateArt ? h('img', { class: 'rw-ft-arch', src: gateArt.src, alt: '', loading: 'lazy', decoding: 'async' }) : null, h('img', { class: 'rw-ft-two', src: art.farewell, alt: '', loading: 'lazy', decoding: 'async' }))] : null),
    h('div', { class: 'rw-ft-in' },
      h('p', { class: 'rw-ft-n', style: `--L:${Math.max(A.length, (B || '').length)}` }, h('span', { text: A }), B ? h('i', { text: '&' }) : null, B ? h('span', { text: B }) : null),
      h('p', { class: 'rw-ft-d', text: [d0 && longDate(d0), cover.city].filter(Boolean).join(' · ') }),
      h('p', { class: 'rw-cl-q', text: clean(content.closing?.message) || 'Some celebrations last a day. Beautiful memories last forever.' }),
      cols, closingSec, closingSec?.querySelector('.made-with'), h('a', { class: 'rw-totop', href: '#rw-home' }, icon('up'), 'Back to the beginning')));
  reveal(foot);

  /* ── guest extras (live invitations only): wishes form, guest photo upload, approved photos and wishes ── */
  // a real invitation shows the gallery only when there is something in it: the family's photos, or guests may add theirs
  const galSync = () => { rt.hidden = isLive && !rtBody.childElementCount; gp.hidden = rt.hidden && !hasGallery; navFit(); };
  // RSVP keeps the middle: two buttons on its left, two on its right, or one and one on a very short card; the rest is in the menu
  const navFit = () => { const as = [...nav.querySelectorAll('a.rw-nav-a')], up = k => pages[k] && !pages[k].hidden, left = up('events'), side = ['families', 'gallery', 'venue'].find(up), both = left && side;
    as.forEach(a => { const k = a.dataset.k; a.hidden = !up(k) || (rsvpHref ? k === 'events' ? !both : !['home', 'rsvp'].includes(k) && !(both && k === side) : k === 'venue'); });
    nav.style.setProperty('--n', String(as.filter(a => !a.hidden).length + 1)); };
  const adopt = () => {
    const m = root.querySelector('.sec-memories'); if (!m) return false;
    const form = m.querySelector('.wish-form'), up = m.querySelector('.mem-up'), feed = m.querySelector('.mem-feed'), ann = m.querySelector('.mem-ann'), thanks = m.querySelector('.mem-thanks');
    if (form) { wishSlot.append(wishBook(form)); wp.hidden = false; }
    if (up) rtBody.append(up); if (feed) rtBody.append(feed);
    if (ann) { lp.hidden = false; announce(ann.textContent); drawMenu(); liveSay.textContent = ann.textContent; liveCard.classList.add('is-now'); }
    if (thanks) cols.before(h('p', { class: 'rw-cl-thanks', text: thanks.textContent }));
    if (feed) new MutationObserver(() => { const w = feed.querySelector('.mem-wishes'); if (w) { wall2.append(...[...w.children].map((li, i) => { li.className = 'rw-note'; li.style.setProperty('--r', `${((i * 37) % 7) - 3}deg`); return li; })); w.remove(); wp.hidden = false; drawMenu(); } }).observe(feed, { childList: true });
    galSync(); drawMenu(); m.remove(); return true;
  };
  // (called below, once the menu and the news bar exist)
  if (!isLive) {   // preview: say honestly what happens on a real invitation
    rtBody.append(h('div', { class: 'rw-rt-demo' }, icon('camera', 'rw-ic rw-rt-ic'), h('p', { text: 'On the wedding day, guests add their photos here from their personal link. Each photo appears only after the couple approves it, and approved photos can be downloaded.' })));
    const status = h('p', { class: 'rw-status', role: 'status', 'aria-live': 'polite' }), nm = h('input', { id: 'rw-wish-n', maxlength: '80', autocomplete: 'name' }), tx = h('textarea', { id: 'rw-wish-m', rows: '3', maxlength: '500' });
    const f = h('form', { class: 'rw-wish-form', novalidate: true }, h('label', { for: 'rw-wish-n', text: 'Your name' }), nm, h('label', { for: 'rw-wish-m', text: 'Your wishes for the couple' }), tx, h('button', { type: 'submit', class: 'rw-btn rw-btn-m' }, 'Send my wishes'), status);
    f.addEventListener('submit', e => { e.preventDefault(); if (!nm.value.trim() || !tx.value.trim()) { status.textContent = 'Please write your name and your wishes.'; return; } status.textContent = 'Preview only: this wish was not sent. On a real invitation it reaches the couple, who approve it before others see it.'; lanternsUp(); });
    wishSlot.append(wishBook(f));
  } else if (!wishSlot.childElementCount) { wp.hidden = true; }   // wishes are switched off: no empty page

  /* ── announcement bar: the family's own announcement first, then what is true today ── */
  const nextEv = evs.find(e => (e.end || new Date(+e.at + 3 * 36e5)) > Date.now());
  const by = content.rsvp?.deadline ? at(content.rsvp.deadline, '23:59') : null;
  const first = foilOn ? ['A surprise awaits: scratch the gold', 'countdown'] : daysLine() ? [daysLine(), 'countdown'] : null;   // the count stays a secret until the foil is off
  const news = [first && pages.home.querySelector('#rw-countdown') ? first : first && !foilOn ? [first[0], 'home'] : null,
    nextEv ? [`Next: ${nextEv.name}, ${fmtDate(nextEv.at, { day: 'numeric', month: 'long' })} at ${timeOf(nextEv.at)}`, 'events'] : null,
    rsvpSec && by && by > Date.now() ? [`Kindly RSVP by ${fmtDate(by, { day: 'numeric', month: 'long' })}`, 'rsvp'] : null].filter(Boolean);
  let annI = 0; const drawNews = () => { annBar.replaceChildren(...news.map(([t, k], i) => h('a', { class: `rw-ann-i${i ? '' : ' on'}`, href: `#rw-${k}`, ...(i ? { 'aria-hidden': 'true', tabindex: '-1' } : {}) }, h('i', { 'aria-hidden': 'true' }), h('span', { text: t })))); annI = 0; annBar.hidden = !news.length; };
  const announce = t => { news.unshift([t, 'live']); drawNews(); };
  const turnNews = () => { if (news.length < 2 || annBar.matches(':hover, :focus-within') || doc.hidden) return; const it = [...annBar.children], was = it[annI]; annI = (annI + 1) % it.length;
    it.forEach((x, i) => { const on = i === annI; x.classList.toggle('on', on); x.classList.toggle('off', x === was); if (on) { x.removeAttribute('aria-hidden'); x.removeAttribute('tabindex'); } else { x.setAttribute('aria-hidden', 'true'); x.tabIndex = -1; } }); };
  onFoil = () => { foilOn = false; const i = news.findIndex(x => x === first); if (i >= 0 && daysLine()) { news[i] = [daysLine(), 'countdown']; drawNews(); } };
  drawNews(); if (!still) { const id = setInterval(() => root.isConnected ? turnNews() : clearInterval(id), 4800); cleanups.push(() => clearInterval(id)); }

  /* ── satin ribbon: the celebrations, running past ── */
  const rb = evs.length ? evs.filter((e, i) => evs.findIndex(o => o.name === e.name && o.date === e.date) === i).map(e => [e.name, e.date, fmtDate(e.at, { day: 'numeric', month: 'short' })]) : [[names], d0 && [longDate(d0)], [cover.city]].filter(x => x && x[0]);
  let runW = 0; const runFit = () => { const one = ribbon.querySelector('.rw-rb-s'); if (!one || still) return; const w = one.offsetWidth; if (w && w !== runW) { runW = w; ribbon.style.setProperty('--run', `${Math.max(14, w / 38).toFixed(1)}s`); } };   // the same calm pace for two events or ten
  if (rb.length) { const item = ([n, iso, d]) => h('li', {}, h('b', { text: n }), d ? h('time', { datetime: iso, text: d }) : null), strip = (times, hide) => h('ul', { class: 'rw-rb-s', ...(hide ? { 'aria-hidden': 'true' } : {}) }, Array.from({ length: times }, () => rb).flat().map(item));
    const many = Math.ceil(9 / rb.length);
    if (still) ribbon.append(h('div', { class: 'rw-rb-run', tabindex: '0', role: 'group', 'aria-label': 'Events and dates' }, strip(1)));
    else { const stop = h('button', { type: 'button', class: 'rw-rb-stop', 'aria-label': 'Pause the moving ribbon', onclick: () => { const p = ribbon.classList.toggle('is-still'); stop.setAttribute('aria-label', p ? 'Play the moving ribbon' : 'Pause the moving ribbon'); } }, h('i', { 'aria-hidden': 'true' }));
      ribbon.append(h('ul', { class: 'rw-sr' }, rb.map(item)), h('div', { class: 'rw-rb-run', 'aria-hidden': 'true' }, strip(many), strip(many)), stop); }
  } else ribbon.remove();

  /* ── every chapter in order; the menu: two palace doors part on the list ── */
  const here = () => ORDER.filter(k => pages[k] && !pages[k].hidden);
  if (content.page?.order?.length) {   // the family moved the parts of their page
    const from = { story: 'couple', events: 'events', families: 'family', gallery: 'gallery', guide: 'info', venue: 'venue', rsvp: 'rsvp', extra: 'custom', faq: 'faq', contact: 'contacts' }, want = pageOrder(config, content);
    const movable = ORDER.filter(k => from[k] && want.includes(from[k])).sort((a, b) => want.indexOf(from[a]) - want.indexOf(from[b]));
    ORDER.splice(0, ORDER.length, ...ORDER.map(k => from[k] && want.includes(from[k]) ? movable.shift() : k)); }
  ORDER.forEach(k => { if (pages[k]) main.append(pages[k]); });
  // Events, Families and Gallery are pages of their own; the other chapters follow one another on the invitation
  const SOLO = ['events', 'families', 'gallery', 'rsvp'].filter(k => pages[k]);
  SOLO.forEach(k => { pages[k].classList.add('is-solo'); pages[k].append(h('p', { class: 'rw-solo-back' }, h('a', { class: 'rw-btn rw-btn-o', href: '#rw-home' }, 'Back to the invitation'))); });
  const menuList = h('ol', { class: 'rw-mn-l' }), menu = h('dialog', { class: 'rw-menu', 'aria-label': 'Menu' }, h('i', { class: 'rw-mn-door rw-mn-l1', 'aria-hidden': 'true' }), h('i', { class: 'rw-mn-door rw-mn-r1', 'aria-hidden': 'true' }),
    h('div', { class: 'rw-mn-in' }, h('button', { type: 'button', class: 'rw-round rw-mn-x', 'aria-label': 'Close the menu', onclick: () => shut() }, icon('close')), h('p', { class: 'rw-mn-n', text: names }), menuList,
      h('p', { class: 'rw-mn-d', text: [d0 && longDate(d0), cover.city].filter(Boolean).join(' · ') }))); app.append(menu);
  function drawMenu() { menuList.replaceChildren(...here().map((k, i) => h('li', { style: `--i:${i}` }, h('a', { href: `#rw-${k}` }, h('span', { text: titles[k] }))))); 
    [['story', 'events', 'families'], ['gallery', 'venue', 'faq']].forEach((ks, i) => barLinks[i].replaceChildren(...ks.filter(k => pages[k] && !pages[k].hidden).map(k => h('a', { href: `#rw-${k}`, 'data-k': k, text: titles[k] }))));
    const col = (t, ks) => { const l = ks.filter(k => pages[k] && !pages[k].hidden); return l.length ? h('nav', { 'aria-label': t }, h('b', { text: t }), l.map(k => h('a', { href: `#rw-${k}`, text: titles[k] }))) : null; };
    const place = [content.venue?.name, content.venue?.address].map(clean).filter(Boolean);
    // every page behind a small golden palace door
    const SHORT = { guide: 'Guest info', faq: 'Questions', wishes: 'Wishes', live: 'Live', extra: titles.extra, details: titles.details }, DOOR = { story: 'heart', events: 'wheel', families: 'family', gallery: 'frame', guide: 'book', venue: 'pin', wishes: 'quill', faq: 'question', contact: 'phone', live: 'live', details: 'star', extra: 'star', rsvp: 'letter' };
    cols.replaceChildren(...[h('nav', { class: 'rw-ft-doors', 'aria-label': 'All pages' }, Object.keys(DOOR).filter(k => pages[k] && !pages[k].hidden).map(k => h('a', { href: `#rw-${k}`, class: k === 'rsvp' ? 'is-r' : '' }, h('span', { 'aria-hidden': 'true' }, icon(DOOR[k])), h('b', { text: SHORT[k] || titles[k] })))),
      on('venue') && place.length ? h('a', { class: 'rw-ft-place', href: `https://www.google.com/maps/dir/?api=1&destination=${placeQ(place[0], place[1])}`, ...ext }, icon('pin'), h('span', {}, h('b', { text: place[0] }), place[1] ? h('small', { text: place[1] }) : null), h('em', { text: 'Directions' })) : null].filter(Boolean)); }
  drawMenu();
  const opens = [burger, nav.lastElementChild], shut = () => { if (!menu.open || menu.classList.contains('is-out')) return; if (still) { menu.close(); return; } menu.classList.add('is-out'); setTimeout(() => { menu.classList.remove('is-out'); menu.close(); }, 420); };
  function openMenu() { if (!menu.open) { menu.showModal(); opens.forEach(b => b.setAttribute('aria-expanded', 'true')); } }
  menu.addEventListener('close', () => opens.forEach(b => b.setAttribute('aria-expanded', 'false')));
  menu.addEventListener('cancel', e => { e.preventDefault(); shut(); });
  menuList.addEventListener('click', e => { if (e.target.closest('a')) menu.close(); });

  /* ── moving through the page: the palace door opens, headings turn, the bars follow ── */
  if (!adopt()) { if (isLive) { const mo = new MutationObserver(() => { if (adopt()) mo.disconnect(); }); mo.observe(root, { childList: true, subtree: true }); cleanups.push(() => mo.disconnect()); } }
  galSync(); drawMenu();
  let current = null, tickQ = 0, solo = '';   // solo: which page is open on its own
  const spy = () => { const y = win.innerHeight * .42; let k = solo || 'home'; if (!solo) here().forEach(x => { if (!SOLO.includes(x) && pages[x].getBoundingClientRect().top <= y) k = x; }); if (k === current) return; current = k; root.dataset.page = k;
    const n = k === 'story' ? 'home' : pages[k] && nav.querySelector(`a[data-k="${k}"]:not([hidden])`) ? k : 'more';
    nav.querySelectorAll('.rw-nav-a').forEach(a => { if (a.dataset.k === n) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    barLinks.flatMap(l => [...l.children]).forEach(a => { if (a.dataset.k === k) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    doc.dispatchEvent(new CustomEvent('nyotly:ev', { detail: { k: 'section', d: k } })); };
  const clamp = v => Math.max(0, Math.min(1, v));
  // masthead: names always fit, whatever their length; --c goes from 0 (full) to 1 (compact)
  let barY = 0, barD = 1; const barFit = () => { const W = bar.clientWidth, wide = W >= 1080, gl = burger.offsetWidth + 14, rs = bar.querySelector('.rw-bar-rsvp')?.offsetWidth || 0, gr = rs ? rs + 24 : gl; barY = annBar.hidden ? 0 : annBar.offsetHeight; barD = Math.max(1, -parseFloat(win.getComputedStyle(bar).top) || 1);
    const room = wide ? W - 2 * Math.max(...barLinks.map(l => l.offsetWidth)) - 330 : W - 36, [na, nb] = barNames.querySelectorAll('span'), first = n => n.trim().split(/\s+/)[0]; let w = 1;
    const size = two => { bar.classList.toggle('is-two', two); bar.style.setProperty('--nk', '1'); if (na) na.textContent = two ? first(A) : A; if (nb) nb.textContent = two ? first(B) : B; w = barNames.offsetWidth || 1; return Math.min(two ? .8 : 1, room / w); };
    let k = size(false); if (k < .62 && nb) k = size(true);   // very long names: first names, one above the other; the full names stay on the page below
    bar.style.setProperty('--nk', k.toFixed(3));
    bar.style.setProperty('--ns', Math.min(bar.classList.contains('is-two') ? .74 : wide ? .6 : .66, (wide ? room : W - gl - gr) / (w * k)).toFixed(3)); bar.style.setProperty('--nx', wide ? '0px' : `${(gl - gr) / 2}px`); runFit(); };
  const move = () => { tickQ = 0; if (!root.isConnected) return; const vh = win.innerHeight, max = doc.documentElement.scrollHeight - vh;
    bar.style.setProperty('--done', clamp(win.scrollY / Math.max(1, max)).toFixed(4)); const c = clamp((win.scrollY - barY) / barD); bar.style.setProperty('--c', still ? String(+(c > .5)) : c.toFixed(3)); bar.classList.toggle('is-slim', c > .5); spy(); if (solo === 'events') pages.events._move?.(vh); if (still) return;
    const r = wrap.getBoundingClientRect(), H = hero.clientHeight, W = hero.clientWidth, span = wrap.offsetHeight - H;
    if (r.bottom > 0 && span > 0) { const q = clamp((bar.offsetHeight - r.top) / span), g = clamp((q - .22) / .66), e = g * g * (3 - 2 * g);
      inner.style.transform = `translate3d(0,${(-q * 26).toFixed(2)}vh,0)`; inner.style.opacity = (1 - clamp((q - .08) / .34)).toFixed(3); inner.style.visibility = q > .45 ? 'hidden' : '';
      sun.style.transform = `translate3d(-50%,${(q * 16).toFixed(2)}vh,0) rotate(${(q * 40).toFixed(1)}deg)`; pal.style.transform = `translate3d(-50%,0,0) scale(${(1 + e * 1.9).toFixed(4)})`; toranEl.style.transform = `translate3d(0,${(-q * 60).toFixed(1)}%,0)`;
      const w = e * Math.max(W * 1.5, H * .95), t = e * H * 2.05; gate.style.clipPath = archPath(W / 2, H + 1, w, t); gateG.style.clipPath = archPath(W / 2, H + 1, w + 14 + e * 26, t + 14 + e * 40); home.style.setProperty('--wl', clamp((q - .5) / .22).toFixed(3)); home.classList.toggle('is-hero', q < .5); gate.style.opacity = gateG.style.opacity = g > .01 ? 1 : 0; }
    turning.forEach(m => { const b = m.getBoundingClientRect(); if (b.bottom > 0 && b.top < vh) m.style.transform = `translate(-50%,-50%) rotate(${((vh - b.top) * .09).toFixed(2)}deg)`; }); };
  const ask = () => { tickQ ||= win.requestAnimationFrame(move); };
  win.addEventListener('scroll', ask, { passive: true }); win.addEventListener('resize', ask); cleanups.push(() => { win.removeEventListener('scroll', ask); win.removeEventListener('resize', ask); });
  // going back from a page of its own returns to the same place on the invitation
  let homeY = 0, byLink = false;
  // pictures that load above the chapter would push it away: keep it in place for a moment, until the guest scrolls
  let letGo = () => {}; const hold = el => { letGo(); const want = parseFloat(win.getComputedStyle(el).scrollMarginTop) || 0, ro = new ResizeObserver(() => { if (Math.abs(el.getBoundingClientRect().top - want) > 4) el.scrollIntoView({ behavior: 'instant' }); }), evs = ['wheel', 'touchmove', 'keydown', 'pointerdown'];
    const stop = () => { ro.disconnect(); clearTimeout(t); evs.forEach(k => win.removeEventListener(k, stop)); }, t = setTimeout(stop, 2500); evs.forEach(k => win.addEventListener(k, stop, { passive: true })); ro.observe(main); letGo = stop; };
  cleanups.push(() => letGo());
  const route = first => { const id = win.location.hash.slice(1), el = /^rw-[a-z0-9-]+$/.test(id) ? doc.getElementById(id) : null, pg = el?.closest('.rw-page')?.dataset.page, want = SOLO.includes(pg) ? pg : '', was = solo;
    if (want !== was) { if (want && !was) homeY = win.scrollY; if (want === 'events') pages.events._all?.(); solo = want; app.classList.toggle('rw-solo', !!want); SOLO.forEach(k => pages[k].classList.toggle('is-open', k === want)); if (want === 'gallery') pages.gallery._show?.(); }
    if (was && !want && !byLink && !first) win.scrollTo({ top: homeY, behavior: 'instant' });
    else if (el) el.scrollIntoView({ behavior: want && want === was && !still ? 'smooth' : 'instant' });
    if (el && !want && !(was && !byLink)) hold(el);
    if (want && want !== was && !first) { const t = pages[want].querySelector('.rw-ph-t'); if (t) { t.tabIndex = -1; t.focus({ preventScroll: true }); } }
    byLink = false; current = null; ask(); };
  const onHash = () => { win.document.querySelectorAll('dialog.rw-lb[open], dialog.rw-sheet[open], dialog.rw-menu[open]').forEach(d => d.close()); route(); }, onLink = e => { const a = e.target.closest?.('a[href^="#rw-"]'); if (a && a.getAttribute('href') !== win.location.hash) byLink = !a.closest('.rw-solo-back'); };
  const narrow = win.matchMedia('(max-width:1079px)'), seat = () => { const m = doc.querySelector('.music-ctl:not(.music-yt-pill)'); if (!m) return; const to = narrow.matches ? bar : doc.body; if (m.parentNode !== to) to.append(m); };
  const mo = new MutationObserver(seat); mo.observe(doc.body, { childList: true }); narrow.addEventListener('change', seat); seat(); cleanups.push(() => { mo.disconnect(); narrow.removeEventListener('change', seat); });
  root.addEventListener('click', onLink); cleanups.push(() => root.removeEventListener('click', onLink));
  win.addEventListener('hashchange', onHash); cleanups.push(() => win.removeEventListener('hashchange', onHash));
  const refit = () => { if (!root.isConnected) return; barFit(); move(); }, ro = new ResizeObserver(() => win.requestAnimationFrame(refit)); [bar, annBar, ...barLinks].forEach(x => ro.observe(x)); cleanups.push(() => ro.disconnect()); doc.fonts?.ready.then(refit);
  win.requestAnimationFrame(() => { refit(); gp._show?.(); route(true); });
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
function revolve(list, { realPhoto, sheet, still, side, faces }) {
  const N = list.length, STEP = 360 / Math.max(N, 8);
  const ring = h('div', { class: 'rw-rev-ring', style: `--n:${Math.max(N, 8)}` });
  const cards = list.map((m, i) => { const ph = realPhoto(m.photo), face = faces?.[clean(m.relation).toLowerCase()];
    const c = h('button', { type: 'button', class: 'rw-rev-c', style: `--a:${i * STEP}deg`, 'aria-label': `${m.relation ? m.relation + ': ' : ''}${m.name}` },
      h('span', { class: 'rw-rev-pic' }, ph ? img(ph, '220px', 'rw-rev-img', m.name) : face ? h('img', { class: 'rw-rev-face', src: face, alt: '', loading: 'lazy', decoding: 'async' }) : h('span', { class: 'rw-rev-ini', 'aria-hidden': 'true' }, mandala(10, 'rw-rev-mandala'), h('b', { text: initials(m.name.split(/\s*&\s*/)).slice(0, 2).join('') }))),
      m.relation ? h('small', { text: m.relation }) : null, h('b', { text: m.name }));
    ring.append(c); return { c, m, ph, face }; });
  const stage = h('div', { class: `rw-rev rw-rev-${side}` }, ring);
  const prev = h('button', { type: 'button', class: 'rw-round', 'aria-label': 'Previous' }, icon('left')), next = h('button', { type: 'button', class: 'rw-round', 'aria-label': 'Next' }, icon('right'));
  const label = h('p', { class: 'rw-rev-label', 'aria-live': 'polite' });
  let cur = 0, turn = 0;
  const go = k => { const n = ((k % N) + N) % N; turn = N < 8 ? n * STEP : turn + ((((n - cur) % N) + N + Math.floor(N / 2)) % N - Math.floor(N / 2)) * STEP; cur = n; ring.style.setProperty('--turn', `${-turn}deg`);
    cards.forEach((x, j) => { x.c.classList.toggle('on', j === n); x.c.tabIndex = j === n ? 0 : -1; x.c.setAttribute('aria-hidden', String(j !== n)); });
    label.textContent = `${pad2(n + 1)} / ${pad2(N)}`; };
  cards.forEach((x, j) => x.c.addEventListener('click', () => { if (j !== cur) return go(j);
    sheet.open(x.m.relation || 'Family', [x.ph ? img(x.ph, '(min-width: 700px) 480px, 86vw', 'rw-sheet-img', x.m.name) : x.face ? h('img', { class: 'rw-sheet-face', src: x.face, alt: '', decoding: 'async' }) : h('span', { class: 'rw-sheet-ini', 'aria-hidden': 'true', text: initials(x.m.name.split(/\s*&\s*/)).slice(0, 2).join('') }), h('p', { class: 'rw-sheet-n', text: x.m.name })]); }));
  prev.addEventListener('click', () => go(cur - 1)); next.addEventListener('click', () => go(cur + 1));
  stage.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { e.preventDefault(); go(cur + 1); cards[cur].c.focus({ preventScroll: true }); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(cur - 1); cards[cur].c.focus({ preventScroll: true }); } });
  swipe(stage, d => go(cur + d)); go(0);
  return h('div', { class: 'rw-rev-wrap' }, stage, N > 1 ? h('div', { class: 'rw-ch-ctrl' }, prev, label, next) : null, h('p', { class: 'rw-hint', text: N > 1 ? 'Swipe to turn · tap the front portrait to see it large' : 'Tap the portrait to see it large' }));
}

/* Our story: the bride and the groom come in from either side; each opens four notes */
function storyPage(p, c, { A, B, art, realPhoto, still, reveal }) {
  const NOTES = [['roots', 'Roots', 'roots', 'lotus-pink-bud'], ['journey', 'Journey', 'path', 'info-map'], ['world', 'World', 'globe', 'rmg-x28-birdcage-v1'], ['secrets', 'Little Secrets', 'key', 'palace-jharokha']], artOf = id => { const a = getWeddingAsset(id); return a && h('img', { src: a.src, width: a.width, height: a.height, alt: '', loading: 'lazy', decoding: 'async' }); };
  const person = (k, first, who, artSrc) => {
    const name = clean(c['name' + k]) || first, ph = realPhoto(c['photo' + k]), pos = k === 'A' ? 'Her' : 'His';
    const notes = NOTES.map(([f, label, ic, pc]) => [f, `${who === 'bride' ? 'Her' : who === 'groom' ? 'His' : pos} ${label}`, ic, clean(c[f + k]) || (f === 'journey' ? [c['edu' + k], c['work' + k]].filter(Boolean).join(' · ') : f === 'world' ? clean(c['hobbies' + k]) : ''), pc]).filter(n => n[3]);
    const text = h('div', { class: 'rw-note-open', 'aria-live': 'polite' });
    const btns = notes.map(([f, label, ic, t, pc], i) => { const b = h('button', { type: 'button', class: 'rw-pn', 'aria-expanded': 'false', style: `--i:${i}` }, h('i', { 'aria-hidden': 'true' }, artOf(pc) || icon(ic)), h('span', { text: label }));
      b.addEventListener('click', () => { const open = b.getAttribute('aria-expanded') !== 'true'; btns.forEach(x => x.setAttribute('aria-expanded', 'false')); b.setAttribute('aria-expanded', String(open));
        text.replaceChildren(...(open ? [h('div', { class: 'rw-letter-in' }, h('b', { text: label }), h('p', { text: t }))] : [])); text.classList.toggle('is-open', open); if (open && !still) { text.classList.remove('is-swap'); void text.offsetWidth; text.classList.add('is-swap'); } }); return b; });
    const card = h('article', { class: `rw-person rw-person-${who}` },
      h('p', { class: 'rw-person-k', text: who === 'bride' ? 'The bride' : who === 'groom' ? 'The groom' : '' }),
      h('div', { class: 'rw-person-pic' }, jharokha(ph ? { src: ph.src, photo: true, alt: name } : { src: artSrc, person: true, alt: artSrc ? `Sample portrait for ${name}` : '' }), ph || artSrc ? null : h('b', { class: 'rw-person-ini', 'aria-hidden': 'true', text: initials([name]).join('') }), h('div', { class: 'rw-petals', 'aria-hidden': 'true' }, Array.from({ length: 7 }, (_, i) => h('i', { style: `--x:${[8, 24, 41, 58, 73, 88, 50][i]}%;--d:${-i * 1.7}s;--t:${8 + (i * 3) % 5}s` })))),
      h('h2', { class: 'rw-person-n', style: `--w:${Math.max(...name.split(/\s+/).map(x => x.length))}`, text: name }), c['nickname' + k] ? h('p', { class: 'rw-person-nick', text: `Fondly called ${c['nickname' + k]}` }) : null,
      c['bio' + k] ? h('p', { class: 'rw-person-bio', text: c['bio' + k] }) : null,
      notes.length ? h('div', { class: 'rw-pnotes' }, btns) : null, text,
      c['message' + k] ? h('blockquote', { class: 'rw-person-q', text: c['message' + k] }) : null);
    reveal(card); return card;
  };
  const sideA = c.sideA === 'groom' ? 'groom' : 'bride', sideB = sideA === 'bride' ? 'groom' : 'bride';
  if (art.ring && art.tender) { const rg = h('div', { class: 'rw-ring', 'aria-hidden': 'true' }, art.ribbon ? h('img', { class: 'rw-ring-rb', src: art.ribbon, alt: '', loading: 'lazy', decoding: 'async' }) : null, h('div', { class: 'rw-ring-in' }, h('img', { src: art.tender, alt: '', loading: 'lazy', decoding: 'async' })), h('img', { class: 'rw-ring-fr', src: art.ring, alt: '', loading: 'lazy', decoding: 'async' })); p.append(rg); reveal(rg); }
  p.append(h('div', { class: 'rw-pair' }, person('A', A, sideA, art[sideA]), person('B', B, sideB, art[sideB])));
  const lt = (c.littleThings || []).filter(x => x.label && (x.a || x.b));
  // the ring game played after the pheras: a bowl of petals, and each time a hand goes in it finds one little thing about the two
  if (lt.length) { const nA = clean(c.nameA) || A, nB = clean(c.nameB) || B, bowlArt = getWeddingAsset('petal-bowl-brass'), rows = lt.map(x => h('div', { class: 'rw-lt-row' }, h('dt', { text: x.label }), h('dd', { class: 'rw-lt-a' }, h('span', { class: 'rw-sr', text: `${nA}: ` }), x.a || '—'), h('dd', { class: 'rw-lt-b' }, h('span', { class: 'rw-sr', text: `${nB}: ` }), x.b || '—')));
    const list = h('dl', { class: 'rw-lt', 'aria-live': 'polite' }, still ? rows : null), head = h('div', { class: 'rw-lt-head', 'aria-hidden': 'true' }, h('b', { text: nA }), h('i'), h('b', { text: nB })); let n = 0;
    const t = h('div', { class: 'rw-little' }, h('h2', { class: 'rw-h2', text: 'The little things that make us, us' }));
    if (still) t.append(head, list);
    else {
      const say = h('p', { class: 'rw-lt-say', text: 'Feel under the petals. Something about us is hidden there.' }), bowl = h('button', { type: 'button', class: 'rw-lt-bowl', 'aria-label': 'Reach into the bowl of petals' }, h('i', { class: 'rw-lt-ripple', 'aria-hidden': 'true' }), bowlArt ? h('img', { src: bowlArt.src, width: bowlArt.width, height: bowlArt.height, alt: '', loading: 'lazy', decoding: 'async' }) : null);
      const all = h('button', { type: 'button', class: 'rw-lt-all', text: 'Show them all' }), done = () => { say.textContent = 'That is everything in the bowl.'; all.hidden = true; bowl.disabled = true; t.classList.add('is-done'); };
      const take = () => { if (n >= rows.length) return; t.classList.add('is-on'); list.append(rows[n]); n++; if (n >= rows.length) done(); else say.textContent = `${n} found, ${rows.length - n} still under the petals.`; };
      bowl.addEventListener('click', () => { take(); bowl.classList.remove('is-dip'); void bowl.offsetWidth; bowl.classList.add('is-dip'); const o = h('span', { class: 'rw-lt-toss', 'aria-hidden': 'true', style: art.petals ? `--pt:url(${art.petals})` : '' }, Array.from({ length: 12 }, (_, i) => h('i', { style: `--a:${-160 + i * 12}deg;--p:${i % 8};--l:${70 + (i * 37) % 60}px` }))); bowl.append(o); setTimeout(() => o.remove(), 1500); });
      all.addEventListener('click', () => { while (n < rows.length) take(); });
      t.append(bowl, say, all, head, list); }
    p.append(t); reveal(t); }
  const tg = h('div', { class: 'rw-story-tog' }, h('div', { class: 'rw-st-knot', 'aria-hidden': 'true' }, svg(`<svg viewBox="0 0 360 120" focusable="false"><g fill="none" stroke-linecap="round" stroke-linejoin="round">${[['#74182B', '#A93A50', 'M-6 34C60 20 96 88 150 74C196 62 206 26 180 24C152 22 156 78 188 84C214 88 224 62 206 52'], ['#C99A3F', '#F3D68C', 'M366 34C300 20 264 88 210 74C164 62 154 26 180 24C208 22 204 78 172 84C146 88 136 62 154 52']].map(([a, b, d]) => `<path d="${d}" pathLength="1" stroke="${a}" stroke-width="15"/><path d="${d}" pathLength="1" stroke="${b}" stroke-width="4" stroke-opacity=".75"/>`).join('')}<path class="t" d="M154 52l-10 -3M206 52l10 -3" stroke="#74182B" stroke-width="0"/></g></svg>`), h('b', { text: initials([A]).join('') }), h('b', { text: initials([B]).join('') })),
    c.story ? h('p', { class: 'rw-st-story', text: c.story }) : null, h('p', { class: 'rw-st-t', text: 'Two stories. One forever.' }));
  p.append(tg); reveal(tg);
}

/* the guest journal's pages, built only from what the couple filled in */
function guidePages(content, { evs }) {
  const on = k => content[k] && content[k].show !== false;
  const info = (on('info') && content.info.items || []).filter(i => i.title || i.text), used = new Set();
  const take = re => { const r = info.filter((x, i) => !used.has(i) && re.test(`${x.icon} ${x.title}`)); r.forEach(x => used.add(info.indexOf(x))); return r; };
  const txt = (...xs) => xs.flat().filter(Boolean);
  const st = on('stay') ? content.stay : {}, pages = [];
  // pictures from the shared wedding library; travel and food pictures follow the family's own words, so nothing is shown that they did not mention
  const says = (t, list) => list.filter(([re]) => re.test(t)).map(([, id]) => id);
  const ART = { venue: () => ['info-venue'], directions: () => ['info-map'], parking: t => [/valet/i.test(t) ? 'info-valet' : 'info-parking'], stay: () => ['info-hotel', 'hotel-key'], schedule: () => ['info-coordinator'], gifts: t => { const g = says(t, [[/presence|blessing/i, 'blessing-thali-b'], [/shagun|envelope|\bcard\b/i, 'shagun-envelopes-om'], [/registry|wish ?list/i, 'gift-registry-clipboard'], [/hamper/i, 'gift-hamper-lily'], [/return (gift|favou?r)/i, 'return-favours']]); return g.length ? g.slice(0, 4) : ['gift-box-lotus-tag']; }, contacts: () => ['info-phone'], faqs: () => ['info-help-desk'],
    travel: t => says(t, [[/airport|flight|\bfly/i, 'info-airport'], [/railway|train|junction/i, 'info-railway'], [/\bbus|coach|shuttle/i, 'info-bus'], [/pick-?\s?up|\bcab|taxi/i, 'info-pickup-car'], [/\brain|shower|monsoon/i, 'weather-rain'], [/sunny|sunshine|warm days/i, 'weather-sunny'], [/cold nights?|cool (nights?|evenings?)/i, 'weather-night']]),
    requests: t => says(t, [[/wheelchair|step-free|ramp|accessib/i, 'info-wheelchair']]),
    food: t => [...says(t, [[/mithila|maithil/i, 'food-mithila-thali'], [/chaat|golgapp|pani ?puri/i, 'food-chaat'], [/live (food )?(counter|station)/i, 'food-live-counter'], [/buffet/i, 'food-buffet'], [/mithai|sweets|laddu/i, 'food-mithai'], [/dessert|ice.?cream|kulfi/i, 'food-desserts'], [/children|kids/i, 'food-kids-plate']]), 'food-handi-flowers'].slice(0, 4) };
  const artFor = (k, body) => { const a = (ART[k] ? ART[k](body.map(x => x.textContent).join(' ')) : []).map(getWeddingAsset).filter(Boolean); return a.length ? h('div', { class: `rw-jart${a.length > 1 ? ' is-many' : ''}`, 'aria-hidden': 'true' }, a.map(x => h('img', { src: x.src, width: x.width, height: x.height, alt: '', loading: 'lazy', decoding: 'async' }))) : null; };
  const P = (k, title, ic, body) => { body = body.filter(Boolean); if (body.length) pages.push({ k, title, ic, body: [artFor(k, body), ...body].filter(Boolean) }); };
  const blk = (t, b) => b ? h('div', { class: 'rw-jb' }, t ? h('h4', { text: t }) : null, h('p', { text: b })) : null;
  const infoBlocks = list => list.map(x => blk(x.title, x.text));
  const dress = evs.filter(e => e.dressCode);
  const looks = [...new Set(dress.map(e => /haldi/i.test(e.name) ? 'haldi' : /mehe?ndi/i.test(e.name) ? 'mehendi' : /sangeet|cocktail/i.test(e.name) ? 'sangeet' : /jaimala|phera|wedding|shaadi|vivah/i.test(e.name) ? 'wedding' : /reception/i.test(e.name) ? 'reception' : null).filter(Boolean))];   // outfit ideas from the shared wedding library
  const lookbook = looks.map(k => DressCodeIllustration({ event: k, label: { haldi: 'Haldi', mehendi: 'Mehendi', sangeet: 'Sangeet', wedding: 'Wedding', reception: 'Reception' }[k] })).filter(Boolean);
  P('dress', 'Dress code', 'dress', [lookbook.length ? h('div', { class: 'rw-looks', tabindex: '0', role: 'group', 'aria-label': 'Outfit ideas' }, lookbook) : null, dress.length ? h('ul', { class: 'rw-jd' }, dress.map(e => h('li', { style: `--ev:${TONE[evIcon(e.name)]}` }, h('i', { 'aria-hidden': 'true' }), h('b', { text: e.name }), h('span', { text: e.dressCode })))) : null, ...infoBlocks(take(/dress|attire|wear/i))]);
  // the venue, the programme, contacts and questions have chapters of their own: the journal keeps to what is said nowhere else
  P('directions', 'Directions', 'path', infoBlocks(take(/direction|route|how to reach/i)));
  P('parking', 'Parking', 'car', infoBlocks(take(/park/i)));
  const hotels = (st.hotels || []).filter(x => x.name);
  P('stay', 'Accommodation', 'bed', [st.intro ? h('p', { text: st.intro }) : null, ...hotels.map(x => h('div', { class: 'rw-jb' }, h('h4', { text: x.name }), x.address ? h('p', { text: x.address }) : null,
    x.checkIn || x.checkOut ? h('p', { class: 'rw-muted', text: txt(x.checkIn ? `Check-in ${timeOf(new Date(`2000-01-01T${x.checkIn}:00+05:30`))}` : '', x.checkOut ? `Check-out ${timeOf(new Date(`2000-01-01T${x.checkOut}:00+05:30`))}` : '').join(' · ') }) : null,
    x.note ? h('p', { text: x.note }) : null, h('p', { class: 'rw-j-acts' }, safeLink(x.bookingUrl) ? h('a', { class: 'rw-btn rw-btn-s', href: safeLink(x.bookingUrl), ...ext }, 'Book') : null, x.phone ? h('a', { class: 'rw-btn rw-btn-s', href: `tel:${tel(x.phone)}` }, 'Call') : null))), ...infoBlocks(take(/stay|hotel|accommod/i))]);
  P('travel', 'Travel', 'plane', [blk('Pickup & drop', st.pickup), (st.shuttles || []).filter(x => x.route).length ? h('ul', { class: 'rw-jl' }, st.shuttles.filter(x => x.route).map(x => h('li', {}, h('b', { text: x.route }), x.times ? h('span', { text: x.times }) : null))) : null, ...infoBlocks(take(/travel|weather|transport|flight|train/i))]);
  P('food', 'Food & dining', 'food', infoBlocks(take(/food|dining|menu|meal|cuisine/i)));
  P('requests', 'Special requests', 'hand', infoBlocks(take(/request|access|need/i)));
  P('gifts', 'Gifts', 'gift', infoBlocks(take(/gift|shagun|present/i)));
  const ct = (st.contacts || []).filter(x => x.name && x.phone);
  P('contacts', 'Stay & travel help', 'phone', [ct.length ? h('ul', { class: 'rw-jl' }, ct.map(x => h('li', {}, h('b', { text: x.name }), h('span', {}, x.role ? `${x.role} · ` : '', h('a', { href: `tel:${tel(x.phone)}`, text: x.phone }))))) : null]);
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

/* Venue: the palace seen through a golden jharokha, then the road through every place of the celebrations, then how to get there */
const JHAROKHA = 'M8 398V176C8 150 22 134 40 126C44 98 64 80 88 76C98 48 126 34 146 30C152 20 156 12 160 4C164 12 168 20 174 30C194 34 222 48 232 76C256 80 276 98 280 126C298 134 312 150 312 176V398Z';
let windowN = 0;
function jharokha(pic) {   // a scalloped window; the picture inside is the family's own venue photo, or the painted courtyard at dusk
  const id = `rwjh${++windowN}`, image = `<image class="rw-jh-pic" ${pic.photo ? 'x="0" y="0" width="320" height="404" preserveAspectRatio="xMidYMid slice"' : pic.person ? 'x="12" y="-26" width="296" height="424" preserveAspectRatio="xMidYMax meet"' : 'x="-94" y="96" width="438" height="310" preserveAspectRatio="xMidYMax slice"'}/>`, el = svg(`<svg class="rw-jh" viewBox="0 0 320 404" ${pic.alt ? `role="img"` : 'aria-hidden="true"'} focusable="false"><defs><clipPath id="${id}c"><path d="${JHAROKHA}"/></clipPath><clipPath id="${id}p"><path d="M8 396V-40H312V396Z"/></clipPath><linearGradient id="${id}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A1230"/><stop offset=".34" stop-color="#A23A47"/><stop offset=".58" stop-color="#EE9A62"/><stop offset=".78" stop-color="#FCDDA6"/><stop offset="1" stop-color="#F6E3BE"/></linearGradient><linearGradient id="${id}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F8E3A6"/><stop offset=".45" stop-color="#BE8C3C"/><stop offset=".7" stop-color="#F3D68E"/><stop offset="1" stop-color="#A8752B"/></linearGradient></defs>
    <g clip-path="url(#${id}c)"><rect width="320" height="404" fill="url(#${id}s)"/><g class="rw-jh-stars" fill="#FFF1C9"><circle cx="96" cy="108" r="1.3"/><circle cx="128" cy="78" r="1"/><circle cx="206" cy="92" r="1.4"/><circle cx="240" cy="122" r="1"/><circle cx="70" cy="146" r="1"/><circle cx="182" cy="62" r="1"/><circle cx="262" cy="150" r="1.3"/></g>${pic.person ? `<g class="rw-jh-halo" fill="none" stroke="#FFE2A0">${Array.from({ length: 24 }, (_, i) => `<path d="M160 ${i % 2 ? 74 : 60}V96" stroke-width="${i % 2 ? 1.2 : 2}" transform="rotate(${i * 15} 160 172)"/>`).join('')}<circle cx="160" cy="172" r="70" stroke-width="1.4"/><circle cx="160" cy="172" r="62" stroke-width="3" stroke-dasharray=".1 9.6" stroke-linecap="round"/></g><circle cx="160" cy="172" r="58" fill="#FFE9B0" opacity=".55"/>` : pic.photo ? '' : '<circle class="rw-jh-sun" cx="160" cy="176" r="34" fill="#FFE9B0"/>'}${pic.person ? '' : image}</g>
    <path d="${JHAROKHA}" fill="none" stroke="url(#${id}g)" stroke-width="7" stroke-linejoin="round"/>${pic.person ? `<g clip-path="url(#${id}p)">${image}</g><path d="M8 398H312" stroke="url(#${id}g)" stroke-width="7"/>` : ''}</svg>`);
  if (pic.src) el.querySelector('image').setAttribute('href', pic.src); else el.querySelector('image').remove();
  if (pic.alt) el.setAttribute('aria-label', pic.alt); return el;
}
function venuePage(p, vn, content, { still, evs, art, realPhoto, reveal }) {
  const key = t => bare(t).toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim(), named = (vn.locations || []).filter(l => l.name || l.address);
  const places = []; const add = l => { const k = key(l.name || l.address), was = places.find(x => x.k === k && (!l.address || !x.address || key(l.address) === key(x.address))); if (was) { for (const f of ['address', 'landmark', 'mapsUrl', 'label']) was[f] ||= l[f]; return was; } const x = { ...l, k, name: clean(l.name), address: clean(l.address), evs: [] }; places.push(x); return x; };
  const main = vn.name || vn.address ? Object.assign(add({ name: vn.name, address: vn.address, landmark: vn.landmark, mapsUrl: vn.mapsUrl }), { main: true }) : null; named.forEach(add);
  evs.forEach(e => { if (clean(e.venue) || clean(e.address)) add({ name: e.venue, address: e.address, mapsUrl: e.mapsUrl }).evs.push(e); });
  const star = main || places[0], go = l => safeLink(l.mapsUrl) || `https://www.google.com/maps/dir/?api=1&destination=${placeQ(l.name, l.address)}`;
  const when = e => `${fmtDate(e.at, { weekday: 'short', day: 'numeric', month: 'short' })}, ${timeOf(e.at)}`;

  // 1 · the window and the name plate
  const ph = realPhoto(vn.photo), pic = ph ? { src: ph.src, photo: true, alt: clean(star.name) || 'The venue' } : art.venue ? { src: art.venue } : null;
  const mapBox = h('div', { class: 'rw-vmap', hidden: true }), mapBtn = vn.showMap !== false ? h('button', { type: 'button', class: 'rw-btn rw-btn-o', 'aria-expanded': 'false' }, icon('globe'), h('span', { text: 'See the map' })) : null;
  mapBtn?.addEventListener('click', () => { const open = mapBox.hidden; mapBox.hidden = !open; mapBtn.setAttribute('aria-expanded', String(open)); mapBtn.lastChild.textContent = open ? 'Hide the map' : 'See the map';
    if (open && !mapBox.childElementCount) mapBox.append(h('iframe', { title: `Map: ${clean(star.name) || 'venue'}`, src: `https://maps.google.com/maps?q=${placeQ(star.name, star.address)}&z=15&output=embed`, loading: 'lazy', referrerpolicy: 'no-referrer-when-downgrade', allowfullscreen: true })); });
  const plate = h('div', { class: 'rw-vplate' }, star.label ? h('p', { class: 'rw-vplate-k', text: star.label }) : null, h('h3', { text: star.name || 'The venue' }), star.address ? h('p', { class: 'rw-vplate-a', text: star.address }) : null,
    star.landmark ? h('p', { class: 'rw-vplate-l' }, icon('pin'), h('span', { text: star.landmark })) : null,
    h('div', { class: 'rw-vplate-b' }, h('a', { class: 'rw-btn rw-btn-g', href: go(star), ...ext }, icon('path'), 'Get directions'), mapBtn), mapBox, vn.note ? h('p', { class: 'rw-vplate-n', text: vn.note }) : null);
  const scene = h('div', { class: `rw-vscene${pic ? '' : ' is-bare'}` }, pic ? h('div', { class: 'rw-vwin' }, art.lantern ? [h('img', { class: 'rw-vlamp', src: art.lantern, alt: '', loading: 'lazy', decoding: 'async' }), h('img', { class: 'rw-vlamp is-r', src: art.lantern, alt: '', loading: 'lazy', decoding: 'async' })] : null, jharokha(pic)) : null, plate);
  p.append(scene); reveal(scene);

  // 2 · the road: every place in the order the guest will visit it, with what happens there
  const stops = places.filter(x => x.evs.length || !x.main).sort((a, b) => (a.evs[0]?.at || Infinity) - (b.evs[0]?.at || Infinity));
  if (stops.length > 1) {
    const road = h('ol', { class: 'rw-road' }, stops.map((l, i) => { const e0 = l.evs[0], ic = e0 ? evIcon(e0.name) : 'pin', his = e0 && sideOf(e0) === 'groom' && ic === 'haldi', src = his ? getWeddingAsset('groom-haldi-f')?.src : art.events?.[ic];
      const li = h('li', { class: `rw-stop${i % 2 ? ' is-r' : ''}` }, i ? svg('<svg class="rw-road-l" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path d="M0 0C0 62 100 38 100 100"/></svg>') : null,
        h('span', { class: `rw-stop-m${src ? '' : ' is-ic'}`, 'aria-hidden': 'true' }, src ? h('img', { src, alt: '', loading: 'lazy', decoding: 'async' }) : icon(ic), h('b', { text: String(i + 1) })),
        h('div', { class: 'rw-stop-t' }, h('h4', { text: l.name || l.address }), l.name && l.address ? h('p', { text: l.address }) : null,
          l.evs.length ? h('ul', {}, l.evs.map(e => h('li', {}, h('b', { text: e.name }), h('time', { datetime: e.date, text: when(e) })))) : l.label ? h('p', { class: 'rw-stop-k', text: l.label }) : null,
          h('a', { class: 'rw-stop-g', href: go(l), 'aria-label': `Directions to ${bare(l.name) || l.address}`, ...ext }, icon('pin'), 'Directions')));
      reveal(li); return li; }));
    p.append(h('div', { class: 'rw-roadw' }, h('p', { class: 'rw-road-hi', lang: 'hi', text: 'उत्सव की राह' }), h('h3', { class: 'rw-h2', text: 'The road to our celebrations' }), road));
  }

  // 3 · getting there: only what the family wrote
  const st = content.stay?.show !== false ? content.stay || {} : {}, ct = (content.contacts?.show !== false && content.contacts?.items || []).find(x => x.name && x.phone), says = clean(`${vn.publicTransport || ''} ${vn.transport || ''}`);
  const rows = [['info-pickup-car', 'Getting there', vn.transport], [/airport|flight/i.test(vn.publicTransport || '') ? 'info-airport' : /railway|train|junction|station/i.test(says) ? 'info-railway' : 'info-bus', 'Nearby transport', vn.publicTransport], [vn.valet ? 'info-valet' : 'info-parking', 'Parking', [vn.parking, vn.valet ? 'Valet available.' : ''].filter(Boolean).join(' ')], ['info-venue', 'Guest entrance', vn.entrance], ['info-wheelchair', 'Accessibility', vn.accessibility],
    ['info-hotel', 'Stay', (st.hotels || []).filter(x => x.name).map(x => x.name).join(' · ') || st.intro, { href: '#rw-guide' }, 'Details'], ['info-phone', 'Need help on the way?', ct ? `${ct.name}${ct.role ? ', ' + ct.role : ''}` : '', ct ? { href: `tel:${tel(ct.phone)}` } : null, 'Call']].filter(r => clean(r[2]));
  if (rows.length) { const ul = h('ul', { class: 'rw-way' }, rows.map(([a, t, b, link, word]) => { const pc = getWeddingAsset(a); return h('li', {}, h('span', { class: 'rw-way-p', 'aria-hidden': 'true' }, pc ? h('img', { src: pc.src, width: pc.width, height: pc.height, alt: '', loading: 'lazy', decoding: 'async' }) : icon('pin')), h('div', {}, h('b', { text: t }), h('p', { text: b })), link ? h('a', { class: 'rw-btn rw-btn-s', ...link, 'aria-label': `${word}: ${t === 'Stay' ? 'where to stay' : b}` }, word) : null); })); p.append(ul); reveal(ul); }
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
