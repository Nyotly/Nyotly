import { celebrationSchema } from '../../library/celebration.js';
// Kites: an old-city terrace on a windy day. Pull the string three times and the patang climbs; then steer it, cut the others, swipe along the roofs and send a pigeon home. Art: drawn in own.js; the first drawings in assets/ belong to the former look (was/).

const LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'patang-birthday-001',
  name: 'Patang',
  occasion: 'birthday',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'birthday', titleSuffix: 'Birthday invitation',

  catalogue: {
    opening: 'moment', opens: 'Pull the string, fly the kite', palette: 'pastel', style: 'Playful',
    cover: '/img/designs/patang-birthday',
    summary: 'A child’s birthday on a kite-flying terrace: pull the string until the patang soars, steer it with a finger and cut the others out of the sky.',
    formats: ['Invitation website'],
    features: ['A kite to pull into the sky', 'A kite you steer, with rivals to cut', 'The invitation on kite paper', 'A champion with a tally', 'A row of rooftops to swipe', 'Windmills to blow for the countdown', 'Photographs in a kite shop', 'A pigeon who shows the way', 'Notes on spools of thread', 'A kite with the guest’s name on it', 'A string to cut at dusk'],
    price: 499   // same as the other birthday designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/patang-birthday-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Baloo+Bhai+2:wght@600;700;800&family=Hind+Vadodara:wght@500;600;700&display=swap',
    palette: { cream: '#FFFBF3', sky: '#3E8FD8', pink: '#E8457A', marigold: '#F2B705', leaf: '#5BB36A', ink: '#24324A' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  own: true, since: '2026-12-28T12:00:00Z',
  live: true,
  opening: { type: 'own', kicker: 'There is wind on the terrace', sayKick: 'Come and fly with', prompt: 'Pull the string down', label: 'Invitation: a kite to fly' },
  music: { mood: 'cheerful', optIn: true, volume: .3, fadeInMs: 2000 },

  sectionOrder: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'stay', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'The party', venue: 'Where', family: 'With love from', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: {
    champ: { src: `${LIB}02-children/boy-explorer-d.webp`, alt: 'A sample portrait of a boy looking up' },
    hug: { src: `${LIB}32-family-moments/family-siblings-hug.webp`, alt: 'A brother and sister hugging' },
    cake: { src: `${LIB}32-family-moments/family-father-son-cake.webp`, alt: 'A father and son with a cake' },
    gift: { src: `${LIB}32-family-moments/family-boy-present.webp`, alt: 'A boy with a present' }
  },

  schema: celebrationSchema({
    cover: { nameLabel: 'Birthday child’s name', subtitleLabel: 'Line below the name (e.g. turns 7)', dateLabel: 'Party date', timeLabel: 'Party time' },
    defaults: { 'cover.heading': 'Come fly kites with', 'cover.subtitle': 'turns 7', 'countdown.title': 'Until the kites go up', 'countdown.style': 'classic',
      'events.title': 'The party', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Where', 'gallery.title': 'Moments',
      'info.title': 'Good to know', 'family.title': 'With love from', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you come fly with us?', 'closing.title': 'See you on the terrace' } }),

  demo: {
    cover: { partnerA: 'Vihaan', partnerB: '', subtitle: 'turns 7', heading: 'Come fly kites with', message: 'Seven years old and already the best kite flyer on the street. Come up to the terrace and try to cut his kite.', date: '2027-01-16', time: '16:00', city: 'Ahmedabad, Gujarat' },
    invite: { show: true, blessing: '', greeting: 'Dear friends & family', hosts: 'Neha & Karan Patel (demo)', request: 'invite you to the seventh birthday of their son', message: 'Bring your own kite if you have a lucky one. We will have plenty of kites, manja and sunscreen for everyone.' },
    countdown: { show: true, title: 'Until the kites go up', style: 'classic' },
    events: { show: true, title: 'The party', layout: 'spotlight', timer: 'none', items: [
      { name: 'Kites on the terrace', date: '2027-01-16', start: '16:00', end: '', venue: 'Our terrace (demo)', description: 'Kites, charkhis and a lot of shouting. Grown-ups hold the charkhi.', style: 'classic', tone: 'auto', dressCode: 'Caps and sunglasses' },
      { name: 'Cake & magic show', date: '2027-01-16', start: '17:45', end: '', venue: 'Our terrace (demo)', description: 'Candles at sunset, then a magician with a very small rabbit.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Dinner', date: '2027-01-16', start: '19:00', end: '20:30', venue: 'Downstairs (demo)', description: 'Undhiyu and puri for the grown-ups, pizza for everyone else.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Where', showMap: true, locations: [{ label: 'Home', name: 'Our home (demo)', address: 'Navrangpura, Ahmedabad, Gujarat', landmark: '', mapsUrl: '' }], parking: '', note: 'The address in this demo is illustrative.' },
    family: { show: false, title: '', blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    star: { show: true, title: 'Seven and undefeated', photo: 'asset:champ', line: 'Vihaan, king of the terrace', text: '', facts: [{ k: 'Kites cut last January', v: 'Eleven, and one clothesline' }, { k: 'Lucky colour', v: 'Pink. Do not argue' }, { k: 'Trains on', v: 'Til chikki' }] },
    gallery: { show: true, title: 'In the kite shop', items: [{ photo: 'asset:hug', caption: 'His charkhi holder and best friend' }, { photo: 'asset:cake', caption: 'Turning six, minus one tooth' }, { photo: 'asset:gift', caption: 'It was a kite. It is always a kite' }] },
    info: { show: true, title: 'Good to know', intro: 'A few things for a happy afternoon.', items: [
      { icon: 'clock', title: 'Timing', text: 'Kites go up at 4. Pick-up any time after dinner.' },
      { icon: 'info', title: 'Safety', text: 'Grown-ups on the terrace at all times; no glass-coated manja.' },
      { icon: 'gift', title: 'Gifts', text: 'A kite is the best gift. Truly, nothing else.' },
      { icon: 'food', title: 'Food', text: 'Vegetarian; tell us about any allergies.' } ]},
    contacts: { show: false, title: '', items: [] },
    faq: { show: false, title: '', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you come fly with us?', note: 'Please let us know by 10 January.', deadline: '2027-01-10', allowGuestCount: true, maxGuests: 6, askDiet: true },
    closing: { show: true, title: 'See you on the terrace', message: 'Thank you for making Vihaan’s seventh birthday fly.', signature: 'Neha, Karan & Vihaan' }
  }
};

export default config;
