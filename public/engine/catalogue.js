// NYOTLY catalogue — what the website lists.
// Single source of truth for visibility is the database (products, templates, categories),
// delivered by the server in #nyotly-site-data. The design index (generated) defines what exists.
import { index } from './templates/index.js';
import { OCC, categoryOf, labelOf, inCategory } from './occasions.js';

/* ── site data from the server (falls back to safe launch defaults) ── */
const SITE = (() => {
  try { return JSON.parse(document.getElementById('nyotly-site-data')?.textContent || 'null'); } catch { return null; }
})() || { products: [{ id: 'interactive-website', name: 'Interactive Invitation Website', status: 'active', sort: 1 }], templates: null, categories: ['wedding', 'birthday', 'housewarming', 'puja', 'baby'] };

/* ── products (stable ids; switched on/off in admin) ── */
export const products = SITE.products;
export const activeProducts = products.filter(p => p.status === 'active');
export const isProductActive = id => activeProducts.some(p => p.id === id);
export const productName = id => (products.find(p => p.id === id) || { name: 'Invitation' }).name;

/* ── occasions shown in website filters: one per category; `category` links to the occasion taxonomy.
   A category can hold designs of several kinds (weddings: wedding, engagement, anniversary): compare d.category, not d.occasion ── */
const ALL_OCCASIONS = [
  { key: 'wedding', category: 'wedding', label: 'Wedding', icon: 'M9 9.5a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM15 9.5a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM10 6l2-2.5L14 6l-2 2z' },
  { key: 'birthday', category: 'birthday', label: 'Birthday', icon: 'M4 12h16v8H4zM4 15.5c2 1.5 4 1.5 6 0s4-1.5 6 0 3 1.2 4 .5M8 12V9M12 12V9M16 12V9M8 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2zM12 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2zM16 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2z' },
  { key: 'housewarming', category: 'housewarming', label: 'Housewarming', icon: 'M3 11.5 12 4l9 7.5M5.5 9.5V20h13V9.5M10 20v-5h4v5' },
  { key: 'puja', category: 'puja', label: 'Puja & Rituals', icon: 'M12 6c2 2.4 2 5.4 0 8-2-2.6-2-5.6 0-8zM12 14c-3-1-5.5-3.6-6-7 3.5.4 5.6 3.3 6 7zM12 14c3-1 5.5-3.6 6-7-3.5.4-5.6 3.3-6 7zM4 15c2.5 2.6 5.2 3.5 8 3.5s5.5-.9 8-3.5' },
  { key: 'baby-shower', category: 'baby', label: 'Baby Celebration', icon: 'M8.5 6a2.5 3.5 0 1 0 0 7 2.5 3.5 0 0 0 0-7zM15.5 9a2.5 3.5 0 1 0 0 7 2.5 3.5 0 0 0 0-7zM6 4.5h.01M8 3.5h.01M10.5 4h.01M13 7h.01M15 6h.01M17.5 6.5h.01' },
  { key: 'festivals', category: 'festivals', label: 'Festivals', icon: 'M3.5 14h17c0 3-3.8 5.5-8.5 5.5S3.5 17 3.5 14zM12 11.5c-1.5-1.3-1.5-3.2 0-5.5 1.5 2.3 1.5 4.2 0 5.5z' },
  { key: 'christmas', category: 'christmas', label: 'Christmas', icon: 'M12 2.5 15.5 8H13.6l3.4 5H15l3.5 5.5h-13L9 13H7l3.4-5H8.5zM10.5 18.5h3V21h-3z' },
  { key: 'new-years-eve', category: 'new-years-eve', label: 'New Year’s Eve', icon: 'M12 7a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM12 10.5V14l2.2 1.4M12 2.5v2M8.5 3.5l1 1.6M15.5 3.5l-1 1.6' },
  { key: 'education', category: 'education', label: 'School & College', icon: 'M2.5 9 12 4.5 21.5 9 12 13.5zM6 11v4.5c1.8 1.6 3.8 2.5 6 2.5s4.2-.9 6-2.5V11M21.5 9v5' },
  { key: 'corporate', category: 'corporate', label: 'Corporate Events', icon: 'M3.5 8h17v11.5h-17zM9 8V5.5h6V8M3.5 13h17' },
  { key: 'parties', category: 'parties', label: 'Parties', icon: 'M12 3.5c3 0 5 2.4 5 5.3 0 3.4-2.6 5.7-5 6.7-2.4-1-5-3.3-5-6.7 0-2.9 2-5.3 5-5.3zM12 15.5v5M10.5 20.5h3' },
  { key: 'entertainment', category: 'entertainment', label: 'Shows & Events', icon: 'M4 7h16v4a1.5 1.5 0 0 0 0 3v4H4v-4a1.5 1.5 0 0 0 0-3zM14 7v2M14 11.5v2M14 16v2' },
  { key: 'achievements', category: 'achievements', label: 'Achievements', icon: 'M7 4h10v5a5 5 0 0 1-10 0zM7 6H4c0 3 1.2 4.6 3.4 5M17 6h3c0 3-1.2 4.6-3.4 5M12 14v4M8.5 20h7' },
  { key: 'community', category: 'community', label: 'Charity & Community', icon: 'M12 20c-5-3.6-8-6.6-8-10a4.2 4.2 0 0 1 8-1.8A4.2 4.2 0 0 1 20 10c0 3.4-3 6.4-8 10z' },
  { key: 'seasonal', category: 'seasonal', label: 'Seasonal & International', icon: 'M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8z' },
  { key: 'religions-international', category: 'religions-international', label: 'Faith Ceremonies', icon: 'M12 3.5a8.5 8.5 0 1 0 0 17 8.5 8.5 0 0 0 0-17zM3.5 12h17M12 3.5c2.4 2.3 3.6 5.1 3.6 8.5s-1.2 6.2-3.6 8.5c-2.4-2.3-3.6-5.1-3.6-8.5s1.2-6.2 3.6-8.5z' },
  { key: 'personal', category: 'personal', label: 'Special Occasions', icon: 'M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8L3.5 9.7l5.9-.9z' }
];
const activeCats = new Set(SITE.categories);
export const occasions = ALL_OCCASIONS.filter(o => activeCats.has(o.category));
/** One or two words for a category: medallions, the home wheel, filters. Every category here has its own picture in /img/occasions/motif/. */
export const shortName = { wedding: 'Weddings', birthday: 'Birthdays', puja: 'Pujas & Faith', festivals: 'Festivals', baby: 'Baby & Family', education: 'School & College', housewarming: 'New Home', christmas: 'Christmas', 'new-years-eve': 'New Year’s Eve',
  corporate: 'Corporate', parties: 'Parties', entertainment: 'Shows & Arts', achievements: 'Achievements', community: 'Community', seasonal: 'Holidays', 'religions-international': 'World Faiths', personal: 'Personal' };
export const occasionLabel = k => OCC[k] ? labelOf(k) : ALL_OCCASIONS.find(o => o.category === k)?.label || 'Celebration';
export { categoryOf, inCategory };

/* ── designs ──
   available = in the design index, published in the database, product active */
const dbTpl = id => SITE.templates?.find(t => t.id === id);
const live = index.map(t => {
  const row = dbTpl(t.id);
  return {
    id: t.id, name: t.name, occasion: t.occasion, category: categoryOf(t.occasion), style: t.style, for: t.for || [], kind: t.titleSuffix || null,
    summary: t.summary, features: t.features,
    product: row?.product || 'interactive-website', sort: row?.sort ?? 0, dbStatus: row?.status ?? (SITE.templates ? 'draft' : 'published'),
    cover: t.cover, price: row?.price ?? t.price ?? null,
    opening: t.opening || null, opens: t.opens || null, single: !!t.single, nameLabel: t.nameLabel || null, palette: t.palette || null, phone: `/img/designs/${t.id}-phone`,
    status: 'available', previewUrl: `/preview/${t.id}`, detailUrl: `/invitations/${t.id}`
  };
}).filter(d => d.dbStatus === 'published' && isProductActive(d.product))
  .sort((a, b) => a.sort - b.sort);

export const designs = live.filter(d => activeCats.has(d.category));
/** A short, varied selection: one design from each category in turn, so a page never loads the whole catalogue at once. */
export function mix(n) {
  const by = {}; designs.forEach(d => (by[d.category] ||= []).push(d));
  const out = [], lists = Object.values(by), total = Math.min(n, designs.length);
  for (let k = 0; out.length < total; k++) for (const l of lists) if (l[k] && out.length < total) out.push(l[k]);
  return out;
}
/* Our best designs, hand-picked (signature artwork and openings, plus the best sellers), in showcase order.
   Anything missing or unpublished is skipped and the rest is filled from mix(). */
const BEST = ['royal-burgundy-wedding', 'ivory-floral-wedding', 'midnight-lanterns-birthday', 'diya-aarti-puja', 'temple-dawn-wedding', 'moon-cradle-baby',
  'green-threshold-housewarming', 'mithila-wedding', '18th-birthday', 'royal-mirror-garden-wedding', 'aangan-kolam-puja', 'anand-karaj',
  'sangeet', 'dehleez-housewarming', 'heirloom-wedding', 'mahashivratri', 'bachelorette-party', 'jhoola-baby',
  'golden-jubilee', 'janmashtami', 'velvet-stage-wedding', '60th-birthday', 'save-the-date', 'nikah'].map(id => id + '-001');
export function best(n) {
  const out = BEST.map(id => designs.find(d => d.id === id && d.status === 'available')).filter(Boolean).slice(0, n);
  for (const d of mix(n * 2)) { if (out.length >= n) break; if (!out.includes(d)) out.push(d); }
  return out;
}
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
