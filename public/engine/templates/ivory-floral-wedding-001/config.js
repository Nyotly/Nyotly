import { weddingSchema } from '../../library/wedding.js';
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
  own: true, since: '2026-12-27T21:19:00Z',

  catalogue: {
    opening: 'envelope', opens: 'Untie a satin bow on an ivory envelope', palette: 'sunlit', style: 'Royal',
    cover: '/img/designs/ivory-floral',
    summary: 'Untie a satin bow, unfold an embossed ivory envelope, and watch one 3D rose open between two names as you scroll into the wedding.',
    formats: ['Invitation website'],
    features: ['Satin bow guests untie', 'Embossed envelope with four flaps', '3D rose that opens as guests scroll', 'Invitation in a flowered arch', 'Rub-the-gold date and live countdown', 'Portraits that drift as you read', 'Deck of celebration cards to slide', 'What to wear guide', 'Magazine photo gallery', 'Illustrated route map', 'Reply in an envelope', 'A last rose that drops its petals', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/ivory-floral-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Italiana&family=Figtree:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { ivory: '#F8F3E9', white: '#FFFDF8', satin: '#D7B48A', gold: '#9A7234', leaf: '#66744F', ink: '#33301F' }
  },

  opening: { type: 'own', prompt: 'Pull the ribbon to open' },
  envelope: { seal: '/seal.webp', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },   // unused fallback
  scratchDate: { foil: `${L}/textures/ivory-gold-foil-v1-800.webp` },

  music: { mood: 'romantic', optIn: true, volume: .35, fadeInMs: 2500 },
  gallery: { variant: 'grid' },

  sectionOrder: ['cover', 'invite', 'countdown', 'couple', 'events', 'story', 'family', 'gallery', 'venue', 'stay', 'info', 'contacts', 'faq', 'custom', 'roots', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Save the date', couple: 'The couple', story: 'Our story', family: 'With blessings', events: 'The celebrations', venue: 'Where', stay: 'For our guests', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },

  assets: {
    couple: { alt: 'Bride and groom seated under a floral arch with lanterns', w: 852, h: 1846 },
    'ev-mehendi': { alt: 'Gold mehendi hands', w: 488, h: 366 },
    'ev-haldi': { alt: 'Gold haldi bowl', w: 487, h: 365 },
    'ev-sangeet': { alt: 'Gold dholak with music notes', w: 475, h: 356 },
    'ev-baraat': { alt: 'Gold baraat horse with umbrella', w: 488, h: 366 },
    'ev-vivah': { alt: 'Gold mandap with sacred fire', w: 484, h: 363 },
    'ev-dinner': { alt: 'Gold dinner cloche', w: 484, h: 363 },
    'ev-reception': { alt: 'Gold champagne toast', w: 483, h: 362 },
    'photo-laughing': { alt: 'Laughing together under the garlands', w: 1400, h: 933 },
    'photo-courtyard': { alt: 'A walk through the courtyard', w: 1400, h: 933 },
    'photo-candle': { alt: 'The couple among white flowers', w: 1400, h: 933 },
    'photo-arches': { alt: 'The couple in the palace arches', w: 1400, h: 933 },
    'photo-us': { alt: 'The couple close together', w: 1100, h: 1375 }
  },

  schema: weddingSchema({ defaults: {
    'cover.heading': 'Together with their families', 'invite.connector': 'weds', 'countdown.title': 'The celebration begins in', 'countdown.style': 'minimal',
    'couple.title': 'The Bride & Groom', 'story.title': 'Our Story', 'family.title': 'With the blessings of', 'events.title': 'Wedding Celebrations', 'events.layout': 'spotlight', 'events.timer': 'none',
    'venue.title': 'Venue & Directions', 'gallery.title': 'Moments', 'info.title': 'Good to Know', 'rsvp.title': 'Kindly Respond', 'closing.title': 'With Love & Gratitude'
  } }),

  demo: {
    cover: { partnerA: 'Janaki', partnerB: 'Amit', heading: 'Together with their families', message: 'are getting married', date: '2027-02-20', time: '19:00', city: 'Udaipur, Rajasthan' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: '', hosts: 'Smt. & Shri Sharma and Smt. & Shri Verma', request: 'invite you to the wedding of their children', connector: 'and', message: '' },
    countdown: { show: true, title: 'Save the date', style: 'minimal' },
    couple: { show: true, title: 'The two of us', nameA: 'Janaki', bioA: 'An architect who sketches every place she loves.', workA: 'Architect', hobbiesA: 'Watercolours and long walks', messageA: 'Come for the flowers, stay for the dancing.', nameB: 'Amit', bioB: 'A musician, and the best cook in the family.', workB: 'Composer', hobbiesB: 'Sitar and slow Sunday lunches', messageB: 'I will save you a plate.' },
    events: { show: true, title: 'Four days', layout: 'spotlight', timer: 'none', items: [
      { name: 'Mehendi', date: '2027-02-18', start: '16:00', end: '', venue: 'Garden courtyard', description: 'Henna, music and marigolds.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Shades of green' },
      { name: 'Haldi', date: '2027-02-19', start: '10:00', end: '', venue: 'Poolside lawn', description: 'Turmeric, laughter and yellow flowers.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Yellow' },
      { name: 'Sangeet', date: '2027-02-19', start: '20:00', end: '', venue: 'The long hall', description: 'Both families on the dance floor.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Indo-western' },
      { name: 'Baraat', date: '2027-02-20', start: '18:00', end: '', venue: 'The main gate', description: 'The groom arrives with music and dance.', photo: '', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Vivah', date: '2027-02-20', start: '19:00', end: '', venue: 'Lakeside mandap', description: 'The pheras, under the stars.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Reception', date: '2027-02-21', start: '19:30', end: '', venue: 'The long hall', description: 'Dinner, toasts and one last dance.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Evening wear' } ]},
    story: { show: true, title: 'How it began', intro: '', milestones: [
      { title: 'One dance', when: 'Winter 2022', text: 'A friend’s sangeet, and a conversation that lasted all night.', photo: '' },
      { title: 'A hundred letters', when: 'Monsoon 2024', text: 'He was away for a year. She kept every one of them.', photo: 'asset:photo-candle' },
      { title: 'Yes', when: 'Spring 2026', text: 'Under the lanterns of an old haveli in Udaipur.', photo: '' } ], coupleMessage: 'We cannot wait to begin, with all of you around us.' },
    family: { show: true, title: 'Our families', brideTitle: 'The bride’s family', brideFamily: 'Smt. Kavita & Shri Mahesh Sharma', groomTitle: 'The groom’s family', groomFamily: 'Smt. Rekha & Shri Suresh Verma', message: '',
      members: [{ name: 'Smt. Savitri Sharma', relation: 'Grandmother of the bride', side: 'bride' }, { name: 'Shri Harish Verma', relation: 'Grandfather of the groom', side: 'groom' }, { name: 'Rohan', relation: 'Brother of the bride', side: 'bride' }, { name: 'Ananya', relation: 'Sister of the groom', side: 'groom' }] },
    gallery: { show: true, title: 'Us, lately', items: [{ photo: 'asset:photo-laughing', caption: 'She told the joke first' }, { photo: 'asset:photo-us', caption: 'Almost home' }, { photo: 'asset:photo-courtyard', caption: 'The long way round' }, { photo: 'asset:photo-arches', caption: 'Looking for the band' }, { photo: 'asset:photo-candle', caption: 'After dinner' }] },
    venue: { show: true, title: 'Getting there', showMap: true, locations: [{ label: 'The wedding', name: 'The Lakeside Palace', address: 'Lake Pichola, Udaipur, Rajasthan', mapsUrl: '' }], parking: 'Leave your car at the main gate.', valet: true, transport: 'Cars will meet you at the airport, about 25 km away.', note: '' },
    stay: { show: true, title: 'Stay and travel', hotels: [{ name: 'The Garden House', address: 'Lake Pichola, Udaipur', rooms: 'Rooms are held for our guests from 18 to 22 February.', checkIn: '14:00' }], shuttles: [], contacts: [] },
    info: { show: true, title: 'Good to know', intro: '', items: [
      { icon: 'weather', title: 'Weather', text: 'Pleasant days and cool evenings, 12 to 26 °C. Bring a shawl.' }, { icon: 'food', title: 'Food', text: 'Every meal is vegetarian. Tell us about allergies in your reply.' }, { icon: 'gift', title: 'Gifts', text: 'Your blessings are the only gift we hope for.' } ]},
    contacts: { show: true, title: 'Ask us', items: [{ name: 'Rohan', role: 'Travel and stay', phone: '+91 98765 43210' }] },
    faq: { show: true, title: 'Questions', items: [{ q: 'Can I bring my children?', a: 'Yes, please do. Add them to your count when you reply.' }, { q: 'When should I arrive?', a: 'The afternoon of 18 February, in time for the mehendi.' }] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Will you come?', note: 'A line from you by 1 February would help.', deadline: '2027-02-01', allowGuestCount: true, maxGuests: 5, askEvents: true, askDiet: true },
    closing: { show: true, title: 'With all our love', monogram: '', message: 'Thank you for being part of our story.', coupleMessage: '', signature: 'Janaki & Amit' }
  }
};

export default config;
