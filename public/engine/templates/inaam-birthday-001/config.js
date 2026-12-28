import { celebrationSchema } from '../../library/celebration.js';
// Template: Inaam (inaam-birthday-001), a child's birthday inside a toy arcade. One coin lights it up; then the claw machine is really played, and every
// capsule it brings up holds a toy and one part of the invitation (own.js).

const LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'inaam-birthday-001',
  name: 'Inaam',
  occasion: 'birthday',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'birthday', titleSuffix: 'Birthday invitation',

  catalogue: {
    opening: 'moment', opens: 'Drop in a coin', palette: 'pastel', style: 'Playful',
    cover: '/img/designs/inaam-birthday',
    summary: 'A child’s birthday inside a toy arcade: drop in a coin, move the claw, press the button, and every capsule brings up a toy and one part of the party.',
    formats: ['Invitation website'],
    features: ['A claw machine you really play', 'A coin to drop in', 'A toy and a surprise in every capsule', 'The party as three levels', 'A photo booth that prints a strip', 'A play mat with a car to drive', 'Animals that pop up with notes', 'A high-score screen about the child', 'A board of lights counting down', 'A big button to say yes'],
    price: 499   // same as the other birthday designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/inaam-birthday-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Lexend:wght@400;500;600;700&display=swap',
    palette: { cream: '#FFF8F0', mint: '#3CC8B4', pink: '#FF5D8F', yellow: '#FFC93C', violet: '#6B4CE6', ink: '#2A1E4A' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  own: true, since: '2026-12-28T10:16:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Fun starts here', prompt: 'Drop the coin in the slot', label: 'Invitation: a toy arcade to switch on' },
  music: { mood: 'cheerful', optIn: true, volume: .3, fadeInMs: 2000 },

  sectionOrder: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'The party', venue: 'Where', family: 'With love from', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: {
    myra: { src: `${LIB}02-children/girl-teddy-hug-a.webp`, alt: 'A sample portrait' },
    booth: { src: `${LIB}23-birthday-moments/moment-photo-booth.webp`, alt: 'Children in a photo booth', w: 321, h: 237 },
    dance: { src: `${LIB}24-games-and-entertainment/game-dancing.webp`, alt: 'Children dancing', w: 283, h: 247 },
    bubbles: { src: `${LIB}32-family-moments/family-children-bubbles.webp`, alt: 'Children with bubbles', w: 293, h: 331 }
  },

  schema: celebrationSchema({
    cover: { nameLabel: 'Birthday child’s name', subtitleLabel: 'Line below the name (e.g. turns 6)', dateLabel: 'Party date', timeLabel: 'Party time' },
    defaults: { 'cover.heading': 'You’re invited to', 'cover.subtitle': 'turns 6', 'countdown.title': 'Until the party', 'countdown.style': 'classic',
      'events.title': 'The party', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Where', 'gallery.title': 'Moments',
      'info.title': 'Good to know', 'family.title': 'With love from', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you come and play?', 'closing.title': 'Game on!' } }),

  demo: {
    cover: { partnerA: 'Myra', partnerB: '', subtitle: 'turns 6', heading: 'You’re invited to', message: 'Six years old and she has never once missed a prize. Come and play games, eat cake and win something.', date: '2027-02-06', time: '16:30', city: 'Surat, Gujarat' },
    invite: { show: true, blessing: '', greeting: 'Dear friends & family', hosts: 'Ritika & Saurabh Joshi (demo)', request: 'invite you to the sixth birthday of their daughter', message: 'There will be games with real prizes, a lot of cake and a claw machine that is not rigged. We promise.' },
    countdown: { show: true, title: 'Until the party', style: 'classic' },
    events: { show: true, title: 'Three levels', layout: 'spotlight', timer: 'none', items: [
      { name: 'Games & prizes', date: '2027-02-06', start: '16:30', end: '', venue: 'Fun Zone party room (demo)', description: 'Ring toss, musical chairs and a tiny claw machine. Every child goes home with a prize.', style: 'classic', tone: 'auto', dressCode: 'Bright colours' },
      { name: 'Cake & candles', date: '2027-02-06', start: '18:00', end: '', venue: 'Fun Zone party room (demo)', description: 'Six candles, one wish and a lot of singing.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Dinner', date: '2027-02-06', start: '18:45', end: '20:00', venue: 'Fun Zone party room (demo)', description: 'Khaman and jalebi for the grown-ups, pasta and fries for everyone else.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Where', showMap: true, locations: [{ label: 'Party', name: 'Fun Zone party room (demo)', address: 'Vesu, Surat, Gujarat', landmark: '', mapsUrl: '' }], parking: '', note: 'The address in this demo is illustrative.' },
    family: { show: false, title: '', blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    star: { show: true, title: 'Player one', photo: 'asset:myra', line: 'Myra, six and unbeaten', text: '', facts: [{ k: 'Hugging power', v: 'Off the chart' }, { k: 'Biggest prize so far', v: 'A bear called Potato' }, { k: 'Bedtime', v: 'Still loading' }] },
    gallery: { show: true, title: 'Say cheese', items: [{ photo: 'asset:booth', caption: 'The moustache is not real' }, { photo: 'asset:dance', caption: 'Dance practice, very serious' }, { photo: 'asset:bubbles', caption: 'Bubble testing department' }] },
    info: { show: true, title: 'Good to know', intro: 'A few things for a happy evening.', items: [
      { icon: 'clock', title: 'Timing', text: 'Games start at 4:30. Pick-up any time after dinner.' },
      { icon: 'info', title: 'Little ones', text: 'Younger brothers and sisters are welcome too.' },
      { icon: 'gift', title: 'Gifts', text: 'Your company is the prize. A card is plenty.' },
      { icon: 'food', title: 'Food', text: 'Vegetarian; tell us about any allergies.' } ]},
    contacts: { show: false, title: '', items: [] },
    faq: { show: false, title: '', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you come and play?', note: 'Please let us know by 31 January.', deadline: '2027-01-31', allowGuestCount: true, maxGuests: 6, askDiet: true },
    closing: { show: true, title: 'Game on!', message: 'Thank you for making Myra’s sixth birthday a winner.', signature: 'Ritika, Saurabh & Myra' }
  }
};

export default config;
