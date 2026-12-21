// NYOTLY catalogue — what the website lists.
// Single source of truth for visibility is the database (products, templates, categories),
// delivered by the server in #nyotly-site-data. The template registry defines what exists.
import { templates } from './templates/registry.js';

/* ── site data from the server (falls back to safe launch defaults) ── */
const SITE = (() => {
  try { return JSON.parse(document.getElementById('nyotly-site-data')?.textContent || 'null'); } catch { return null; }
})() || { products: [{ id: 'interactive-website', name: 'Interactive Invitation Website', status: 'active', sort: 1 }], templates: null, categories: ['wedding', 'birthday', 'housewarming', 'puja', 'baby'] };

/* ── products (stable ids; switched on/off in admin) ── */
export const products = SITE.products;
export const activeProducts = products.filter(p => p.status === 'active');
export const isProductActive = id => activeProducts.some(p => p.id === id);
export const productName = id => (products.find(p => p.id === id) || { name: 'Invitation' }).name;

/* ── occasions shown in website filters; `category` links to the occasion taxonomy ── */
const ALL_OCCASIONS = [
  { key: 'wedding', category: 'wedding', label: 'Wedding', icon: 'M9 9.5a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM15 9.5a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM10 6l2-2.5L14 6l-2 2z' },
  { key: 'birthday', category: 'birthday', label: 'Birthday', icon: 'M4 12h16v8H4zM4 15.5c2 1.5 4 1.5 6 0s4-1.5 6 0 3 1.2 4 .5M8 12V9M12 12V9M16 12V9M8 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2zM12 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2zM16 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2z' },
  { key: 'housewarming', category: 'housewarming', label: 'Housewarming', icon: 'M3 11.5 12 4l9 7.5M5.5 9.5V20h13V9.5M10 20v-5h4v5' },
  { key: 'puja', category: 'puja', label: 'Puja & Rituals', icon: 'M12 6c2 2.4 2 5.4 0 8-2-2.6-2-5.6 0-8zM12 14c-3-1-5.5-3.6-6-7 3.5.4 5.6 3.3 6 7zM12 14c3-1 5.5-3.6 6-7-3.5.4-5.6 3.3-6 7zM4 15c2.5 2.6 5.2 3.5 8 3.5s5.5-.9 8-3.5' },
  { key: 'baby-shower', category: 'baby', label: 'Baby Celebration', icon: 'M8.5 6a2.5 3.5 0 1 0 0 7 2.5 3.5 0 0 0 0-7zM15.5 9a2.5 3.5 0 1 0 0 7 2.5 3.5 0 0 0 0-7zM6 4.5h.01M8 3.5h.01M10.5 4h.01M13 7h.01M15 6h.01M17.5 6.5h.01' },
  { key: 'engagement', category: 'engagement', label: 'Engagement', icon: 'M6 4h12l3 5-9 11L3 9zM3 9h18M9 4l3 16M15 4l-3 16M6 4l3 5M18 4l-3 5' },
  { key: 'anniversary', category: 'anniversary', label: 'Anniversary', icon: 'M6 3.5h4l-.4 4.6a1.6 1.6 0 0 1-3.2 0zM8 9.7V19M6 19h4M14 3.5h4l-.4 4.6a1.6 1.6 0 0 1-3.2 0zM16 9.7V19M14 19h4' },
  { key: 'festivals', category: 'festivals', label: 'Festivals', icon: 'M3.5 14h17c0 3-3.8 5.5-8.5 5.5S3.5 17 3.5 14zM12 11.5c-1.5-1.3-1.5-3.2 0-5.5 1.5 2.3 1.5 4.2 0 5.5z' },
  { key: 'christmas', category: 'christmas', label: 'Christmas', icon: 'M12 2.5 15.5 8H13.6l3.4 5H15l3.5 5.5h-13L9 13H7l3.4-5H8.5zM10.5 18.5h3V21h-3z' },
  { key: 'new-years-eve', category: 'new-years-eve', label: 'New Year’s Eve', icon: 'M12 7a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM12 10.5V14l2.2 1.4M12 2.5v2M8.5 3.5l1 1.6M15.5 3.5l-1 1.6' },
  { key: 'corporate', category: 'corporate', label: 'Corporate Events', icon: 'M3.5 8h17v11.5h-17zM9 8V5.5h6V8M3.5 13h17' }
];
const activeCats = new Set(SITE.categories);
export const occasions = ALL_OCCASIONS.filter(o => activeCats.has(o.category));
export const occasionLabel = k => (ALL_OCCASIONS.find(o => o.key === k) || { label: 'Celebration' }).label;
const occasionActive = k => occasions.some(o => o.key === k);

/* ── designs ──
   available   = in the template registry, published in the database, product active
   planned     = artwork concept only (labelled, never purchasable)                       */
const dbTpl = id => SITE.templates?.find(t => t.id === id);
const live = Object.values(templates).map(t => {
  const row = dbTpl(t.id);
  return {
    id: t.id, name: t.name, occasion: t.occasion, style: t.catalogue.style,
    summary: t.catalogue.summary, features: t.catalogue.features,
    product: row?.product || 'interactive-website', sort: row?.sort ?? 0, dbStatus: row?.status ?? (SITE.templates ? 'draft' : 'published'),
    cover: t.catalogue.cover, price: t.catalogue.price ?? null,
    opening: t.catalogue.opening || null, opens: t.catalogue.opens || null, single: !!t.singleName, nameLabel: t.schema.sections.find(x => x.key === 'cover')?.fields.find(f => f.key === 'partnerA')?.label || null, palette: t.catalogue.palette || null, phone: `/img/designs/${t.id}-phone`,
    status: 'available', previewUrl: `/preview/${t.id}`, detailUrl: `/invitations/${t.id}`
  };
}).filter(d => d.dbStatus === 'published' && isProductActive(d.product))
  .sort((a, b) => a.sort - b.sort);

const planned = [
  { id: 'floral-engagement', name: 'Blush Garden', occasion: 'engagement', style: 'Floral', cover: '/img/designs/floral-engagement', summary: 'Soft peonies and gold sprigs for a romantic ring ceremony.' }
].map(d => ({ ...d, status: 'planned', product: 'interactive-website', price: null }));

export const designs = [...live, ...planned].filter(d => occasionActive(d.occasion) && isProductActive(d.product));
export const getDesign = id => designs.find(d => d.id === id) || null;

/* Favourites + recently viewed (stored on this device only) */
const read = k => { try { return JSON.parse(localStorage.getItem(k) || '[]'); } catch { return []; } };
const write = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };
export const favourites = {
  list: () => read('nyotly-favs'),
  has: id => read('nyotly-favs').includes(id),
  toggle(id) { const l = read('nyotly-favs'); const i = l.indexOf(id); i >= 0 ? l.splice(i, 1) : l.unshift(id); write('nyotly-favs', l); dispatchEvent(new Event('nyotly:favs')); globalThis.nyTrack?.('favourite', { d: id, on: i < 0 }); return i < 0; }
};
export const recent = {
  list: () => read('nyotly-recent'),
  add(id) { const l = read('nyotly-recent').filter(x => x !== id); l.unshift(id); write('nyotly-recent', l.slice(0, 8)); }
};
