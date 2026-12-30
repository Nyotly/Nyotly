import { celebrationSchema } from '../../library/celebration.js';
// Template: Deepdaan (deepdaan-puja-001) — Puja & religious ceremonies. Design studio batch 15, 20 Dec 2026.
// Concept: a sal leaf lies on the ghat. The guest folds in one side, then the other; the leaf becomes a cup with marigolds and a flame and goes out on the river (own.js).
// The former look stays in was/ for invitations already made.
// Artwork: original, scripts/art/deepdaan_ghat.py and ghat_setu_pieces.py.

const A = '/engine/templates/deepdaan-puja-001/assets/', LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'deepdaan-puja-001',
  name: 'Deepdaan',
  occasion: 'puja',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'puja', titleSuffix: 'Puja invitation',

  catalogue: {
    opening: 'moment', opens: 'Fold a leaf, float a lamp', palette: 'sunlit', style: 'Traditional',   // finder buckets; the guest folds a leaf cup
    cover: '/img/designs/deepdaan-puja',
    summary: 'A leaf lies on the ghat at dusk. Fold in one side, then the other: it becomes a cup with marigolds and a flame, and slides out on the river with the others.',
    formats: ['Invitation website'],
    features: ['A leaf cup the guest folds', 'More lamps to float', 'Letter on the stone steps', 'Days painted on a boat', 'The evening under ghat umbrellas', 'Photos with their reflection', 'A rickshaw through the lanes', 'Sky lamps to hoist', 'Guest’s name woven in zari', 'A little wind for the lamps', 'Venue with Google Maps'],
    price: 499   // same as the other puja designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/deepdaan-puja-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Vidaloka&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { river: '#13244A', deep: '#0C1834', lamp: '#F2B544', saffron: '#E2643A', lime: '#F4E8D2' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T01:36:00Z',
  live: true,
  opening: { type: 'own', kickerHi: 'दीपदान', kicker: 'One leaf, one lamp', sayKick: 'You are invited to', prompt: 'Fold the leaf inward', label: 'Invitation: a lamp for the river' },
  music: { mood: 'devotional', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Shubh muhurat', events: 'The evening', venue: 'Where', family: 'With blessings', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { boat: A + 'boat-lit.svg', band: A + 'band.svg', elder: { src: `${LIB}32-family-moments/family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' }, photo: { src: `${LIB}32-family-moments/family-photo.webp`, alt: 'A sample photograph of a family' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Puja or occasion (e.g. Ganga Puja & Deepdaan)', subtitleLabel: 'Line below (e.g. with the Mishra family)', dateLabel: 'Puja date', timeLabel: 'Puja time' },
    defaults: { 'cover.heading': 'With the blessings of Maa Ganga', 'invite.blessing': '॥ ॐ नमः शिवाय ॥', 'countdown.title': 'The lamps go on the river in',
      'events.title': 'The evening', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Where', 'family.title': 'With the blessings of',
      'gallery.title': 'Moments', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you float a diya with us?', 'closing.title': 'May every lamp reach the far bank' } }),

  demo: {
    cover: { partnerA: 'Ganga Puja & Deepdaan', partnerB: '', subtitle: 'with the Mishra family', heading: 'With the blessings of Maa Ganga', message: 'Shobha & Alok invite you to the puja at home and to float a diya with them on the river', date: '2027-11-06', time: '17:00', city: 'Varanasi, Uttar Pradesh' },
    invite: { show: true, blessing: '॥ ॐ नमः शिवाय ॥', greeting: 'Dear family & friends', hosts: 'Shobha & Alok Mishra (demo)', request: 'invite you to a Ganga puja and deepdaan with our family', message: 'We begin with the puja at home in the afternoon, then walk down to the ghat together for the evening aarti and float our diyas. Bring nothing but yourselves; the donas are ready.' },
    countdown: { show: true, title: 'The lamps go on the river in', style: 'classic' },
    events: { show: true, title: 'The evening', layout: 'spotlight', timer: 'none', items: [
      { name: 'Puja at home', date: '2027-11-06', start: '17:00', end: '', venue: 'Mishra Bhawan (demo)', description: 'The puja with Pandit ji, then we fold the donas together.', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Aarti & deepdaan', date: '2027-11-06', start: '18:30', end: '', venue: 'The ghat, a short walk away (demo)', description: 'The evening aarti on the steps, then every guest floats a diya.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Prasad & dinner', date: '2027-11-06', start: '20:00', end: '22:00', venue: 'Mishra Bhawan (demo)', description: 'Back home for prasad and a satvik dinner on the terrace.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Where', showMap: true, locations: [{ label: 'Home', name: 'Mishra Bhawan (demo)', address: 'Assi, Varanasi, Uttar Pradesh', landmark: 'Two lanes up from the ghat (demo)', mapsUrl: '' }], parking: 'The lanes are narrow; please leave cars at the main road (demo).', note: 'The address in this demo is illustrative.' },
    family: { show: false, title: 'With the blessings of', blessing: '', brideTitle: 'Our elders', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'From the last deepdaan', items: [{ photo: 'asset:elder', caption: 'Before we walked down' }, { photo: 'asset:photo', caption: 'After the aarti' }] },
    info: { show: true, title: 'Good to know', intro: 'A few details for the evening.', items: [
      { icon: 'clock', title: 'Timing', text: 'The aarti starts at sunset; please be at home by 6 PM so we walk down together.' },
      { icon: 'dress', title: 'Dress', text: 'Traditional wear, and shoes you can slip off on the ghat steps.' },
      { icon: 'food', title: 'Prasad', text: 'A satvik dinner after we come back.' },
      { icon: 'info', title: 'The donas', text: 'Leaf cups, marigolds and diyas are ready for everyone; nothing plastic goes on the river.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you float a diya with us?', note: 'Please let us know so we fold a dona for you.', deadline: '2027-10-31', allowGuestCount: true, maxGuests: 6 },
    closing: { show: true, title: 'May every lamp reach the far bank', message: 'Thank you for spending the evening with us on the river.', signature: 'Shobha & Alok' }
  }
};

export default config;
