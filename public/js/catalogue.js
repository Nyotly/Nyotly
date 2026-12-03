// /invitations — browse, filter and search designs
import { h, observeReveal } from './site.js';
import { designCard } from './cards.js';
import { namesPanel } from './names.js';
import { designs, occasions, occasionLabel, activeProducts, productName } from '/engine/catalogue.js';

const params = new URLSearchParams(location.search);
const q = document.getElementById('q'), grid = document.getElementById('grid'), count = document.getElementById('count');
// ?format= kept for links; only active products are accepted (the server redirects inactive ones)
const FMT = { website: 'interactive-website', card: 'digital-card', video: 'video', print: 'print' };
let fmt = activeProducts.some(p => p.id === FMT[params.get('format')]) ? params.get('format') : null;
let occ = occasions.some(o => o.key === params.get('occasion')) ? params.get('occasion') : 'all';
q.value = params.get('q') || '';
if (params.has('search')) q.focus();

const filters = document.getElementById('filters');
const MOTIF = { wedding: 'wedding', birthday: 'birthday', housewarming: 'housewarming', puja: 'puja', baby: 'baby' };
function renderFilters() {
  filters.replaceChildren(...[['all', 'All', null], ...occasions.filter(o => o.key !== 'other').map(o => [o.key, o.label.replace(' & Rituals', '').replace(' Celebration', ''), o.category])].map(([k, l, cat]) =>
    h('a', { href: k === 'all' ? '/invitations' : `/invitations?occasion=${k}`, 'aria-current': k === occ ? 'page' : null, 'data-k': k, class: 'xa-c' },
      h('span', { class: 'xa-ring' }, h('img', { src: k === 'all' ? '/seal.webp' : `/img/occasions/motif/${MOTIF[cat] || 'wedding'}.svg`, alt: '', width: '96', height: '96', loading: 'lazy', decoding: 'async', class: k === 'all' ? 'is-seal' : '' })),
      h('span', { class: 'xa-cl', text: l }))));
}
/* Gallery wall: the top five designs — live ones first, then designs being made (clearly labelled) */
(() => {
  const wall = document.getElementById('xa-wall'); if (!wall) return;
  const top = [...designs.filter(d => d.status === 'available'), ...designs.filter(d => d.status !== 'available')].slice(0, 5);
  const order = top.length === 5 ? [3, 1, 0, 2, 4] : top.length === 4 ? [1, 0, 2, 3] : top.length === 3 ? [1, 0, 2] : top.map((_, i) => i);
  const mid = order.indexOf(0);
  wall.replaceChildren(...order.map((idx, pos) => {
    const d = top[idx], live = d.status === 'available', dist = Math.abs(pos - mid);
    const img = live ? `${d.phone}-400.webp` : `${d.cover}-400.webp`;
    return h('li', { class: `xa-f xa-d${dist}`, style: `--k:${pos}` },
      h('a', { href: live ? d.detailUrl : `/invitations?occasion=${d.occasion}`, 'aria-label': `${d.name} — ${occasionLabel(d.occasion)}${live ? '' : ' (coming soon)'}` },
        h('span', { class: 'xa-frame' + (dist === 0 ? ' is-gold' : '') }, h('img', { src: img, alt: '', width: '400', height: live ? '866' : '500', loading: 'eager', decoding: 'async', onerror: e => { e.target.src = `${d.cover}-400.webp`; } })),
        live ? null : h('span', { class: 'xa-soon', text: 'Soon' })));
  }));
})();
document.getElementById('xa-search')?.addEventListener('submit', e => { e.preventDefault(); clearTimeout(t); sync(); render(); if (q.value.trim()) window.nyTrack?.('search', { q: q.value.trim(), n: grid.querySelectorAll('.dcard').length }); document.getElementById('xa-list').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' }); });
filters.addEventListener('click', e => {
  const a = e.target.closest('a[data-k]'); if (!a) return;
  e.preventDefault(); occ = a.dataset.k; fmt = null; sync(); render(); renderFilters(); filters.querySelector('[aria-current]')?.scrollIntoView({ inline: 'center', block: 'nearest', behavior: 'smooth' });
});
let t; q.addEventListener('input', () => { clearTimeout(t); t = setTimeout(() => { sync(); render(); }, 150); });
function sync() {
  const p = new URLSearchParams(); if (occ !== 'all') p.set('occasion', occ); if (fmt) p.set('format', fmt); if (q.value.trim()) p.set('q', q.value.trim());
  history.replaceState(null, '', '/invitations' + (p.toString() ? '?' + p : ''));
}
let names = null;
function render() {
  // Wedding selected: show 'See every design with your names' above the designs
  if (occ === 'wedding' && !names) { names = namesPanel(designs.filter(d => d.status === 'available' && d.occasion === 'wedding'), { screenFor: d => grid.querySelector(`.dcard[data-id="${d.id}"] .dcard-screen`) }); if (names) grid.before(names); }
  if (names) names.hidden = occ !== 'wedding';
  const term = q.value.trim().toLowerCase();
  const list = designs.filter(d => (occ === 'all' || d.occasion === occ) && (!fmt || d.product === FMT[fmt]) &&
    (!term || [d.name, d.style, d.summary, occasionLabel(d.occasion)].join(' ').toLowerCase().includes(term)))
    .sort((a, b) => (a.status === 'available' ? 0 : 1) - (b.status === 'available' ? 0 : 1));
  const fmtName = fmt ? productName(FMT[fmt]) + 's' : null;
  document.getElementById('cat-title').textContent = fmtName || (occ === 'all' ? 'All Invitations' : `${occasionLabel(occ)} Invitations`);
  document.title = `${occ === 'all' ? 'All Invitation Designs' : occasionLabel(occ) + ' Invitation Designs'} · NYOTLY`;
  const live = list.filter(d => d.status === 'available').length;
  count.textContent = list.length ? `${live} live design${live === 1 ? '' : 's'}${list.length > live ? ` · ${list.length - live} planned` : ''}` : '';
  grid.replaceChildren(...(list.length ? list.map(d => designCard(d)) : [h('div', { class: 'empty' },
    h('h2', { text: term ? 'No designs match your search' : `${occasionLabel(occ)} designs are on their way` }),
    h('p', { text: term ? 'Try another word, or browse all designs.' : 'Our designers are crafting this collection now. Meanwhile, explore our live designs.' }),
    h('a', { class: 'btn btn-wine', href: '/invitations', onclick: e => { e.preventDefault(); occ = 'all'; fmt = null; q.value = ''; sync(); renderFilters(); render(); } }, 'Browse all designs'))]));
  if (names && occ === 'wedding') names.refresh();   // names typed earlier appear on the freshly drawn cards
}
renderFilters(); render(); observeReveal();
