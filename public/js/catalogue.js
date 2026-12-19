// /invitations — the lookbook: search, occasion + style filters, cards that turn over as they arrive
import { h } from './site.js';
import { lookCard } from './cards.js';
import { namesPanel } from './names.js';
import { mountToran } from './toran.js';
import { designs, occasions, occasionLabel, activeProducts, productName } from '/engine/catalogue.js';

const params = new URLSearchParams(location.search);
const q = document.getElementById('q'), grid = document.getElementById('grid'), count = document.getElementById('count');
const clear = document.getElementById('lb-clear');
// ?format= kept for links; only active products are accepted (the server redirects inactive ones)
const FMT = { website: 'interactive-website', card: 'digital-card', video: 'video', print: 'print' };
let fmt = activeProducts.some(p => p.id === FMT[params.get('format')]) ? params.get('format') : null;
let occ = occasions.some(o => o.key === params.get('occasion')) ? params.get('occasion') : 'all';
let sty = params.get('style') || 'all';
q.value = params.get('q') || '';
if (params.has('search')) q.focus();
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* occasion chips: picture, name and how many designs */
const filters = document.getElementById('filters'), styles = document.getElementById('lb-styles');
const IMG = { wedding: 'wedding', birthday: 'birthday', housewarming: 'housewarming', puja: 'puja', baby: 'baby', christmas: 'christmas', 'new-years-eve': 'new-years-eve' };
const short = o => o.label.replace(' & Rituals', '').replace(' Celebration', '').replace('Housewarming', 'New home');
function renderFilters() {
  const n = k => designs.filter(d => k === 'all' || d.occasion === k).length;
  const list = [['all', 'All', null], ...occasions.filter(o => o.key !== 'other' && n(o.key)).map(o => [o.key, short(o), o.category])];
  filters.replaceChildren(...list.map(([k, l, cat]) =>
    h('a', { href: k === 'all' ? '/invitations' : `/invitations?occasion=${k}`, 'aria-current': k === occ ? 'page' : null, 'data-k': k, class: 'lb-o' },
      k === 'all' ? h('span', { class: 'lb-o-all', 'aria-hidden': 'true' }, h('i'), h('i'), h('i'))
        : h('img', { src: `/img/occasions/${IMG[cat] || 'wedding'}-300.webp`, alt: '', width: '300', height: '300', loading: 'lazy', decoding: 'async' }),
      h('span', { class: 'lb-o-l', text: l }), h('small', { text: String(n(k)) }))));
  // styles available within the chosen occasion
  const pool = designs.filter(d => occ === 'all' || d.occasion === occ);
  const sts = [...new Set(pool.map(d => d.style).filter(Boolean))].sort();
  if (sty !== 'all' && !sts.includes(sty)) sty = 'all';
  styles.hidden = sts.length < 2;
  styles.replaceChildren(...[['all', 'All styles'], ...sts.map(s => [s, s])].map(([k, l]) =>
    h('button', { type: 'button', class: 'lb-s', 'aria-pressed': String(k === sty), 'data-s': k }, l, k === 'all' ? null : h('small', { text: String(pool.filter(d => d.style === k).length) }))));
}

document.getElementById('xa-search')?.addEventListener('submit', e => { e.preventDefault(); clearTimeout(t); sync(); render(); q.blur(); if (q.value.trim()) window.nyTrack?.('search', { q: q.value.trim(), n: grid.querySelectorAll('.lc').length }); });
/* ── the toran: occasions hang from a marigold garland; tap one to filter (tap again for all) ── */
const MOTIF = new Set(['wedding', 'birthday', 'housewarming', 'puja', 'baby', 'christmas', 'new-years-eve']);
const toranItems = occasions.filter(o => o.key !== 'other' && designs.some(d => d.occasion === o.key && d.status === 'available'))
  .map(o => ({ key: o.key, name: short(o), img: MOTIF.has(o.category) ? `/img/occasions/motif/${o.category}.svg` : `/img/occasions/${o.category}-300.webp`, href: `/invitations?occasion=${o.key}` }));
const toran = toranItems.length > 1 ? mountToran(toranItems, { current: occ, label: 'Browse by occasion', onPick: k => { occ = occ === k ? 'all' : k; fmt = null; sync(); renderFilters(); toran.setCurrent(occ); render(true); } }) : null;
if (toran) {
  toran.classList.add('lb-toran');
  document.querySelector('.lb-head').after(toran);
  // the small occasion chips in the sticky bar appear only once the toran has scrolled away
  const bar = document.getElementById('lb-bar');
  if ('IntersectionObserver' in window) new IntersectionObserver(([e]) => bar.classList.toggle('toran-on', e.isIntersecting), { rootMargin: '-60px 0px 0px 0px' }).observe(toran);
}

/* ── rails above the grid: New arrivals always; Top sellers and Trending only from real data (server ranks) ── */
const railsBox = h('section', { class: 'wrap lb-rails', 'aria-label': 'Highlights' });
document.getElementById('xa-list').before(railsBox);
const byId = new Map(designs.map(d => [d.id, d]));
const railCard = (d, i, extra) => h('a', { class: 'rl-card', href: d.detailUrl, style: `--i:${i}` },
  h('span', { class: 'rl-phone' }, h('img', { src: `${d.phone}-400.webp`, alt: '', width: '400', height: '866', loading: 'lazy', decoding: 'async', onerror: e => { e.target.src = `${d.cover}-400.webp`; } })),
  extra || null,
  h('span', { class: 'rl-txt' }, h('b', { text: d.name }), h('small', { text: `${occasionLabel(d.occasion)} · ₹${d.price || 499}` })));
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
  try { r = (await (await fetch('/api/catalogue')).json()).ranks; } catch {}
  const newest = r?.newest?.length ? r.newest : designs.filter(d => d.status === 'available').slice(-4).reverse().map(d => d.id);
  railsBox.replaceChildren(...[
    rail('new', 'New arrivals', ['Fresh from the ', em('studio')], newest, () => h('span', { class: 'rl-ribbon', text: 'New' })),
    r?.top?.length ? rail('top', 'Top sellers', ['The ones families ', em('choose')], r.top, (d, i) => h('span', { class: 'rl-num', 'aria-label': `Number ${i + 1}`, text: String(i + 1) })) : null,
    r?.trending?.length ? rail('trend', 'Trending', ['Most previewed this ', em('fortnight')], r.trending, () => h('span', { class: 'rl-hot' }, h('i', { 'aria-hidden': 'true' }), 'Trending')) : null
  ].filter(Boolean));
  showRails();
})();
function showRails() { railsBox.hidden = !(occ === 'all' && sty === 'all' && !fmt && !q.value.trim()); }

filters.addEventListener('click', e => {
  const a = e.target.closest('a[data-k]'); if (!a) return;
  e.preventDefault(); occ = a.dataset.k; fmt = null; sync(); renderFilters(); toran?.setCurrent(occ); render(true);
  filters.querySelector('[aria-current]')?.scrollIntoView({ inline: 'center', block: 'nearest', behavior: RM ? 'auto' : 'smooth' });
});
styles.addEventListener('click', e => { const b = e.target.closest('[data-s]'); if (!b) return; sty = b.dataset.s; sync(); renderFilters(); render(true); });
let t; q.addEventListener('input', () => { clear.hidden = !q.value; clearTimeout(t); t = setTimeout(() => { sync(); render(); }, 150); });
clear.addEventListener('click', () => { q.value = ''; clear.hidden = true; sync(); render(); q.focus(); });
clear.hidden = !q.value;
function sync() {
  const p = new URLSearchParams(); if (occ !== 'all') p.set('occasion', occ); if (sty !== 'all') p.set('style', sty); if (fmt) p.set('format', fmt); if (q.value.trim()) p.set('q', q.value.trim());
  history.replaceState(null, '', '/invitations' + (p.toString() ? '?' + p : ''));
}

/* cards turn over (from their NYOTLY back) as they come into view */
const turn = 'IntersectionObserver' in window && !RM ? new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('is-turned'); turn.unobserve(e.target); }
}), { threshold: .25, rootMargin: '0px 0px -4% 0px' }) : null;
if (turn) document.documentElement.classList.add('lb-js');

let names = null;
function render(scroll = false) {
  if (typeof showRails === 'function') showRails();
  // Wedding selected: 'See every design with your names' sits above the designs
  if (occ === 'wedding' && !names) { names = namesPanel(designs.filter(d => d.status === 'available' && d.occasion === 'wedding'), { screenFor: d => grid.querySelector(`.lc[data-id="${d.id}"] .lc-screen`) }); if (names) grid.before(names); }
  if (names) names.hidden = occ !== 'wedding';
  const term = q.value.trim().toLowerCase();
  const list = designs.filter(d => (occ === 'all' || d.occasion === occ) && (sty === 'all' || d.style === sty) && (!fmt || d.product === FMT[fmt]) &&
    (!term || [d.name, d.style, d.summary, occasionLabel(d.occasion)].join(' ').toLowerCase().includes(term)))
    .sort((a, b) => (a.status === 'available' ? 0 : 1) - (b.status === 'available' ? 0 : 1));
  const fmtName = fmt ? productName(FMT[fmt]) + 's' : null;
  document.getElementById('cat-title').textContent = fmtName || (occ === 'all' ? 'All Invitations' : `${occasionLabel(occ)} Invitations`);
  document.title = `${occ === 'all' ? 'All Invitation Designs' : occasionLabel(occ) + ' Invitation Designs'} · NYOTLY`;
  const live = designs.filter(d => d.status === 'available').length;
  count.textContent = `${live} live design${live === 1 ? '' : 's'}`;
  grid.replaceChildren(...(list.length ? list.map((d, i) => lookCard(d, i)) : [h('div', { class: 'lb-empty' },
    h('h2', { text: term ? 'No designs match your search' : `${occasionLabel(occ)} designs are on their way` }),
    h('p', { text: term ? 'Try another word, or browse all designs.' : 'Our designers are crafting this collection now. Meanwhile, explore our live designs.' }),
    h('a', { class: 'btn btn-wine', href: '/invitations', onclick: e => { e.preventDefault(); occ = 'all'; sty = 'all'; fmt = null; q.value = ''; clear.hidden = true; sync(); renderFilters(); render(); } }, 'Browse all designs'))]));
  grid.querySelectorAll('.lc').forEach(c => turn ? turn.observe(c) : c.classList.add('is-turned'));
  if (names && occ === 'wedding') names.refresh();   // names typed earlier appear on the freshly drawn cards
  if (scroll) { const bar = document.getElementById('lb-bar'), y = grid.getBoundingClientRect().top + scrollY - bar.offsetHeight - 70; if (scrollY > y) scrollTo({ top: y, behavior: RM ? 'auto' : 'smooth' }); }
}
renderFilters(); render();
