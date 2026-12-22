import { weddingSchema } from '../../library/wedding.js';
// Template: Mohar (mohar-wedding-001) — Wedding, a letter on handmade paper and a book of watercolours. Built 22 Dec 2026
// from the owner's reference video (a sealed-envelope wedding site), as an original, finished Nyotly design.
// Concept: the invitation arrives as a letter. A deckled cotton-paper envelope is tied with red silk thread and closed
// with a vermilion wax seal (a lotus pressed into the wax). Tap the seal: it cracks in two and falls with the thread,
// the flap lifts towards you showing its lehariya lining, the card rises out of the envelope and the couple's names are
// written on it. Below, the page reads like a sketchbook of watercolours on warm paper: a painted mandap under marigold
// strings on the cover, garlands that swing in above the parts, a save-the-date sealed with a paper band that the guest
// tears open, a painted still life for each function, a dress code drawn as a rack of outfits that take each function's
// colours, and the RSVP reply sealed into a little red envelope once it is sent.
// Artwork: original, painted by scripts/art/mohar_paint.py (envelope, thread, card, mandap, functions, garland); the wax seal,
// paper fibres, bead strings and petals by scripts/art/mohar_real.py (the seal from Amit's own Heirloom master set, recoloured).

const A = '/engine/templates/mohar-wedding-001/assets/';
const G = { cls: 'mh-garland', src: A + 'garland-800.webp', srcset: `${A}garland-800.webp 800w, ${A}garland.webp 1200w`, sizes: '(min-width: 700px) 640px, 100vw' };

export const config = {
  id: 'mohar-wedding-001',
  name: 'Mohar',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',

  catalogue: {
    opening: 'envelope', opens: 'A wax seal cracks open', palette: 'light', style: 'Elegant',   // finder buckets; the opening breaks a wax seal on a paper envelope
    cover: '/img/designs/mohar-wedding',
    summary: 'A letter on handmade paper: break the wax seal, the card rises with your names, and a book of watercolours opens with the date to tear open and a dress code for every function.',
    formats: ['Invitation website'],
    features: ['Wax-seal envelope opening', 'Watercolour mandap and function paintings', 'Tear-open save the date', 'Dress code for each function', 'Garlands that swing in', 'Countdown', 'Meet the couple', 'Wedding celebrations', 'Venue with Google Maps', 'RSVP sealed in an envelope', 'Background music'],
    price: 999   // weddings ₹999 (owner, 19 Dec 2026)
  },

  theme: {
    stylesheet: '/engine/templates/mohar-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Bellefair&family=Mrs+Saint+Delafield&family=Albert+Sans:wght@400;500;600&family=Martel:wght@400;600&display=swap',
    palette: { paper: '#FBF6EE', vermilion: '#B3122B', gold: '#C9973A', marigold: '#EF8F1E', leaf: '#6E9A48', ink: '#3A1A22' }
  },

  opening: {
    type: 'mohar',
    back: A + 'env-back.svg', card: A + 'card.webp', pocket: A + 'env-pocket.webp', flap: A + 'env-flap.webp', flapIn: A + 'env-flapin.webp',
    thread: A + 'thread.svg', sealL: A + 'seal-l.webp', sealR: A + 'seal-r.webp',
    note: 'for you, with love', kicker: 'A letter for you', kickerHi: '॥ शुभ विवाह ॥', cardKick: 'The wedding of', joiner: 'weds',
    prompt: 'Tap the seal to open',
    label: 'Invitation: a letter sealed with wax'
  },
  music: { mood: 'romantic', volume: .35, fadeInMs: 2500 },

  sectionOrder: ['cover', 'invite', 'countdown', 'couple', 'story', 'family', 'events', 'venue', 'stay', 'gallery', 'info', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting down to', couple: 'The couple', story: 'Our story', family: 'With blessings', events: 'The celebrations', venue: 'Where', stay: 'For our guests', gallery: 'Moments to treasure', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'Kindly reply' },
  assets: {
    seal: A + 'seal.webp', band: A + 'band.svg', edge: A + 'edge.svg',
    hero: { alt: 'A watercolour mandap under strings of marigolds', w: 1000, h: 1150 },
    'ev-haldi': { alt: 'A brass urli of turmeric with marigolds', w: 800, h: 600 },
    'ev-mehendi': { alt: 'Henna cones, a bowl of henna and bangles', w: 800, h: 600 },
    'ev-sangeet': { alt: 'A dholak with marigolds and dandiya sticks', w: 800, h: 600 },
    'ev-phere': { alt: 'The sacred fire and a kalash', w: 800, h: 600 },
    'ev-reception': { alt: 'Brass lanterns and roses under strings of lights', w: 800, h: 600 }
  },
  decor: {
    cover: [{ cls: 'mh-hero', src: A + 'hero-800.webp', srcset: `${A}hero-800.webp 800w, ${A}hero.webp 1000w`, sizes: '(min-width: 700px) 600px, 100vw', priority: true }],
    countdown: [G], events: [G], rsvp: [G]
  },

  schema: weddingSchema({ defaults: {
    'cover.heading': 'The wedding of', 'invite.connector': 'weds', 'countdown.title': 'our special day', 'countdown.style': 'classic',
    'couple.title': 'Two souls, one journey', 'story.title': 'Our story', 'family.title': 'With the blessings of', 'events.title': 'The celebrations', 'events.layout': 'spotlight', 'events.timer': 'none',
    'venue.title': 'Where', 'gallery.title': 'Moments to treasure', 'info.title': 'Good to know', 'rsvp.title': 'Will you join us?', 'closing.title': 'With love, and a seal on it'
  } }),

  demo: {
    cover: { partnerA: 'Aarohi', partnerB: 'Vivaan', heading: 'The wedding of', message: 'invite you to celebrate their wedding', date: '2027-02-14', time: '19:30', city: 'Udaipur, Rajasthan', familyLine: 'With the blessings of the Mehta and Rathore families (demo)' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'The Mehta and Rathore families (demo)',
      request: 'request the pleasure of your company at the wedding of their children', connector: 'weds', message: 'Two families, three days and one very long guest list. Come for the haldi, stay for the sangeet, and be with us when we take the seven steps.' },
    countdown: { show: true, title: 'our special day', style: 'classic' },
    couple: { show: true, title: 'Two souls, one journey', nameA: 'Aarohi', bioA: 'Architect, draws on every napkin, including the one Vivaan proposed on (demo).', nameB: 'Vivaan', bioB: 'Chef, has already planned the wedding menu twice (demo).' },
    story: { show: false, title: 'Our story', intro: '', milestones: [], coupleMessage: '' },
    family: { show: false, title: 'With the blessings of', brideTitle: 'The bride’s family', brideFamily: '', groomTitle: 'The groom’s family', groomFamily: '', message: '' },
    events: { show: true, title: 'The celebrations', layout: 'spotlight', timer: 'none', items: [
      { name: 'Haldi', date: '2027-02-13', start: '10:00', end: '', venue: 'The courtyard (demo)', description: 'Turmeric, marigolds and a lot of laughter. Wear something you don’t mind getting yellow.', photo: 'asset:ev-haldi', style: 'classic', tone: 'auto', dressCode: 'Yellow & white' },
      { name: 'Mehendi', date: '2027-02-13', start: '16:00', end: '', venue: 'The garden pavilion (demo)', description: 'Henna, folk songs and chai as the sun goes down over the lake.', photo: 'asset:ev-mehendi', style: 'classic', tone: 'auto', dressCode: 'Greens & pastels' },
      { name: 'Sangeet', date: '2027-02-13', start: '20:00', end: '', venue: 'The lawn by the lake (demo)', description: 'Both families on one stage. Rehearsals are already serious.', photo: 'asset:ev-sangeet', style: 'classic', tone: 'auto', dressCode: 'Pink & gold' },
      { name: 'Pheras', date: '2027-02-14', start: '19:30', end: '', venue: 'The mandap by the lake (demo)', description: 'The seven steps around the sacred fire, under the stars.', photo: 'asset:ev-phere', style: 'classic', tone: 'auto', dressCode: 'Traditional, reds & ivory' },
      { name: 'Reception', date: '2027-02-15', start: '20:00', end: '', venue: 'The palace terrace (demo)', description: 'Dinner, music and a long night of dancing.', photo: 'asset:ev-reception', style: 'classic', tone: 'auto', dressCode: 'Evening, navy & gold' } ]},
    venue: { show: true, title: 'Where', showMap: true, locations: [{ label: 'Wedding', name: 'A lakeside palace (demo venue)', address: 'Udaipur, Rajasthan', mapsUrl: '' }], parking: 'Valet at the main gate (demo).', note: 'The venue in this demo is illustrative.' },
    stay: { show: false, title: 'Stay & travel', hotels: [], shuttles: [], contacts: [] },
    gallery: { show: false, title: 'Moments to treasure', items: [] },
    info: { show: true, title: 'Good to know', intro: 'A few details for the three days.', items: [
      { icon: 'dress', title: 'Dress code', text: 'Each function has its colours; see the rack above.' },
      { icon: 'weather', title: 'Weather', text: 'Warm February days, cool evenings by the lake; bring a shawl.' },
      { icon: 'food', title: 'Food', text: 'Rajasthani and continental, vegetarian throughout.' },
      { icon: 'transport', title: 'Getting there', text: 'Udaipur airport is 30 minutes away; we will share car details.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Will you join us?', note: 'Please reply by 31 January. Your answer will be sealed and sent to us.', deadline: '2027-01-31', allowGuestCount: true, maxGuests: 5, askEvents: true, askDiet: true },
    closing: { show: true, title: 'With love, and a seal on it', monogram: 'A & V', message: 'Thank you for being part of our story.', coupleMessage: 'We cannot wait to see you there.', signature: 'Aarohi & Vivaan' }
  }
};

export default config;
