import { celebrationSchema } from '../../library/celebration.js';
// Template: Havan (havan-puja-001) — Puja & religious ceremonies (havan, griha shanti, navgraha shanti, yagna).
// Design studio, 21 Dec 2026.
// Concept: fire from wood (agni manthan). The guest pulls the cord of the arani left and right; the wood smokes, an ember glows and the sacred fire stands up in the copper kund (own.js).
// The former look stays in was/ for invitations already made.
// Artwork: original, scripts/art/havan_kund.py and havan_jagran_pieces.py.

const A = '/engine/templates/havan-puja-001/assets/', LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'havan-puja-001',
  name: 'Havan',
  occasion: 'puja',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'puja', titleSuffix: 'Puja invitation',

  catalogue: {
    opening: 'moment', opens: 'Draw fire from wood', palette: 'festive', style: 'Traditional',   // finder buckets; the guest turns the arani until it catches
    cover: '/img/designs/havan-puja',
    summary: 'Fire the oldest way: your guest pulls the cord of the arani left and right, the wood begins to smoke, an ember glows, and the sacred fire stands up in the copper kund.',
    formats: ['Invitation website'],
    features: ['Fire drawn from wood by the guest', 'Samagri to offer', 'Letter inside a brick altar', 'Days in glowing coals', 'The morning, poured from wooden ladles', 'Photos framed in mango wood', 'A cow that walks home', 'Nine grahas to turn', 'Guest’s name on a copper plate', 'A navagraha cloth to lay', 'Venue with Google Maps'],
    price: 499   // same as the other puja designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/havan-puja-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Gotu&family=Hanken+Grotesk:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { ivory: '#FBF3E6', maroon: '#6E1F17', saffron: '#E8762B', copper: '#B8642E', gold: '#F2C14E', ink: '#3A1A12' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kickerHi: '॥ ॐ स्वाहा ॥', kicker: 'Fire, from two pieces of wood', sayKick: 'You are invited to', prompt: 'Pull the cord left and right', label: 'Invitation: a sacred fire for a puja' },
  music: { mood: 'devotional', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Shubh muhurat', events: 'The morning', venue: 'Where', family: 'With blessings', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { kund: A + 'kund.svg', band: A + 'band.svg', elder: { src: `${LIB}32-family-moments/family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' }, photo: { src: `${LIB}32-family-moments/family-three-generations.webp`, alt: 'A sample photograph of three generations' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Puja or occasion (e.g. Griha Shanti Havan)', subtitleLabel: 'Line below (e.g. with the Kulkarni family)', dateLabel: 'Puja date', timeLabel: 'Puja time' },
    defaults: { 'cover.heading': 'With the blessings of Agni Dev', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'The fire is lit in',
      'events.title': 'The morning', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Where', 'family.title': 'With the blessings of',
      'gallery.title': 'Moments', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you join the havan?', 'closing.title': 'May the fire bless every home' } }),

  demo: {
    cover: { partnerA: 'Navgraha Shanti Havan', partnerB: '', subtitle: 'with the Kulkarni family', heading: 'With the blessings of Agni Dev', message: 'Meena & Shrikant invite you to a havan at home for peace and good health in the new year.', date: '2027-01-24', time: '07:30', city: 'Nashik, Maharashtra' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Meena & Shrikant Kulkarni (demo)', request: 'invite you to a Navgraha Shanti havan at our home', message: 'Panditji lights the fire at sunrise. We offer ahutis for each of the nine grahas, then sit down together for prasad and a simple lunch.' },
    countdown: { show: true, title: 'The fire is lit in', style: 'classic' },
    events: { show: true, title: 'The morning', layout: 'spotlight', timer: 'none', items: [
      { name: 'Ganesh puja & sankalp', date: '2027-01-24', start: '07:30', end: '', venue: 'The courtyard (demo)', description: 'We begin with Ganesh ji and the family’s sankalp.', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Havan', date: '2027-01-24', start: '08:15', end: '', venue: 'The courtyard (demo)', description: 'Ahutis for the nine grahas; everyone is welcome to offer samagri.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Purnahuti, aarti & prasad', date: '2027-01-24', start: '10:45', end: '12:30', venue: 'The courtyard (demo)', description: 'The final offering, aarti, then prasad and lunch.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Where', showMap: true, locations: [{ label: 'Home', name: 'Kulkarni Wada (demo)', address: 'Gangapur Road, Nashik, Maharashtra', landmark: 'Opposite the old banyan tree (demo)', mapsUrl: '' }], note: 'The address in this demo is illustrative.' },
    family: { show: false, title: 'With the blessings of', blessing: '', brideTitle: 'Our elders', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'Round the fire last year', items: [{ photo: 'asset:elder', caption: 'Blessings, before the sankalp' }, { photo: 'asset:photo', caption: 'After the purnahuti' }] },
    info: { show: true, title: 'Good to know', intro: 'A few details for the morning.', items: [
      { icon: 'clock', title: 'Timing', text: 'The fire is lit at 8:15 sharp; please come a little early.' },
      { icon: 'info', title: 'Seating', text: 'We sit on the floor around the kund; chairs for anyone who needs one.' },
      { icon: 'gift', title: 'Gifts', text: 'Your presence is the blessing. No gifts, please.' },
      { icon: 'food', title: 'Prasad', text: 'Sattvik lunch after the aarti: no onion or garlic.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you join the havan?', note: 'Please let us know so we keep a seat by the fire for you.', deadline: '2027-01-18', allowGuestCount: true, maxGuests: 6 },
    closing: { show: true, title: 'May the fire bless every home', message: 'Thank you for joining us at the havan. Your presence is our blessing.', signature: 'Meena & Shrikant Kulkarni' }
  }
};

export default config;
