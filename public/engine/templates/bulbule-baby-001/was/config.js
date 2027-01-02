// The look this design had until 2026-12-30T11:09:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { celebrationSchema } from '../../../library/celebration.js';
// Template: Bulbule (bulbule-baby-001) — Baby welcome (Naamkaran, baby shower, first bath, first birthday), soft and playful.
// Design studio, 21 Dec 2026.
// Concept: bath time. A rubber duck sits in the foam; the guest pushes it under with a finger and lets go, and every bubble that follows its leap carries one
// letter of the name (own.js). Below: a towel, one enormous bubble, taps, a steamed-up mirror, a submarine, bubbles to pop, soap, and the plug.
// Artwork: original NYOTLY drawings, in own.js.


export const config = {
  id: 'bulbule-baby-001',
  name: 'Bulbule',
  occasion: 'baby-shower',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'naamkaran', titleSuffix: 'Naamkaran invitation',

  catalogue: {
    opening: 'moment', opens: 'Push the duck under', palette: 'pastel', style: 'Playful',
    cover: '/img/designs/bulbule-baby',
    summary: 'Bath time for a new baby: your guest pushes a rubber duck under the foam and lets go. It leaps, and bubbles rise after it, one for each letter of your baby’s name.',
    formats: ['Invitation website'],
    features: ['A duck to push under the foam', 'A bubble for every letter of the name', 'A duck to squeeze', 'Letter on a warm towel', 'Days inside one enormous bubble', 'A tap for every hour', 'Photos in a mirror somebody wipes', 'A toy submarine that finds the house', 'A soap with the guest’s name', 'A plug to pull'],
    price: 499   // same as the other baby designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/bulbule-baby-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Sniglet&family=Quicksand:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { milk: '#F3FAFC', aqua: '#8FD3E8', pink: '#F7B6C8', butter: '#FFE08A', lilac: '#CDB8F0', rose: '#B03A66', ink: '#2D3A5A' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:51:00Z',
  live: true,
  opening: { type: 'own', kickerHi: 'नन्हा मेहमान', kicker: 'Nobody wants to get out', sayKick: 'Say hello to', prompt: 'Push the duck under', label: 'Invitation: bath time for a new baby' },
  music: { mood: 'cheerful', volume: .28, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'The day', venue: 'Where', family: 'With blessings', gallery: 'First pictures', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { mother: { src: '/assets/nyotly-birthday/32-family-moments/family-mother-hug.webp', alt: 'A sample photograph of a mother and child' }, bless: { src: '/assets/nyotly-birthday/32-family-moments/family-mother-blessing.webp', alt: 'A sample photograph of a mother and child' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Baby’s name', subtitleLabel: 'Line below the name (e.g. Naamkaran)', dateLabel: 'Date', timeLabel: 'Start time' },
    defaults: { 'cover.heading': 'Please come and meet', 'cover.subtitle': 'Naamkaran', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'Until we meet', 'countdown.style': 'classic',
      'events.title': 'The day', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Where', 'family.title': 'With the blessings of', 'gallery.title': 'First pictures',
      'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you come and bless our little one?', 'closing.title': 'Thank you for the blessings' } }),

  demo: {
    cover: { partnerA: 'Ishaan', partnerB: '', subtitle: 'Naamkaran', heading: 'Please come and meet', message: 'He loves his bath, hates his socks and is about to be called by his name for the first time. Come and hear it.', date: '2027-03-07', time: '10:30', city: 'Mangaluru, Karnataka' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Shreya & Rohan Shetty', request: 'invite you to the Naamkaran of their son', message: 'A short puja at home with both grandmothers in charge, then lunch on the terrace. Please come, bless him and stay for a second helping.' },
    countdown: { show: true, title: 'Until we meet', style: 'classic' },
    events: { show: true, title: 'The day', layout: 'spotlight', timer: 'none', items: [
      { name: 'Naamkaran puja', date: '2027-03-07', start: '10:30', end: '', venue: 'At home', description: 'His name is whispered in his ear first, then said out loud for everyone.', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Lunch on the terrace', date: '2027-03-07', start: '12:15', end: '14:30', venue: 'At home', description: 'Neer dosa, patrode, and payasam for anyone who held the baby.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Where', showMap: true, locations: [{ label: 'Home', name: 'Our home', address: 'Kadri, Mangaluru, Karnataka', landmark: 'Near the park gate', mapsUrl: '' }], note: 'The address shown here is illustrative.' },
    family: { show: false, title: 'With the blessings of', blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'Clean, for now', items: [{ photo: 'asset:bless', caption: 'After the bath' }, { photo: 'asset:mother', caption: 'Before the next one' }] },
    info: { show: true, title: 'Good to know', intro: 'A few things for a calm, happy morning.', items: [
      { icon: 'clock', title: 'Timing', text: 'Please come by 10:15; the puja is short and starts on time.' },
      { icon: 'info', title: 'For the baby', text: 'He is little: please wash your hands, and no perfume near him.' },
      { icon: 'gift', title: 'Gifts', text: 'Your blessings are enough. If you insist, a book to read to him.' },
      { icon: 'food', title: 'Food', text: 'Vegetarian; tell us about allergies.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you come and bless him?', note: 'Please let us know by 1 March.', deadline: '2027-03-01', allowGuestCount: true, maxGuests: 6, askDiet: true },
    closing: { show: true, title: 'Thank you for the blessings', message: 'Thank you for welcoming our little one. We can’t wait for you to meet him.', signature: 'Shreya, Rohan & Ishaan' }
  }
};

export default config;
