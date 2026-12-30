// The look this design had until 2026-12-30T10:01:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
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
    summary: 'Rock a crescent-moon palna with your finger: with every swing the town grows darker and more stars come out. Then one long night, with a sheep for every hour and a moon that will not go to bed.',
    formats: ['Invitation website'],
    features: ['A cradle guests really rock', 'A lullaby to hum', 'Letter behind the curtains', 'A moon that grows full by the day', 'A sheep to count for every hour', 'Photos behind the clouds', 'An owl that knows the house', 'Night lamps that light the notes', 'A star with the guest’s name', 'A moon to put to bed'],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/moon-cradle-baby-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..600;1,9..144,300..500&family=Nunito:wght@400;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { sky: '#DCE8F5', blush: '#F4C9CC', night: '#3A4A78', gold: '#D4AF6A', ivory: '#FFFBF5' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  live: true,
  own: true, since: '2026-12-30T03:40:00Z', first: '2026-12-25T20:35:15Z',   // own.js: the opening and the page
  opening: { type: 'own', kicker: 'Rock the cradle, the stars will do the rest', sayKick: 'Come and bless', prompt: 'Rock the cradle, side to side', label: 'Baby welcome invitation: rock the cradle' },
  music: { mood: 'cheerful', volume: .3, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'The celebration', venue: 'Where', family: 'With love', gallery: 'Little moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { baby: { src: '/assets/nyotly-birthday/01-babies/newborn-bear-wrap-b.webp', alt: 'A sample photograph of a newborn baby' }, elder: { src: '/assets/nyotly-birthday/32-family-moments/family-grandparents-blessing.webp', alt: 'A sample photograph of a family with grandparents' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Little one’s name (e.g. Baby Aarohi)', subtitleLabel: 'The celebration (e.g. Naamkaran)', dateLabel: 'Date', timeLabel: 'Time' },
    defaults: { 'cover.heading': 'With love and blessings', 'countdown.title': 'The celebration begins in',
      'events.title': 'The celebration', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Venue', 'family.title': 'With love from',
      'gallery.title': 'Little moments', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you join us?', 'closing.title': 'Thank you for your blessings' } }),

  demo: {
    cover: { partnerA: 'Baby Aarohi', partnerB: '', subtitle: 'Naamkaran · Naming ceremony', heading: 'With love and blessings', message: 'Kavya & Aditya invite you to bless their little one', date: '2027-04-18', time: '11:00', city: 'Patna, Bihar' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Kavya & Aditya', request: 'joyfully invite you to the naming ceremony of our daughter', message: 'Come and shower her with your love and blessings.' },
    countdown: { show: true, title: 'The celebration begins in', style: 'classic' },
    events: { show: true, title: 'The celebration', layout: 'spotlight', timer: 'none', items: [
      { name: 'Naamkaran Puja', date: '2027-04-18', start: '11:00', end: '', venue: 'Our home', description: 'Pandit ji whispers her name for the very first time.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Lunch & Celebration', date: '2027-04-18', start: '13:00', end: '15:30', venue: 'Our home', description: 'Lunch, laughter and many cuddles.', style: 'classic', tone: 'auto', dressCode: 'Pastels' } ]},
    venue: { show: true, title: 'Venue', showMap: true, locations: [{ label: 'Home', name: 'Our home', address: 'Boring Road, Patna, Bihar', landmark: '', mapsUrl: '' }], parking: 'Parking in the society compound.', note: 'The address shown here is illustrative.' },
    family: { show: false, title: 'With love from', blessing: '', brideTitle: 'Grandparents', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'While everyone whispered', items: [{ photo: 'asset:baby', caption: 'Nobody breathe' }, { photo: 'asset:elder', caption: 'Nana and Nani, first in the queue' }] },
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
