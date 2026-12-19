// /invitations — the lookbook: search, occasion + style filters, cards that turn over as they arrive
import { h } from './site.js';
import { lookCard } from './cards.js';
import { namesPanel } from './names.js';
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
const IMG = { wedding: 'wedding', birthday: 'birthday', housewarming: 'housewarming', puja: 'puja', baby: 'baby' };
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
filters.addEventListener('click', e => {
  const a = e.target.closest('a[data-k]'); if (!a) return;
  e.preventDefault(); occ = a.dataset.k; fmt = null; sync(); renderFilters(); render(true);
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
