// The look this design had until 2026-12-27T19:05:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { weddingSchema } from '../../../library/wedding.js';
// Template: Royal Mirror Garden (royal-mirror-garden-wedding-001)
// Arched peacock card — tap the lotus seal, the carved doors swing open → layered palace-garden hero (sky, drifting clouds,
// palace wall, cypress arcade, mandap, silk drapes, swinging lanterns, reflecting pool, diyas, falling petals) with the names
// in the sky → invitation on a scroll between two rollers → scratch-to-reveal date → couple, story, celebrations, venue,
// gallery, good to know → RSVP under a marigold toran → closing gate whose doors open onto the thank-you seal.
// Artwork: NYOTLY Design Library · Royal Mirror Garden (design-library/royal-mirror-garden/catalogue.json), versioned -v1.
const L = '/library/royal-mirror-garden';
const W = (path, small = true) => ({ src: `${L}/${path}${small ? '-800' : ''}.webp`, srcset: small ? `${L}/${path}-800.webp 800w, ${L}/${path}.webp 2000w` : null });

export const config = {
  id: 'royal-mirror-garden-wedding-001',
  name: 'Royal Mirror Garden',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',

  catalogue: {
    opening: 'doors', opens: 'Peacock doors swing open', palette: 'pastel', style: 'Royal',
    cover: '/img/designs/royal-mirror-garden',
    summary: 'Break a gold lotus seal, swing open carved peacock doors and step into a pastel palace garden of lanterns, silk drapes and a reflecting pool.',
    formats: ['Invitation website'],
    features: ['Peacock gatefold opening', 'Lotus wax seal', 'Layered palace-garden scene', 'Invitation scroll', 'Scratch-to-reveal date', 'Live countdown', 'Meet the couple', 'Our story', 'Venue & directions', 'Photo gallery', 'Guest RSVP', 'Opening palace gate', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/royal-mirror-garden-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Manrope:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { ivory: '#FBF4E8', champagne: '#E2C690', gold: '#B0843E', blush: '#E9B3B8', sage: '#8FA478', maroon: '#8C2232', ink: '#3B2B2A' }
  },

  opening: {
    type: 'gatefold',
    inside: `${L}/opening/rmg-002-card-inside-v1-800.webp`,
    left: `${L}/opening/rmg-003-flap-left-v1.webp`,
    right: `${L}/opening/rmg-004-flap-right-v1.webp`,
    seal: `${L}/opening/rmg-005-wax-seal-v1.webp`,
    ratio: '985/1650',
    decor: [
      { src: `${L}/florals/rmg-010-corner-01-v1-800.webp`, cls: 'gfd-corner-tl' },
      { src: `${L}/florals/rmg-010-corner-02-v1-800.webp`, cls: 'gfd-corner-br' },
      { src: `${L}/opening/rmg-007-elephant-left-v1-800.webp`, cls: 'gfd-el gfd-el-l' },
      { src: `${L}/opening/rmg-008-elephant-right-v1-800.webp`, cls: 'gfd-el gfd-el-r' }
    ],
    petals: [1, 2, 3, 4, 5, 6].map(n => `${L}/motion/rmg-020-petal-0${n}-v1-128.webp`),
    prompt: 'Tap the seal to open'
  },
  envelope: { seal: '/seal.webp', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },   // unused fallback
  scratchDate: { foil: '/library/ivory-floral-wedding/textures/ivory-gold-foil-v1-800.webp' },

  // artwork layers placed behind sections (positions and motion live in theme.css)
  decor: {
    cover: [
      { ...W('hero/rmg-011-sky-v1'), cls: 'hz-sky', priority: true },
      { ...W('hero/rmg-012-cloud-01-v1'), cls: 'hz-cloud hz-cloud-1' },
      { ...W('hero/rmg-012-cloud-02-v1'), cls: 'hz-cloud hz-cloud-2' },
      { ...W('hero/rmg-013-palace-wall-v1'), cls: 'hz-palace', priority: true },
      { ...W('hero/rmg-014-arches-cypress-v1'), cls: 'hz-arches', priority: true },
      { ...W('hero/rmg-015-mandap-v1'), cls: 'hz-mandap', priority: true },
      { ...W('hero/rmg-017-reflecting-pool-v1'), cls: 'hz-pool' },
      { ...W('hero/rmg-019-diya-01-v1'), cls: 'hz-diya hz-diya-1' },
      { ...W('hero/rmg-019-diya-02-v1'), cls: 'hz-diya hz-diya-2' },
      { ...W('hero/rmg-018-lantern-01-v1', false), cls: 'hz-lantern hz-lantern-1' },
      { ...W('hero/rmg-018-lantern-03-v1', false), cls: 'hz-lantern hz-lantern-2' },
      { ...W('hero/rmg-016-drape-left-v1', false), cls: 'hz-drape hz-drape-l' },
      { ...W('hero/rmg-016-drape-right-v1', false), cls: 'hz-drape hz-drape-r' },
      ...[1, 3, 5, 2, 6, 4].map((n, i) => ({ src: `${L}/motion/rmg-020-petal-0${n}-v1-128.webp`, cls: `hz-petal hz-petal-${i + 1}` }))
    ],
    countdown: [
      { src: `${L}/florals/rmg-010-corner-01-v1-800.webp`, cls: 'dz-corner dz-tl' },
      { src: `${L}/florals/rmg-010-corner-01-v1-800.webp`, cls: 'dz-corner dz-tr' }
    ],
    events: [
      { src: `${L}/hero/rmg-018-lantern-02-v1.webp`, cls: 'dz-lantern dz-lantern-l' },
      { src: `${L}/hero/rmg-018-lantern-02-v1.webp`, cls: 'dz-lantern dz-lantern-r' }
    ],
    rsvp: [
      { src: `${L}/gate/rmg-048-toran-marigold-v1-800.webp`, cls: 'dz-toran' }
    ],
    closing: [
      { src: `${L}/gate/rmg-050-thank-you-seal-v1.webp`, cls: 'dz-ty' },
      { src: `${L}/gate/rmg-046-gate-door-left-v1.webp`, cls: 'dz-door dz-door-l' },
      { src: `${L}/gate/rmg-047-gate-door-right-v1.webp`, cls: 'dz-door dz-door-r' },
      { src: `${L}/gate/rmg-045-gate-arch-opt-d-v1.webp`, cls: 'dz-arch' },
      { src: `${L}/opening/rmg-007-elephant-left-v1-800.webp`, cls: 'dz-el dz-el-l' },
      { src: `${L}/opening/rmg-008-elephant-right-v1-800.webp`, cls: 'dz-el dz-el-r' }
    ]
  },

  music: { mood: 'romantic', volume: .35, fadeInMs: 2500 },
  gallery: { variant: 'grid' },

  sectionOrder: ['cover', 'invite', 'countdown', 'couple', 'story', 'family', 'events', 'venue', 'stay', 'gallery', 'info', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Save the date', couple: 'The couple', story: 'Our story', family: 'With blessings', events: 'The celebrations', venue: 'Where', stay: 'For our guests', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },

  assets: {},

  schema: weddingSchema({ defaults: {
    'cover.heading': 'Together with their families', 'invite.connector': 'weds', 'countdown.title': 'The celebration begins in', 'countdown.style': 'minimal',
    'couple.title': 'The Bride & Groom', 'story.title': 'Our Story', 'family.title': 'With the blessings of', 'events.title': 'Wedding Celebrations', 'events.layout': 'spotlight', 'events.timer': 'none',
    'venue.title': 'Venue & Directions', 'gallery.title': 'Moments', 'info.title': 'Good to Know', 'rsvp.title': 'Kindly Respond', 'closing.title': 'With Love & Gratitude'
  } }),

  demo: {
    cover: { partnerA: 'Aditi', partnerB: 'Raghav', heading: 'Together with their families', message: 'invite you to celebrate their wedding', date: '2027-02-20', time: '19:00', city: 'Udaipur, Rajasthan' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Smt. & Shri Sharma and Smt. & Shri Verma (demo)',
      request: 'request the pleasure of your company at the wedding of their children', connector: 'weds', message: 'In a garden of lanterns and lotus, two families become one. Your blessings would make it complete.' },
    countdown: { show: true, title: 'The celebration begins in', style: 'minimal' },
    couple: { show: true, title: 'The Bride & Groom', nameA: 'Aditi', bioA: 'Architect who sketches every palace she visits (demo).', nameB: 'Raghav', bioB: 'Musician and the family’s best cook (demo).' },
    story: { show: true, title: 'Our Story', intro: 'A chance meeting at a friend’s Sangeet turned into a lifetime of music and laughter.',
      milestones: [{ title: 'First meeting', when: 'Winter 2022', text: 'One dance, one conversation that lasted all night.' }, { title: 'The proposal', when: 'Spring 2026', text: 'Beside a lotus pool, under the lanterns of an old haveli.' }],
      coupleMessage: 'We can’t wait to begin this journey surrounded by the people we love.' },
    family: { show: false, title: 'With the blessings of', brideTitle: 'The bride’s family', brideFamily: '', groomTitle: 'The groom’s family', groomFamily: '', message: '' },
    events: { show: true, title: 'Wedding Celebrations', layout: 'spotlight', timer: 'none', items: [
      { name: 'Mehendi', date: '2027-02-18', start: '16:00', end: '', venue: 'Garden courtyard (demo)', description: 'Henna, music and marigolds.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Shades of green' },
      { name: 'Haldi', date: '2027-02-19', start: '10:00', end: '', venue: 'Poolside lawn (demo)', description: 'Turmeric, laughter and yellow flowers.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Yellow' },
      { name: 'Sangeet', date: '2027-02-19', start: '20:00', end: '', venue: 'Mirror hall (demo)', description: 'Both families on the dance floor.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Indo-western glam' },
      { name: 'Vivah', date: '2027-02-20', start: '19:00', end: '', venue: 'Garden mandap (demo)', description: 'Pheras under the stars.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Reception', date: '2027-02-21', start: '19:30', end: '', venue: 'Palace lawns (demo)', description: 'Dinner, toasts and celebration.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Pastels & gold' } ]},
    venue: { show: true, title: 'Venue & Directions', showMap: true, locations: [{ label: 'Wedding', name: 'Garden palace (demo venue)', address: 'Lake Pichola, Udaipur, Rajasthan', mapsUrl: '' }], parking: 'Valet parking at the main gate (demo).', note: 'The venue in this demo is illustrative.' },
    stay: { show: false, title: 'Stay & Travel', hotels: [], shuttles: [], contacts: [] },
    gallery: { show: false, title: 'Moments', items: [] },
    info: { show: true, title: 'Good to Know', intro: 'A few details for a perfect celebration.', items: [
      { icon: 'dress', title: 'Dress code', text: 'Pastels and gold for the day, jewel tones for the evening.' },
      { icon: 'weather', title: 'Weather', text: 'Pleasant days and cool evenings (12–26 °C).' },
      { icon: 'transport', title: 'Travel', text: 'Udaipur airport is about 25 km away; cabs will be arranged.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & Answers', items: [] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Kindly Respond', note: 'Please let us know by 1 February.', deadline: '2027-02-01', allowGuestCount: true, maxGuests: 5, askEvents: true, askDiet: true },
    closing: { show: true, title: 'With Love & Gratitude', monogram: 'A & R', message: 'Thank you for being part of our story.', coupleMessage: 'We can’t wait to celebrate with you in the garden.', signature: 'Aditi & Raghav' }
  }
};

export default config;
