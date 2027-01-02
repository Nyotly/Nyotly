// The look this design had until 2026-12-30T11:23:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { celebrationSchema } from '../../../library/celebration.js';
// Template: Jhoola (jhoola-baby-001) — Godh Bharai / baby shower, warm traditional. Design studio batch 14, 20 Dec 2026.
// Concept: godh bharai means filling the lap. A red chunri lies open on a flower swing and the guest tosses the fruit up into it, one by one,
// until the swing sways with the weight of it (own.js). Below: knitted days, booties, embroidery hoops, a stork, her cravings.
// Artwork: original NYOTLY drawings, in own.js.


export const config = {
  id: 'jhoola-baby-001',
  name: 'Jhoola',
  occasion: 'baby-shower',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'godh-bharai', titleSuffix: 'Godh Bharai invitation',

  catalogue: {
    opening: 'moment', opens: 'Toss the fruit into her lap', palette: 'pastel', style: 'Traditional',
    cover: '/img/designs/jhoola-baby',
    summary: 'A Godh Bharai invitation: a red chunri lies open on a flower swing. Your guest tosses the fruit up into it, coconut, mango, sweets, and the swing sways with all of it.',
    formats: ['Invitation website'],
    features: ['Fruit to toss into her lap', 'A swing to push', 'Letter on a swing of its own', 'Days knitted in wool', 'Booties that walk in', 'Photos in embroidery hoops', 'A stork that knows the roof', 'Her cravings, with a bite out of each', 'A cushion with the guest’s name', 'A dandelion to blow'],
    price: 499   // same as the other baby designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/jhoola-baby-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Eczar:wght@400;500;600&family=Nunito+Sans:wght@400;600;700;800&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { blush: '#FBF0EC', rose: '#C2405A', marigold: '#F39A1C', leaf: '#4E8A3E', ink: '#4A2236' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:51:00Z',
  live: true,
  opening: { type: 'own', kickerHi: 'गोद भराई', kicker: 'Her lap is empty', sayKick: 'Godh Bharai of', prompt: 'Toss the fruit up', label: 'Invitation: fruit to toss into the lap of the mother-to-be' },
  music: { mood: 'cheerful', volume: .32, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'The celebration', venue: 'Where', family: 'With blessings', gallery: 'Little moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { mother: { src: '/assets/nyotly-birthday/32-family-moments/family-mother-hug.webp', alt: 'A sample photograph of a mother and child' }, kids: { src: '/assets/nyotly-birthday/32-family-moments/family-siblings-hug.webp', alt: 'A sample photograph of two children' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'The mother-to-be’s name (e.g. Avni)', subtitleLabel: 'Line below the name (e.g. A little one is on the way)', dateLabel: 'Date', timeLabel: 'Start time' },
    defaults: { 'cover.heading': 'Godh Bharai', 'cover.subtitle': 'A little one is on the way', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'Until the swing is dressed',
      'countdown.style': 'classic', 'events.title': 'The celebration', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Join us at', 'family.title': 'With the blessings of',
      'gallery.title': 'Little moments', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you bless her?', 'closing.title': 'For a happy, healthy little one' } }),

  demo: {
    cover: { partnerA: 'Avni', partnerB: '', subtitle: 'A little one is on the way', heading: 'Godh Bharai', message: 'Come fill her lap with blessings, sing with us, and push the swing for her.', date: '2027-02-20', time: '11:00', city: 'Nagpur, Maharashtra' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Pranav and both families', request: 'invite you to Avni’s Godh Bharai', message: 'The swing is ready, the flowers are ordered and the dholak has been found. All that is missing is you.' },
    countdown: { show: true, title: 'Until the swing is dressed', style: 'classic' },
    events: { show: true, title: 'The celebration', layout: 'spotlight', timer: 'none', items: [
      { name: 'Godh Bharai', date: '2027-02-20', start: '11:00', end: '', venue: 'The courtyard at home', description: 'Avni on the flower swing, her lap filled with fruit, sweets and blessings.', style: 'classic', tone: 'auto', dressCode: 'Pink or green' },
      { name: 'Songs & games', date: '2027-02-20', start: '12:15', end: '', venue: 'The courtyard at home', description: 'Dholak songs, and a game of guessing the baby’s birthday.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Lunch', date: '2027-02-20', start: '13:30', end: '15:30', venue: 'The terrace', description: 'All of Avni’s cravings, on one table.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Join us at', showMap: true, locations: [{ label: 'Home', name: 'The Deshmukh home', address: 'Dharampeth, Nagpur, Maharashtra', landmark: 'Near the temple corner', mapsUrl: '' }], note: 'The address shown here is illustrative.' },
    family: { show: false, title: 'With the blessings of', blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'Things to look forward to', items: [{ photo: 'asset:mother', caption: 'Didi and hers' }, { photo: 'asset:kids', caption: 'The welcoming committee' }] },
    info: { show: true, title: 'Good to know', intro: 'A few things for the day.', items: [
      { icon: 'dress', title: 'Dress', text: 'Pink or green, the colours of the swing.' },
      { icon: 'gift', title: 'Gifts', text: 'Your blessings are enough. Fruit for her lap is always welcome.' },
      { icon: 'accessible', title: 'Comfort', text: 'The courtyard is step-free and shaded; seating for everyone.' },
      { icon: 'food', title: 'Food', text: 'Vegetarian lunch; tell us about allergies.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you bless her?', note: 'Please let us know by 13 February.', deadline: '2027-02-13', allowGuestCount: true, maxGuests: 5, askDiet: true },
    closing: { show: true, title: 'For a happy, healthy little one', message: 'Thank you for every blessing in her lap. We will send news soon.', signature: 'Avni & Pranav' }
  }
};

export default config;
