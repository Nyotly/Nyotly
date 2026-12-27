import { weddingSchema } from '../../library/wedding.js';
// Template: The Heirloom Collection (heirloom-wedding-001)
// A sculptural keepsake card in ivory folded paper: an arched cap and two asymmetric wings painted with jasmine and sage,
// tied with a champagne silk cord under a gold wax seal pressed with the couple's initials. Tap the seal → the cord falls
// away, the cap folds back, the wings open, the card rises, the seal becomes the crest and the card writes itself in
// (openings/heirloom.js + src/client/heirloom-ritual.js) → the same card is the cover → a quiet ivory invitation with
// jasmine sprays, a botanical divider between sections and the seal again on the closing.
// Artwork: NYOTLY originals made by the owner (master set kept apart from the web copies in /img/heirloom/).
// Every word is live text from the content; the artwork never carries text.

export const config = {
  id: 'heirloom-wedding-001',
  name: 'The Heirloom Collection',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  own: true, since: '2026-12-27T22:28:00Z',

  catalogue: {
    opening: 'envelope', opens: 'Turn a brass key and a walnut box opens', palette: 'jewel', style: 'Floral',
    cover: '/img/designs/heirloom',
    summary: 'Turn the key of a walnut keepsake box. Inside, each part of the wedding has its own compartment: a locket, old letters, a watch, the family album and a map.',
    formats: ['Invitation website'],
    features: ['3D walnut box and brass key', 'Eight compartments to explore', 'Folded card that opens out', 'Locket with your portraits', 'Letters that stack as guests read', 'Pocket watch countdown', 'Family album with photo corners', 'Index cards for each celebration', 'A map that unfolds', 'Wax seal pressed on a yes', 'What to wear guide', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/heirloom-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Gilda+Display&family=Karla:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { walnut: '#2A1E16', velvet: '#3D4A2B', brass: '#C79A4E', paper: '#FBF3E2', oxblood: '#6E211F', ink: '#33281B' }
  },

  opening: { type: 'own', prompt: 'Turn the key', kicker: 'Something kept for you' },
  envelope: { seal: '/seal.webp', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },   // unused fallback

  music: { mood: 'romantic', optIn: true, volume: .35, fadeInMs: 2500 },
  gallery: { variant: 'grid' },

  sectionOrder: ['cover', 'invite', 'couple', 'story', 'countdown', 'family', 'events', 'gallery', 'venue', 'stay', 'info', 'contacts', 'faq', 'custom', 'roots', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Save the date', couple: 'The couple', story: 'Our story', family: 'With blessings', events: 'The celebrations', venue: 'Where', stay: 'For our guests', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },

  assets: {
    'photo-candle': { alt: 'The couple among flowers', w: 1400, h: 933 }, 'photo-courtyard': { alt: 'A walk through the courtyard', w: 1400, h: 933 },
    'photo-laughing': { alt: 'Laughing together', w: 1400, h: 933 }, 'photo-palace': { alt: 'In the palace hall', w: 1400, h: 933 },
    'face-a': { alt: 'The bride', w: 640, h: 842 }, 'face-b': { alt: 'The groom', w: 640, h: 842 }
  },

  schema: weddingSchema({ defaults: {
    'cover.heading': 'Together with their families', 'invite.connector': 'weds', 'countdown.title': 'Counting the days', 'countdown.style': 'minimal',
    'couple.title': 'The Bride & Groom', 'story.title': 'Our Story', 'family.title': 'With the blessings of', 'events.title': 'Wedding Celebrations', 'events.layout': 'spotlight', 'events.timer': 'none',
    'venue.title': 'Venue & Directions', 'gallery.title': 'Moments', 'info.title': 'Good to Know', 'rsvp.title': 'Kindly Respond', 'closing.title': 'With Love & Gratitude'
  } }),

  demo: {
    cover: { partnerA: 'Sia', partnerB: 'Vihaan', heading: 'Together with their families', message: 'request the honour of your presence at their wedding', date: '2027-02-20', time: '18:30', city: 'Jaipur, Rajasthan' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: '', hosts: 'Smt. & Shri Jha and Smt. & Shri Mishra', request: 'request the pleasure of your company at the wedding of their children', connector: 'weds', message: 'Some things are made to be kept.' },
    couple: { show: true, title: 'The two of us', photoA: 'asset:face-a', nameA: 'Sia', bioA: 'She keeps every handwritten letter she has ever received.', workA: 'Paper conservator', hobbiesA: 'Pressed flowers, second-hand books', messageA: 'Write to us. We answer.', photoB: 'asset:face-b', nameB: 'Vihaan', bioB: 'He makes the best chai in both families.', workB: 'Watchmaker', hobbiesB: 'Old clocks, long walks', messageB: 'I will be on time.' },
    story: { show: true, title: 'Old letters', intro: '', milestones: [
      { title: 'The first letter', when: 'Winter 2020', text: 'It was meant for somebody else. Sia read it, corrected the spelling, and sent it back.', photo: '' },
      { title: 'One hundred and twelve more', when: '2021 to 2024', text: 'Between Jaipur and Pune, one a week, in blue ink. The postman was the first to guess.', photo: 'asset:photo-candle' },
      { title: 'The shortest one', when: 'Spring 2026', text: 'Four words from Vihaan. One from Sia.', photo: '' } ], coupleMessage: 'We kept them all in this box. Now it is your turn to open it.' },
    countdown: { show: true, title: 'The day', style: 'minimal' },
    family: { show: true, title: 'The family album', brideTitle: 'The bride’s family', brideFamily: 'Smt. Nandini & Shri Prakash Jha', groomTitle: 'The groom’s family', groomFamily: 'Smt. Lata & Shri Mohan Mishra', message: '', members: [{ name: 'Smt. Vimla Jha', relation: 'Grandmother of the bride', side: 'bride' }, { name: 'Shri Gopal Mishra', relation: 'Grandfather of the groom', side: 'groom' }, { name: 'Aarush', relation: 'Brother of the bride', side: 'bride' }, { name: 'Mira', relation: 'Sister of the groom', side: 'groom' }] },
    events: { show: true, title: 'The celebrations', layout: 'spotlight', timer: 'none', items: [
      { name: 'Mehendi', date: '2027-02-18', start: '16:00', end: '', venue: 'Jasmine courtyard', description: 'Henna, music and fresh flowers.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Sage and ivory' },
      { name: 'Haldi', date: '2027-02-19', start: '10:00', end: '', venue: 'Garden terrace', description: 'Turmeric and laughter in the morning sun.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Yellow' },
      { name: 'Sangeet', date: '2027-02-19', start: '19:30', end: '', venue: 'The old library', description: 'Songs both grandmothers know by heart.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Anything that swirls' },
      { name: 'Vivah', date: '2027-02-20', start: '18:30', end: '', venue: 'Garden mandap', description: 'The pheras at dusk, under strings of jasmine.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Reception', date: '2027-02-21', start: '19:30', end: '', venue: 'Haveli lawns', description: 'Dinner, toasts and a very late last dance.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Ivory and gold' } ]},
    gallery: { show: true, title: 'Loose photographs', items: [{ photo: 'asset:photo-laughing', caption: 'Before the rain' }, { photo: 'asset:photo-palace', caption: 'Looking at the clock' }, { photo: 'asset:photo-courtyard', caption: 'Her favourite walk' }, { photo: 'asset:photo-candle', caption: 'Letter number forty' }] },
    venue: { show: true, title: 'The way there', showMap: true, locations: [{ label: 'The wedding', name: 'The Garden Haveli', address: 'Amer Road, Jaipur, Rajasthan', mapsUrl: '' }], parking: 'Leave your car at the main gate.', valet: true, transport: '', note: '' },
    stay: { show: true, title: 'Stay and travel', hotels: [{ name: 'The Orchard House', address: 'Amer Road, Jaipur', rooms: 'Rooms are held for our guests from 18 to 22 February.', checkIn: '14:00' }], shuttles: [], contacts: [] },
    info: { show: true, title: 'Notes in the margin', intro: '', items: [
      { icon: 'weather', title: 'Weather', text: 'Warm days and cool evenings, 12 to 25 °C.' }, { icon: 'food', title: 'Meals', text: 'Everything is vegetarian. Tell us about allergies in your answer.' }, { icon: 'gift', title: 'Gifts', text: 'A letter would be the best one.' } ]},
    contacts: { show: true, title: 'Ask us anything', items: [{ name: 'Aarush', role: 'Travel and stay', phone: '+91 98765 43210' }] },
    faq: { show: true, title: 'Questions', items: [{ q: 'Can I bring my children?', a: 'Yes, please do. Add them to your count when you answer.' }, { q: 'When should I arrive?', a: 'The afternoon of 18 February, in time for the mehendi.' }] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Your answer', note: 'We will keep this one too. Please write by 1 February.', deadline: '2027-02-01', allowGuestCount: true, maxGuests: 5, askEvents: true, askDiet: true },
    closing: { show: true, title: 'Kept with love', monogram: '', message: 'Thank you for being part of our story.', coupleMessage: '', signature: 'Sia & Vihaan' }
  }
};

export default config;
