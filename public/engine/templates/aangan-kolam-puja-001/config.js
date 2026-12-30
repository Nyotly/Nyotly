import { celebrationSchema } from '../../library/celebration.js';
// Template: Aangan (aangan-kolam-puja-001) — Puja & religious ceremonies. Design studio batch 1, 19 Dec 2026.
// Concept: a finished kolam lies under the night's leaves. The guest pushes them aside with a finger, the white line comes clear on the red floor and four lamps light (own.js).
// The former look stays in was/ for invitations already made. Sample: Varalakshmi Puja in a Tamil home, Friday 13 August 2027; it also suits Navaratri Golu, Pongal or a Griha Pravesh puja.
// Artwork: original, scripts/art/aangan_kolam.py (genuine one-line kolams) and tulsi_aangan_pieces.py. No stock, no AI images.

const LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'aangan-kolam-puja-001',
  name: 'Aangan',
  occasion: 'puja',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'puja', titleSuffix: 'Puja invitation',

  catalogue: {
    opening: 'moment', opens: 'Brush the leaves off the kolam', palette: 'sunlit', style: 'Traditional',   // finder buckets; leaves are pushed off a kolam
    cover: '/img/designs/aangan-kolam',
    summary: 'The kolam is already there, under the night’s leaves. Push them aside with a finger, the white line comes clear on the red floor, and four lamps light at its points.',
    formats: ['Invitation website'],
    features: ['Leaves to brush off a kolam', 'A border and flowers to lay', 'Letter on a striped temple wall', 'Days in rice dots and lines', 'The evening on wooden planks', 'Photos in the open courtyard roof', 'A sparrow that hops home', 'Venue with Google Maps', 'Guest’s name on a yellow cloth bag', 'Sparrows to feed'],
    price: 499   // placeholder, same as Diya Aarti; the owner sets the real price (a site-wide override may apply)
  },

  theme: {
    stylesheet: '/engine/templates/aangan-kolam-puja-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Figtree:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&family=Tiro+Tamil&display=swap',
    palette: { geru: '#7A2E1F', earth: '#5E2214', rice: '#F6EEDD', turmeric: '#F0B743', kumkum: '#D2453A', clay: '#B9592F' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kickerHi: 'வரவேற்கிறோம்', kickerLang: 'ta', kicker: 'Something lies under the leaves', sayKick: 'You are invited to', prompt: 'Push the leaves aside', label: 'Invitation: a kolam under the leaves' },
  music: { mood: 'devotional', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Shubh muhurat', events: 'The evening', venue: 'Where', family: 'With blessings', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { bless: { src: `${LIB}32-family-moments/family-mother-blessing.webp`, alt: 'A sample photograph of a mother and child' }, elder: { src: `${LIB}06-seniors/couple-seniors-gold-d.webp`, alt: 'A sample photograph of grandparents' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Puja or occasion (e.g. Varalakshmi Puja)', subtitleLabel: 'Line below (e.g. at the Iyer residence)', dateLabel: 'Puja date', timeLabel: 'Puja time' },
    defaults: { 'cover.heading': 'With the blessings of Maa Lakshmi', 'invite.blessing': '॥ ॐ श्री महालक्ष्म्यै नमः ॥', 'countdown.title': 'The puja begins in',
      'events.title': 'The evening', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Our home', 'family.title': 'With the blessings of',
      'gallery.title': 'Moments', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Shall we keep a bag for you?', 'closing.title': 'May your home be full of light' } }),

  demo: {
    cover: { partnerA: 'Varalakshmi Puja', partnerB: '', subtitle: 'at the Iyer home', heading: 'With the blessings of Maa Lakshmi', message: 'Meenakshi & Raghav invite you to the puja and to vettrilai pakku in the evening', date: '2027-08-13', time: '09:00', city: 'Kumbakonam, Tamil Nadu' },
    invite: { show: true, blessing: '॥ ॐ श्री महालक्ष्म्यै नमः ॥', greeting: 'Dear family & friends', hosts: 'Meenakshi & Raghav Iyer (demo)', request: 'invite you and your family to the Varalakshmi puja at our home', message: 'Amma draws the kolam before the sun is up. Come in the evening, when the lamps are lit, and take home vettrilai pakku and a little sundal.' },
    countdown: { show: true, title: 'The puja begins in', style: 'classic' },
    events: { show: true, title: 'The evening', layout: 'spotlight', timer: 'none', items: [
      { name: 'The puja', date: '2027-08-13', start: '09:00', end: '10:30', venue: 'Puja room (demo)', description: 'The kalasam is dressed on Thursday night. In the morning we do the puja and tie the yellow thread.', style: 'classic', tone: 'auto', dressCode: 'Silk, if you like' },
      { name: 'Vettrilai pakku', date: '2027-08-13', start: '17:30', end: '20:00', venue: 'The thinnai and the hall (demo)', description: 'Lamps, songs, sundal and coffee. A bag of thamboolam for everyone who comes.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Our home', showMap: true, locations: [{ label: 'Home', name: 'The Iyer home (demo)', address: 'Kumbakonam, Tamil Nadu', landmark: 'Second street behind the tank (demo)', mapsUrl: '' }], parking: 'Parking along the lane (demo).', note: 'The address in this demo is illustrative.' },
    family: { show: false, title: 'With the blessings of', blessing: '', brideTitle: 'Our elders', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'In the mutram', items: [{ photo: 'asset:elder', caption: 'Thatha and Paati, on the thinnai' }, { photo: 'asset:bless', caption: 'After the puja last year' }] },
    info: { show: true, title: 'Good to know', intro: 'A few details for the evening.', items: [
      { icon: 'clock', title: 'Muhurat', text: 'Our vadhyar will confirm the exact time for the morning. We will message you if it moves.' },
      { icon: 'dress', title: 'Dress', text: 'Traditional wear; we will sit on the floor for the puja.' },
      { icon: 'food', title: 'Prasadam', text: 'Sundal, vadai and payasam. No onion or garlic.' },
      { icon: 'info', title: 'The kolam', text: 'Please step round it. It took Amma an hour.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Shall we keep a bag for you?', note: 'Please let us know if you can join us.', deadline: '2027-08-08', allowGuestCount: true, maxGuests: 6 },
    closing: { show: true, title: 'May your home be full of light', message: 'Thank you for coming to our door. The kolam will be there tomorrow too.', signature: 'Meenakshi & Raghav' }
  }
};

export default config;
