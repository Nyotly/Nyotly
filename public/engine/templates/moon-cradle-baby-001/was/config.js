// The look this design had until 2026-12-25T20:35:15Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { celebrationSchema } from '../../../library/celebration.js';
// Template: Moon Cradle v2 (moon-cradle-baby-001) — Baby welcome. Premium pass, Dec 2026.
// "Lori": a crescent-moon palna rocks to a lullaby as the stars hush on, then night turns to a soft dawn. Inside, a watercolour
// nursery sky — the palna on the cover, moon-phase countdown, star-numbered programme. v1 kept as config-v1.js.
// A powder-blue envelope opens to a crescent-moon cradle among clouds, under a hanging mobile of stars, clouds and hearts.
// Artwork: original NYOTLY vector drawings in ./assets (moon, mobile, stars).

export const config = {
  id: 'moon-cradle-baby-001',
  name: 'Moon Cradle',
  occasion: 'baby-shower',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'celebration', titleSuffix: 'Baby celebration invitation',

  catalogue: {
    opening: 'lori', palette: 'pastel', style: 'Storybook',
    cover: '/img/designs/moon-cradle',
    summary: 'Rock a crescent-moon palna to a lullaby and watch night turn to dawn — a soft storybook invitation for a Naamkaran, Annaprashan or baby welcome.',
    formats: ['Invitation website'],
    features: ['Rock-the-cradle lullaby opening', 'Moon-cradle (palna) artwork', 'Celebration programme', 'Countdown', 'Venue with Google Maps', 'Photo gallery', 'Guest RSVP', 'Background music'],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/moon-cradle-baby-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..600;1,9..144,300..500&family=Nunito:wght@400;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { sky: '#DCE8F5', blush: '#F4C9CC', night: '#3A4A78', gold: '#D4AF6A', ivory: '#FFFBF5' }
  },

  look: { foot: 'scene', cover: 'poster', cards: 'path', count: 'round', info: 'chips' },   // layout choices of the design kit (kit.css)
  decor: { cover: [{ cls: 'k-art', src: '/engine/templates/moon-cradle-baby-001/assets/stage.svg' }] },
  live: true, acts: { leave: [200, 540, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: {
    type: 'scene', act: 'tap', scene: '/engine/templates/moon-cradle-baby-001/assets/scene.svg',
    kicker: 'Lori · a lullaby', kickerHi: 'Someone little is waiting', kickerLang: 'en', sayKick: 'Come and bless',
    prompt: 'Tap to rock the cradle', label: 'Baby welcome invitation',
    steps: [[1200, 'fin']], nameAt: 1700, leaveAt: 5600
  },
  music: { mood: 'cheerful', volume: .3, fadeInMs: 2500 },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'venue', 'family', 'gallery', 'info', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'The celebration', venue: 'Where', family: 'With love', gallery: 'Little moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: {},

  schema: celebrationSchema({
    cover: { nameLabel: 'Little one’s name (e.g. Baby Aarohi)', subtitleLabel: 'The celebration (e.g. Naamkaran)', dateLabel: 'Date', timeLabel: 'Time' },
    defaults: { 'cover.heading': 'With love and blessings', 'countdown.title': 'The celebration begins in',
      'events.title': 'The celebration', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Venue', 'family.title': 'With love from',
      'gallery.title': 'Little moments', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you join us?', 'closing.title': 'Thank you for your blessings' } }),

  demo: {
    cover: { partnerA: 'Baby Aarohi', partnerB: '', subtitle: 'Naamkaran · Naming ceremony', heading: 'With love and blessings', message: 'Kavya & Aditya invite you to bless their little one', date: '2027-04-18', time: '11:00', city: 'Patna, Bihar' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Kavya & Aditya (demo)', request: 'joyfully invite you to the naming ceremony of our daughter', message: 'Come and shower her with your love and blessings.' },
    countdown: { show: true, title: 'The celebration begins in', style: 'classic' },
    events: { show: true, title: 'The celebration', layout: 'spotlight', timer: 'none', items: [
      { name: 'Naamkaran Puja', date: '2027-04-18', start: '11:00', end: '', venue: 'Our home (demo)', description: 'Pandit ji whispers her name for the very first time.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Lunch & Celebration', date: '2027-04-18', start: '13:00', end: '15:30', venue: 'Our home (demo)', description: 'Lunch, laughter and many cuddles.', style: 'classic', tone: 'auto', dressCode: 'Pastels' } ]},
    venue: { show: true, title: 'Venue', showMap: true, locations: [{ label: 'Home', name: 'Our home (demo)', address: 'Boring Road, Patna, Bihar', landmark: '', mapsUrl: '' }], parking: 'Parking in the society compound (demo).', note: 'The address in this demo is illustrative.' },
    family: { show: false, title: 'With love from', blessing: '', brideTitle: 'Grandparents', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: false, title: 'Little moments', items: [] },
    info: { show: true, title: 'Good to know', intro: 'A few gentle notes.', items: [
      { icon: 'clock', title: 'Timing', text: 'The puja begins at 11 am; please arrive a little early.' },
      { icon: 'gift', title: 'Gifts', text: 'Your blessings are the only gift we wish for.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you join us?', note: 'Please let us know by 10 April.', deadline: '2027-04-10', allowGuestCount: true, maxGuests: 5 },
    closing: { show: true, title: 'Thank you for your blessings', message: 'Our little one is lucky to have you.', signature: 'Kavya, Aditya & Aarohi' }
  }
};

export default config;
