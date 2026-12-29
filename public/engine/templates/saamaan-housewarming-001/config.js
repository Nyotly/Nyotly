import { celebrationSchema } from '../../library/celebration.js';
// Template: Saamaan (saamaan-housewarming-001) — Housewarming, modern and warm. Design studio, 21 Dec 2026.
// Moving day: cut the tape on the first box and a cat looks out; the page is the rest of the move. The former look stays in was/ for invitations already made.

const A = '/engine/templates/saamaan-housewarming-001/assets/', LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'saamaan-housewarming-001',
  name: 'Saamaan',
  occasion: 'housewarming',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'griha-pravesh', titleSuffix: 'Housewarming invitation',

  catalogue: {
    opening: 'moment', opens: 'Cut the tape on the first box', palette: 'sunlit', style: 'Playful',   // finder buckets; the opening unpacks a moving box
    cover: '/img/designs/saamaan-housewarming',
    summary: 'Draw the cutter down the tape, the flaps fall open and a cat looks out of the first box. Then there is bubble wrap to pop, parcels to scan, a van on its way to the new address, and a cat asleep in the last box who likes to be stroked.',
    formats: ['Invitation website'],
    features: ['Cut the tape with a finger', 'Biscuit the cat', 'Boxes with something in each', 'Bubble wrap to pop', 'Parcel labels you can scan', 'A paw that keeps the count', 'Photographs that unwrap', 'A van that drives to your address', 'Stickers for the notes', 'A parcel with your guest’s name', 'Venue with Google Maps', 'Guest RSVP'],
    price: 499   // same as the other housewarming designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/saamaan-housewarming-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Saira+Stencil+One&family=Asap:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { cream: '#FBF4EA', kraft: '#C8955A', terracotta: '#B8402E', sage: '#4E9B60', mustard: '#F0BE55', ink: '#3A2A20' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T23:22:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Forty-two boxes. Start with this one', sayKick: 'Come and unpack with', prompt: 'Cut down the tape', label: 'Invitation: open the first box in a new home' },
  music: { mood: 'cheerful', volume: .32, fadeInMs: 2200, optIn: true },

  sectionOrder: ['cover', 'invite', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'The day', venue: 'Our new address', family: 'With blessings', gallery: 'Our home', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { us: { src: `/assets/nyotly-housewarming/04-families/scene-couple-first-home.webp`, alt: 'A sample photograph of a couple' }, help: { src: `${LIB}32-family-moments/family-photo.webp`, alt: 'A sample photograph of a family' }, boy: { src: `/assets/nyotly-housewarming/04-families/scene-children-box-house.webp`, alt: 'A sample picture of two children in a moving box' }, box: { src: A + 'box.svg', alt: '' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Your names or family name (e.g. Tanvi & Rahul)', subtitleLabel: 'Line below (e.g. Our new home)', dateLabel: 'Date', timeLabel: 'Time' },
    defaults: { 'cover.heading': 'Griha Pravesh', 'cover.subtitle': 'Our new home', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'Until the last box is open',
      'countdown.style': 'classic', 'events.title': 'The day at home', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Our new address', 'family.title': 'With the blessings of',
      'gallery.title': 'Our home', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you come over?', 'closing.title': 'Mind the boxes, come on in' } }),

  demo: {
    cover: { partnerA: 'Tanvi & Rahul', partnerB: '', subtitle: 'Our new home', heading: 'Griha Pravesh', message: 'Forty-two boxes, one cat and a lot of bubble wrap later, we are home. Come and help us open the rest.', date: '2027-11-28', time: '10:00', city: 'Indiranagar, Bengaluru' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Tanvi & Rahul Menon (demo)', request: 'invite you to the Griha Pravesh of their new home', message: 'The kitchen is unpacked, the rest is getting there. We begin with a small puja in the morning and keep the door open for lunch, chai and a house tour.' },
    countdown: { show: true, title: 'Until the last box is open', style: 'classic' },
    events: { show: true, title: 'The day at home', layout: 'spotlight', timer: 'none', items: [
      { name: 'Griha Pravesh puja', date: '2027-11-28', start: '10:00', end: '', venue: 'At home (demo)', description: 'Milk boils over in the new kitchen, then Ganesh ji and a short Vastu puja.', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Lunch & house tour', date: '2027-11-28', start: '12:30', end: '', venue: 'At home (demo)', description: 'Sadya on banana leaves, then we show you every cupboard.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Chai under the fairy lights', date: '2027-11-28', start: '17:30', end: '20:00', venue: 'The balcony (demo)', description: 'Filter coffee for the purists, chai for everyone else, and the lights on.', style: 'classic', tone: 'auto', dressCode: 'Comfortable' } ]},
    venue: { show: true, title: 'Our new address', showMap: true, locations: [{ label: 'Home', name: 'Flat 3B, Jacaranda Court (demo)', address: 'Indiranagar, Bengaluru, Karnataka', landmark: 'Next to the corner bakery (demo)', mapsUrl: '' }], note: 'The address in this demo is illustrative.' },
    family: { show: false, title: 'With the blessings of', blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'Wrapped with care', items: [{ photo: 'asset:us', caption: 'Us, on box thirty-one' }, { photo: 'asset:help', caption: 'The people who carried the sofa' }, { photo: 'asset:boy', caption: 'They have already moved in' }] },
    info: { show: true, title: 'Good to know', intro: 'A few things before you ring the bell.', items: [
      { icon: 'clock', title: 'Timing', text: 'Come for the puja at 10, or any time after lunch.' },
      { icon: 'parking', title: 'Parking', text: 'Street parking on the cross road; the building lot is full of moving vans.' },
      { icon: 'gift', title: 'Gifts', text: 'No gifts, please. A plant for the window, if you must.' },
      { icon: 'food', title: 'Food', text: 'Vegetarian all day; tell us about allergies. The cat is friendly.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you come over?', note: 'Please let us know by 21 November.', deadline: '2027-11-21', allowGuestCount: true, maxGuests: 6, askDiet: true },
    closing: { show: true, title: 'Mind the boxes, come on in', message: 'Thank you for making our new house feel like home already.', signature: 'Tanvi, Rahul & Biscuit the cat' }
  }
};

export default config;
