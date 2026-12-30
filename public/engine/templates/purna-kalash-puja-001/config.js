import { celebrationSchema } from '../../library/celebration.js';
// Template: Purna (purna-kalash-puja-001) — Puja / Katha, warm traditional. Design studio batch 11, 20 Dec 2026.
// Concept: one long note on the conch. While the guest holds, the banana stems rise, the toran drops and the kalash comes to its place; on the page the guest finishes it with mauli, swastik and lamps (own.js).
// The former look stays in was/ for invitations already made.
// Artwork: original, scripts/art/purna_kalash.py and purna_naad_pieces.py. No stock, no AI images.

const A = '/engine/templates/purna-kalash-puja-001/assets/', LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'purna-kalash-puja-001',
  name: 'Purna',
  occasion: 'puja',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'puja', titleSuffix: 'Puja invitation',

  catalogue: {
    opening: 'moment', opens: 'Sound the conch', palette: 'jewel', style: 'Traditional',   // finder buckets; a held note on the conch brings the puja to its place
    cover: '/img/designs/purna-kalash',
    summary: 'Your guest holds one long note on the conch. As far as it travels, the house gets ready: banana stems rise, the toran drops, the lamps light and the kalash comes to its place.',
    formats: ['Invitation website'],
    features: ['A conch the guest sounds', 'A kalash to finish by hand', 'Kankotri with haldi at its corners', 'Days on betel leaves', 'Mauli tied round every hour', 'Photos behind strings of mogra', 'A car that drives home', 'Notes in bowls of panchamrit', 'Prasad packet with the guest’s name', 'The merchant’s ship from the katha', 'Venue with Google Maps'],
    price: 499   // same as the other puja designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/purna-kalash-puja-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Rozha+One&family=Hind:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { ivory: '#FFF9EE', copper: '#B4572A', kumkum: '#B8101E', saffron: '#E39A22', leaf: '#3E6B22', ink: '#2B1A10' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T01:54:00Z',
  live: true,
  opening: { type: 'own', kickerHi: 'शुभ पूजा', kicker: 'One long note, and we begin', sayKick: 'You are invited to', prompt: 'Hold to sound the conch', label: 'Invitation: a conch, and a kalash for the puja' },
  music: { mood: 'devotional', volume: .3, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'Order of the puja', venue: 'The address', family: 'With blessings', gallery: 'Moments', info: 'Before you come', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { kalash: A + 'kalash-whole.svg', band: A + 'band.svg', leaf: A + 'leaf.svg', flame: A + 'flame.svg', elder: { src: `${LIB}32-family-moments/family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' }, kids: { src: `${LIB}32-family-moments/family-siblings-hug.webp`, alt: 'A sample photograph of two children' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'The puja (e.g. Shri Satyanarayan Katha)', subtitleLabel: 'Line below (e.g. at the home of the Shah family)', dateLabel: 'Date', timeLabel: 'Start time' },
    defaults: { 'cover.heading': 'With the blessings of the Lord', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'Until the kalash is set',
      'events.title': 'The order of the puja', 'events.layout': 'timeline', 'events.timer': 'none', 'venue.title': 'Where', 'family.title': 'With the blessings of',
      'gallery.title': 'Moments', 'info.title': 'Kindly note', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you join us?', 'closing.title': '॥ शुभम् भवतु ॥' } }),

  demo: {
    cover: { partnerA: 'Shri Satyanarayan Katha', partnerB: '', subtitle: 'at the home of the Shah family', heading: 'With the blessings of the Lord', message: 'We are setting up the kalash for our first katha in the new flat. Come for the katha, the aarti and the prasad.', date: '2027-02-21', time: '10:00', city: 'Ahmedabad, Gujarat' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Smt. Hetal & Shri Nirav Shah (demo)',
      request: 'humbly invite you to a Shri Satyanarayan Katha at their home', message: 'Dadi will tie the mauli, Pandit ji will tell all five chapters, and there will be sheera for everyone. Please come and take the prasad with us.' },
    countdown: { show: true, title: 'Until the kalash is set', style: 'classic' },
    events: { show: true, title: 'The order of the puja', layout: 'timeline', timer: 'none', items: [
      { name: 'Kalash sthapana & Ganesh puja', date: '2027-02-21', start: '10:00', end: '', venue: 'The puja room (demo)', description: 'The kalash is set up and the family takes the sankalp.', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Satyanarayan Katha', date: '2027-02-21', start: '10:45', end: '', venue: 'The living room (demo)', description: 'All five chapters of the katha, told by Pandit ji.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Aarti, prasad & lunch', date: '2027-02-21', start: '12:30', end: '14:30', venue: 'The living room (demo)', description: 'The aarti, then sheera and panchamrit, then a Gujarati thali.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Where', showMap: true, locations: [{ label: 'Home', name: 'Our home (demo)', address: 'Satellite, Ahmedabad, Gujarat', landmark: '', mapsUrl: '' }], parking: '', note: 'The address in this demo is illustrative.' },
    family: { show: false, title: '', blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'From our last katha', items: [{ photo: 'asset:elder', caption: 'Dadi, who ties the mauli' }, { photo: 'asset:kids', caption: 'In charge of the sheera' }] },
    info: { show: true, title: 'Kindly note', intro: 'A few gentle notes for the morning.', items: [
      { icon: 'clock', title: 'Timing', text: 'Please come by 9:45 so you are there when the kalash is set.' },
      { icon: 'dress', title: 'Dress', text: 'Traditional; please leave footwear at the door.' },
      { icon: 'food', title: 'Prasad', text: 'Sheera and panchamrit after the aarti, then lunch.' },
      { icon: 'gift', title: 'Gifts', text: 'Your presence is the blessing. Nothing else, please.' } ]},
    contacts: { show: false, title: '', items: [] },
    faq: { show: false, title: '', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you join us?', note: 'Please let us know by 15 February.', deadline: '2027-02-15', allowGuestCount: true, maxGuests: 6 },
    closing: { show: true, title: '॥ शुभम् भवतु ॥', message: 'With folded hands, we await your presence and your blessings.', signature: 'The Shah family' }
  }
};

export default config;
