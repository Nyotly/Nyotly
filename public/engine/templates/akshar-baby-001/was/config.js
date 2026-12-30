// The look this design had until 2026-12-30T11:09:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { celebrationSchema } from '../../../library/celebration.js';
// Template: Akshar (akshar-baby-001) — Baby / Naamkaran, warm traditional. Design studio batch 9, 19 Dec 2026.
// Concept: at a Naamkaran the baby’s name is written for the first time, in rice, with a gold ring. The guest draws the ring across the
// thali and the letters open behind it (own.js). Below: other things to write in the rice, akshat on the letter, days gathered out of grains.
// Artwork: original NYOTLY drawings, in own.js.


export const config = {
  id: 'akshar-baby-001',
  name: 'Akshar',
  occasion: 'baby-shower',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'naamkaran', titleSuffix: 'Naming ceremony invitation',

  catalogue: {
    opening: 'moment', opens: 'Write the name with a gold ring', palette: 'jewel', style: 'Traditional',
    cover: '/img/designs/akshar-baby',
    summary: 'A Naamkaran invitation: a gold ring lies on a thali of rice. Your guest draws it across, and your baby’s name is written for the first time, letter by letter, under their finger.',
    formats: ['Invitation website'],
    features: ['A name the guest writes in rice', 'A thali to smooth and write on again', 'Akshat thrown over the letter', 'Days gathered out of loose grains', 'Anklets that ring for every hour', 'Photos in a cloth that folds open', 'The milkman, who knows the house', 'The first letters of the chart', 'Guest’s name on a gold ring', 'The baby’s name, said aloud by all'],
    price: 499   // same as the other baby designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/akshar-baby-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Laila:wght@400;500;600&family=Tiro+Devanagari+Hindi&family=Mulish:wght@400;500;600;700;800&display=swap',
    palette: { rice: '#FBF8F1', kumkum: '#B3261E', haldi: '#E6B53C', brass: '#B8893A', leaf: '#557A3E', ink: '#2E211B' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:51:00Z',
  live: true,
  opening: { type: 'own', kickerHi: 'नामकरण', kicker: 'A name, for the first time', sayKick: 'Come and say it with us', prompt: 'Draw the ring across the rice', label: 'Invitation: a name written in rice' },
  music: { mood: 'devotional', volume: .3, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'The ceremony', venue: 'Where', family: 'With blessings', gallery: 'Little moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { bless: { src: '/assets/nyotly-birthday/32-family-moments/family-mother-blessing.webp', alt: 'A sample photograph of a mother and child' }, elder: { src: '/assets/nyotly-birthday/32-family-moments/family-grandparents-blessing.webp', alt: 'A sample photograph of a family with grandparents' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Baby’s name', subtitleLabel: 'Line below the name (e.g. Our daughter’s naming ceremony)', dateLabel: 'Date', timeLabel: 'Time' },
    defaults: { 'cover.heading': 'Naamkaran', 'cover.subtitle': 'Our daughter’s naming ceremony', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'Until we say the name together',
      'countdown.style': 'classic', 'events.title': 'The ceremony', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Join us at', 'family.title': 'With the blessings of',
      'gallery.title': 'Little moments', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you bless her?', 'closing.title': 'Welcome, little one' } }),

  demo: {
    cover: { partnerA: 'Anaya', partnerB: '', subtitle: 'Our daughter’s naming ceremony', heading: 'Naamkaran', message: 'She has a name now. Come and hear it said aloud for the first time, and bless her.', date: '2027-03-06', time: '11:00', city: 'Nagpur, Maharashtra' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Pooja & Siddharth Kulkarni', request: 'invite you to the naming ceremony of their daughter', message: 'Her grandmother will write her name in rice, Pandit ji will say it into her ear, and then we eat. Please come and give her your blessings.' },
    countdown: { show: true, title: 'Until we say the name together', style: 'classic' },
    events: { show: true, title: 'The ceremony', layout: 'spotlight', timer: 'none', items: [
      { name: 'Naamkaran puja', date: '2027-03-06', start: '11:00', end: '', venue: 'At home', description: 'Ganesh puja, then the name is written in rice and whispered into her ear.', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Into the cradle', date: '2027-03-06', start: '12:00', end: '', venue: 'At home', description: 'The women of the family sing as she is placed in her cradle for the first time.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Lunch', date: '2027-03-06', start: '12:45', end: '15:00', venue: 'The terrace', description: 'Puran poli, masale bhaat and a lot of photographs.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Join us at', showMap: true, locations: [{ label: 'Home', name: 'Kulkarni Wada', address: 'Dharampeth, Nagpur, Maharashtra', landmark: 'Behind the temple on the corner', mapsUrl: '' }], note: 'The address shown here is illustrative.' },
    family: { show: false, title: 'With the blessings of', blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'The people who chose it', items: [{ photo: 'asset:elder', caption: 'Aaji and Ajoba, who had a list' }, { photo: 'asset:bless', caption: 'And the one who decided' }] },
    info: { show: true, title: 'Good to know', intro: 'A few things before you come.', items: [
      { icon: 'clock', title: 'Timing', text: 'Please come by 10:45. The name is said at the muhurat.' },
      { icon: 'info', title: 'For the baby', text: 'She is little; please wash your hands before holding her.' },
      { icon: 'gift', title: 'Gifts', text: 'Your blessings are the gift. Nothing else, please.' },
      { icon: 'food', title: 'Food', text: 'Vegetarian Maharashtrian lunch.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you bless her?', note: 'Please let us know by 1 March.', deadline: '2027-03-01', allowGuestCount: true, maxGuests: 6, askDiet: true },
    closing: { show: true, title: 'Welcome, little one', message: 'Thank you for giving her your blessings on the day her name was first said aloud.', signature: 'Pooja & Siddharth' }
  }
};

export default config;
