// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { weddingSchema } from '../../../library/wedding.js';
// Template: Luxury Ivory Floral Wedding (ivory-floral-wedding-001)
// Embossed ivory envelope with four layered flaps and a lotus wax seal → cover with the couple under a floral arch
// → invitation card in the arch → scratch-to-reveal date and countdown → story → celebrations with champagne-gold icons
// → venue → gallery → good to know → RSVP → closing.
// Artwork: NYOTLY Design Library · Luxury Ivory Floral Wedding (design-library/ivory-floral-wedding, catalogue.json).
// Frames and textures load from the versioned library (-v1); content images are snapshotted in ./assets.
const L = '/library/ivory-floral-wedding';

export const config = {
  id: 'ivory-floral-wedding-001',
  name: 'Ivory Floral',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',

  catalogue: {
    opening: 'envelope', palette: 'sunlit', style: 'Royal',
    cover: '/img/designs/ivory-floral',
    summary: 'Break an ivory lotus wax seal and watch an embossed envelope unfold into a luxurious floral wedding invitation, with a scratch-to-reveal date.',
    formats: ['Invitation website'],
    features: ['Embossed envelope opening', 'Lotus wax seal', 'Scratch-to-reveal date', 'Live countdown', 'Gold-icon timeline', 'Meet the couple', 'Our story', 'Venue & directions', 'Photo gallery', 'Guest RSVP', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/ivory-floral-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Manrope:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { ivory: '#FFF8EC', champagne: '#E4C98E', gold: '#B78A42', blush: '#E9A6A6', ink: '#3A2E2A' }
  },

  opening: {
    type: 'flaps',
    base: `${L}/envelope/ivory-envelope-back-v1.webp`,
    top: `${L}/envelope/ivory-flap-top-v1.webp`, bottom: `${L}/envelope/ivory-flap-bottom-v1.webp`,
    left: `${L}/envelope/ivory-flap-left-v1.webp`, right: `${L}/envelope/ivory-flap-right-v1.webp`,
    seal: `${L}/wax-seal/ivory-wax-seal-v1-800.webp`,
    prompt: 'Tap the seal to open'
  },
  envelope: { seal: '/seal.webp', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },   // unused fallback
  scratchDate: { foil: `${L}/textures/ivory-gold-foil-v1-800.webp` },

  music: { mood: 'romantic', volume: .35, fadeInMs: 2500 },
  gallery: { variant: 'grid' },

  sectionOrder: ['cover', 'invite', 'countdown', 'couple', 'story', 'family', 'events', 'venue', 'stay', 'gallery', 'info', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Save the date', couple: 'The couple', story: 'Our story', family: 'With blessings', events: 'The celebrations', venue: 'Where', stay: 'For our guests', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },

  assets: {
    couple: { alt: 'Bride and groom seated under a floral arch with lanterns', w: 852, h: 1846 },
    'ev-mehendi': { alt: 'Gold mehendi hands', w: 488, h: 366 },
    'ev-haldi': { alt: 'Gold haldi bowl', w: 487, h: 365 },
    'ev-sangeet': { alt: 'Gold dholak with music notes', w: 475, h: 356 },
    'ev-baraat': { alt: 'Gold baraat horse with umbrella', w: 488, h: 366 },
    'ev-vivah': { alt: 'Gold mandap with sacred fire', w: 484, h: 363 },
    'ev-dinner': { alt: 'Gold dinner cloche', w: 484, h: 363 },
    'ev-reception': { alt: 'Gold champagne toast', w: 483, h: 362 }
  },

  schema: weddingSchema({ defaults: {
    'cover.heading': 'Together with their families', 'invite.connector': 'weds', 'countdown.title': 'The celebration begins in', 'countdown.style': 'minimal',
    'couple.title': 'The Bride & Groom', 'story.title': 'Our Story', 'family.title': 'With the blessings of', 'events.title': 'Wedding Celebrations', 'events.layout': 'spotlight', 'events.timer': 'none',
    'venue.title': 'Venue & Directions', 'gallery.title': 'Moments', 'info.title': 'Good to Know', 'rsvp.title': 'Kindly Respond', 'closing.title': 'With Love & Gratitude'
  } }),

  demo: {
    cover: { partnerA: 'Janaki', partnerB: 'Amit', heading: 'Together with their families', message: 'invite you to celebrate their wedding', date: '2027-02-20', time: '19:00', city: 'Udaipur, Rajasthan' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Smt. & Shri Sharma and Smt. & Shri Verma (demo)',
      request: 'request the pleasure of your company at the wedding of their children', connector: 'weds', message: 'With the blessings of our elders, two families come together in love.' },
    countdown: { show: true, title: 'The celebration begins in', style: 'minimal' },
    couple: { show: true, title: 'The Bride & Groom', nameA: 'Janaki', bioA: 'Architect who sketches every place she loves (demo).', nameB: 'Amit', bioB: 'Musician and the family’s best cook (demo).' },
    story: { show: true, title: 'Our Story', intro: 'A chance meeting at a friend’s Sangeet turned into a lifetime of music and laughter.',
      milestones: [{ title: 'First meeting', when: 'Winter 2022', text: 'One dance, one conversation that lasted all night.' }, { title: 'The proposal', when: 'Spring 2026', text: 'Under the lanterns of an old haveli in Udaipur.' }],
      coupleMessage: 'We can’t wait to begin this journey surrounded by the people we love.' },
    family: { show: false, title: 'With the blessings of', brideTitle: 'The bride’s family', brideFamily: '', groomTitle: 'The groom’s family', groomFamily: '', message: '' },
    events: { show: true, title: 'Wedding Celebrations', layout: 'spotlight', timer: 'none', items: [
      { name: 'Mehendi', date: '2027-02-18', start: '16:00', end: '', venue: 'Garden courtyard (demo)', description: 'Henna, music and marigolds.', photo: 'asset:ev-mehendi', style: 'classic', tone: 'auto', dressCode: 'Shades of green' },
      { name: 'Haldi', date: '2027-02-19', start: '10:00', end: '', venue: 'Poolside lawn (demo)', description: 'Turmeric, laughter and yellow flowers.', photo: 'asset:ev-haldi', style: 'classic', tone: 'auto', dressCode: 'Yellow' },
      { name: 'Sangeet', date: '2027-02-19', start: '20:00', end: '', venue: 'Grand ballroom (demo)', description: 'Both families on the dance floor.', photo: 'asset:ev-sangeet', style: 'classic', tone: 'auto', dressCode: 'Indo-western glam' },
      { name: 'Baraat', date: '2027-02-20', start: '18:00', end: '', venue: 'Palace gates (demo)', description: 'The groom arrives with music and dance.', photo: 'asset:ev-baraat', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Vivah', date: '2027-02-20', start: '19:00', end: '', venue: 'Lakeside mandap (demo)', description: 'Pheras under the stars.', photo: 'asset:ev-vivah', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Dinner', date: '2027-02-20', start: '21:30', end: '', venue: 'Courtyard (demo)', description: 'A royal Rajasthani feast.', photo: 'asset:ev-dinner', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Reception', date: '2027-02-21', start: '19:30', end: '', venue: 'Grand ballroom (demo)', description: 'Dinner, toasts and celebration.', photo: 'asset:ev-reception', style: 'classic', tone: 'auto', dressCode: 'Black tie' } ]},
    venue: { show: true, title: 'Venue & Directions', showMap: true, locations: [{ label: 'Wedding', name: 'Lakeside palace (demo venue)', address: 'Lake Pichola, Udaipur, Rajasthan', mapsUrl: '' }], parking: 'Valet parking at the main gate (demo).', note: 'The venue in this demo is illustrative.' },
    stay: { show: false, title: 'Stay & Travel', hotels: [], shuttles: [], contacts: [] },
    gallery: { show: false, title: 'Moments', items: [] },
    info: { show: true, title: 'Good to Know', intro: 'A few details for a perfect celebration.', items: [
      { icon: 'dress', title: 'Dress code', text: 'Festive Indian — pastels for the day, rich colours for the evening.' },
      { icon: 'weather', title: 'Weather', text: 'Pleasant days and cool evenings (12–26 °C).' },
      { icon: 'transport', title: 'Travel', text: 'Udaipur airport is about 25 km away; cabs will be arranged.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & Answers', items: [] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Kindly Respond', note: 'Please let us know by 1 February.', deadline: '2027-02-01', allowGuestCount: true, maxGuests: 5, askEvents: true, askDiet: true },
    closing: { show: true, title: 'With Love & Gratitude', monogram: 'J & A', message: 'Thank you for being part of our story.', coupleMessage: 'We can’t wait to celebrate with you.', signature: 'Janaki & Amit' }
  }
};

export default config;
