import { weddingSchema } from '../../library/wedding.js';
// Template: Rangmanch (velvet-stage-wedding-001)
// Glitter & curtain opening: the guest wipes away red glitter, velvet curtains part, spotlights find the
// couple's names written on stage. Then a classic one-page invitation in velvet, gold and ivory.
// All artwork is original NYOTLY work (CSS/canvas, no images copied from references).


export const config = {
  id: 'velvet-stage-wedding-001',
  name: 'Rangmanch',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  own: true, since: '2026-12-25T20:50:00Z',

  catalogue: {
    opening: 'curtain', opens: 'Pull back a velvet curtain that moves like cloth', palette: 'midnight', style: 'Cinematic',
    cover: '/img/designs/rangmanch',
    summary: 'Pull the velvet curtain aside and take your seat. A live stage changes its scenery, lights and cast for every part of the wedding, down to the curtain call.',
    formats: ['Invitation website'],
    features: ['Velvet curtain guests pull', 'A live stage with 18 scenes', 'Follow-spot that guests move', 'Scenery for every function', 'Photos on a cinema screen', 'Ticket that tears when guests reply', 'Curtain call with an encore', 'What to wear guide', 'Illustrated route map', 'Countdown to curtain up', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/velvet-stage-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Limelight&family=Outfit:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { velvet: '#8E0F22', night: '#150711', gold: '#E8B95C', footlight: '#FFE2A0', ivory: '#FFF1D8' }
  },

  opening: { type: 'own', prompt: 'Pull the curtain aside', kicker: 'Please take your seats' },
  envelope: { seal: '/seal.webp', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },   // unused fallback

  music: { mood: 'romantic', optIn: true, volume: .35, fadeInMs: 2500 },
  gallery: { variant: 'grid' },

  sectionOrder: ['cover', 'invite', 'story', 'couple', 'events', 'family', 'gallery', 'venue', 'stay', 'roots', 'info', 'contacts', 'faq', 'custom', 'rsvp', 'countdown', 'closing'],

  assets: {
    'gallery-1': { alt: 'Marigold garlands and brass lamps', w: 1600, h: 2000 },
    'gallery-2': { alt: 'Two gold rings on burgundy velvet', w: 1600, h: 1600 },
    'gallery-3': { alt: 'Lotus pond at golden hour', w: 1600, h: 1067 },
    'gallery-4': { alt: 'Carved jharokha window with lanterns', w: 1600, h: 2000 },
    'gallery-5': { alt: 'A row of glowing diyas', w: 1600, h: 1067 },
    'gallery-6': { alt: 'Rose petals in gold light', w: 1600, h: 1600 },
    'portrait-a': { alt: 'Illustrated portrait of the groom (demo)', w: 800, h: 1000 },
    'portrait-b': { alt: 'Illustrated portrait of the bride (demo)', w: 800, h: 1000 },
    'photo-laughing': { alt: 'The couple laughing', w: 1400, h: 933 },
    'photo-palace': { alt: 'The couple in the palace', w: 1400, h: 933 },
    'photo-candle': { alt: 'The couple by candlelight', w: 1400, h: 933 },
    'photo-courtyard': { alt: 'The couple in the courtyard', w: 1400, h: 933 }
  },

  // Content fields come from the shared Wedding library; this design only sets its default headings.
  schema: weddingSchema({ defaults: {"cover.heading": "Together with their families", "invite.connector": "weds", "events.title": "Wedding Celebration Timeline", "events.layout": "timeline", "events.timer": "none", "couple.title": "Meet the Bride & Groom", "gallery.title": "Almost time to celebrate", "venue.title": "Looking forward to seeing you", "venue.showMap": true, "contacts.title": "For any help", "faq.title": "Questions & answers", "rsvp.title": "Kindly respond", "rsvp.allowGuestCount": true, "rsvp.maxGuests": 5, "info.title": "Things to know", "family.title": "With the blessings of", "family.brideTitle": "Bride's family", "family.groomTitle": "Groom's family", "countdown.title": "The countdown begins", "countdown.style": "classic", "closing.title": "We can’t wait to celebrate with you", "music.enabled": true, "music.track": "auto"} }),

  demo: {
    cover: { partnerA: 'Anaya', partnerB: 'Kabir', heading: 'Together with their families', message: 'request your company at their wedding', date: '2027-03-20', time: '19:00', city: 'Jaipur, Rajasthan' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', hosts: 'Mrs. & Mr. Rao and Mrs. & Mr. Malhotra', request: 'request the pleasure of your company at the wedding of their children', connector: 'weds', message: 'One performance only.' },
    story: { show: true, title: 'How it began', intro: 'A college play, a forgotten line, and a voice from the wings.', milestones: [
      { title: 'The forgotten line', when: 'Winter 2018', text: 'Kabir went blank on opening night. Anaya whispered the line from the wings, and then the next one.', photo: '' },
      { title: 'The long interval', when: '2020 to 2023', text: 'Two cities, one phone bill, and a play written in turns by letter.', photo: '' },
      { title: 'The question', when: 'Monsoon 2026', text: 'On an empty stage, with the house lights up. She did not need a prompt.', photo: '' } ], coupleMessage: 'Take your seats. Our favourite scene is about to begin.' },
    couple: { show: true, title: 'In order of appearance', nameA: 'Anaya', bioA: 'A theatre director who has never missed a curtain call.', workA: 'Director', hobbiesA: 'Old posters, new plays, strong coffee', messageA: 'Please laugh loudly.', nameB: 'Kabir', bioB: 'A film editor who knows every Kishore song.', workB: 'Editor', hobbiesB: 'Vinyl, cricket, midnight parathas', messageB: 'I know my lines this time.' },
    events: { show: true, title: 'Three days, five scenes', items: [
      { name: 'Haldi', date: '2027-03-19', start: '10:00', end: '', venue: 'The courtyard', description: 'Turmeric, laughter and marigolds.', dressCode: 'Yellow' },
      { name: 'Mehendi', date: '2027-03-19', start: '16:00', end: '', venue: 'Garden terrace', description: 'Henna, music and chai.', dressCode: 'Shades of green' },
      { name: 'Sangeet', date: '2027-03-19', start: '20:00', end: '', venue: 'The lawn', description: 'Both families on the dance floor, rehearsed or not.', dressCode: 'Something that moves' },
      { name: 'Wedding', date: '2027-03-20', start: '19:00', end: '', venue: 'Palace courtyard', description: 'The pheras, under the stars.', dressCode: 'Traditional' },
      { name: 'Reception', date: '2027-03-21', start: '19:30', end: '', venue: 'The ballroom', description: 'Dinner, toasts and one last dance.', dressCode: 'Evening wear' } ]},
    family: { show: true, title: 'Our families', brideTitle: 'The bride’s family', brideFamily: 'Smt. Meera & Shri Arvind Rao', groomTitle: 'The groom’s family', groomFamily: 'Smt. Neelam & Shri Rakesh Malhotra', message: '', members: [{ name: 'Smt. Sharada Rao', relation: 'Grandmother of the bride', side: 'bride' }, { name: 'Shri Om Malhotra', relation: 'Grandfather of the groom', side: 'groom' }, { name: 'Nikhil', relation: 'Brother of the bride', side: 'bride' }, { name: 'Tara', relation: 'Sister of the groom', side: 'groom' }] },
    gallery: { show: true, title: 'Scenes from our album', items: [{ photo: 'asset:photo-laughing', caption: 'He got the line right' }, { photo: 'asset:photo-palace', caption: 'Waiting for the band' }, { photo: 'asset:photo-courtyard', caption: 'Exit, stage left' }, { photo: 'asset:photo-candle', caption: 'After the show' }] },
    venue: { show: true, title: 'The way to the palace', showMap: true, locations: [{ label: 'The wedding', name: 'The City Palace', address: 'Jantar Mantar Road, Jaipur, Rajasthan', mapsUrl: '' }], parking: 'Leave your car at the main gate.', valet: true, transport: 'Cars will meet you at the airport, 12 km away.', note: '' },
    stay: { show: true, title: 'Stay and travel', hotels: [{ name: 'The Old Haveli', address: 'MI Road, Jaipur', rooms: 'Rooms are held for our guests from 18 to 22 March.', checkIn: '14:00' }], shuttles: [], contacts: [] },
    info: { show: true, title: 'Before the show', intro: '', items: [
      { icon: 'weather', title: 'Weather', text: 'Warm days and pleasant evenings, 18 to 32 °C.' }, { icon: 'food', title: 'Supper', text: 'Every meal is vegetarian. Tell us about allergies in your reply.' }, { icon: 'camera', title: 'Phones', text: 'Away during the pheras, please. Everywhere else, click away.' } ]},
    contacts: { show: true, title: 'Ask the ushers', items: [{ name: 'Nikhil', role: 'Travel and stay', phone: '+91 98765 43210' }] },
    faq: { show: true, title: 'Questions guests ask', items: [{ q: 'Can I bring my children?', a: 'Yes, please do. Add them to your count when you reply.' }, { q: 'When should I arrive?', a: 'The morning of 19 March, in time for the haldi.' }] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Your ticket', note: 'Please tell us by 5 March, so we can keep your seat.', deadline: '2027-03-05', allowGuestCount: true, maxGuests: 5, askEvents: true, askDiet: true },
    countdown: { show: true, title: 'Not long now', style: 'minimal' },
    closing: { show: true, title: 'See you in the front row', message: 'Thank you for being part of our story.', signature: 'Anaya & Kabir' }
  }
};

export default config;
