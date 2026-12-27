import { weddingSchema } from '../../library/wedding.js';
// Template: Thapa (thapa-haldi-wedding-001) — Wedding, the Haldi. Design studio batch 16, 21 Dec 2026.
// Concept: the haldi morning, played. A white wall and turmeric paste to throw at it (3D relief, scripts/art/haldi3d); bowls of dry colour that burst
// open, a banana leaf, one umbrella for two, bunting, pinwheels, hopscotch, and two handprints that move closer until the guest adds a third.

const A = '/engine/templates/thapa-haldi-wedding-001/assets/';

export const config = {
  id: 'thapa-haldi-wedding-001',
  name: 'Thapa',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  own: true, since: '2026-12-27T23:10:00Z',

  catalogue: {
    opening: 'moment', opens: 'Throw haldi at a white wall', palette: 'sunlit', style: 'Traditional',   // finder buckets; the opening presses haldi handprints
    cover: '/img/designs/thapa-haldi',
    summary: 'Your guests throw the haldi themselves. Bowls of colour burst open, photographs are wiped clean, and every yes leaves a handprint on your wall.',
    formats: ['Invitation website'],
    features: ['Haldi your guests throw', 'Powder bowls that burst into every celebration', 'Your story, as two handprints coming closer', 'Photographs to wipe clean', 'A countdown that sloshes', 'One umbrella for the two of you', 'Pinwheels in the colours to wear', 'Hopscotch to the venue', 'A handprint for every yes', 'Background music'],
    price: 999   // weddings ₹999 (owner, 19 Dec 2026)
  },

  theme: {
    stylesheet: '/engine/templates/thapa-haldi-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Modak&family=Mukta:wght@500;600;700;800&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { lime: '#FBF8EE', haldi: '#F4B41C', kumkum: '#A81E12', leaf: '#2F7231', ink: '#4A2606' }
  },

  live: true,
  opening: { type: 'own', kicker: 'Go on, throw some haldi', prompt: 'Touch the wall', label: 'Invitation: a white wall, waiting for haldi' },
  music: { mood: 'festive', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'events', 'invite', 'couple', 'story', 'gallery', 'family', 'countdown', 'venue', 'stay', 'info', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', couple: 'The couple', story: 'Our story', family: 'With blessings', events: 'The celebrations', venue: 'Where', stay: 'For our guests', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { 'photo-candle': { alt: 'The couple by candlelight', w: 1400, h: 933 }, 'photo-courtyard': { alt: 'In the courtyard', w: 1400, h: 933 }, 'photo-laughing': { alt: 'Laughing together', w: 1400, h: 933 }, 'photo-palace': { alt: 'In the old hall', w: 1400, h: 933 }, motif: A + 'motif.svg', band: A + 'band.svg', toran: A + 'toran.svg' },

  schema: weddingSchema({ defaults: {
    'cover.heading': 'Together with their families', 'invite.connector': 'weds', 'countdown.title': 'Until the haldi', 'countdown.style': 'classic',
    'couple.title': 'The bride & groom', 'story.title': 'Our story', 'family.title': 'With the blessings of', 'events.title': 'The celebrations', 'events.layout': 'spotlight', 'events.timer': 'none',
    'venue.title': 'Where', 'gallery.title': 'Moments', 'info.title': 'Good to know', 'rsvp.title': 'Will you bless us?', 'closing.title': 'With love & gratitude'
  } }),

  demo: {
    cover: { partnerA: 'Rhea', partnerB: 'Ved', heading: 'Together with their families', message: 'are about to get very yellow', date: '2027-02-26', time: '10:00', city: 'Lucknow, Uttar Pradesh', familyLine: 'With the blessings of the Srivastava and Tandon families' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Smt. & Shri Srivastava and Smt. & Shri Tandon',
      request: 'invite you to the haldi and the wedding of their children', connector: 'weds', message: 'The haldi is ground and the wall is freshly painted. Come in yellow, and come prepared to get some on you.' },
    countdown: { show: true, title: 'Until the haldi', style: 'classic' },
    couple: { show: true, title: 'One umbrella, two people', nameA: 'Rhea', bioA: 'Has painted every wall she has ever lived with.', workA: 'Paediatrician', hobbiesA: 'Terrace gardens, old songs', nameB: 'Ved', bioB: 'Keeps a spreadsheet of every chai he has made her.', workB: 'Chartered accountant', hobbiesB: 'Cricket, and that spreadsheet' },
    story: { show: true, title: 'Closer and closer', intro: '', milestones: [
      { title: 'Two ends of a table', when: 'Holi, 2023', text: 'A friend’s terrace in Hazratganj. She threw first. He says it was an accident.', photo: '' },
      { title: 'Two seats apart', when: 'That monsoon', text: 'The same film twice, because neither of them had watched it the first time.', photo: '' },
      { title: 'Side by side', when: '2024 to 2026', text: 'One balcony, one leaking tap, and eleven plants that somehow survived.', photo: '' },
      { title: 'Hand in hand', when: 'Diwali, 2026', text: 'He asked while painting the wall. The print is still there.', photo: '' } ], coupleMessage: 'Now there is only yours to add.' },
    family: { show: true, title: 'Hung out for the day', brideTitle: 'The Srivastavas', brideFamily: 'Smt. Alka & Shri Nitin Srivastava', groomTitle: 'The Tandons', groomFamily: 'Smt. Rekha & Shri Sunil Tandon', message: '', members: [{ name: 'Smt. Sarla', relation: 'Grandmother of the bride', side: 'bride' }, { name: 'Ishaan', relation: 'Brother of the bride', side: 'bride' }, { name: 'Meera', relation: 'Sister of the bride', side: 'bride' }, { name: 'Shri Om', relation: 'Grandfather of the groom', side: 'groom' }, { name: 'Pooja', relation: 'Sister of the groom', side: 'groom' }, { name: 'Karan', relation: 'Brother of the groom', side: 'groom' }] },
    events: { show: true, title: 'Pick a bowl', layout: 'spotlight', timer: 'none', items: [
      { name: 'Haldi', date: '2027-02-26', start: '10:00', end: '', venue: 'The courtyard at home', description: 'Haldi for both of us, handprints on the wall, and a dhol that does not stop.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Yellow, and nothing you love' },
      { name: 'Sangeet', date: '2027-02-26', start: '19:30', end: '', venue: 'The terrace', description: 'Both families, one dance floor.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Festive' },
      { name: 'Vivah', date: '2027-02-27', start: '19:00', end: '', venue: 'The garden lawn', description: 'The pheras at the muhurat, then dinner.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Traditional' } ]},
    venue: { show: true, title: 'Hop over', showMap: true, locations: [{ label: 'Wedding', name: 'A garden lawn by the river', address: 'Gomti Nagar, Lucknow, Uttar Pradesh', mapsUrl: '' }], parking: 'Parking inside the lawn gate.', note: '' },
    stay: { show: false, title: 'Stay & travel', hotels: [], shuttles: [], contacts: [] },
    gallery: { show: true, title: 'Clean us up', items: [{ photo: 'asset:photo-laughing', caption: 'Before the haldi' }, { photo: 'asset:photo-courtyard', caption: 'The courtyard, still clean' }, { photo: 'asset:photo-candle', caption: 'Diwali' }, { photo: 'asset:photo-palace', caption: 'Bara Imambara, in the rain' }] },
    info: { show: true, title: 'Good to know', intro: '', items: [
      { icon: 'dress', title: 'Clothes', text: 'Yellow for the haldi, and nothing you mind staining. A fresh set to change into is a good idea.' },
      { icon: 'weather', title: 'Weather', text: 'Pleasant days and cool evenings. Bring a shawl for the wedding night.' },
      { icon: 'food', title: 'Food', text: 'Vegetarian Awadhi food throughout. Tell us about allergies.' },
      { icon: 'info', title: 'Washing up', text: 'Towels, soap and warm water are by the garden tap.' } ]},
    contacts: { show: true, title: 'Ask us', items: [{ name: 'Ishaan', role: 'Travel and stay', phone: '+91 98765 43210' }] },
    faq: { show: true, title: 'Questions', items: [{ q: 'Will it stain?', a: 'Yes. That is rather the point.' }, { q: 'Can the children join in?', a: 'Please. They have the best aim.' }] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Leave your print', note: 'Please let us know by 15 February.', deadline: '2027-02-15', allowGuestCount: true, maxGuests: 5, askEvents: true, askDiet: true },
    closing: { show: true, title: 'See you at the wall', monogram: 'R & V', message: 'Thank you for being part of our story.', coupleMessage: 'We can’t wait to celebrate with you.', signature: 'Rhea & Ved' }
  }
};

export default config;
