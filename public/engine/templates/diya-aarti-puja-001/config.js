import { celebrationSchema } from '../../library/celebration.js';
// Template: Diya Aarti (diya-aarti-puja-001) — Puja & religious ceremonies, traditional.
// The guest circles the lamp three times and the temple fills with light. Below, a lamp tower is lit row by row, the letter sits in a bell,
// and the five offerings of an aarti carry the day (own.js). The first version is kept in config-v1.js / theme-v1.css.
// Artwork: original NYOTLY vector drawings, in own.js.

export const config = {
  id: 'diya-aarti-puja-001',
  name: 'Diya Aarti',
  occasion: 'puja',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'puja', titleSuffix: 'Puja invitation',

  catalogue: {
    opening: 'aarti', palette: 'sunlit', style: 'Traditional',
    cover: '/img/designs/diya-aarti',
    summary: 'Circle the lamp three times and the temple fills with light. Then light a tower of twenty-three lamps, row by row, and let each part of the puja come as an offering. For Satyanarayan Katha, Ganesh or Lakshmi Puja, havan and kirtan.',
    formats: ['Invitation website'],
    features: ['Aarti opening you do by hand', 'A lamp tower to light, row by row', 'Letter inside a great bell', 'Days on a turning aarti thali', 'The five offerings, one for each part', 'Photos in brass hand mirrors', 'A bullock cart that finds the way', 'Notes on small temple bells', 'Guest’s name on the great bell', 'Camphor that burns clean away'],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/diya-aarti-puja-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Rozha+One&family=Mukta:wght@300;400;500;600&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { saffron: '#E3761B', vermilion: '#B3261E', marigold: '#F59E0B', brass: '#C8913A', ivory: '#FFF7E8' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T09:00:00Z', first: '2026-12-25T20:35:15Z',
  live: true,
  opening: { type: 'own', kickerHi: 'आमंत्रण', sayKick: 'You are invited to', prompt: 'Circle the lamp three times', label: 'Invitation: circle the lamp to begin the aarti' },
  envelope: { style: 'full-screen-four-flap', seal: '/seal.webp', prompt: 'Tap the seal to open', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },
  music: { mood: 'devotional', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Shubh muhurat', events: 'The programme', venue: 'Where', family: 'With blessings', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { elder: { src: '/assets/nyotly-birthday/32-family-moments/family-grandparents-blessing.webp', alt: 'A sample photograph of a family with grandparents' }, bless: { src: '/assets/nyotly-birthday/32-family-moments/family-mother-blessing.webp', alt: 'A sample photograph of a mother and child' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Puja or occasion (e.g. Satyanarayan Katha)', subtitleLabel: 'Line below (e.g. at the Gupta residence)', dateLabel: 'Puja date', timeLabel: 'Puja time' },
    defaults: { 'cover.heading': 'With the blessings of the Almighty', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'The auspicious muhurat',
      'events.title': 'The programme', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Venue', 'family.title': 'With the blessings of',
      'gallery.title': 'Moments', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Kindly respond', 'closing.title': 'Your presence is our blessing' } }),

  demo: {
    cover: { partnerA: 'Satyanarayan Katha', partnerB: '', subtitle: 'at the Jha residence', heading: 'With the blessings of the Almighty', message: 'Babita & Manoj invite you to join the puja and seek the blessings of Lord Satyanarayan', date: '2027-03-14', time: '10:00', city: 'Darbhanga, Bihar' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Babita & Manoj Jha (demo)', request: 'request the pleasure of your presence at the Satyanarayan Katha at our home', message: 'Please join us for the katha, aarti and prasad.' },
    countdown: { show: true, title: 'The auspicious muhurat', style: 'classic' },
    events: { show: true, title: 'The programme', layout: 'spotlight', timer: 'none', items: [
      { name: 'Ganesh Vandana & Sankalp', date: '2027-03-14', start: '10:00', end: '', venue: 'Our home (demo)', description: 'We begin with Lord Ganesha and take the sankalp.', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Satyanarayan Katha', date: '2027-03-14', start: '10:30', end: '', venue: 'Our home (demo)', description: 'The five chapters of the katha, read by Pandit ji.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Aarti & Prasad', date: '2027-03-14', start: '12:30', end: '14:00', venue: 'Our home (demo)', description: 'Aarti together, followed by prasad and a satvik lunch.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Venue', showMap: true, locations: [{ label: 'Home', name: 'Jha Niwas (demo)', address: 'Laheriasarai, Darbhanga, Bihar', landmark: 'Near the Shyama Mandir road (demo)', mapsUrl: '' }], parking: 'Parking along the lane (demo).', note: 'The address in this demo is illustrative.' },
    family: { show: false, title: 'With the blessings of', blessing: '', brideTitle: 'Our elders', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'After last year’s aarti', items: [{ photo: 'asset:elder', caption: 'Baba and Dadi, by the lamps' }, { photo: 'asset:bless', caption: 'Prasad first' }] },
    info: { show: true, title: 'Good to know', intro: 'A few details for the day.', items: [
      { icon: 'clock', title: 'Timing', text: 'Please arrive by 9:45 am for the sankalp.' },
      { icon: 'dress', title: 'Dress', text: 'Traditional wear; we will be seated on the floor.' },
      { icon: 'food', title: 'Prasad', text: 'Satvik lunch, with no onion or garlic.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Kindly respond', note: 'Please let us know if you can join us.', deadline: '2027-03-08', allowGuestCount: true, maxGuests: 6 },
    closing: { show: true, title: 'Your presence is our blessing', message: 'Thank you for joining us in prayer and celebration.', signature: 'Babita & Manoj' }
  }
};

export default config;
