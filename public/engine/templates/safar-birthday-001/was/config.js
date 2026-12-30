// The look this design had until 2026-12-28T10:16:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { celebrationSchema } from '../../../library/celebration.js';
// Template: Safar (safar-birthday-001) — Birthday, typographic. Design studio batch 2, 19 Dec 2026.
// Concept: a birthday is a journey, and this is the departure board. On a night platform, a railway split-flap board
// sits blank; one tap and every flap clatters through the alphabet and settles on the birthday person's name, the age,
// the day and the place, with the party's time in the corner. The lamp turns amber (BOARDING) and the board lifts away.
// The invitation keeps the language of a timetable: condensed caps, flap-style countdown, the evening's plan as
// departures, a ticket for the invitation and the RSVP, a route line that ends at a bright last station.
// Made for milestone birthdays (18, 21, 30, 40, 50, 60); it suits any age, and a trip or a farewell party too.
// Artwork: original, made for this design (route line, station clock); the board is built in code. No stock, no AI images.

const A = '/engine/templates/safar-birthday-001/assets/';

export const config = {
  id: 'safar-birthday-001',
  name: 'Safar',
  occasion: 'birthday',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'birthday', titleSuffix: 'Birthday invitation',

  catalogue: {
    opening: 'moment', opens: 'The departure board turns', palette: 'midnight', style: 'Modern',   // finder buckets; the opening is its own (a departure board)
    cover: '/img/designs/safar-birthday',
    summary: 'A railway departure board clatters into life and spells out the birthday star’s name, the age and the place; the invitation follows as a timetable for the evening.',
    formats: ['Invitation website'],
    features: ['Departure board opening', 'Flap countdown', 'The evening as a timetable', 'Venue with Google Maps', 'Good to know', 'Ticket-style RSVP', 'Background music'],
    price: 499   // placeholder, same as Midnight Lanterns; the owner sets the real price (a site-wide override may apply)
  },

  theme: {
    stylesheet: '/engine/templates/safar-birthday-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,400..800&family=Barlow+Condensed:wght@500;600;700&family=DM+Mono:wght@400;500&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { night: '#0E1416', board: '#121A1D', cream: '#F3E9D2', amber: '#FFB02E', signal: '#E5533D', ticket: '#F1E4C6' }
  },

  look: { foot: 'scene', foot: 'scene' },

  decor: { cover: [{ cls: 'sf-art', src: '/engine/templates/safar-birthday-001/assets/cover.svg' }] },
  opening: {
    type: 'safar',
    kicker: 'Departures', kickerHi: 'प्रस्थान',
    prompt: 'Tap the board to see where you’re going',
    label: 'Invitation: a departure board',
    station: 'NYOTLY CENTRAL',
    waiting: 'WAITING', boarding: 'BOARDING'
  },
  music: { mood: 'festive', volume: .35, fadeInMs: 2500 },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'venue', 'gallery', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Departs in', events: 'Timetable', venue: 'Platform', gallery: 'Moments', info: 'Good to know', family: 'With love', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { route: A + 'route.svg', clock: A + 'clock.svg' },

  schema: celebrationSchema({
    cover: { nameLabel: 'Birthday star’s name', subtitleLabel: 'Line below the name (e.g. turns 40)', dateLabel: 'Party date', timeLabel: 'Party time' },
    defaults: { 'cover.heading': 'You’re invited aboard', 'cover.subtitle': 'turns 40', 'countdown.title': 'The party departs in', 'countdown.style': 'flip',
      'events.title': 'The evening', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Where we’ll be', 'gallery.title': 'Moments',
      'info.title': 'Good to know', 'family.title': 'Hosted with love by', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Are you on board?', 'closing.title': 'See you at the last stop' } }),

  demo: {
    cover: { partnerA: 'Ira', partnerB: '', subtitle: 'turns 40', heading: 'You’re invited aboard', message: 'Forty years, one stop at a time. Come and celebrate the next one with Ira.', date: '2027-06-12', time: '20:00', city: 'Bandra, Mumbai' },
    invite: { show: true, greeting: 'Dear friends & family', hosts: 'Nikhil & the kids (demo)', request: 'request the pleasure of your company at Ira’s fortieth birthday party', message: 'No gifts, no speeches longer than a minute. Just good food, old friends and music till the last train.' },
    countdown: { show: true, title: 'The party departs in', style: 'flip' },
    events: { show: true, title: 'The evening', layout: 'spotlight', timer: 'none', items: [
      { name: 'All aboard', date: '2027-06-12', start: '20:00', end: '', venue: 'The terrace (demo)', description: 'Welcome drinks as the sun goes down over the sea.', style: 'classic', tone: 'auto', dressCode: 'Black, white and one bright thing' },
      { name: 'Dinner & the cake', date: '2027-06-12', start: '21:00', end: '', venue: 'The long table (demo)', description: 'A long table, Ira’s favourite dishes, and one candle for every decade.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Last train', date: '2027-06-12', start: '22:30', end: '00:30', venue: 'The terrace (demo)', description: 'The dance floor opens. It closes when the last train leaves.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Where we’ll be', showMap: true, locations: [{ label: 'Party', name: 'Sea-facing terrace (demo venue)', address: 'Bandstand, Bandra West, Mumbai', mapsUrl: '' }], note: 'The venue in this demo is illustrative.' },
    gallery: { show: false, title: 'Moments', items: [] },
    info: { show: true, title: 'Good to know', intro: 'A few details before you board.', items: [
      { icon: 'dress', title: 'Dress code', text: 'Black and white, with one bright thing.' },
      { icon: 'parking', title: 'Getting there', text: 'Bandra station is ten minutes away; valet at the gate.' },
      { icon: 'gift', title: 'Gifts', text: 'Please, none. Bring a story about Ira instead.' },
      { icon: 'info', title: 'Kids', text: 'Little ones welcome until dinner.' } ]},
    family: { show: false, title: 'Hosted with love by', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Are you on board?', note: 'Please let us know by 1 June.', deadline: '2027-06-01', allowGuestCount: true, maxGuests: 4, askDiet: true },
    closing: { show: true, title: 'See you at the last stop', message: 'Thank you for being part of Ira’s journey.', signature: 'Ira & Nikhil' }
  }
};

export default config;
