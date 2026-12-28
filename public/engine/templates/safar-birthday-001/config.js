import { celebrationSchema } from '../../library/celebration.js';
// Template: Safar (safar-birthday-001), a birthday told as a night on the sleeper train. The guest pulls the signal lever, the train is let through, and the
// country goes by behind the name board at a speed the guest sets (own.js).

const LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'safar-birthday-001',
  name: 'Safar',
  occasion: 'birthday',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'birthday', titleSuffix: 'Birthday invitation',

  catalogue: {
    opening: 'moment', opens: 'Pull the signal lever', palette: 'midnight', style: 'Illustrated',
    cover: '/img/designs/safar-birthday',
    summary: 'A birthday as a night on the sleeper train: pull the signal, set the speed, walk through a carriage for every ten years, and punch your ticket to say yes.',
    formats: ['Invitation website'],
    features: ['A signal lever to pull', 'A night train whose speed you set', 'A carriage for every ten years', 'A window seat with a shutter', 'Stops with signals that turn green', 'Photographs in curtained berths', 'A junction that switches for directions', 'A chain to pull', 'A station clock counting down', 'A ticket to punch for the reply'],
    price: 499   // placeholder, same as Midnight Lanterns; the owner sets the real price (a site-wide override may apply)
  },

  theme: {
    stylesheet: '/engine/templates/safar-birthday-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,400..800&family=Hind:wght@500;600;700&display=swap',
    palette: { night: '#0E1416', board: '#121A1D', cream: '#F3E9D2', amber: '#FFB02E', signal: '#E5533D', ticket: '#F1E4C6' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  own: true, since: '2026-12-28T10:16:00Z',
  live: true,
  opening: { type: 'own', kicker: 'The line is almost clear', prompt: 'Pull the lever', label: 'Invitation: a signal to clear for the night train' },
  music: { mood: 'festive', optIn: true, volume: .35, fadeInMs: 2500 },

  sectionOrder: ['cover', 'invite', 'star', 'journey', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Departs in', events: 'Timetable', venue: 'Platform', gallery: 'Moments', info: 'Good to know', family: 'With love', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: {
    baby: { src: `${LIB}01-babies/baby-girl-rose-clapping-d.webp`, alt: 'A baby' },
    girl: { src: `${LIB}02-children/girl-sunflowers-hat-d.webp`, alt: 'A girl in a sun hat' },
    case: { src: `${LIB}19-travel-and-adventure/suitcase-hat.webp`, alt: 'A suitcase with a hat on it' },
    two: { src: `${LIB}05-couples/couple-thirties-pink-saree-c.webp`, alt: 'A couple' },
    ira: { src: `${LIB}04-adults/woman-lilac-dress-d.webp`, alt: 'A sample portrait' },
    grandma: { src: `${LIB}32-family-moments/family-mother-blessing.webp`, alt: 'A mother and her daughter' },
    three: { src: `${LIB}32-family-moments/family-three-generations.webp`, alt: 'Three generations together' },
    friends: { src: `${LIB}23-birthday-moments/moment-group-selfie.webp`, alt: 'Friends taking a picture together' },
    cake: { src: `${LIB}23-birthday-moments/moment-cake-cutting.webp`, alt: 'A cake being cut' }
  },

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
    star: { show: true, title: 'The window seat', photo: 'asset:ira', line: 'Ira has never once given it up.', text: '', facts: [{ k: 'Travels with', v: 'One bag and four snacks' }, { k: 'Wakes for', v: 'Tea at any station' }, { k: 'Always asks', v: 'Which stop is this?' }] },
    journey: { show: true, title: 'Forty years, five carriages', intro: 'Walk through, or let them roll', items: [{ when: '1987', photo: 'asset:baby', title: 'Upper berth', text: 'Born in Bhopal, three hours after a train her father nearly missed.' }, { when: '1997', photo: 'asset:girl', title: 'Window seat', text: 'Every summer to Nani’s house, counting bridges.' }, { when: '2007', photo: 'asset:case', title: 'One way', text: 'A suitcase, a hostel in Bombay and no idea how to cook.' }, { when: '2017', photo: 'asset:two', title: 'Seat for two', text: 'Nikhil offered her his window. That settled it.' }, { when: '2027', photo: 'asset:three', title: 'Family coach', text: 'Two children, one dog, and still no seat to herself.' }] },
    gallery: { show: true, title: 'Behind the curtains', items: [{ photo: 'asset:friends', caption: 'The hostel gang, slightly older' }, { photo: 'asset:three', caption: 'Nani, who packed the food' }, { photo: 'asset:cake', caption: 'Last year’s rehearsal' }] },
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
