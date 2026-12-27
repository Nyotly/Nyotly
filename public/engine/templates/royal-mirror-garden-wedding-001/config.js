import { weddingSchema } from '../../library/wedding.js';
// Template: Royal Mirror Garden (royal-mirror-garden-wedding-001)
// Second edition: a day in the palace garden, from rose dawn to lantern night. own.js directs the opening and the page; the parts guests touch come
// from the shared wedding kit (/engine/wedding-kit). The first edition stays in was/ for invitations made before this one.
// Artwork: NYOTLY Design Library · Royal Mirror Garden (design-library/royal-mirror-garden/catalogue.json), versioned -v1.

export const config = {
  id: 'royal-mirror-garden-wedding-001',
  name: 'Royal Mirror Garden',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  own: true, since: '2026-12-27T00:00:00Z',

  catalogue: {
    opening: 'doors', opens: 'Peacock doors swing open', palette: 'pastel', style: 'Royal',
    cover: '/img/designs/royal-mirror-garden',
    summary: 'Break a gold lotus seal, walk through carved peacock doors and spend a day in a palace garden: from a rose dawn to a sky full of lanterns.',
    formats: ['Invitation website'],
    features: ['Walk-through palace doors', 'Lotus wax seal', 'Garden scene with depth', 'Wheel of celebrations', 'Turning cards for couple and family', 'Story book with turning pages', 'Live royal clock', 'Scratch-to-reveal date', 'What to wear guide', 'Illustrated journey map', 'Photo wall', 'Reply in an envelope', 'Lantern night finale', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/royal-mirror-garden-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;1,400&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Manrope:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { ivory: '#FBF4E8', champagne: '#E2C690', gold: '#B0843E', blush: '#E9B3B8', sage: '#8FA478', maroon: '#8C2232', ink: '#3B2B2A' }
  },

  opening: { type: 'own', prompt: 'Tap the seal to open', kicker: 'You are invited by', kickerHi: 'पधारिए' },
  envelope: { seal: '/seal.webp', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },   // unused fallback
  scratchDate: { foil: '/library/ivory-floral-wedding/textures/ivory-gold-foil-v1-800.webp' },

  music: { mood: 'romantic', optIn: true, volume: .35, fadeInMs: 2500 },
  gallery: { variant: 'grid' },

  sectionOrder: ['cover', 'invite', 'couple', 'story', 'family', 'events', 'countdown', 'venue', 'stay', 'gallery', 'info', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Save the date', couple: 'The couple', story: 'Our story', family: 'With blessings', events: 'The celebrations', venue: 'Where', stay: 'For our guests', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },

  assets: {
    evening: { src: '/engine/templates/royal-mirror-garden-wedding-001/assets/evening.webp', alt: 'The couple by the lotus pool' },
    swing: { src: '/engine/templates/royal-mirror-garden-wedding-001/assets/swing.webp', alt: 'The flower swing in the garden' },
    throne: { src: '/engine/templates/royal-mirror-garden-wedding-001/assets/throne.webp', alt: 'The couple on their seat under the mandap' },
    twirl: { src: '/engine/templates/royal-mirror-garden-wedding-001/assets/twirl.webp', alt: 'The bride in a twirl' },
    walk: { src: '/engine/templates/royal-mirror-garden-wedding-001/assets/walk.webp', alt: 'A walk through the palace arches' },
    courtyard: { src: '/engine/templates/royal-mirror-garden-wedding-001/assets/courtyard.webp', alt: 'The courtyard with its fountain' }
  },

  schema: weddingSchema({ defaults: {
    'cover.heading': 'Together with their families', 'invite.connector': 'weds', 'countdown.title': 'The celebration begins in', 'countdown.style': 'minimal',
    'couple.title': 'The bride and groom', 'story.title': 'Our story', 'family.title': 'With the blessings of', 'events.title': 'The celebrations', 'events.layout': 'spotlight', 'events.timer': 'none',
    'venue.title': 'The way to the wedding', 'gallery.title': 'Moments', 'info.title': 'Good to know', 'rsvp.title': 'Will you join us?', 'closing.title': 'With love and gratitude'
  } }),

  demo: {
    cover: { partnerA: 'Aditi', partnerB: 'Raghav', heading: 'Together with their families', message: 'invite you to celebrate their wedding', date: '2027-02-20', time: '19:00', city: 'Udaipur, Rajasthan' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family and friends', hosts: 'Smt. & Shri Sharma and Smt. & Shri Verma',
      request: 'request the pleasure of your company at the wedding of their children', connector: 'weds', message: '' },
    countdown: { show: true, title: 'The celebration begins in', style: 'minimal' },
    couple: { show: true, title: 'The bride and groom', nameA: 'Aditi', bioA: 'An architect who sketches every palace she visits.', workA: 'Architect', hobbiesA: 'Watercolours, old havelis, filter coffee', messageA: 'Come early. The garden is at its best at dusk.',
      nameB: 'Raghav', bioB: 'A musician, and the best cook in the family.', workB: 'Composer', hobbiesB: 'Sitar, cricket, slow Sunday lunches', messageB: 'Bring your dancing shoes.' },
    story: { show: true, title: 'Our story', intro: 'A chance meeting at a friend’s sangeet, and everything after it.',
      milestones: [{ title: 'One dance', when: 'Winter 2022', text: 'One song, and a conversation that lasted until breakfast.', photo: '' }, { title: 'A lake at sunrise', when: 'Monsoon 2024', text: 'Our first trip together. We missed the boat and did not mind.', photo: '' }, { title: 'The question', when: 'Spring 2026', text: 'Beside a lotus pool, under the lanterns of an old haveli.', photo: '' }],
      coupleMessage: 'We can’t wait to begin this with the people we love around us.' },
    family: { show: true, title: 'With the blessings of', brideTitle: 'The bride’s family', brideFamily: 'Smt. Kavita & Shri Mahesh Sharma', groomTitle: 'The groom’s family', groomFamily: 'Smt. Rekha & Shri Suresh Verma', message: '',
      members: [{ name: 'Smt. Savitri Sharma', relation: 'Grandmother of the bride', side: 'bride' }, { name: 'Shri Harish Verma', relation: 'Grandfather of the groom', side: 'groom' }, { name: 'Rohan', relation: 'Brother of the bride', side: 'bride' }, { name: 'Ananya', relation: 'Sister of the groom', side: 'groom' }] },
    events: { show: true, title: 'The celebrations', layout: 'spotlight', timer: 'none', items: [
      { name: 'Mehendi', date: '2027-02-18', start: '16:00', end: '', venue: 'Garden courtyard', description: 'Henna, folk songs and marigolds.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Shades of green' },
      { name: 'Haldi', date: '2027-02-19', start: '10:00', end: '', venue: 'Poolside lawn', description: 'Turmeric, laughter and yellow flowers.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Yellow' },
      { name: 'Sangeet', date: '2027-02-19', start: '20:00', end: '', venue: 'Mirror hall', description: 'Both families on one dance floor.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Indo-western, with some sparkle' },
      { name: 'Baraat', date: '2027-02-20', start: '17:30', end: '', venue: 'The palace gate', description: 'Dhol, a white horse and a very happy groom.', photo: '', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Jaimala', date: '2027-02-20', start: '19:00', end: '', venue: 'Lotus pool', description: 'The garlands are exchanged at sunset.', photo: '', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Pheras', date: '2027-02-20', start: '21:00', end: '', venue: 'Garden mandap', description: 'Seven steps around the fire, under the stars.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Traditional silks' },
      { name: 'Vidaai', date: '2027-02-21', start: '06:30', end: '', venue: 'The palace gate', description: 'A tender goodbye at dawn.', photo: '', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Reception', date: '2027-02-21', start: '19:30', end: '', venue: 'Palace lawns', description: 'Dinner, toasts and one last dance.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Evening wear' } ]},
    venue: { show: true, title: 'The way to the garden', showMap: true, locations: [{ label: 'The wedding', name: 'The Garden Palace', address: 'Lake Pichola, Udaipur, Rajasthan', mapsUrl: '' }], parking: 'Leave your car at the main gate.', valet: true, transport: 'Cars will meet you at the airport and the station. Tell us your arrival time in your reply.', note: '' },
    stay: { show: true, title: 'Stay and travel', hotels: [{ name: 'Lakeside Haveli', address: 'Lake Pichola, Udaipur', rooms: 'Rooms are held for our guests from 18 to 21 February.', checkIn: '14:00' }], shuttles: [], contacts: [] },
    gallery: { show: true, title: 'Moments', items: [{ photo: 'asset:evening', caption: 'By the lotus pool', album: 'Us' }, { photo: 'asset:swing', caption: 'The flower swing', album: 'The garden' }, { photo: 'asset:throne', caption: 'Under the mandap', album: 'Us' }, { photo: 'asset:twirl', caption: 'One twirl', album: 'Us' }, { photo: 'asset:walk', caption: 'Through the arches', album: 'Us' }, { photo: 'asset:courtyard', caption: 'The courtyard', album: 'The garden' }] },
    info: { show: true, title: 'Good to know', intro: 'A few things that make the days easier.', items: [
      { icon: 'weather', title: 'Cool evenings', text: 'Days are pleasant and evenings drop to about 12 °C, so bring a shawl.' },
      { icon: 'food', title: 'Meals', text: 'Every meal is vegetarian. Tell us about allergies in your reply.' },
      { icon: 'gift', title: 'Gifts', text: 'Your blessings are the only gift we hope for.' },
      { icon: 'camera', title: 'Photographs', text: 'Please keep phones away during the pheras. Everywhere else, click away.' } ]},
    contacts: { show: true, title: 'Need a hand?', items: [{ name: 'Rohan', role: 'Travel and stay', phone: '+91 98765 43210' }] },
    faq: { show: true, title: 'Questions guests ask', items: [{ q: 'Can I bring my children?', a: 'Yes, please do. Add them to your count when you reply.' }, { q: 'When should I arrive?', a: 'The afternoon of 18 February, in time for the mehendi.' }, { q: 'Is the venue easy for elders?', a: 'Yes. There are ramps from the gate to the lawns, and a car can drive up to the mandap.' }] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Will you join us?', note: 'Tell us who is coming, and what you love to eat.', deadline: '2027-02-01', allowGuestCount: true, maxGuests: 5, askEvents: true, askDiet: true },
    closing: { show: true, title: 'Until the lanterns rise', monogram: 'A & R', message: 'Thank you for being part of our story.', coupleMessage: 'We can’t wait to celebrate with you in the garden.', signature: 'Aditi & Raghav' }
  }
};

export default config;
