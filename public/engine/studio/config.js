// The configuration behind an invitation made from scratch: the same content fields, RSVP, music and prices as every other
// invitation, plus one field that holds the design document (model.js).
import { weddingSchema } from '../library/wedding.js';
import { celebrationSchema } from '../library/celebration.js';

const KEEP = new Set(['cover', 'countdown', 'events', 'venue', 'family', 'couple', 'story', 'gallery', 'info', 'stay', 'contacts', 'faq', 'rsvp', 'closing']);
const HEAD = { countdown: 'Counting down', events: 'The celebrations', venue: 'The venue', family: 'With the blessings of', gallery: 'Moments', info: 'Good to know', stay: 'Travel & stay', contacts: 'For any help', faq: 'Questions & answers', rsvp: 'Will you join us?', closing: 'Thank you' };

export function studioConfig({ id, name, occasion, price, wedding }) {
  const defaults = Object.fromEntries(Object.entries(HEAD).map(([k, v]) => [`${k}.title`, v]));
  const schema = wedding ? weddingSchema({ defaults }) : celebrationSchema({ defaults });
  const sections = schema.sections.filter(s => KEEP.has(s.key)).map(s => s.key !== 'cover' ? s : { ...s, fields: s.fields.map(f => ['partnerB', 'time'].includes(f.key) ? { ...f, required: false } : f.key === 'heading' ? { ...f, default: '' } : f) });
  sections.push({ key: 'studio', label: 'Design', fields: [{ key: 'doc', label: 'Design', type: 'studio' }] });
  const off = Object.fromEntries(sections.filter(s => s.toggleable).map(s => [s.key, { show: false }]));
  return { id, name, occasion, version: 1, timezoneOffset: '+05:30', layout: 'studio', studio: true, singleName: true, slugWord: 'celebrates', titleSuffix: wedding ? 'Wedding invitation' : 'Invitation',
    catalogue: { price, formats: ['Invitation website'] }, theme: { stylesheet: '/engine/studio/studio.css', fonts: '' }, opening: { type: 'studio' }, assets: {}, music: {}, sectionOrder: [], eventsLayout: 'spotlight',
    schema: { ...schema, sections }, demo: { cover: {}, ...off } };
}
