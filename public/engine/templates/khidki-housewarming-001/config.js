import { celebrationSchema } from '../../library/celebration.js';
// Template: Khidki (khidki-housewarming-001) — Housewarming, modern city. Design studio batch 13, 20 Dec 2026.
// One dark window across the road lights up; then the guest is inside, looking out, and a day passes in the view as the page is read. The former look
// stays in was/ for invitations already made.

const A = '/engine/templates/khidki-housewarming-001/assets/', LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'khidki-housewarming-001',
  name: 'Khidki',
  occasion: 'housewarming',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'griha-pravesh', titleSuffix: 'Housewarming invitation',

  catalogue: {
    opening: 'moment', opens: 'Find the one dark window', palette: 'midnight', style: 'Cinematic',   // finder buckets; the opening lights up a city tower
    cover: '/img/designs/khidki-housewarming',
    summary: 'Every window across the road is lit but one. Touch it, and the family is home. Then you are inside looking out: the sun rises, it rains, the evening comes and the city lights up as you read, and you can drag the sun yourself.',
    formats: ['Invitation website'],
    features: ['Light the last window', 'A living view from morning to night', 'Drag the sun across the sky', 'A letter on a misty pane you can draw on', 'Blinds for each part of the day', 'A building that counts in lit windows', 'Photographs behind shutters', 'A lift to the right floor', 'Plants to water', 'A lamp for the reply', 'Venue with Google Maps', 'Guest RSVP'],
    price: 499   // same as the other housewarming designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/khidki-housewarming-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Epilogue:wght@700;800&family=Golos+Text:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { paper: '#F7F2EC', indigo: '#26306A', marigold: '#F2A93B', rose: '#C2405A', ink: '#1E2452' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Everyone is home but one', sayKick: 'The lights are on at last for', prompt: 'Touch the dark window', label: 'Invitation: light our window' },
  music: { mood: 'cheerful', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'The day', venue: 'Our new address', family: 'With blessings', gallery: 'Our home', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { us: { src: `${LIB}05-couples/couple-young-olive-c.webp`, alt: 'A sample photograph of a couple' }, amma: { src: `${LIB}32-family-moments/family-mother-hug.webp`, alt: 'A sample photograph of a mother' }, nana: { src: `${LIB}06-seniors/couple-sixties-laughing-a.webp`, alt: 'A sample photograph of grandparents' }, window: { src: A + 'window.svg', alt: '' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Your names or family name (e.g. Nisha & Kunal)', subtitleLabel: 'Line below (e.g. Our new home)', dateLabel: 'Date', timeLabel: 'Time' },
    defaults: { 'cover.heading': 'Griha Pravesh', 'cover.subtitle': 'Our new home', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'Until the lights come on',
      'countdown.style': 'classic', 'events.title': 'The day at home', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Come home to', 'family.title': 'With the blessings of',
      'gallery.title': 'Our home', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you come home?', 'closing.title': 'May this window always be lit' } }),

  demo: {
    cover: { partnerA: 'Nisha & Kunal', partnerB: '', subtitle: 'Our new home', heading: 'Griha Pravesh', message: 'Our window in the city has its light on at last. Come up and see it with us.', date: '2027-11-14', time: '09:00', city: 'Powai, Mumbai' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Nisha & Kunal Desai (demo)', request: 'invite you to the Griha Pravesh of their new home', message: 'Eleven floors up, two balconies, one very small kitchen. We begin with the puja in the morning and light the diyas at dusk, and we would love you there for either, or both.' },
    countdown: { show: true, title: 'Until the lights come on', style: 'classic' },
    events: { show: true, title: 'The day at home', layout: 'spotlight', timer: 'none', items: [
      { name: 'Griha Pravesh puja', date: '2027-11-14', start: '09:00', end: '', venue: 'At the front door (demo)', description: 'We step in with the kalash, then Ganesh ji and the Vastu puja.', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Lunch', date: '2027-11-14', start: '12:30', end: '', venue: 'The living room (demo)', description: 'Thali lunch for everyone who came for the puja.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Diyas at dusk', date: '2027-11-14', start: '18:30', end: '21:30', venue: 'Both balconies (demo)', description: 'We light the first diyas at the window as the city lights come on, then dinner and chai.', style: 'classic', tone: 'auto', dressCode: 'Festive' } ]},
    venue: { show: true, title: 'Come home to', showMap: true, locations: [{ label: 'Home', name: 'Flat 1104, Tower B, Lakeview Heights (demo)', address: 'Powai, Mumbai, Maharashtra', landmark: 'Behind the lake promenade (demo)', mapsUrl: '' }], note: 'The address in this demo is illustrative.' },
    family: { show: false, title: 'With the blessings of', blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'Who is at the window', items: [{ photo: 'asset:us', caption: 'Us, on the day we got the keys' }, { photo: 'asset:amma', caption: 'Amma, who found the flat before the broker did' }, { photo: 'asset:nana', caption: 'Nana and Nani, first to ask about the lift' }] },
    info: { show: true, title: 'Good to know', intro: 'A few things before you take the lift up.', items: [
      { icon: 'clock', title: 'Puja time', text: 'Please come by 8:45 for the puja, or any time after 6:30 for the diyas.' },
      { icon: 'parking', title: 'Parking', text: 'Visitor parking on level P2; tell the gate you are coming to 1104.' },
      { icon: 'gift', title: 'Gifts', text: 'Your blessings are enough. A diya for the balcony, if you insist.' },
      { icon: 'food', title: 'Food', text: 'Vegetarian all day; tell us about allergies.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you come home?', note: 'Please let us know by 7 November.', deadline: '2027-11-07', allowGuestCount: true, maxGuests: 6, askDiet: true },
    closing: { show: true, title: 'May this window always be lit', message: 'Thank you for blessing our new home. The chai is on, and the door is open.', signature: 'Nisha & Kunal' }
  }
};

export default config;
