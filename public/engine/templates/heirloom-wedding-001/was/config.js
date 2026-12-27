// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { weddingSchema } from '../../../library/wedding.js';
// Template: The Heirloom Collection (heirloom-wedding-001)
// A sculptural keepsake card in ivory folded paper: an arched cap and two asymmetric wings painted with jasmine and sage,
// tied with a champagne silk cord under a gold wax seal pressed with the couple's initials. Tap the seal → the cord falls
// away, the cap folds back, the wings open, the card rises, the seal becomes the crest and the card writes itself in
// (openings/heirloom.js + src/client/heirloom-ritual.js) → the same card is the cover → a quiet ivory invitation with
// jasmine sprays, a botanical divider between sections and the seal again on the closing.
// Artwork: NYOTLY originals made by the owner (master set kept apart from the web copies in /img/heirloom/).
// Every word is live text from the content; the artwork never carries text.
const A = '/img/heirloom';

export const config = {
  id: 'heirloom-wedding-001',
  name: 'The Heirloom Collection',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',

  catalogue: {
    opening: 'envelope', opens: 'Press the seal, unfold the card', palette: 'sunlit', style: 'Floral',   // finder buckets: a wax-seal opening, ivory, floral
    cover: '/img/designs/heirloom',
    summary: 'Press a gold wax seal with your initials and unfold a sculptural ivory keepsake card painted with jasmine and sage, then step into a quiet, heirloom-style invitation.',
    formats: ['Invitation website'],
    features: ['Folded-paper 3D opening', 'Wax seal with your initials', 'Card that writes itself in', 'Falling jasmine florets', 'Live countdown', 'Meet the couple', 'Wedding celebrations', 'Venue & directions', 'Photo gallery', 'Guest RSVP', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/heirloom-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Manrope:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { ivory: '#F8F1E4', paper: '#FCF8F0', champagne: '#D8C7A6', gold: '#A07E45', sage: '#8E9A78', ink: '#3A3327' }
  },

  opening: {
    type: 'heirloom',
    art: {
      paper: `${A}/paper.webp`, cap: `${A}/cap.webp`, left: `${A}/wing-left.webp`, right: `${A}/wing-right.webp`, seal: `${A}/seal.webp`,
      cornerTop: `${A}/corner-top.webp`, cornerBottom: `${A}/corner-bottom.webp`,
      florets: ['a', 'b', 'c', 'd'].map(k => `${A}/floret-${k}.webp`)
    },
    prompt: 'Tap the seal to open'
  },
  envelope: { seal: '/seal.webp', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },   // unused fallback

  // a botanical divider above sections (positions live in theme.css)
  decor: {
    countdown: [{ src: `${A}/divider.webp`, cls: 'hd-divider' }],
    events: [{ src: `${A}/divider.webp`, cls: 'hd-divider' }],
    gallery: [{ src: `${A}/divider.webp`, cls: 'hd-divider' }],
    rsvp: [{ src: `${A}/divider.webp`, cls: 'hd-divider' }],
    closing: [{ src: `${A}/corner-top.webp`, cls: 'hd-corner hd-corner-t' }, { src: `${A}/corner-bottom.webp`, cls: 'hd-corner hd-corner-b' }]
  },

  music: { mood: 'romantic', volume: .35, fadeInMs: 2500 },
  gallery: { variant: 'grid' },

  sectionOrder: ['cover', 'invite', 'countdown', 'couple', 'story', 'family', 'events', 'venue', 'stay', 'gallery', 'info', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Save the date', couple: 'The couple', story: 'Our story', family: 'With blessings', events: 'The celebrations', venue: 'Where', stay: 'For our guests', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },

  assets: {},

  schema: weddingSchema({ defaults: {
    'cover.heading': 'Together with their families', 'invite.connector': 'weds', 'countdown.title': 'Counting the days', 'countdown.style': 'minimal',
    'couple.title': 'The Bride & Groom', 'story.title': 'Our Story', 'family.title': 'With the blessings of', 'events.title': 'Wedding Celebrations', 'events.layout': 'spotlight', 'events.timer': 'none',
    'venue.title': 'Venue & Directions', 'gallery.title': 'Moments', 'info.title': 'Good to Know', 'rsvp.title': 'Kindly Respond', 'closing.title': 'With Love & Gratitude'
  } }),

  demo: {
    cover: { partnerA: 'Sia', partnerB: 'Vihaan', heading: 'Together with their families', message: 'request the honour of your presence at their wedding', date: '2027-02-20', time: '18:30', city: 'Jaipur, Rajasthan', familyLine: 'With the blessings of the Jha and Mishra families (demo)' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Smt. & Shri Jha and Smt. & Shri Mishra (demo)',
      request: 'request the pleasure of your company at the wedding of their children', connector: 'weds', message: 'Some things are made to be kept. We would love you there as two families become one.' },
    countdown: { show: true, title: 'Counting the days', style: 'minimal' },
    couple: { show: true, title: 'The Bride & Groom', nameA: 'Sia', bioA: 'Keeps every handwritten letter she has ever received (demo).', nameB: 'Vihaan', bioB: 'Makes the best chai in both families (demo).' },
    story: { show: false, title: 'Our Story', intro: '', milestones: [], coupleMessage: '' },
    family: { show: false, title: 'With the blessings of', brideTitle: 'The bride’s family', brideFamily: '', groomTitle: 'The groom’s family', groomFamily: '', message: '' },
    events: { show: true, title: 'Wedding Celebrations', layout: 'spotlight', timer: 'none', items: [
      { name: 'Mehendi', date: '2027-02-18', start: '16:00', end: '', venue: 'Jasmine courtyard (demo)', description: 'Henna, music and fresh flowers.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Sage and ivory' },
      { name: 'Haldi', date: '2027-02-19', start: '10:00', end: '', venue: 'Garden terrace (demo)', description: 'Turmeric and laughter in the morning sun.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Yellow' },
      { name: 'Vivah', date: '2027-02-20', start: '18:30', end: '', venue: 'Garden mandap (demo)', description: 'Pheras at dusk, under strings of jasmine.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Reception', date: '2027-02-21', start: '19:30', end: '', venue: 'Haveli lawns (demo)', description: 'Dinner, toasts and celebration.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Ivory and gold' } ]},
    venue: { show: true, title: 'Venue & Directions', showMap: true, locations: [{ label: 'Wedding', name: 'Garden haveli (demo venue)', address: 'Amer Road, Jaipur, Rajasthan', mapsUrl: '' }], parking: 'Valet parking at the main gate (demo).', note: 'The venue in this demo is illustrative.' },
    stay: { show: false, title: 'Stay & Travel', hotels: [], shuttles: [], contacts: [] },
    gallery: { show: false, title: 'Moments', items: [] },
    info: { show: true, title: 'Good to Know', intro: 'A few details for a perfect celebration.', items: [
      { icon: 'dress', title: 'Dress code', text: 'Soft ivory, sage and gold for the wedding; anything festive for the rest.' },
      { icon: 'weather', title: 'Weather', text: 'Warm days and cool evenings (12–25 °C).' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & Answers', items: [] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Kindly Respond', note: 'Please let us know by 1 February.', deadline: '2027-02-01', allowGuestCount: true, maxGuests: 5, askEvents: true, askDiet: true },
    closing: { show: true, title: 'With Love & Gratitude', monogram: 'S & V', message: 'Thank you for being part of our story.', coupleMessage: 'We can’t wait to celebrate with you.', signature: 'Sia & Vihaan' }
  }
};

export default config;
