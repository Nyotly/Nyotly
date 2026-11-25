// NYOTLY catalogue — what the website lists. Real, purchasable designs come from
// the template registry. "Coming soon" designs are clearly labelled and cannot be bought.
import { templates } from './templates/registry.js';

export const occasions = [
  { key: 'wedding', label: 'Wedding', icon: 'M9 9.5a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM15 9.5a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM10 6l2-2.5L14 6l-2 2z' },
  { key: 'engagement', label: 'Engagement', icon: 'M6 4h12l3 5-9 11L3 9zM3 9h18M9 4l3 16M15 4l-3 16M6 4l3 5M18 4l-3 5' },
  { key: 'birthday', label: 'Birthday', icon: 'M4 12h16v8H4zM4 15.5c2 1.5 4 1.5 6 0s4-1.5 6 0 3 1.2 4 .5M8 12V9M12 12V9M16 12V9M8 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2zM12 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2zM16 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2z' },
  { key: 'anniversary', label: 'Anniversary', icon: 'M6 3.5h4l-.4 4.6a1.6 1.6 0 0 1-3.2 0zM8 9.7V19M6 19h4M14 3.5h4l-.4 4.6a1.6 1.6 0 0 1-3.2 0zM16 9.7V19M14 19h4' },
  { key: 'baby-shower', label: 'Baby Celebration', icon: 'M8.5 6a2.5 3.5 0 1 0 0 7 2.5 3.5 0 0 0 0-7zM15.5 9a2.5 3.5 0 1 0 0 7 2.5 3.5 0 0 0 0-7zM6 4.5h.01M8 3.5h.01M10.5 4h.01M13 7h.01M15 6h.01M17.5 6.5h.01' },
  { key: 'housewarming', label: 'Housewarming', icon: 'M3 11.5 12 4l9 7.5M5.5 9.5V20h13V9.5M10 20v-5h4v5' },
  { key: 'puja', label: 'Puja & Rituals', icon: 'M12 6c2 2.4 2 5.4 0 8-2-2.6-2-5.6 0-8zM12 14c-3-1-5.5-3.6-6-7 3.5.4 5.6 3.3 6 7zM12 14c3-1 5.5-3.6 6-7-3.5.4-5.6 3.3-6 7zM4 15c2.5 2.6 5.2 3.5 8 3.5s5.5-.9 8-3.5' },
  { key: 'festivals', label: 'Festivals', icon: 'M3.5 14h17c0 3-3.8 5.5-8.5 5.5S3.5 17 3.5 14zM12 11.5c-1.5-1.3-1.5-3.2 0-5.5 1.5 2.3 1.5 4.2 0 5.5z' },
  { key: 'corporate', label: 'Corporate Events', icon: 'M3.5 8h17v11.5h-17zM9 8V5.5h6V8M3.5 13h17' },
  { key: 'other', label: 'More', icon: 'M7 4.5a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM17 4.5a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM7 14.5a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM17 14.5a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5z' }
];
export const formats = { website: 'Invitation website', video: 'Video invitation', card: 'Digital card', print: 'Printable PDF' };
export const occasionLabel = k => (occasions.find(o => o.key === k) || { label: 'Celebration' }).label;

const live = Object.values(templates).map(t => ({
  id: t.id, name: t.name, occasion: t.occasion, style: t.catalogue.style,
  summary: t.catalogue.summary, features: t.catalogue.features, formats: t.catalogue.formats,
  cover: t.catalogue.cover, price: t.catalogue.price ?? null,
  status: 'available', previewUrl: `/preview/${t.id}`, detailUrl: `/invitations/${t.id}`
}));

const upcoming = [
  { id: 'floral-engagement', name: 'Blush Garden', occasion: 'engagement', style: 'Floral', cover: '/img/designs/floral-engagement', summary: 'Soft peonies and gold sprigs for a romantic ring ceremony.' },
  { id: 'cinematic-birthday', name: 'Midnight Lanterns', occasion: 'birthday', style: 'Cinematic', cover: '/img/designs/cinematic-birthday', summary: 'A night-sky celebration with glowing lanterns.' },
  { id: 'griha-pravesh', name: 'Green Threshold', occasion: 'housewarming', style: 'Traditional', cover: '/img/designs/griha-pravesh', summary: 'Mango leaves, marigolds and a warm new home.' }
].map(d => ({ ...d, status: 'coming-soon', formats: ['Invitation website'], price: null }));

export const designs = [...live, ...upcoming];
export const getDesign = id => designs.find(d => d.id === id) || null;

/* Favourites + recently viewed (stored on this device only) */
const read = k => { try { return JSON.parse(localStorage.getItem(k) || '[]'); } catch { return []; } };
const write = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };
export const favourites = {
  list: () => read('nyotly-favs'),
  has: id => read('nyotly-favs').includes(id),
  toggle(id) { const l = read('nyotly-favs'); const i = l.indexOf(id); i >= 0 ? l.splice(i, 1) : l.unshift(id); write('nyotly-favs', l); dispatchEvent(new Event('nyotly:favs')); return i < 0; }
};
export const recent = {
  list: () => read('nyotly-recent'),
  add(id) { const l = read('nyotly-recent').filter(x => x !== id); l.unshift(id); write('nyotly-recent', l.slice(0, 8)); }
};
