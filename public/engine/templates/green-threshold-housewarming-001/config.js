import { celebrationSchema } from '../../library/celebration.js';
// Template: Green Threshold (green-threshold-housewarming-001) — Housewarming / Griha Pravesh, traditional.
// The guest draws the plan, the house rises off the paper, and then it can be turned and lifted apart. The former look stays in was/ for invitations
// already made; v1 is in config-v1.js / theme-v1.css.

export const config = {
  id: 'green-threshold-housewarming-001',
  name: 'Green Threshold',
  occasion: 'housewarming',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'griha-pravesh', titleSuffix: 'Griha Pravesh invitation',

  catalogue: {
    opening: 'moment', opens: 'Draw the plan, the house rises', palette: 'sunlit', style: 'Modern editorial',
    cover: '/img/designs/griha-pravesh',
    summary: 'Draw the plan with a finger and the house rises off the paper in 3D. Turn it round, lift the roof and look into the rooms where each part of the day happens. A tape measure, a compass and a rubber stamp do the rest.',
    formats: ['Invitation website'],
    features: ['Draw-the-plan opening', 'A 3D house guests can turn and lift apart', 'The right room lit for every part of the day', 'A tape measure that counts the days', 'Drawings that unroll', 'A site plan with a compass', 'Sample tiles for the notes', 'A rubber stamp for the reply', 'A spirit level to balance', 'Blessings from your elders', 'Venue with Google Maps', 'Guest RSVP'],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/green-threshold-housewarming-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Rajdhani:wght@600;700&family=Sarabun:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { leaf: '#3F7A35', leafDeep: '#2E5A2B', marigold: '#F5A623', terracotta: '#B5452E', ivory: '#FFF8EA' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  decor: { cover: [{ cls: 'k-art', src: '/engine/templates/green-threshold-housewarming-001/assets/stage.svg' }] },
  live: true,
  opening: { type: 'own', kicker: 'First, there was a drawing', sayKick: 'Now there is a home for', prompt: 'Draw with a finger', label: 'Invitation: draw our new home' },
  music: { mood: 'devotional', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Shubh muhurat', events: 'The programme', venue: 'Our new home', family: 'With blessings', gallery: 'Our home', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { us: { src: '/assets/nyotly-birthday/05-couples/couple-thirties-pink-saree-c.webp', alt: 'A sample photograph of a couple' }, kids: { src: '/assets/nyotly-birthday/32-family-moments/family-siblings-hug.webp', alt: 'A sample photograph of two children' }, elders: { src: '/assets/nyotly-birthday/06-seniors/couple-seniors-laughing-b.webp', alt: 'A sample photograph of grandparents' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Family name (e.g. The Sharma Family)', subtitleLabel: 'Line below the name (e.g. Griha Pravesh)', dateLabel: 'Puja date', timeLabel: 'Puja time' },
    defaults: { 'cover.heading': 'With the blessings of Lord Ganesha', 'cover.subtitle': 'Griha Pravesh', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'The auspicious muhurat',
      'events.title': 'The programme', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Our new home', 'family.title': 'With the blessings of',
      'gallery.title': 'Our home', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Kindly respond', 'closing.title': 'Please bless our new home' } }),

  demo: {
    cover: { partnerA: 'The Sharma Family', partnerB: '', subtitle: 'Griha Pravesh', heading: 'With the blessings of Lord Ganesha', message: 'invite you to bless our new home', date: '2027-10-24', time: '09:30', city: 'Pune, Maharashtra' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Ritu & Sandeep Sharma (demo)', request: 'request your gracious presence at the Griha Pravesh puja of our new home', message: 'Your blessings will make this house a home.' },
    countdown: { show: true, title: 'The auspicious muhurat', style: 'classic' },
    events: { show: true, title: 'The programme', layout: 'spotlight', timer: 'none', items: [
      { name: 'Ganesh Puja & Kalash Sthapana', date: '2027-10-24', start: '09:30', end: '', venue: 'Our new home (demo)', description: 'We begin with Lord Ganesha and place the kalash at the threshold.', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Vastu Shanti Havan', date: '2027-10-24', start: '10:30', end: '', venue: 'Our new home (demo)', description: 'Havan for peace and prosperity in the home.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Prasad & Lunch', date: '2027-10-24', start: '13:00', end: '15:00', venue: 'Our new home (demo)', description: 'A home-cooked satvik lunch with everyone.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Our new home', showMap: true, locations: [{ label: 'Home', name: 'Flat 1202, Green Meadows (demo)', address: 'Baner, Pune, Maharashtra', landmark: 'Opposite the community park (demo)', mapsUrl: '' }], parking: 'Visitor parking in basement 1 (demo).', note: 'The address in this demo is illustrative.' },
    family: { show: true, title: 'With the blessings of', blessing: '', brideTitle: 'Our elders', brideFamily: 'Smt. & Shri Sharma (demo)\nSmt. & Shri Joshi (demo)', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'Who lives here', items: [{ photo: 'asset:us', caption: 'The clients. Changed their minds eleven times' }, { photo: 'asset:kids', caption: 'Wanted a slide in place of the stairs' }, { photo: 'asset:elders', caption: 'Got the room with the morning sun' }] },
    info: { show: true, title: 'Good to know', intro: 'A few details to help you on the day.', items: [
      { icon: 'clock', title: 'Timing', text: 'Please arrive by 9:15 am for the puja.' },
      { icon: 'parking', title: 'Parking', text: 'Visitor parking in basement 1.' },
      { icon: 'food', title: 'Food', text: 'Satvik lunch, with no onion or garlic.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Kindly respond', note: 'Please let us know if you can join us.', deadline: '2027-10-18', allowGuestCount: true, maxGuests: 6 },
    closing: { show: true, title: 'Please bless our new home', message: 'Thank you for being part of our new beginning.', signature: 'The Sharma Family' }
  }
};

export default config;
