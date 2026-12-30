import { celebrationSchema } from '../../library/celebration.js';
// Template: Tulsi (tulsi-puja-001) — Puja & religious ceremonies (Ekadashi or Kartik tulsi puja, griha puja, any morning puja).
// Design studio, 21 Dec 2026.
// Concept: an empty vrindavan before dawn. The guest draws a finger up from the soil and the tulsi grows with it, leaf after leaf, while the sun comes over the wall (own.js).
// The former look stays in was/ for invitations already made. Many families do not water the tulsi on Ekadashi or on Sundays, so the sample is an ordinary Friday.
// Artwork: original, scripts/art/tulsi_vrindavan.py and tulsi_aangan_pieces.py; the plant itself is drawn in own.js.

const A = '/engine/templates/tulsi-puja-001/assets/', LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'tulsi-puja-001',
  name: 'Tulsi',
  occasion: 'puja',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'puja', titleSuffix: 'Puja invitation',

  catalogue: {
    opening: 'moment', opens: 'Draw the tulsi up to the sun', palette: 'sunlit', style: 'Traditional',   // finder buckets; the tulsi grows with the finger
    cover: '/img/designs/tulsi-puja',
    summary: 'An empty vrindavan before dawn. Draw a finger up from the soil and the tulsi grows with it, leaf after leaf, while the sun comes over the courtyard wall and the diya lights.',
    formats: ['Invitation website'],
    features: ['A tulsi the guest grows', 'Water from a copper lota', 'Letter with sprigs growing round it', 'Days written in leaves', 'A sapling for each part', 'Photos on pressed-plant sheets', 'A squirrel that knows the way', 'Venue with Google Maps', 'Guest’s name on a clay label', 'A diya to take round the tulsi'],
    price: 499   // same as the other puja designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/tulsi-puja-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Rasa:wght@400;500;600&family=Red+Hat+Text:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { cream: '#FFF6E8', terracotta: '#C4532E', sindoor: '#D6342A', leaf: '#2F6A30', copper: '#B5652B', sunrise: '#F9C98E', ink: '#3A2418' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T01:17:00Z',
  live: true,
  opening: { type: 'own', kickerHi: '॥ ॐ श्री तुलस्यै नमः ॥', kicker: 'Before the sun is up', sayKick: 'You are invited to', prompt: 'Draw up from the soil', label: 'Invitation: a puja at the tulsi at sunrise' },
  music: { mood: 'devotional', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Shubh muhurat', events: 'The morning', venue: 'Where', family: 'With blessings', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { emblem: A + 'emblem.svg', band: A + 'band.svg', elder: { src: `${LIB}32-family-moments/family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' }, flowers: { src: `${LIB}32-family-moments/family-flowers-girl.webp`, alt: 'A sample photograph of a child with flowers' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Puja or occasion (e.g. Tulsi Puja)', subtitleLabel: 'Line below (e.g. at the Sharma home)', dateLabel: 'Puja date', timeLabel: 'Puja time' },
    defaults: { 'cover.heading': 'With the blessings of Tulsi Maa', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'The puja begins in',
      'events.title': 'The morning', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Where', 'family.title': 'With the blessings of',
      'gallery.title': 'Moments', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you join us for the puja?', 'closing.title': 'May every home be blessed' } }),

  demo: {
    cover: { partnerA: 'Tulsi Puja', partnerB: '', subtitle: 'at the Trivedi home', heading: 'With the blessings of Tulsi Maa', message: 'Hema & Pranav invite you to a sunrise puja at the tulsi that has grown in our courtyard for twenty years.', date: '2027-01-29', time: '07:15', city: 'Vadodara, Gujarat' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Hema & Pranav Trivedi (demo)', request: 'invite you to a tulsi puja at our home', message: 'We offer water to the tulsi as the sun comes up, light the diya and sing a few bhajans together in the courtyard. Please come early and stay for a warm breakfast.' },
    countdown: { show: true, title: 'The puja begins in', style: 'classic' },
    events: { show: true, title: 'The morning', layout: 'spotlight', timer: 'none', items: [
      { name: 'Tulsi puja and aarti', date: '2027-01-29', start: '07:15', end: '08:15', venue: 'Courtyard, at home (demo)', description: 'Water for the tulsi at sunrise, the diya, the aarti and bhajans.', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Prasad and breakfast', date: '2027-01-29', start: '08:30', end: '10:00', venue: 'At home (demo)', description: 'Sukhdi, khaman and masala chai, served on the terrace.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Where', showMap: true, locations: [{ label: 'Home', name: 'The Trivedi home (demo)', address: 'Alkapuri, Vadodara, Gujarat', landmark: 'Lane behind the garden (demo)', mapsUrl: '' }], note: 'The address in this demo is illustrative.' },
    family: { show: false, title: 'With the blessings of', blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'Twenty years of leaves', items: [{ photo: 'asset:elder', caption: 'Ba, who planted her' }, { photo: 'asset:flowers', caption: 'Flowers for the puja' }] },
    info: { show: true, title: 'Good to know', intro: 'A few things for a peaceful morning.', items: [
      { icon: 'clock', title: 'Timing', text: 'Please come by 7; the water is offered as the sun rises.' },
      { icon: 'info', title: 'In the courtyard', text: 'Shoes off at the door, please. Mats are laid out to sit on.' },
      { icon: 'gift', title: 'Gifts', text: 'No gifts, please. Bring your voice for the bhajans.' },
      { icon: 'food', title: 'Food', text: 'Satvik and vegetarian, no onion or garlic.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you join us for the puja?', note: 'Please let us know by 22 January.', deadline: '2027-01-22', allowGuestCount: true, maxGuests: 6, askDiet: false },
    closing: { show: true, title: 'May every home be blessed', message: 'Thank you for coming to our courtyard. Your presence is the best offering.', signature: 'Hema & Pranav Trivedi' }
  }
};

export default config;
