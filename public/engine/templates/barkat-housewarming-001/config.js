import { celebrationSchema } from '../../library/celebration.js';
// Template: Barkat (barkat-housewarming-001) — Housewarming, warm traditional. Design studio batch 8, 19 Dec 2026.
// Concept: the first milk in a new kitchen, and then the kitchen itself. The former look stays in was/ for invitations already made.

const A = '/engine/templates/barkat-housewarming-001/assets/';

export const config = {
  id: 'barkat-housewarming-001',
  name: 'Barkat',
  occasion: 'housewarming',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'griha-pravesh', titleSuffix: 'Housewarming invitation',

  catalogue: {
    opening: 'moment', opens: 'Turn the knob, let the milk rise', palette: 'sunlit', style: 'Traditional',   // finder buckets; the opening is milk boiling over
    cover: '/img/designs/barkat-housewarming',
    summary: 'Turn the gas knob and the first milk climbs and spills over the brass pot for plenty in the home. The page is the new kitchen: a tiffin, a cooker that whistles, a fridge door and a glass of chai with your guest’s name.',
    formats: ['Invitation website'],
    features: ['A gas knob to turn', 'Milk that rises while you hold the pot', 'The invitation as a recipe card', 'A tiffin with one tier for every part of the day', 'A cooker that whistles the days', 'Photographs on the fridge door', 'A masala box for the way home', 'Jars of notes', 'A glass of chai for the reply', 'A roti that puffs up', 'Venue with Google Maps', 'Guest RSVP'],
    price: 499   // same as the other housewarming designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/barkat-housewarming-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Corben:wght@700&family=Rubik:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { milk: '#FBF5E8', oxide: '#9E3B22', ochre: '#D39A2C', brass: '#B98A3E', leaf: '#4F7A3A', ink: '#2A211C' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T23:22:00Z',
  decor: { cover: [{ cls: 'k-art', src: '/engine/templates/barkat-housewarming-001/assets/stage.svg' }] },
  live: true,
  opening: { type: 'own', kicker: 'The first milk in our new kitchen', sayKick: 'Come and bless the home of', prompt: 'Turn the knob to light the stove', label: 'Invitation: the first milk in our new kitchen' },
  music: { mood: 'festive', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'events', 'countdown', 'gallery', 'venue', 'family', 'info', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'The day', venue: 'Our new address', family: 'With blessings', gallery: 'Our home', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { us: { src: '/assets/nyotly-birthday/05-couples/couple-young-olive-c.webp', alt: 'A sample photograph of a couple' }, elders: { src: '/assets/nyotly-birthday/32-family-moments/family-grandparents-blessing.webp', alt: 'A sample photograph of a family' }, all: { src: '/assets/nyotly-housewarming/04-families/scene-family-elders-blessing.webp', alt: 'A sample photograph of a family' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Your names or family name (e.g. Meera & Rohan)', subtitleLabel: 'Line below (e.g. Our new home)', dateLabel: 'Date', timeLabel: 'Time' },
    defaults: { 'cover.heading': 'Griha Pravesh', 'cover.subtitle': 'Our new home', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'Until the milk boils over',
      'countdown.style': 'classic', 'events.title': 'The day at home', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Come home to', 'family.title': 'With the blessings of',
      'gallery.title': 'Our home', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you come home?', 'closing.title': 'May this home never run dry' } }),

  demo: {
    cover: { partnerA: 'Meera & Rohan', partnerB: '', subtitle: 'Our new home', heading: 'Griha Pravesh', message: 'The milk will boil over in our new kitchen, for plenty in the home. Come and see it with us.', date: '2027-11-21', time: '08:30', city: 'Indore, Madhya Pradesh' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Meera & Rohan Joshi (demo)', request: 'invite you to the Griha Pravesh of their new home', message: 'We begin early, with Ganesh ji, the kalash at the door and a pot of milk on the new stove. Then breakfast, and the whole house to show you.' },
    countdown: { show: true, title: 'Until the milk boils over', style: 'classic' },
    events: { show: true, title: 'The day at home', layout: 'spotlight', timer: 'none', items: [
      { name: 'Griha Pravesh puja', date: '2027-11-21', start: '08:30', end: '', venue: 'At the front door (demo)', description: 'We step in with the kalash and begin with Ganesh ji and the Vastu puja.', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'The first milk', date: '2027-11-21', start: '10:00', end: '', venue: 'The new kitchen (demo)', description: 'Milk on the new stove until it boils over. Everyone gets a little kheer.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Breakfast & house tour', date: '2027-11-21', start: '10:30', end: '13:00', venue: 'All over the house (demo)', description: 'Poha, jalebi and chai on the terrace, then every room.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Come home to', showMap: true, locations: [{ label: 'Home', name: 'Flat 302, Shanti Residency (demo)', address: 'Vijay Nagar, Indore, Madhya Pradesh', landmark: 'Opposite the park gate (demo)', mapsUrl: '' }], note: 'The address in this demo is illustrative.' },
    family: { show: false, title: 'With the blessings of', blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'On the fridge', items: [{ photo: 'asset:us', caption: 'The day we got the keys' }, { photo: 'asset:elders', caption: 'Nani says the kitchen is too small' }, { photo: 'asset:all', caption: 'Everybody who carried a box' }] },
    info: { show: true, title: 'Good to know', intro: 'A few things before you ring the bell.', items: [
      { icon: 'clock', title: 'Puja time', text: 'Please come by 8:15. The muhurat waits for no one.' },
      { icon: 'parking', title: 'Parking', text: 'Visitor parking at the back gate.' },
      { icon: 'gift', title: 'Gifts', text: 'Your blessings are enough. A plant, if you insist.' },
      { icon: 'food', title: 'Food', text: 'Vegetarian breakfast; tell us about allergies.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you come home?', note: 'Please let us know by 14 November.', deadline: '2027-11-14', allowGuestCount: true, maxGuests: 6, askDiet: true },
    closing: { show: true, title: 'May this home never run dry', message: 'Thank you for blessing our new home. There is always a cup of chai here for you.', signature: 'Meera & Rohan' }
  }
};

export default config;
