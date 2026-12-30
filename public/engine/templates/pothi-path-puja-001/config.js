import { celebrationSchema } from '../../library/celebration.js';
// Template: Pothi (pothi-path-puja-001) — Puja / Path, a book. Design studio batch 6, 19 Dec 2026.
// Concept: the scribes of the palm-leaf books sewed strips of leaf edge to edge so that they fold like a fan, and drew one picture across
// all of them. The guest draws the bundle down, strip after strip turns over, and the picture is whole (own.js).
// It was a book with pages to swipe until December 2026; invitations made then keep it. A path is a reading at home: Sundarkand, Ramayan, Gita.
// Artwork: original, scripts/art/talapatra_pieces.py. No stock, no AI images.

export const config = {
  id: 'pothi-path-puja-001',
  name: 'Pothi',
  occasion: 'puja',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'puja', titleSuffix: 'Puja invitation',
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',

  catalogue: {
    opening: 'moment', opens: 'Draw the palm leaves down', palette: 'jewel', style: 'Traditional',   // finder buckets; palm leaves are drawn down
    cover: '/img/designs/pothi-path',
    summary: 'One picture, drawn across eight strips of palm leaf. Your guest draws the bundle down, strip after strip turns over, and the picture is whole. For a Sundarkand, Ramayan or Gita path, or any katha.',
    formats: ['Invitation website'],
    features: ['Eight palm leaves that unfold', 'Little doors in the picture', 'Letter on one long leaf', 'Days on the painted cover board', 'The path on leaves that swing out', 'Photos behind turning slats', 'A tonga that finds the way', 'Notes on a reader’s four things', 'Guest’s name cut with a stylus', 'A pothi to tie up for next time'],
    price: 499   // placeholder, same as the other puja designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/pothi-path-puja-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Yatra+One&family=Martel:wght@400;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { cloth: '#7E1E16', leaf: '#E4C88A', ink: '#2A1A10', vermilion: '#B8401E', saffron: '#E39A2E', teak: '#6A4024' }
  },

  opening: { type: 'own', kickerHi: '॥ श्री गणेशाय नमः ॥', kicker: 'One picture across eight leaves', sayKick: 'You are invited to', prompt: 'Draw the leaves down', label: 'Invitation: palm leaves to unfold' },
  music: { mood: 'devotional', volume: .32, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'Order of the path', venue: 'The address', family: 'With blessings', gallery: 'Moments', info: 'Before you come', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { elder: { src: '/assets/nyotly-birthday/32-family-moments/family-grandparents-blessing.webp', alt: 'A sample photograph of a family with grandparents' }, photo: { src: '/assets/nyotly-birthday/32-family-moments/family-photo.webp', alt: 'A sample photograph of a family' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'The path or puja (e.g. Sundarkand Path)', subtitleLabel: 'Line below (e.g. at the home of the Mishra family)', dateLabel: 'Date', timeLabel: 'Start time' },
    defaults: { 'cover.heading': 'With the blessings of the Lord', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'Until the path begins',
      'events.title': 'The order of the day', 'events.layout': 'timeline', 'events.timer': 'none', 'venue.title': 'Where', 'family.title': 'With the blessings of',
      'gallery.title': 'Moments', 'info.title': 'Kindly note', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you join us?', 'closing.title': '॥ शुभम् भवतु ॥' } }),

  demo: {
    cover: { partnerA: 'Sundarkand Path', partnerB: '', subtitle: 'at the home of the Mishra family', heading: 'With the blessings of the Lord', message: 'Join us to read the Sundarkand together, for the aarti and for prasad.', date: '2027-03-13', time: '16:00', city: 'Lucknow, Uttar Pradesh' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Smt. Kavita & Shri Alok Mishra (demo)',
      request: 'humbly invite you to a Sundarkand Path at their home', message: 'Papa has read the Sundarkand every Saturday for forty years. This time we would like to read it with all of you.' },
    countdown: { show: true, title: 'Until the path begins', style: 'classic' },
    events: { show: true, title: 'The order of the day', layout: 'timeline', timer: 'none', items: [
      { name: 'Sankalp & Hanuman Chalisa', date: '2027-03-13', start: '16:00', end: '', venue: 'The puja room (demo)', description: 'The lamp is lit and the family takes the sankalp.', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Sundarkand Path', date: '2027-03-13', start: '16:30', end: '', venue: 'The courtyard (demo)', description: 'All sixty dohas, read and sung together with the mandali. Books are kept for everyone.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Aarti & Prasad', date: '2027-03-13', start: '19:15', end: '20:30', venue: 'The courtyard (demo)', description: 'Hanuman ji’s aarti, then prasad and dinner.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Where', showMap: true, locations: [{ label: 'Home', name: 'Our home (demo)', address: 'Aliganj, Lucknow, Uttar Pradesh', landmark: '', mapsUrl: '' }], parking: '', note: 'The address in this demo is illustrative.' },
    family: { show: false, title: '', blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'Forty years of Saturdays', items: [{ photo: 'asset:elder', caption: 'Papa, first to arrive, last to leave' }, { photo: 'asset:photo', caption: 'The day we all read' }] },
    info: { show: true, title: 'Kindly note', intro: 'A few gentle notes for the evening.', items: [
      { icon: 'clock', title: 'Timing', text: 'The path takes about two and a half hours; come when you can and stay as long as you like.' },
      { icon: 'dress', title: 'Dress', text: 'Traditional; please leave footwear at the door.' },
      { icon: 'food', title: 'Prasad', text: 'Sattvic dinner after the aarti.' },
      { icon: 'info', title: 'Books', text: 'Gutkas are kept for everyone; bring your own if you like.' } ]},
    contacts: { show: false, title: '', items: [] },
    faq: { show: false, title: '', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you join us?', note: 'Please let us know by 6 March.', deadline: '2027-03-06', allowGuestCount: true, maxGuests: 6 },
    closing: { show: true, title: '॥ शुभम् भवतु ॥', message: 'With folded hands, we await your presence and blessings.', signature: 'The Mishra family' }
  }
};

export default config;
