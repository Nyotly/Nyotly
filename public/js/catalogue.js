// /invitations — the lookbook: search, occasion + style filters, cards that turn over as they arrive
import { h } from './site.js';
import { lookCard } from './cards.js';
import { namesPanel } from './names.js';
import { mountToran } from './toran.js';
import { designs, occasions, shortName, inCategory, occasionLabel, categoryOf, activeProducts, productName } from '/engine/catalogue.js';
import { tagOf, OCC } from '/engine/occasions.js';

const params = new URLSearchParams(location.search);
const q = document.getElementById('q'), grid = document.getElementById('grid'), count = document.getElementById('count');
const clear = document.getElementById('lb-clear');
// ?format= kept for links; only active products are accepted (the server redirects inactive ones)
const FMT = { website: 'interactive-website', card: 'digital-card', video: 'video', print: 'print' };
let fmt = activeProducts.some(p => p.id === FMT[params.get('format')]) ? params.get('format') : null;
const keyFor = v => occasions.find(o => o.key === v || o.category === categoryOf(v))?.key;
let occ = keyFor(params.get('occasion')) || 'all';
let sub = params.get('for') || '';                       // one occasion inside the category, e.g. annaprashan
let shown = 24;                                          // cards on the page; more arrive as the visitor reaches the end
const inOcc = (d, k) => k === 'all' || inCategory(d, categoryOf(k));
let names4 = new Map(), tagged = {};                     // occasion slug → name, design → occasions (from /api/catalogue)
const suits = (d, s) => d.for.includes(s) || (tagged[d.id] || []).includes(s);
let sty = params.get('style') || 'all';
q.value = params.get('q') || '';
if (params.has('search')) q.focus();
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* occasion chips: picture, name and how many designs */
const filters = document.getElementById('filters'), styles = document.getElementById('lb-styles');
const short = o => o.label.replace(' & Rituals', '').replace(' Celebration', '').replace('Housewarming', 'New home');
function renderFilters() {
  const n = k => designs.filter(d => inOcc(d, k)).length;
  const list = [['all', 'All', null], ...occasions.filter(o => o.key !== 'other' && n(o.key)).map(o => [o.key, short(o), o.category])];
  filters.replaceChildren(...list.map(([k, l, cat]) =>
    h('a', { href: k === 'all' ? '/invitations' : `/invitations?occasion=${k}`, 'aria-current': k === occ ? 'page' : null, 'data-k': k, class: 'lb-o' },
      k === 'all' ? h('span', { class: 'lb-o-all', 'aria-hidden': 'true' }, h('i'), h('i'), h('i'))
        : h('img', { src: `/img/occasions/${cat}-300.webp`, alt: '', width: '300', height: '300', loading: 'lazy', decoding: 'async' }),
      h('span', { class: 'lb-o-l', text: l }), h('small', { text: String(n(k)) }))));
  // styles available within the chosen occasion
  const pool = designs.filter(d => inOcc(d, occ) && (!sub || suits(d, sub)));
  const sts = [...new Set(pool.map(d => d.style).filter(Boolean))].sort();
  if (sty !== 'all' && !sts.includes(sty)) sty = 'all';
  subList();
  styles.hidden = sts.length < 2;
  styles.replaceChildren(...[['all', 'All styles'], ...sts.map(s => [s, s])].map(([k, l]) =>
    h('button', { type: 'button', class: 'lb-s', 'aria-pressed': String(k === sty), 'data-s': k }, l, k === 'all' ? null : h('small', { text: String(pool.filter(d => d.style === k).length) }))));
}

/* one occasion inside the chosen category: a plain picker, so 40 festivals never become 40 buttons */
const pick = h('select', { id: 'lb-for', 'aria-label': 'Choose the exact occasion' }), pickBox = h('label', { class: 'lb-for', hidden: true }, h('span', { text: 'Occasion' }), pick);
styles.before(pickBox);
pick.addEventListener('change', () => { sub = pick.value; sty = 'all'; sync(); renderFilters(); render(true); });
function subList() {
  const list = occ === 'all' ? [] : [...new Set(designs.filter(d => inOcc(d, occ)).flatMap(d => d.for))].filter(s => names4.has(s)).map(s => [s, names4.get(s)]).sort((a, b) => a[1].localeCompare(b[1]));
  pickBox.hidden = list.length < 2;
  if (sub && names4.size && !list.some(([s]) => s === sub)) { if (names4.has(sub)) list.push([sub, names4.get(sub)]); else sub = ''; }
  pick.replaceChildren(h('option', { value: '', text: `All in ${OCC[occ]?.[2] || 'this group'}` }), ...list.map(([s, n]) => h('option', { value: s, text: n, selected: s === sub })));
}

document.getElementById('xa-search')?.addEventListener('submit', e => { e.preventDefault(); clearTimeout(t); sync(); render(); q.blur(); if (q.value.trim()) window.nyTrack?.('search', { q: q.value.trim(), n: grid.querySelectorAll('.lc').length }); });
/* ── the toran: occasions hang from a marigold garland; tap one to filter (tap again for all) ── */
const HANG = Object.keys(shortName);   // every category with designs hangs on the garland, in this order
const toranItems = occasions.filter(o => o.key !== 'other' && designs.some(d => inCategory(d, o.category)))
  .sort((a, b) => HANG.indexOf(a.category) - HANG.indexOf(b.category))
  .map(o => ({ key: o.key, name: shortName[o.category] || short(o), img: `/img/occasions/motif/${o.category}.svg`, href: `/invitations?occasion=${o.key}` }));
const toran = toranItems.length > 1 ? mountToran(toranItems, { current: occ, label: 'Browse by occasion', onPick: k => { occ = occ === k ? 'all' : k; sub = ''; fmt = null; sync(); renderFilters(); toran.setCurrent(occ); render(true); } }) : null;
if (toran) {
  toran.classList.add('lb-toran');
  document.querySelector('.lb-head').after(toran);
  // the small occasion chips in the sticky bar appear only once the toran has scrolled away
  const bar = document.getElementById('lb-bar');
  if ('IntersectionObserver' in window) new IntersectionObserver(([e]) => bar.classList.toggle('toran-on', e.isIntersecting), { rootMargin: '-60px 0px 0px 0px' }).observe(toran);
}

/* ── rails above the grid: New arrivals always; Top sellers and Trending only from real data (server ranks) ── */
const railsBox = document.getElementById('lb-rails');
const byId = new Map(designs.map(d => [d.id, d]));
const railCard = (d, i, extra) => h('a', { class: 'rl-card', href: d.detailUrl, style: `--i:${i}` },
  h('span', { class: 'rl-phone' }, h('img', { src: `${d.phone}-400.webp`, alt: '', width: '400', height: '866', loading: 'lazy', decoding: 'async', onerror: e => { e.target.src = `${d.cover}-400.webp`; } })),
  extra || null,
  h('span', { class: 'rl-txt' }, h('b', { text: d.name }), h('small', { text: `${tagOf(d)} · ₹${d.price || 499}` })));
function rail(kind, eyebrow, title, ids, extra) {
  const list = ids.map(id => byId.get(id)).filter(d => d && d.status === 'available');
  if (!list.length) return null;
  const sec = h('section', { class: `rl rl-${kind}`, 'aria-label': eyebrow },
    h('div', { class: 'rl-head' }, h('p', { class: 'rl-eye', text: eyebrow }), h('h2', { class: 'rl-h' }, ...title)),
    h('div', { class: 'rl-track' }, list.map((d, i) => railCard(d, i, extra?.(d, i)))));
  if (RM || !('IntersectionObserver' in window)) sec.classList.add('is-in');
  else new IntersectionObserver(([e], o) => { if (e.isIntersecting) { o.disconnect(); sec.classList.add('is-in'); } }, { threshold: .25 }).observe(sec);
  return sec;
}
const em = t => h('em', { text: t });
(async () => {
  let r = null;
  try { const c = await (await fetch('/api/catalogue')).json(); r = c.ranks; tagged = c.templateOccasions; names4 = new Map(c.occasions.map(o => [o.slug, o.name])); renderFilters(); if (sub || q.value.trim()) render(); } catch {}
  const newest = r?.newest?.length ? r.newest : designs.filter(d => d.status === 'available').slice(-4).reverse().map(d => d.id);
  railsBox.replaceChildren(...[
    rail('new', 'New arrivals', ['Fresh from the ', em('studio')], newest, () => h('span', { class: 'rl-ribbon', text: 'New' })),
    r?.top?.length ? rail('top', 'Top sellers', ['The ones families ', em('choose')], r.top, (d, i) => h('span', { class: 'rl-num', 'aria-label': `Number ${i + 1}`, text: String(i + 1) })) : null,
    r?.trending?.length ? rail('trend', 'Trending', ['Most previewed this ', em('fortnight')], r.trending, () => h('span', { class: 'rl-hot' }, h('i', { 'aria-hidden': 'true' }), 'Trending')) : null
  ].filter(Boolean));
  railsBox.classList.remove('is-wait'); showRails();
})();
function showRails() { railsBox.hidden = !(occ === 'all' && sty === 'all' && !fmt && !q.value.trim()); }

filters.addEventListener('click', e => {
  const a = e.target.closest('a[data-k]'); if (!a) return;
  e.preventDefault(); occ = a.dataset.k; sub = ''; fmt = null; sync(); renderFilters(); toran?.setCurrent(occ); render(true);
  filters.querySelector('[aria-current]')?.scrollIntoView({ inline: 'center', block: 'nearest', behavior: RM ? 'auto' : 'smooth' });
});
styles.addEventListener('click', e => { const b = e.target.closest('[data-s]'); if (!b) return; sty = b.dataset.s; sync(); renderFilters(); render(true); });
let t; q.addEventListener('input', () => { clear.hidden = !q.value; clearTimeout(t); t = setTimeout(() => { sync(); render(); }, 150); });
clear.addEventListener('click', () => { q.value = ''; clear.hidden = true; sync(); render(); q.focus(); });
clear.hidden = !q.value;
const hay = d => (d.hay ||= [d.name, d.style, d.summary, d.kind, d.opens, tagOf(d), occasionLabel(d.occasion), ...d.for.map(s => s.replace(/-/g, ' '))].join(' ').toLowerCase()) + ' ' + d.for.map(s => names4.get(s) || '').join(' ').toLowerCase();
function sync() {
  const p = new URLSearchParams(); if (occ !== 'all') p.set('occasion', occ); if (sub) p.set('for', sub); if (sty !== 'all') p.set('style', sty); if (fmt) p.set('format', fmt); if (q.value.trim()) p.set('q', q.value.trim());
  history.replaceState(null, '', '/invitations' + (p.toString() ? '?' + p : ''));
}

/* cards turn over (from their NYOTLY back) as they come into view */
const turn = 'IntersectionObserver' in window && !RM ? new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('is-turned'); turn.unobserve(e.target); }
}), { threshold: .25, rootMargin: '0px 0px -4% 0px' }) : null;
if (turn) document.documentElement.classList.add('lb-js');

let names = null;
const moreBtn = h('button', { type: 'button', class: 'btn btn-outline' }), moreBox = h('p', { class: 'oz-all', hidden: true }, moreBtn);
grid.after(moreBox);
const more = () => { shown += 24; render(false, true); };
moreBtn.addEventListener('click', more);
if ('IntersectionObserver' in window) new IntersectionObserver(([e]) => { if (e.isIntersecting && !moreBox.hidden) more(); }, { rootMargin: '500px 0px' }).observe(moreBox);
function render(scroll = false, grow = false) {
  if (!grow) shown = 24;
  if (typeof showRails === 'function') showRails();
  // Wedding selected: 'See every design with your names' sits above the designs
  if (occ === 'wedding' && !names) { names = namesPanel(designs.filter(d => d.occasion === 'wedding'), { screenFor: d => grid.querySelector(`.lc[data-id="${d.id}"] .lc-screen`) }); if (names) grid.before(names); }
  if (names) names.hidden = occ !== 'wedding';
  const term = q.value.trim().toLowerCase();
  const pool = designs.filter(d => inOcc(d, occ) && (!sub || suits(d, sub)) && (sty === 'all' || d.style === sty) && (!fmt || d.product === FMT[fmt]) &&
    true);
  const found = term ? findDesigns(pool, term) : { list: pool, mode: 'all' }, list = found.list;
  searchNote(found, term);
  const fmtName = fmt ? productName(FMT[fmt]) + 's' : null;
  document.getElementById('cat-title').textContent = fmtName || (occ === 'all' ? 'All Invitations' : `${occasionLabel(occ)} Invitations`);
  document.title = `${occ === 'all' ? 'All Invitation Designs' : occasionLabel(occ) + ' Invitation Designs'} · NYOTLY`;
  const live = designs.filter(d => d.status === 'available').length;
  count.textContent = `${live} live design${live === 1 ? '' : 's'}`;
  moreBox.hidden = list.length <= shown; moreBtn.textContent = `Show more (${Math.max(0, list.length - shown)} left)`;
  if (grow) { const at = grid.children.length; grid.append(...list.slice(at, shown).map((d, i) => lookCard(d, at + i))); grid.querySelectorAll('.lc:not(.is-turned)').forEach(c => turn ? turn.observe(c) : c.classList.add('is-turned')); return; }
  grid.replaceChildren(...(list.length ? list.slice(0, shown).map((d, i) => lookCard(d, i)) : [h('div', { class: 'lb-empty' },
    h('h2', { text: `${occasionLabel(occ)} designs are on their way` }),
    h('p', { text: 'Our designers are crafting this collection now. Meanwhile, explore our live designs.' }),
    h('a', { class: 'btn btn-wine', href: '/invitations', onclick: e => { e.preventDefault(); occ = 'all'; sub = ''; sty = 'all'; fmt = null; q.value = ''; clear.hidden = true; sync(); renderFilters(); render(); } }, 'Browse all designs'))]));
  grid.querySelectorAll('.lc').forEach(c => turn ? turn.observe(c) : c.classList.add('is-turned'));
  if (names && occ === 'wedding') names.refresh();   // names typed earlier appear on the freshly drawn cards
  if (scroll) { const bar = document.getElementById('lb-bar'), y = grid.getBoundingClientRect().top + scrollY - bar.offsetHeight - 70; if (scrollY > y) scrollTo({ top: y, behavior: RM ? 'auto' : 'smooth' }); }
}
document.getElementById('kx')?.classList.add('is-deal');

/* ── search that always finds something ──
   1 every word matches (with Indian and everyday synonyms)  2 typo-tolerant  3 any word matches  4 popular designs.
   PDF and video words also show a link to those products. */
const SYN = [
  ['wedding', 'shaadi shadi vivah vivaah marriage biyah byah lagan nikah shubh vivah wed bride groom dulha dulhan pheras'],
  ['engagement', 'sagai roka ring ceremony mangni tilak'], ['haldi', 'pithi ubtan'], ['mehndi', 'mehendi henna'], ['sangeet', 'music night ladies sangeet'],
  ['reception', 'party after wedding'], ['save the date', 'std savethedate'], ['anniversary', 'saalgirah salgirah jubilee'],
  ['birthday', 'bday b-day janmdin janamdin janmadin happy birthday turning'], ['first birthday', '1st birthday pehla janmdin'],
  ['housewarming', 'griha pravesh grihapravesh grah pravesh gruhapravesh new home new house house warming'],
  ['puja', 'pooja path satyanarayan katha havan yagya jagran kirtan bhajan'], ['baby', 'baby shower godh bharai godbharai seemantham naamkaran namkaran naming mundan annaprashan cradle'],
  ['diwali', 'deepavali dipawali deepawali lakshmi'], ['holi', 'rang colours'], ['navratri', 'garba dandiya durga puja'], ['ganesh', 'ganpati ganesh chaturthi vinayak'],
  ['eid', 'iftar ramzan ramadan'], ['christmas', 'xmas'], ['new year', 'new years eve nye'], ['festival', 'festivals tyohar utsav'],
  ['farewell', 'send off sendoff'], ['school', 'college school annual day freshers alumni reunion graduation convocation'], ['retirement', 'retire'],
  ['corporate', 'office company business launch opening inauguration conference seminar'], ['party', 'parties kitty get together cocktail'],
  ['black gold', 'black and gold'], ['royal', 'rajasthani palace regal'], ['floral', 'flowers flower'],
];
const ALIAS = new Map(); SYN.forEach(([k, v]) => { const all = [k, ...v.split(' ')]; all.forEach(w => ALIAS.set(w, all)); });
const words = term => term.toLowerCase().replace(/[^a-z0-9\u0900-\u097f ]+/g, ' ').split(/\s+/).filter(w => w.length > 1 && !['invitation', 'invitations', 'invite', 'card', 'cards', 'design', 'designs', 'for', 'the', 'and', 'of', 'ka', 'ki', 'ke'].includes(w));
const PROD_WORDS = new Set(['pdf', 'print', 'printable', 'video', 'videos', 'film', 'films', 'reel', 'reels', 'movie', 'status', 'website', 'websites', 'online', 'digital', 'link', 'ecard', 'e-card']);
const near = (a, b) => { if (Math.abs(a.length - b.length) > 1) return false; let i = 0, j = 0, e = 0; while (i < a.length && j < b.length) { if (a[i] === b[j]) { i++; j++; continue; } if (++e > 1) return false; if (a.length > b.length) i++; else if (b.length > a.length) j++; else { i++; j++; } } return e + (a.length - i) + (b.length - j) <= 1; };
function wordHits(d, w) {
  const text = hay(d), alts = ALIAS.get(w) || [w];
  if (alts.some(a => text.includes(a))) return 2;
  if (w.length >= 4) { const toks = text.split(/[^a-z0-9]+/); if (toks.some(t => t.length >= 4 && (near(w, t) || t.startsWith(w.slice(0, -1)))) || alts.some(a => toks.some(t => near(a, t)))) return 1; }
  return 0;
}
function findDesigns(pool, term) {
  const ws = words(term).filter(w => !PROD_WORDS.has(w)); if (!ws.length) return { list: pool, mode: words(term).length ? 'product' : 'all' };
  const scored = pool.map(d => { const hits = ws.map(w => wordHits(d, w)); return { d, all: hits.every(Boolean), n: hits.filter(Boolean).length, s: hits.reduce((a, b) => a + b, 0) }; });
  const by = (a, b) => b.s - a.s;
  const all = scored.filter(r => r.all).sort(by);
  if (all.length) return { list: all.map(r => r.d), mode: 'match' };
  const some = scored.filter(r => r.n).sort((a, b) => b.n - a.n || by(a, b));
  if (some.length) return { list: some.map(r => r.d), mode: 'close' };
  const pop = (pool.length ? pool : designs).filter(d => d.status === 'available');
  return { list: pop.slice(0, 24), mode: 'popular' };
}
const noteBox = h('div', { class: 'lb-snote', hidden: true, 'aria-live': 'polite' }); grid.before(noteBox);
function searchNote(found, term) {
  const t = (term || '').toLowerCase(), pdf = /\bpdf\b|print/.test(t), vid = /video|film|reel|movie|status/.test(t);
  const kids = [];
  if (found.mode === 'close') kids.push(h('p', {}, 'No design has every word of ', h('b', { text: `“${term}”` }), ' — here are the closest.'));
  if (found.mode === 'popular') kids.push(h('p', {}, 'Nothing matched ', h('b', { text: `“${term}”` }), ' yet — here are our most-loved designs. Try:'),
    h('div', { class: 'lb-sugg' }, ...['Wedding', 'Birthday', 'Griha Pravesh', 'Puja', 'Baby', 'Diwali'].map(w => h('button', { type: 'button', onclick: () => { q.value = w; clear.hidden = false; sync(); render(true); } }, w))));
  if (found.mode === 'product' && (pdf || vid)) kids.push(h('p', { text: `${pdf && vid ? 'PDF and video invitations have their own pages' : pdf ? 'The free PDF invitation has its own page' : 'Video invitations have their own page'}. Every invitation website design is below.` }));
  if (pdf || vid) kids.push(h('div', { class: 'lb-sprod' },
    pdf ? h('a', { href: '/free-pdf-invitation' }, h('small', { text: 'Free' }), h('b', { text: 'PDF invitation' }), h('i', { 'aria-hidden': 'true', text: '→' })) : null,
    vid ? h('a', { href: '/video-invitation' }, h('small', { text: 'From ₹499' }), h('b', { text: 'Video invitation' }), h('i', { 'aria-hidden': 'true', text: '→' })) : null));
  noteBox.replaceChildren(...kids); noteBox.hidden = !kids.length;
}
renderFilters(); render();
