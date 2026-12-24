// Home · "What Are We Celebrating?" — the Occasion Wheel. A ring of all 17 kinds of celebration around the NYOTLY mark. One tap chooses a
// celebration and shows its designs; a second tap on it, or on the centre, goes inside and turns the ring into that celebration's own occasions (Weddings → Engagement, Haldi, Sangeet …), eight at a time, and lays its real
// designs out as cards. The wheel turns like a real one: it drifts slowly until touched, follows a finger, glides on and settles with one piece at the top. The piece at the top is always the chosen one: coloured, named in the middle, its designs below. Built from the live catalogue; the plain links in index.html work without it. Styles: .ow-* in site.css.
import { h, reduceMotion } from './site.js';
import { designs, inCategory } from '/engine/catalogue.js';

/* round the ring: short words at the narrow top and bottom, long ones at the sides */
const ORDER = 'wedding baby parties birthday puja festivals education housewarming new-years-eve personal seasonal achievements christmas corporate community entertainment religions-international'.split(' ');
const round = l => [...l].sort((a, b) => (ORDER.indexOf(a) + 1 || 99) - (ORDER.indexOf(b) + 1 || 99));
const PAGE = { christmas: '/christmas', 'new-years-eve': '/new-years-eve' }, catHref = s => PAGE[s] || `/occasions/${s}`;
const NAME = { wedding: 'Weddings', birthday: 'Birthdays', puja: 'Religious', festivals: 'Festivals', baby: 'Baby', education: 'School', housewarming: 'Home', christmas: 'Christmas', 'new-years-eve': 'New Year', corporate: 'Corporate', parties: 'Parties', entertainment: 'Shows', achievements: 'Awards', community: 'Community', seasonal: 'Seasons', 'religions-international': 'Faiths', personal: 'Personal' };
/* what most families look for first; everything else follows in catalogue order */
const FIRST = {
  wedding: 'engagement save-the-date haldi mehendi sangeet wedding-ceremony reception wedding-anniversary', birthday: 'first-birthday kids-birthday 18th-birthday 25th-birthday 50th-birthday surprise-birthday theme-birthday birthday-party',
  puja: 'ganesh-chaturthi diwali navratri satyanarayan-katha durga-puja janmashtami lakshmi-puja mata-ki-chowki', festivals: 'diwali holi navratri raksha-bandhan karwa-chauth onam pongal lohri',
  baby: 'baby-shower naming-ceremony annaprashan mundan godh-bharai first-birthday baby-announcement cradle-ceremony', education: 'school-annual-day graduation-ceremony sports-day freshers-party school-farewell college-fest teachers-day alumni-reunion',
  housewarming: 'griha-pravesh vastu-shanti new-home-celebration shop-opening office-inauguration restaurant-opening showroom-launch griha-shanti', corporate: 'conference product-launch awards-night annual-function office-inauguration corporate-party seminar retirement-party',
  parties: 'house-party cocktail-party pool-party dinner-party theme-party get-together game-night brunch-party', seasonal: 'valentines-day-celebration mothers-day fathers-day new-years-day christmas-eve halloween international-womens-day'
};
const SHORT = { 'wedding-celebration': 'Full Wedding', 'valentines-day-celebration': 'Valentine’s Day', 'international-womens-day': 'Women’s Day', 'new-years-day': 'New Year’s Day', 'new-years-eve': 'New Year’s Eve', 'renovated-home-celebration': 'Renovated Home', 'new-apartment-celebration': 'New Apartment', 'annual-general-meeting': 'Annual Meeting', 'educational-excursion': 'Excursion', 'bachelorette-party': 'Bachelorette', 'hanuman-chalisa': 'Hanuman Chalisa', 'sundarkand-path': 'Sundarkand Path', 'school-open-house': 'Open House', 'achievement-celebration': 'Achievement', 'blood-donation-camp': 'Blood Donation', 'fruit-vegetable-day': 'Fruit & Veg Day' };
/** The name on a piece: no needless “Ceremony” or “Celebrations”, one name where the catalogue gives two. */
const nameOf = o => { if (SHORT[o.slug]) return SHORT[o.slug]; const n = o.name.split(' / ')[0], x = n.replace(/ (Ceremony|Celebrations?|Event)$/, ''); return /^(Wedding|Baby Naming|Cradle|Graduation|Award|Personal Achievement|Office|Couple|Inauguration)$/.test(x) ? n : x; };
/* line pictures on a 24 grid */
const I = {
  rings: 'M9 9a5.500 5.500 0 1 0 0 11 5.500 5.500 0 0 0 0-11zM15.500 9.200a5.500 5.500 0 1 1-2 10.400M7.500 5h3l1.300 1.500L9 9 6.200 6.500z', cake: 'M4 20h16M5 20v-7h14v7M5 15.500c1.500 1.500 3 1.500 4.700 0 1.500 1.500 3 1.500 4.600 0 1.600 1.500 3.200 1.500 4.700 0M12 13V8.500M12 5.500c-1 1-1 2 0 2.500 1-.5 1-1.500 0-2.500z',
  diya: 'M3 13h18c0 4-4 6.500-9 6.500S3 17 3 13zM12 4c-2.500 3-2.500 5 0 6.500C14.500 9 14.500 7 12 4z', kite: 'M12 3l6.500 7L12 17 5.500 10zM12 3v14M5.500 10h13M12 17c0 2-2.500 1.500-2.500 4', pram: 'M4 10h13a6.500 6.500 0 0 1-13 0zM10.500 10V3.500A6.500 6.500 0 0 1 17 10l2-4h2M7.500 20.500a1.300 1.300 0 1 0 0-.1M14 20.500a1.300 1.300 0 1 0 0-.1', cap: 'M12 5l10 4.500L12 14 2 9.500zM6 11.500V16c3 2.500 9 2.500 12 0v-4.500M22 9.500V15',
  home: 'M3.500 11.500 12 4l8.500 7.500M6 10v10h12V10M10 20v-5.500h4V20', tree: 'M12 3l4.500 6h-2.500l4 5h-3l3.500 4.500h-13L9 14H6l4-5H7.500zM12 18.500V22', clock: 'M12 3.500a8.500 8.500 0 1 0 0 17 8.500 8.500 0 0 0 0-17zM12 7.500V12l3 2', brief: 'M3.500 8h17v11h-17zM9 8V5h6v3M3.500 13h17M12 12v2', glass: 'M5 4h14l-7 8zM12 12v7.500M8 20h8M7.500 7h9', mask: 'M4 5c5 1.500 11 1.500 16 0v7c0 4.500-4 8-8 8s-8-3.500-8-8zM8 10.500c1-.8 2-.8 3 0M13 10.500c1-.8 2-.8 3 0M8.500 15c2 1.500 5 1.500 7 0',
  cup: 'M7 4h10v6a5 5 0 0 1-10 0zM7 6H3.500c0 3 1.500 5 4 5M17 6h3.500c0 3-1.500 5-4 5M12 15v3.500M8 20.500h8', people: 'M9 5a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM3 19.500c0-4 2-6 6-6s6 2 6 6M16 5.500a3 3 0 0 1 0 5.500M17.500 13.800c2.300.7 3.500 2.700 3.500 5.700', sun: 'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2.500v2.500M12 19v2.500M2.500 12H5M19 12h2.500M5.300 5.300 7 7M17 17l1.700 1.700M18.700 5.300 17 7M7 17l-1.700 1.700', window: 'M5 21V11c0-4 4-5 7-8.500 3 3.500 7 4.500 7 8.500v10zM12 7v14M5 14h14', mail: 'M3.500 6h17v12.500h-17zM3.500 6.500l8.500 7 8.500-7',
  heart: 'M12 20C5 15 3 11.500 4 8s6-4.500 8 0c2-4.500 7-3.500 8 0s-1 7-8 12z', leaf: 'M5 19C4 10 9 5 20 4c0 11-5 16-13 14.500M5 21c1-5 4-8.500 8.500-10.500', hand: 'M8 21v-4L4.500 12c-.8-1.500 1-2.500 2-1.200L8 12.500V6c0-1.600 2.200-1.600 2.200 0v-1c0-1.700 2.300-1.700 2.300 0v1c0-1.600 2.300-1.600 2.300 0v1.500c0-1.500 2.200-1.500 2.200 0V15l-1.500 3v3', drum: 'M5 7c0-3 14-3 14 0v10c0 3-14 3-14 0zM5 7c0 3 14 3 14 0M5 9l5 9.500M19 9l-5 9.500M10 9.500 5.500 18M14 9.500l4.500 8.500', fire: 'M12 3c1 4 5 5 5 10a5 5 0 0 1-10 0c0-2.500 1.500-3.500 2-5.500 1 .5 1.500 1.500 1.500 2.500C12 8 12.500 6 12 3zM5 21h14', plate: 'M12 5a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM12 8.500a3.500 3.500 0 1 0 0 7 3.500 3.500 0 0 0 0-7zM2.500 5v14M21.500 5v14',
  balloon: 'M12 3a6 6.500 0 0 0 0 13 6 6.500 0 0 0 0-13zM11 18h2l-1-2zM12 18c0 2-1.500 2-1 4', star: 'M12 3.500l2.600 5.500 6 .8-4.400 4.200 1.100 6-5.300-2.900L6.700 20l1.100-6L3.400 9.800l6-.8z', gift: 'M4 11h16v9.500H4zM3 7.500h18V11H3zM12 7.500v13M12 7.500C9 7.500 7 6 8 4.300s3.500-.5 4 3.200c.5-3.700 3-4.900 4-3.200s-1 3.200-4 3.200z', note: 'M9 18V5l11-2v13M9 18a2.700 2.300 0 1 1-.3-1.200M20 16a2.700 2.300 0 1 1-.3-1.200M9 8.500l11-2', book: 'M12 6.500C10 5 7 4.500 3.500 5v13.500c3.500-.5 6.500 0 8.500 1.500 2-1.500 5-2 8.500-1.500V5C17 4.500 14 5 12 6.500zM12 6.500V20', ball: 'M12 3.500a8.500 8.500 0 1 0 0 17 8.500 8.500 0 0 0 0-17zM12 8l3.800 2.800-1.500 4.400H9.700l-1.500-4.400zM12 3.500V8M20 10l-4.200.8M17 18.800l-2.700-3.600M7 18.800l2.700-3.600M4 10l4.200.8',
  camera: 'M3.500 7.500H8L9.500 5h5L16 7.500h4.500v11.500h-17zM12 9.500a3.500 3.500 0 1 0 0 7 3.500 3.500 0 0 0 0-7z', mic: 'M12 3a3 3 0 0 0-3 3v5a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3zM6 11a6 6 0 0 0 12 0M12 17v4M8.500 21h7', shop: 'M4 9.500 5.500 4h13L20 9.500M4 9.500c0 3 4 3 4 0 0 3 4 3 4 0 0 3 4 3 4 0 0 3 4 3 4 0M5.500 12v8.500h13V12M10 20.500V15h4v5.500', moon: 'M19 15A8 8 0 1 1 10 4.500 6.500 6.500 0 0 0 19 15zM17 4.500l.7 1.800 1.800.7-1.800.7-.7 1.800-.7-1.800-1.800-.7 1.800-.7z', wheel: 'M12 3.500a8.500 8.500 0 1 0 0 17 8.500 8.500 0 0 0 0-17zM12 10a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM12 3.500V10M12 14v6.500M3.500 12H10M14 12h6.500M6 6l4.600 4.600M13.400 13.400 18 18M18 6l-4.600 4.600M10.600 13.400 6 18',
  cross: 'M12 3v18M7 8.500h10', flower: 'M12 9.500a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5zM12 9.500C9.500 7 10 3.500 12 3.500s2.500 3.500 0 6zM14.500 12c2.500-2.500 6-2 6 0s-3.500 2.500-6 0zM12 14.500c2.500 2.500 2 6 0 6s-2.500-3.500 0-6zM9.500 12c-2.500 2.500-6 2-6 0s3.500-2.500 6 0z', pot: 'M8 9h8M7 9c-3 3-3 11 5 11.500C20 20 20 12 17 9M12 8.500c-2-1.500-2-4 0-5.500 2 1.500 2 4 0 5.500zM8.500 8C6.500 7.500 5.500 6 5.500 4.500 7.500 4.500 9 5.500 9.500 7M15.500 8c2-.5 3-2 3-3.500-2 0-3.500 1-4 2.500M7 15h10', lotus: 'M12 18.500c-4-3-4-9 0-13.500 4 4.500 4 10.500 0 13.500zM12 18.500C8 19 4.500 16.500 3.500 11c2.500 0 4.200.8 5.600 2M12 18.500c4 .5 7.500-2 8.500-7.500-2.500 0-4.200.8-5.600 2M6 20.500h12', bell: 'M12 3v2M12 5c-4 0-5 4-5 7.500 0 2.500-1 4-2.500 5h15C18 16.500 17 15 17 12.500 17 9 16 5 12 5zM10.500 20a1.500 1.500 0 0 0 3 0', modak: 'M12 3.500c1 4 8 6 8 11 0 4-3.500 6-8 6s-8-2-8-6c0-5 7-7 8-11zM12 9v11M8.500 12c-1 2.500-1 5 0 8M15.500 12c1 2.500 1 5 0 8', drop: 'M12 3.500c4 5 6 8 6 11a6 6 0 0 1-12 0c0-3 2-6 6-11z', paw: 'M12 12c-3 0-5.500 3-5 5.500.5 2.500 3 1.500 5 1.500s4.500 1 5-1.500C17.500 15 15 12 12 12zM5 9.500a1.500 2 0 1 0 0 .1M9.500 6a1.500 2 0 1 0 0 .1M17.500 6a1.500 2 0 1 0 0 .1M22 9.500a1.500 2 0 1 0 0 .1', more: 'M5 12h13M13 6.500l5.500 5.500-5.500 5.500', grid: 'M4 4h6.500v6.500H4zM13.500 4H20v6.500h-6.500zM4 13.500h6.500V20H4zM13.500 13.500H20V20h-6.500z', scissors: 'M7 4.500a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5zM7 14.500a2.500 2.500 0 1 0 0 5 2.500 2.500 0 0 0 0-5zM9 8.500l11 8M9 15.500l11-8', sofa: 'M5 11V7h14v4M3 11h3v4h12v-4h3v8H3zM6 19v2M18 19v2'
};
const CAT_ICON = { wedding: 'rings', birthday: 'cake', puja: 'diya', festivals: 'kite', baby: 'pram', education: 'cap', housewarming: 'home', christmas: 'tree', 'new-years-eve': 'clock', corporate: 'brief', parties: 'glass', entertainment: 'mask', achievements: 'cup', community: 'people', seasonal: 'sun', 'religions-international': 'window', personal: 'mail' };
const WORDS = [['blood', 'drop'], ['engagement|roka|sagai|ring-|nikah|walima|wedding-ceremony|christian-wedding|interfaith', 'rings'], ['save-the|announce', 'mail'], ['haldi|kalash|griha-pravesh|satyanarayan|vastu|griha-puja|cradle|pongal|havan-', 'pot'], ['mehendi', 'hand'], ['sangeet|garba|dandiya|dance|baisakhi|bihu|drum', 'drum'], ['pheras|mandap|havan|yagna|lohri|holika|bbq', 'fire'], ['reception|cocktail|bachelor|vow|toast', 'glass'], ['dinner|brunch|annaprashan|first-rice|dohale|little-chef', 'plate'], ['anniversary|jubilee|couple|valentine|friendship|karwa', 'heart'],
  ['kids-birthday|theme-birthday|childrens|balloon|1\\dth|21st|teen', 'balloon'], ['surprise|christmas-eve|thank', 'gift'], ['birthday', 'cake'], ['mundan|haircut', 'scissors'], ['baby|naam|naming|godh|first-steps|gender|seeman|valaikap|jata', 'pram'], ['ganesh|ganpati', 'modak'], ['mata|jagran|kirtan|hanuman|temple|rudra', 'bell'], ['diwali|aarti', 'diya'], ['lakshmi|saraswati|spiritual|kuldevi', 'lotus'], ['navratri', 'drum'], ['durga|onam|holi|ugadi|vishu|teej|garden|mothers|womens', 'flower'], ['janmashtami|bhajan|music|satsang|dj-', 'note'], ['raksha|bhai|fathers|family|parents|reunion|get-together|society|networking', 'people'], ['makar|uttarayan|independence|republic', 'kite'], ['chhath|sun|gudi|camp', 'sun'], ['eid|milad|pyjama|movie|halloween', 'moon'], ['buddh', 'wheel'], ['christian|church|baptism|easter|service', 'cross'],
  ['graduat|convocation|kindergarten|school-farewell|college-farewell', 'cap'], ['sports|games|game-', 'ball'], ['award|prize|achievement|company-ann', 'cup'], ['book|reading|story|katha|path|ram-|orientation|workshop|seminar', 'book'], ['annual|conference|summit|talent|press|speaker|recital|live', 'mic'], ['theatre|fancy|costume|fashion|cultural|fest', 'mask'], ['photo|film|media|exhibition|science', 'camera'], ['shop|showroom|restaurant|store|trade|dealer', 'shop'], ['home|apartment|house|office|property|estate|studio', 'home'], ['pool', 'drop'], ['pet', 'paw'], ['environment|picnic|excursion|jain|paryushan|mahavir|memorial', 'leaf'], ['new-year', 'clock'], ['launch|party|celebration|day|wedding', 'star']].map(([r, i]) => [new RegExp(r), i]);
const iconFor = (slug, cat) => WORDS.find(([r]) => r.test(slug))?.[1] || CAT_ICON[cat] || 'star';

const root = document.getElementById('ow'), svg = document.getElementById('ow-ring');
if (root && svg) {
  const $ = id => document.getElementById(id), hub = $('ow-hub'), back = $('ow-back'), row = $('ow-cards'), title = $('ow-title'), all = $('ow-all'), say = $('ow-say'), chips = $('ow-chips');
  const NS = 'http://www.w3.org/2000/svg', s = (t, a = {}, ...kids) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); e.append(...kids); return e; };
  const ready = designs.filter(d => d.status === 'available'), inCat = c => ready.filter(d => inCategory(d, c));
  let cats = round([...root.querySelectorAll('.ow-links a')].map(a => a.dataset.slug)), live = null, cat = null, sub = null, picked = cats[0], turn = 0, chosen = false;

  const madeFor = o => { const has = d => (d.for || []).includes(o), l = ready.filter(d => has(d) || (live?.templateOccasions[d.id] || []).includes(o)); return [...l.filter(has), ...l.filter(d => !has(d))]; };
  const memo = new Map();
  /** The occasions of one celebration that have designs: the best-known first. */
  function subsOf(c) {
    if (!live?.occasions) return []; if (memo.has(c)) return memo.get(c);
    const by = new Map(live.occasions.map(o => [o.slug, o])), first = (FIRST[c] || '').split(' ').map(x => by.get(x)).filter(Boolean);
    const rest = live.occasions.filter(o => (o.primary === c || o.categories.includes(c)) && !first.includes(o));
    const l = [...first, ...rest].filter(o => madeFor(o.slug).length && o.slug !== c); memo.set(c, l); return l;
  }
  const subHref = o => `/occasions/${o.primary && o.categories.includes(o.primary) ? o.primary : o.categories[0]}/${o.slug}`;
  const split = t => { if (t.length < 9 || !t.includes(' ')) return [t]; const w = t.split(' '); let best = [t], len = 99; for (let i = 1; i < w.length; i++) { const a = w.slice(0, i).join(' '), b = w.slice(i).join(' '), m = Math.max(a.length, b.length); if (m < len) { len = m; best = [a, b]; } } return best; };

  /** Everything on the ring: the 17 celebrations, or all occasions of one of them (eight are seen at a time; more arrive as it turns). */
  function items() {
    if (!cat) return cats.map(c => ({ key: c, text: NAME[c] || c, icon: CAT_ICON[c] || 'star', href: catHref(c) }));
    const l = subsOf(cat);
    return [...(l.length < 5 ? [{ key: '', text: `All ${NAME[cat]}`, icon: 'grid', href: catHref(cat) }] : []), ...l.map(o => ({ key: o.slug, text: nameOf(o), icon: iconFor(o.slug, cat), href: subHref(o) }))];
  }

  /* rot: which piece is at the top, in pieces (2.5 = half way between the third and the fourth). The pieces turn; their words stay upright. */
  let list = [], n = 0, rot = 0, W = [], G = {}, fits = new Map();
  let shown = null, laid = '';   // the piece at the top; what the cards show
  const mod = (a, b) => ((a % b) + b) % b, topItem = () => list[mod(Math.round(rot), list.length)];

  function draw(motion) {
    list = items(); n = Math.min(list.length, cat ? 8 : 99); const S = svg.clientWidth || 360, C = S / 2, R = C - 2, r = S * (n > 10 ? .222 : .245), arc = 2 * Math.PI / n, gap = n > 10 ? 2.5 : S * .012, big = n <= 10;
    svg.setAttribute('viewBox', `0 0 ${S} ${S}`); hub.style.setProperty('--d', `${(r * 2 - S * .045).toFixed(1)}px`);
    G = { S, C, R, r, arc, big, fs: big ? Math.max(12.5, Math.min(17, S * .034)) : Math.max(10.8, Math.min(15, S * .0305)), ic: big ? Math.min(34, S * .068) : Math.min(28, S * .055) }; fits.clear();
    const pt = (q, a) => `${(C + q * Math.sin(a)).toFixed(2)} ${(C - q * Math.cos(a)).toFixed(2)}`, a = -arc / 2, b = arc / 2, go = gap / 2 / R, gi = gap / 2 / r, large = arc > Math.PI ? 1 : 0;
    const piece = `M${pt(R, a + go)}A${R} ${R} 0 ${large} 1 ${pt(R, b - go)}L${pt(r, b - gi)}A${r} ${r} 0 ${large} 0 ${pt(r, a + gi)}z`;
    W = Array.from({ length: n }, () => { const shape = s('path', { class: 'ow-w', d: piece }), icon = s('path', { class: 'ow-ic' }), words = s('g'), el = s('a', { class: 'ow-i' }, shape, s('g', { class: 'ow-t' }, icon, words)); return { el, shape, icon, words, v: null }; });
    const probe = G.probe = s('text', { 'font-size': '100', 'text-anchor': 'middle', visibility: 'hidden' }); svg.replaceChildren(s('g', { class: 'ow-i' }, probe), ...W.map(w => w.el));
    shown = null; probe.textContent = 'Ag'; const bb = probe.getBBox(); G.asc = -bb.y / 100; G.high = bb.height / 100;
    place(); back.hidden = !cat; root.classList.toggle('is-top', !cat); centre();
    svg.classList.remove('is-in'); if (motion && !reduceMotion.matches) { void svg.getBoundingClientRect(); svg.classList.add('is-in'); }
  }
  /** Where the words and the picture of one piece go when it rests in one place of the ring: no word may touch the edge of its piece. */
  function fit(it, slot) {
    const id = `${it.key}|${slot}`; if (fits.has(id)) return fits.get(id);
    const { S, C, R, r, arc, big, fs, ic } = G, m = slot * arc, lines = big ? split(it.text) : [it.text], f = big && Math.max(...lines.map(t => t.length)) > 11 ? fs * .9 : fs;
    // seventeen narrow pieces: near the top and bottom the word sits at the wide outer end
    const up = Math.cos(m) > .55 && !big, mid = big ? (R + r) / 2 + S * .012 : Math.abs(Math.cos(m)) > .55 ? R * .79 : R * .745, x = C + mid * Math.sin(m), y = C - mid * Math.cos(m), hText = lines.length * fs * 1.16, y0 = y - (ic + 6 + hText) / 2;
    const iy = (up ? y0 + hText + 6 : y0) + ic / 2, ty = (up ? y0 : y0 + ic + 6) + fs * .86;
    const bx = lines.map((t, k) => { G.probe.textContent = t; const w = G.probe.getBBox().width * f / 100; return { x: x - w / 2, y: ty + k * fs * 1.16 - G.asc * f, width: w, height: G.high * f }; }), cy = bx[0].y;
    const out = (dx, dy, k) => { let top = -99; for (const b of bx) for (const X0 of [b.x, b.x + b.width]) for (const Y0 of [b.y + 3, b.y + b.height - 3]) { const X = x + (X0 - x) * k + dx - C, Y = cy + (Y0 - cy) * k + dy - C, q = Math.hypot(X, Y); let t = Math.atan2(X, -Y) - m; t = Math.atan2(Math.sin(t), Math.cos(t)); top = Math.max(top, (Math.abs(t) - arc / 2) * q, q - R, r - q); } return top + (big ? 5 : 2.5); };
    let k = 1, d = [0, 0];
    if (out(0, 0, 1) > 0) find: for (k of [1, .95, .9, .85, .8, .74]) { let best = null; for (let dx = -26; dx <= 26; dx += 2) for (let dy = -26; dy <= 26; dy += 2) { const far = Math.hypot(dx, dy); if ((!best || far < best[2]) && out(dx, dy, k) <= 0) best = [dx, dy, far]; } if (best) { d = best; break find; } }
    const polar = (px, py) => { const X = x + (px - x) * k + d[0] - C, Y = cy + (py - cy) * k + d[1] - C; let t = Math.atan2(X, -Y) - m; return [Math.hypot(X, Y), Math.atan2(Math.sin(t), Math.cos(t))]; };
    const v = { k, w: polar(x, ty), i: polar(x, iy), up }; fits.set(id, v); return v;
  }
  /** Put every piece where the wheel now stands. */
  function place() {
    const { C, arc, fs, ic, big } = G, L = list.length;
    W.forEach((w, j) => {
      const v = j + n * Math.round((rot - j) / n), p = v - rot, it = list[mod(v, L)];
      if (w.v !== v) {                                                    // a new occasion comes round at the bottom
        const first = w.v === null, same = !first && mod(w.v, L) === mod(v, L); w.v = v; w.el.style.setProperty('--i', Math.round(mod(p, n))); w.el.style.setProperty('--a', `${(p * arc * 57.3).toFixed(1)}deg`);
        if (!same) { const lines = big ? split(it.text) : [it.text], f = big && Math.max(...lines.map(t => t.length)) > 11 ? fs * .9 : fs; w.it = it; w.el.setAttribute('href', it.href); w.el.dataset.k = it.key; w.el.setAttribute('aria-label', it.text); w.icon.setAttribute('d', I[it.icon]);
          w.words.replaceChildren(...lines.map((t, k) => { const e = s('text', { x: 0, y: (k * fs * 1.16).toFixed(1), 'font-size': f.toFixed(1), 'text-anchor': 'middle' }); e.textContent = t; return e; })); }
      }
      const lo = Math.floor(p + 1e-6), t = Math.max(0, p - lo), A = fit(it, mod(lo, n)), B = t < .002 ? A : fit(it, mod(lo + 1, n)), mix = (a, b) => a + (b - a) * t, m = p * arc, k = mix(A.k, B.k);
      const at = key => { const q = mix(A[key][0], B[key][0]), g = m + mix(A[key][1], B[key][1]); return [C + q * Math.sin(g), C - q * Math.cos(g)]; }, [tx, ty] = at('w'), [ix, iy] = at('i'), z = ic / 24 * k;
      w.shape.setAttribute('transform', `rotate(${(m * 57.29578).toFixed(2)} ${C} ${C})`); w.words.setAttribute('transform', `translate(${tx.toFixed(1)} ${ty.toFixed(1)}) scale(${k.toFixed(3)})`); w.icon.setAttribute('transform', `translate(${(ix - 12 * z).toFixed(1)} ${(iy - 12 * z).toFixed(1)}) scale(${z.toFixed(3)})`);
      if (A.up !== B.up || w.dim) { w.dim = A.up !== B.up && t > 0; w.icon.style.opacity = w.dim ? Math.max(0, Math.min(1, (Math.abs(2 * t - 1) - .62) / .34)).toFixed(2) : ''; }   // the word and the picture change places here: never one over the other
      const on = v === Math.round(rot) || (L < 2); if (on !== w.on || !w.el.hasAttribute('data-on')) { w.on = on; w.el.dataset.on = +on; on ? w.el.setAttribute('aria-current', 'true') : w.el.removeAttribute('aria-current'); }
    });
    const top = topItem().key; if (top !== shown) { shown = top; if (cat) sub = top || null; else { picked = top; centre(); } }
  }
  /* turning */
  let raf = 0; const still = () => { cancelAnimationFrame(raf); raf = 0; };
  function spin(to, ms, done) {
    still(); const from = rot; if (reduceMotion.matches || Math.abs(to - from) < .001) { rot = to; place(); done?.(); return; }
    let t0 = 0; const step = now => { t0 ||= now; const t = Math.min(1, (now - t0) / ms); rot = from + (to - from) * (1 - (1 - t) ** 3); if (t < 1) { place(); raf = requestAnimationFrame(step); } else { rot = to; place(); raf = 0; done?.(); } }; raf = requestAnimationFrame(step);
  }
  /** Until someone touches it the whole wheel drifts slowly, one turn in about two minutes. */
  let drift = !reduceMotion.matches, seen = false, over = false;
  function roll() { still(); if (!drift || !seen || cat) return; let last = 0; const step = now => { if (!drift || !seen || cat) { raf = 0; return; } if (last && !over && !document.hidden) { rot += Math.min(50, now - last) / 7200; place(); if (laid !== key()) cards(true, true); } last = now; raf = requestAnimationFrame(step); }; raf = requestAnimationFrame(step); }
  const key = () => cat ? `${cat}/${sub || ''}` : picked;
  const stop = () => { if (drift) { drift = false; still(); } };
  /** The middle of the wheel: what is chosen, and the way inside. */
  function centre() {
    const inside = cat ? 0 : subsOf(picked).length, go = inside > 1;
    hub.replaceChildren(...[h('b', { text: NAME[cat || picked] }), h('span', { text: cat ? `${subsOf(cat).length} occasions` : go ? `${inside} occasions` : `${inCat(picked).length} designs` }), go ? h('em', {}, 'Go inside') : null].filter(Boolean));
    hub.classList.add('is-sub'); hub.disabled = !cat && !go; hub.setAttribute('aria-label', cat ? `${NAME[cat]}. Back to all celebrations` : go ? `${NAME[picked]}: go inside to its ${inside} occasions` : NAME[picked]);
  }
  /** The cards under the wheel: real designs of whatever is chosen. */
  function cards(motion, quiet) {
    laid = cat || !sub ? key() : `${picked}/${sub}`;
    const o = sub && live?.occasions.find(x => x.slug === sub), l = o ? madeFor(sub) : inCat(cat || picked), name = o ? o.name : NAME[cat || picked];
    title.textContent = name; all.href = o ? subHref(o) : catHref(cat || picked);
    all.firstChild.textContent = l.length === 1 ? 'See this design ' : `See all ${l.length} `; if (!quiet) say.textContent = `${name}: ${l.length} design${l.length === 1 ? '' : 's'}`;
    // its occasions in a row, seen without going inside the wheel
    const list = cat ? [] : subsOf(picked); chips.hidden = !!cat;   // always one row, so nothing below it jumps as the wheel turns
    if (!chips.hidden && chips.dataset.c !== picked) { chips.dataset.c = picked; chips.scrollLeft = 0; chips.replaceChildren(...list.length < 2 ? [h('li', {}, h('a', { href: catHref(picked) }, `All ${NAME[picked]} designs`))] : list.map(x => h('li', {}, h('a', { href: subHref(x), 'data-k': x.slug }, nameOf(x))))); }
    chips.querySelectorAll('a').forEach(a => a.dataset.k === sub ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
    row.replaceChildren(...l.slice(0, 10).map((d, i) => h('li', { style: `--i:${i}` }, h('a', { href: `/invitations/${d.id}` }, h('img', { src: `${d.cover}-400.webp`, alt: '', width: '400', height: '500', loading: 'lazy', decoding: 'async' }), h('span', { text: d.name })))));
    row.scrollLeft = 0; row.classList.remove('is-in'); if (motion && !reduceMotion.matches) { void row.offsetWidth; row.classList.add('is-in'); }
  }
  const focusBack = kb => { if (kb) svg.querySelector('a')?.focus({ preventScroll: true }); };
  /** Make the piece at place v the chosen one, and bring it to the top. */
  function pick(v, ms = 850) {
    const it = list[mod(v, list.length)]; if (cat) sub = it.key || null; else { picked = it.key; chosen = true; sub = null; }
    if (laid !== key()) cards(true); spin(v, ms);   // the designs are ready while the wheel is still settling
  }
  function inside(kb) { stop(); still(); cat = picked; sub = null; rot = 0; draw(true); cards(true); focusBack(kb); }
  function home(kb) { if (!cat) return; still(); cat = sub = null; rot = Math.max(0, cats.indexOf(picked)); draw(true); cards(true); if (kb) svg.querySelector('[aria-current]')?.focus({ preventScroll: true }); }
  svg.addEventListener('click', e => { const a = e.target.closest('a.ow-i'); if (!a || e.metaKey || e.ctrlKey || e.shiftKey) return; e.preventDefault(); if (Date.now() < turn) return; stop();
    const w = W.find(x => x.el === a); if (!cat && chosen && w.it.key === picked && subsOf(picked).length > 1) { inside(e.detail === 0); return; }   // the second tap goes in
    pick(w.v); });
  chips.addEventListener('click', e => { const a = e.target.closest('a'); if (!a?.dataset.k || e.metaKey || e.ctrlKey || e.shiftKey) return; e.preventDefault(); stop(); sub = sub === a.dataset.k ? null : a.dataset.k; cards(true); });
  back.addEventListener('click', e => home(e.detail === 0)); hub.addEventListener('click', e => cat ? home(e.detail === 0) : inside(e.detail === 0));
  root.addEventListener('keydown', e => {
    if (e.key === 'Escape' && cat) { home(true); return; }
    const w = W.find(x => x.el === document.activeElement), d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (!w || !d) return;
    e.preventDefault(); stop(); const v = w.v + d; pick(v, 380); W.find(x => mod(x.v - v, n) === 0)?.el.focus({ preventScroll: true });
  });
  root.addEventListener('focusin', e => { if (e.target.matches?.(':focus-visible')) stop(); }); for (const el of [row, chips]) el.addEventListener('pointerdown', stop);   // looking at the designs: they stay
  root.addEventListener('pointerenter', e => { over = e.pointerType === 'mouse'; }); root.addEventListener('pointerleave', () => { over = false; });
  // a finger (or the mouse) turns the wheel; up and down still scrolls the page
  let hold = null, peek = 0; const angle = e => { const b = svg.getBoundingClientRect(); return Math.atan2(e.clientX - b.left - b.width / 2, b.top + b.height / 2 - e.clientY); };
  svg.addEventListener('pointerdown', e => { if (e.button || !e.isPrimary) return; const moving = raf && !drift; stop(); still(); hold = { id: e.pointerId, x: e.clientX, y: e.clientY, a: angle(e), on: false, moving, trail: [] }; });
  addEventListener('pointermove', e => {
    if (!hold || e.pointerId !== hold.id) return; if (!hold.on) { if (Math.hypot(e.clientX - hold.x, e.clientY - hold.y) < 7) return; hold.on = true; hold.a = angle(e); root.classList.add('is-held'); try { svg.setPointerCapture(e.pointerId); } catch { /* already gone */ } }
    const a = angle(e); let d = a - hold.a; d = Math.atan2(Math.sin(d), Math.cos(d)); hold.a = a; rot -= d / G.arc; hold.trail.push([e.timeStamp, rot]); if (hold.trail.length > 6) hold.trail.shift(); place(); clearTimeout(peek); peek = setTimeout(() => { if (laid.split('/')[cat ? 1 : 0] === (cat ? sub || '' : picked)) return; if (!cat) sub = null; cards(true, true); }, 130);
  });
  const drop = e => { if (!hold || e.pointerId !== hold.id) return; const g = hold; hold = null; clearTimeout(peek); root.classList.remove('is-held');
    if (!g.on) { if (g.moving && e.type === 'pointercancel') pick(Math.round(rot), 300); return; }
    turn = Date.now() + 350; const [t0, r0] = g.trail[0] || [0, rot], t = e.timeStamp, v = t - (g.trail.at(-1)?.[0] || 0) < 90 && t > t0 ? (rot - r0) / (t - t0) : 0, go = Math.max(-n * .8, Math.min(n * .8, v * 250)); pick(Math.round(rot + go), 700 + Math.min(1300, Math.abs(go) * 190)); };
  addEventListener('pointerup', drop); addEventListener('pointercancel', drop); svg.addEventListener('dragstart', e => e.preventDefault());

  root.classList.add('is-on'); draw(false); cards(false);
  let w = svg.clientWidth; new ResizeObserver(() => { if (Math.abs(svg.clientWidth - w) > 1) { w = svg.clientWidth; draw(false); } }).observe(svg);
  document.fonts?.ready.then(() => draw(false));
  if ('IntersectionObserver' in window && !reduceMotion.matches) { const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { io.disconnect(); if (!cat && drift) { rot = -4; draw(false); spin(0, 2000, roll); } cards(true); } }, { threshold: .35 }); io.observe(svg);
    new IntersectionObserver(([e]) => { const was = seen; seen = e.isIntersecting; if (seen && !was && !raf) roll(); }, { threshold: .2 }).observe(svg); }
  const load = async () => {
    try {
      const c = await (await fetch('/api/catalogue')).json(); live = c;
      const l = round(c.categories.filter(x => !x.parent && inCat(x.slug).length).sort((a, b) => a.sort - b.sort).map(x => x.slug));
      if (l.length && l.join() !== cats.join() && !cat) { cats = l; still(); rot = 0; draw(false); cards(false); roll(); } else if (!cat) { centre(); cards(false); }
    } catch { /* the seventeen celebrations still work; their pages list every occasion */ }
  };
  new IntersectionObserver(([e], io) => { if (e.isIntersecting) { io.disconnect(); load(); } }, { rootMargin: '900px' }).observe(root);
}
