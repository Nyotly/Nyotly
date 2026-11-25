// /invitations — browse, filter and search designs
import { h, observeReveal } from './site.js';
import { designCard } from './cards.js';
import { designs, occasions, occasionLabel, formats } from '/engine/catalogue.js';

const params = new URLSearchParams(location.search);
const q = document.getElementById('q'), grid = document.getElementById('grid'), count = document.getElementById('count');
let fmt = formats[params.get('format')] ? params.get('format') : null;
let occ = occasions.some(o => o.key === params.get('occasion')) ? params.get('occasion') : 'all';
q.value = params.get('q') || '';
if (params.has('search')) q.focus();

const filters = document.getElementById('filters');
function renderFilters() {
  filters.replaceChildren(...[['all', 'All'], ...occasions.filter(o => o.key !== 'other').map(o => [o.key, o.label])].map(([k, l]) =>
    h('a', { href: k === 'all' ? '/invitations' : `/invitations?occasion=${k}`, 'aria-current': k === occ ? 'page' : null, 'data-k': k }, l)));
}
filters.addEventListener('click', e => {
  const a = e.target.closest('a[data-k]'); if (!a) return;
  e.preventDefault(); occ = a.dataset.k; fmt = null; sync(); render(); renderFilters();
});
let t; q.addEventListener('input', () => { clearTimeout(t); t = setTimeout(() => { sync(); render(); }, 150); });
function sync() {
  const p = new URLSearchParams(); if (occ !== 'all') p.set('occasion', occ); if (fmt) p.set('format', fmt); if (q.value.trim()) p.set('q', q.value.trim());
  history.replaceState(null, '', '/invitations' + (p.toString() ? '?' + p : ''));
}
function render() {
  const term = q.value.trim().toLowerCase();
  const list = designs.filter(d => (occ === 'all' || d.occasion === occ) && (!fmt || (d.status === 'available' && d.formats.includes(formats[fmt]))) &&
    (!term || [d.name, d.style, d.summary, occasionLabel(d.occasion)].join(' ').toLowerCase().includes(term)))
    .sort((a, b) => (a.status === 'available' ? 0 : 1) - (b.status === 'available' ? 0 : 1));
  const fmtName = fmt ? { website: 'Interactive Invitation Websites', video: 'Video Invitations', card: 'Digital Invitation Cards', print: 'Print Invitations' }[fmt] : null;
  document.getElementById('cat-title').textContent = fmtName || (occ === 'all' ? 'All Invitations' : `${occasionLabel(occ)} Invitations`);
  document.title = `${occ === 'all' ? 'All Invitation Designs' : occasionLabel(occ) + ' Invitation Designs'} · NYOTLY`;
  const live = list.filter(d => d.status === 'available').length;
  count.textContent = list.length ? `${live} live design${live === 1 ? '' : 's'}${list.length > live ? ` · ${list.length - live} coming soon` : ''}` : '';
  grid.replaceChildren(...(list.length ? list.map(d => designCard(d)) : [h('div', { class: 'empty' },
    h('h2', { text: term ? 'No designs match your search' : fmt && fmt !== 'website' ? `${fmtName} are coming soon` : `${occasionLabel(occ)} designs are on their way` }),
    h('p', { text: term ? 'Try another word, or browse all designs.' : fmt && fmt !== 'website' ? 'We’re building this format now. Meanwhile, explore our interactive invitation websites — they include animations, music, schedules, maps and RSVP.' : 'Our designers are crafting this collection now. Meanwhile, explore our live designs.' }),
    h('a', { class: 'btn btn-wine', href: '/invitations', onclick: e => { e.preventDefault(); occ = 'all'; fmt = null; q.value = ''; sync(); renderFilters(); render(); } }, 'Browse all designs'))]));
}
renderFilters(); render(); observeReveal();
