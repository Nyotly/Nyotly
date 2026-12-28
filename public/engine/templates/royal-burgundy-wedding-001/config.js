import { weddingSchema } from '../../library/wedding.js';
import { countdownStyle, eventDesignFields, eventLayoutFields, sections as shared } from '../../fields.js';

// Template: Royal Burgundy Wedding (royal-burgundy-wedding-001)
// Everything visual or structural about this design lives here or in theme.css.
// Customer content is NOT stored here — only the demo sample shown in previews.

const ev = [
  { key: 'name', label: 'Function name', type: 'text', max: 60, required: true, placeholder: 'e.g. Sangeet' },
  { key: 'date', label: 'Date', type: 'date', required: true },
  { key: 'start', label: 'Start time', type: 'time', required: true },
  { key: 'end', label: 'End time (optional)', type: 'time' },
  { key: 'venue', label: 'Venue', type: 'text', max: 120 },
  { key: 'description', label: 'Description', type: 'textarea', max: 300 },
  { key: 'photo', label: 'Photo (optional)', type: 'image' },
  ...eventDesignFields
];

export const config = {
  id: 'royal-burgundy-wedding-001',
  name: 'Royal Burgundy',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',

  layout: 'classic',
  own: true, since: '2026-12-28T03:45:00Z',

  catalogue: {
    opening: 'doors', opens: 'Velvet doors open on a palace by candlelight', palette: 'jewel', style: 'Royal',
    cover: '/img/designs/royal-wedding',
    summary: 'Break the gold seal on a pair of velvet doors and walk through a palace by candlelight: a burgundy hall, a plum salon, a gold ballroom, and a terrace over a moonlit lake.',
    formats: ['Invitation website'],
    features: ['Six 3D palace rooms guests walk through', 'Velvet doors and gold seal', 'Letter that rises from its envelope', 'Bride and groom who meet as guests scroll', 'Portraits lit on the wall', 'A candle to light for each celebration', 'What to wear guide', 'Photo gallery in gilt frames', 'Illustrated route map', 'Place card that writes the guest’s name', 'Countdown and scratch-to-reveal date', 'Fireworks over the lake', 'Background music'],
    price: 999 // set when pricing is approved
  },

  theme: {
    stylesheet: '/engine/templates/royal-burgundy-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Bodoni+Moda:opsz,wght@6..96,400;6..96,500&family=Hanken+Grotesk:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { burgundy: '#5C1029', plum: '#3A1540', gold: '#C79A4E', goldLight: '#F3D798', ivory: '#FBF1DE', night: '#141536' }
  },

  opening: { type: 'own', prompt: 'Tap the seal to open', kicker: 'You are invited by' },
  envelope: { seal: '/seal.webp', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },   // unused fallback

  // Background music (engine standard): silent until the guest asks for it.
  music: { mood: 'romantic', optIn: true, volume: .35, fadeInMs: 2500 },
  gallery: { variant: 'grid' },

  // Order of sections on the invitation page. Cover is always first and always shown.
  sectionOrder: ['cover', 'invite', 'couple', 'story', 'family', 'events', 'gallery', 'venue', 'stay', 'info', 'faq', 'contacts', 'custom', 'roots', 'rsvp', 'countdown', 'closing'],
  eventsLayout: 'spotlight', countdownStyle: 'minimal',
  eyebrows: { countdown: 'Save the date', events: 'The celebrations', couple: 'The couple', venue: 'Where we celebrate', gallery: 'Moments', info: 'For our guests', family: 'With love', contacts: 'Need anything?', faq: 'Good to know', rsvp: 'RSVP' },

  // Built-in artwork customers may use (served from ./assets/<name>.webp and <name>-800.webp).
  assets: {
    'portrait-a': { alt: 'Illustrated portrait of the groom (demo)', w: 800, h: 1000 },
    'portrait-b': { alt: 'Illustrated portrait of the bride (demo)', w: 800, h: 1000 },
    'venue-palace': { alt: 'Illustration of a palace courtyard at dusk', w: 1600, h: 1067 },
    'gallery-1': { alt: 'Marigold garlands and brass lamps', w: 1600, h: 2000 },
    'gallery-2': { alt: 'Two gold rings on burgundy velvet', w: 1600, h: 1600 },
    'gallery-3': { alt: 'Lotus pond at golden hour', w: 1600, h: 1067 },
    'gallery-4': { alt: 'Carved jharokha window with lanterns', w: 1600, h: 2000 },
    'gallery-5': { alt: 'A row of glowing diyas', w: 1600, h: 1067 },
    'gallery-6': { alt: 'Rose petals in gold light', w: 1600, h: 1600 },
    'photo-candlelight': { alt: 'The couple by candlelight', w: 1400, h: 933 },
    'photo-courtyard': { alt: 'A walk under falling petals', w: 1400, h: 933 },
    'photo-laughing': { alt: 'Laughing together under the garlands', w: 1400, h: 933 },
    'photo-palace': { alt: 'The couple in the palace hall', w: 1400, h: 933 }
  },

  // Content fields come from the shared Wedding library; this design only sets its default headings.
  schema: weddingSchema({ defaults: {"cover.heading": "Together with their families", "invite.connector": "weds", "countdown.title": "The celebration begins in", "countdown.style": "minimal", "events.title": "Schedule of events", "events.layout": "spotlight", "events.timer": "none", "venue.title": "The venue", "gallery.title": "Our moments", "couple.title": "About the bride & groom", "info.title": "Good to know", "family.title": "With the blessings of", "family.brideTitle": "Bride's family", "family.groomTitle": "Groom's family", "contacts.title": "For any help", "faq.title": "Questions & answers", "rsvp.title": "Kindly respond", "rsvp.allowGuestCount": true, "rsvp.maxGuests": 5, "closing.title": "We hope to see you there", "music.enabled": true, "music.track": "auto"} }),

  // Fictional sample. Shown in previews and the public demo; always labelled as a demo.
  demo: {
    cover: { partnerA: 'Ishita', partnerB: 'Aarav', heading: 'Together with their families', message: 'invite you to an evening at the palace', date: '2027-02-20', time: '19:00', city: 'Jaipur, Rajasthan' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: '', hosts: 'Mrs. & Mr. Sharma and Mrs. & Mr. Mehta', request: 'request the pleasure of your company at the wedding celebrations of their children', connector: 'weds', message: '' },
    couple: { show: true, title: 'The bride and groom', nameA: 'Ishita', bioA: 'A Kathak dancer who has never missed a sunrise.', workA: 'Dancer and teacher', hobbiesA: 'Rehearsals, chai, rainy afternoons', messageA: 'Wear shoes you can dance in.',
      nameB: 'Aarav', bioB: 'An architect from Jaipur who loves old havelis and older songs.', workB: 'Architect', hobbiesB: 'Ghazals, chess, long drives', messageB: 'Save me one dance.' },
    story: { show: true, title: 'Our story', intro: 'Five years, two cities and many cups of chai.', milestones: [
      { title: 'The last diya', when: 'Diwali 2021', text: 'We met at a friend’s party and talked until the last diya burnt out.', photo: 'asset:photo-candlelight' },
      { title: 'Two cities', when: 'Monsoon 2023', text: 'One moved, one stayed. We learnt every train on the timetable.', photo: 'asset:photo-courtyard' },
      { title: 'The question', when: 'Winter 2025', text: 'It was meant to be a surprise. She had already bought the bangles.', photo: 'asset:photo-laughing' } ], coupleMessage: 'We are ready for forever, and we would love you to be there.' },
    family: { show: true, blessing: '', title: 'With the blessings of', brideTitle: 'The bride’s family', brideFamily: 'Smt. Meena & Shri Rajesh Sharma', groomTitle: 'The groom’s family', groomFamily: 'Smt. Sunita & Shri Anil Mehta', message: '',
      members: [{ name: 'Shri Mohan Mehta', relation: 'Grandfather of the groom', side: 'groom' }, { name: 'Smt. Kamla Sharma', relation: 'Grandmother of the bride', side: 'bride' }, { name: 'Rohit', relation: 'Brother of the bride', side: 'bride' }, { name: 'Kavya', relation: 'Sister of the groom', side: 'groom' }] },
    events: { show: true, title: 'The celebrations', layout: 'spotlight', timer: 'none', items: [
      { name: 'Mehendi', date: '2027-02-19', start: '16:00', end: '', venue: 'Zenana courtyard', description: 'An afternoon of henna, folk songs and marigolds.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Shades of green' },
      { name: 'Sangeet', date: '2027-02-19', start: '20:00', end: '', venue: 'The gold ballroom', description: 'Both families, one dance floor.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Indo-western, with some sparkle' },
      { name: 'Baraat', date: '2027-02-20', start: '17:00', end: '', venue: 'The palace gate', description: 'Dhol, a white horse and a very happy groom.', photo: '', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Pheras', date: '2027-02-20', start: '19:00', end: '', venue: 'The inner courtyard', description: 'Seven steps around the fire.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Traditional silks' },
      { name: 'Reception', date: '2027-02-21', start: '20:00', end: '', venue: 'The gold ballroom', description: 'Dinner, toasts and one last dance.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Evening wear' } ]},
    gallery: { show: true, title: 'Moments', items: [{ photo: 'asset:photo-palace', caption: 'In the great hall' }, { photo: 'asset:photo-candlelight', caption: 'By candlelight' }, { photo: 'asset:photo-courtyard', caption: 'Petals in the courtyard' }, { photo: 'asset:photo-laughing', caption: 'Under the garlands' }] },
    venue: { show: true, title: 'The way to the palace', showMap: true, locations: [{ label: 'The wedding', name: 'The Lake Palace', address: 'Amer Road, Jaipur, Rajasthan', mapsUrl: '' }], parking: 'Drive up to the main steps.', valet: true, transport: 'Cars will meet you at the airport and the station. Add your arrival time to your reply.', note: '' },
    stay: { show: true, title: 'Stay and travel', hotels: [{ name: 'The Garden Wing', address: 'Amer Road, Jaipur', rooms: 'Rooms are held for our guests from 19 to 22 February.', checkIn: '14:00' }], shuttles: [], contacts: [] },
    info: { show: true, title: 'Good to know', intro: '', items: [
      { icon: 'weather', title: 'Cool evenings', text: 'It drops to about 12 °C after dark, so bring a shawl.' }, { icon: 'food', title: 'Dinner', text: 'Every meal is vegetarian. Tell us about allergies in your reply.' }, { icon: 'gift', title: 'Gifts', text: 'Your blessings are the only gift we hope for.' }, { icon: 'camera', title: 'Photographs', text: 'Please keep phones away during the pheras.' } ]},
    faq: { show: true, title: 'Questions guests ask', items: [{ q: 'Can I bring my children?', a: 'Yes, please do. Add them to your count when you reply.' }, { q: 'Is the palace easy for elders?', a: 'Yes. There is a lift to the ballroom, and cars can drive up to the steps.' }] },
    contacts: { show: true, title: 'For any help', items: [{ name: 'Rohit', role: 'Travel and stay', phone: '+91 98765 43210', whatsapp: true }] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Will you join us?', note: 'We are writing the place cards.', deadline: '2027-02-05', allowGuestCount: true, maxGuests: 5, askEvents: true, askDiet: true },
    countdown: { show: true, title: 'Until the doors open', style: 'minimal' },
    closing: { show: true, title: 'See you at the palace', message: 'Thank you for being part of our story.', signature: 'Ishita & Aarav' }
  }
};

export default config;
