import { celebrationSchema } from '../../library/celebration.js';
// Template: Side A (side-a-birthday-001), a milestone birthday as one long-playing record. The guest carries the needle to the groove; from then on
// discs turn by hand, a crate holds a sleeve for every decade, and a needle finds each part of the evening (own.js).

const LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'side-a-birthday-001',
  name: 'Side A',
  occasion: 'birthday',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'birthday', titleSuffix: 'Birthday invitation',

  catalogue: {
    opening: 'moment', opens: 'Carry the needle to the record', palette: 'sunlit', style: 'Retro',
    cover: '/img/designs/side-a-birthday',
    summary: 'A milestone birthday on one long-playing record: guests lower the needle, turn the disc by hand to hear its tune, and flick through a crate with a sleeve for every decade.',
    formats: ['Invitation website'],
    features: ['Carry the needle to the groove', 'A record that plays as you turn it', 'A crate with a sleeve for every decade', 'The evening as a track list', 'Photographs as picture discs', 'Grooves that count down', 'A tape deck for directions', 'Notes in a jukebox', 'Your guest’s name on the label', 'A sleeve for the letter'],
    price: 499   // placeholder, same as the other birthday designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/side-a-birthday-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Shrikhand&family=Work+Sans:wght@400;500;600;700;800&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { cream: '#F3E4C4', tangerine: '#E2612C', mustard: '#E5A93B', berry: '#A8325E', teal: '#16706D', ink: '#2B1B17' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Put this one on', prompt: 'Move the needle to the record', label: 'Invitation: a record to put on' },
  music: { mood: 'festive', optIn: true, volume: .35, fadeInMs: 2000 },

  sectionOrder: ['cover', 'invite', 'star', 'journey', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Now playing in', events: 'Track list', venue: 'The venue', gallery: 'Moments', info: 'Liner notes', family: 'Hosted with love', contacts: 'Need anything?', faq: 'Questions', rsvp: 'Request line' },
  assets: {
    vinod: { src: `${LIB}04-adults/man-ivory-waistcoat-b.webp`, alt: 'A sample portrait', w: 280, h: 331 },
    family: { src: `${LIB}32-family-moments/family-three-generations.webp`, alt: 'A family around a cake', w: 296, h: 330 },
    pair: { src: `${LIB}05-couples/couple-fifties-b.webp`, alt: 'A couple laughing', w: 376, h: 331 },
    garden: { src: `${LIB}17-party-scenes/scene-garden.webp`, alt: 'A garden set for the evening', w: 762, h: 334 }
  },

  schema: celebrationSchema({
    cover: { nameLabel: 'Birthday star’s name', subtitleLabel: 'Line below the name (e.g. turns 60)', dateLabel: 'Party date', timeLabel: 'Party time' },
    defaults: { 'cover.heading': 'Put this one on', 'cover.subtitle': 'turns 60', 'countdown.title': 'Until the needle drops', 'countdown.style': 'classic',
      'events.title': 'The evening', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Where it plays', 'gallery.title': 'Moments',
      'info.title': 'Good to know', 'family.title': 'Hosted with love by', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you be there?', 'closing.title': 'Play it again' } }),

  demo: {
    cover: { partnerA: 'Vinod', partnerB: '', subtitle: 'turns 60', heading: 'The man, the music,', message: 'Sixty years of good songs. Come and dance to a few more with Papa.', date: '2027-04-10', time: '19:30', city: 'Koregaon Park, Pune' },
    invite: { show: true, greeting: 'Dear family & friends', hosts: 'Neha & Karan (demo)', request: 'invite you to a surprise sixtieth birthday party for their father', message: 'He still knows every word of every song from 1975. Please keep it a secret until the evening.' },
    countdown: { show: true, title: 'Until the needle drops', style: 'classic' },
    events: { show: true, title: 'The evening', layout: 'spotlight', timer: 'none', items: [
      { name: 'Surprise!', date: '2027-04-10', start: '19:30', end: '', venue: 'The garden (demo)', description: 'Please be in by 7:15. Papa walks in at 7:30.', style: 'classic', tone: 'auto', dressCode: 'Something from the seventies' },
      { name: 'Dinner & the cake', date: '2027-04-10', start: '20:30', end: '', venue: 'The long table (demo)', description: 'His favourite dishes, and sixty candles if the fire alarm allows.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Requests', date: '2027-04-10', start: '21:30', end: '23:30', venue: 'The garden (demo)', description: 'The dance floor opens. Bring a song request he can’t say no to.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Where it plays', showMap: true, locations: [{ label: 'Party', name: 'Our garden (demo)', address: 'Koregaon Park, Pune, Maharashtra', mapsUrl: '' }], note: 'The venue in this demo is illustrative.' },
    star: { show: true, title: 'The artist', photo: 'asset:vinod', line: 'Sings in the car. Sings in the lift.', text: '', facts: [{ k: 'First record he bought', v: 'With his bus money, in 1979' }, { k: 'Best room for singing', v: 'The kitchen' }, { k: 'Never misses', v: 'The high note, by very much' }] },
    journey: { show: true, title: 'Sixty years, six sleeves', intro: 'Flick through the crate', items: [{ when: '1967', title: 'Born in the rain', text: 'July, Nagpur, and a power cut. The radio ran on batteries.' }, { when: '1979', title: 'Bus money blues', text: 'He walked home for a month and came back with one record.' }, { when: '1988', title: 'The girl in row two', text: 'She said the band was too loud. They have been married ever since.' }, { when: '1996', title: 'Two small drummers', text: 'Neha on the saucepans, Karan on everything else.' }, { when: '2011', title: 'The garden years', text: 'Tomatoes, neighbours, and speakers in the mango tree.' }, { when: '2027', title: 'Side B', text: 'This one is still being recorded. You are on it.' }] },
    gallery: { show: true, title: 'Picture discs', items: [{ photo: 'asset:family', caption: 'The backing singers' }, { photo: 'asset:pair', caption: 'Row two, forty years on' }, { photo: 'asset:garden', caption: 'The garden, ready' }] },
    info: { show: true, title: 'Good to know', intro: 'A few notes before the needle drops.', items: [
      { icon: 'dress', title: 'Dress code', text: 'Anything from the seventies: bell-bottoms, big collars, big hair.' },
      { icon: 'clock', title: 'It’s a surprise', text: 'Please arrive by 7:15 and park round the corner.' },
      { icon: 'gift', title: 'Gifts', text: 'None, please. Bring a song he loves instead.' },
      { icon: 'info', title: 'Little ones', text: 'Children are welcome all evening.' } ]},
    family: { show: false, title: 'Hosted with love by', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you be there?', note: 'Please let us know by 1 April, and don’t tell Papa.', deadline: '2027-04-01', allowGuestCount: true, maxGuests: 4, askDiet: true },
    closing: { show: true, title: 'Play it again', message: 'Thank you for being part of the soundtrack of his life.', signature: 'Neha & Karan' }
  }
};

export default config;
