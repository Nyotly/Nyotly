import { celebrationSchema } from '../../library/celebration.js';
// Template: Green Threshold (green-threshold-housewarming-001) — Housewarming / Griha Pravesh, traditional.
// A leaf-green envelope opens to a home dressed with a mango-leaf and marigold toran, kalash at the door and a rangoli.
// Artwork: original NYOTLY vector drawings in ./assets (toran, house, rangoli).

export const config = {
  id: 'green-threshold-housewarming-001',
  name: 'Green Threshold',
  occasion: 'housewarming',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'griha-pravesh', titleSuffix: 'Griha Pravesh invitation',

  catalogue: {
    opening: 'envelope', palette: 'sunlit', style: 'Traditional',
    cover: '/img/designs/griha-pravesh',
    summary: 'Mango leaves, marigolds and a warm new home — a Griha Pravesh invitation with puja timings and directions.',
    formats: ['Invitation website'],
    features: ['Envelope opening', 'Toran & rangoli artwork', 'Puja programme', 'Countdown to the muhurat', 'Venue with Google Maps', 'Photo gallery', 'Guest RSVP', 'Good to know', 'Background music'],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/green-threshold-housewarming-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Manrope:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { leaf: '#3F7A35', leafDeep: '#2E5A2B', marigold: '#F5A623', terracotta: '#B5452E', ivory: '#FFF8EA' }
  },

  envelope: { style: 'full-screen-four-flap', seal: '/seal.webp', prompt: 'Tap the seal to open', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },
  music: { mood: 'devotional', volume: .35, fadeInMs: 2500 },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'venue', 'family', 'gallery', 'info', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Shubh muhurat', events: 'The programme', venue: 'Our new home', family: 'With blessings', gallery: 'Our home', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: {},

  schema: celebrationSchema({
    cover: { nameLabel: 'Family name (e.g. The Sharma Family)', subtitleLabel: 'Line below the name (e.g. Griha Pravesh)', dateLabel: 'Puja date', timeLabel: 'Puja time' },
    defaults: { 'cover.heading': 'With the blessings of Lord Ganesha', 'cover.subtitle': 'Griha Pravesh', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'The auspicious muhurat',
      'events.title': 'The programme', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Our new home', 'family.title': 'With the blessings of',
      'gallery.title': 'Our home', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Kindly respond', 'closing.title': 'Please bless our new home' } }),

  demo: {
    cover: { partnerA: 'The Sharma Family', partnerB: '', subtitle: 'Griha Pravesh', heading: 'With the blessings of Lord Ganesha', message: 'invite you to bless our new home', date: '2027-01-24', time: '09:30', city: 'Pune, Maharashtra' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Neha & Vikram Sharma (demo)', request: 'request your gracious presence at the Griha Pravesh puja of our new home', message: 'Your blessings will make this house a home.' },
    countdown: { show: true, title: 'The auspicious muhurat', style: 'classic' },
    events: { show: true, title: 'The programme', layout: 'spotlight', timer: 'none', items: [
      { name: 'Ganesh Puja & Kalash Sthapana', date: '2027-01-24', start: '09:30', end: '', venue: 'Our new home (demo)', description: 'We begin with Lord Ganesha and place the kalash at the threshold.', style: 'classic', tone: 'auto', dressCode: 'Traditional' },
      { name: 'Vastu Shanti Havan', date: '2027-01-24', start: '10:30', end: '', venue: 'Our new home (demo)', description: 'Havan for peace and prosperity in the home.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Prasad & Lunch', date: '2027-01-24', start: '13:00', end: '15:00', venue: 'Our new home (demo)', description: 'A home-cooked satvik lunch with everyone.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Our new home', showMap: true, locations: [{ label: 'Home', name: 'Flat 1202, Green Meadows (demo)', address: 'Baner, Pune, Maharashtra', landmark: 'Opposite the community park (demo)', mapsUrl: '' }], parking: 'Visitor parking in basement 1 (demo).', note: 'The address in this demo is illustrative.' },
    family: { show: true, title: 'With the blessings of', blessing: '', brideTitle: 'Our elders', brideFamily: 'Smt. & Shri Sharma (demo)\nSmt. & Shri Joshi (demo)', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: false, title: 'Our home', items: [] },
    info: { show: true, title: 'Good to know', intro: 'A few details to help you on the day.', items: [
      { icon: 'clock', title: 'Timing', text: 'Please arrive by 9:15 am for the puja.' },
      { icon: 'parking', title: 'Parking', text: 'Visitor parking in basement 1.' },
      { icon: 'food', title: 'Food', text: 'Satvik lunch — no onion or garlic.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Kindly respond', note: 'Please let us know if you can join us.', deadline: '2027-01-18', allowGuestCount: true, maxGuests: 6 },
    closing: { show: true, title: 'Please bless our new home', message: 'Thank you for being part of our new beginning.', signature: 'The Sharma Family' }
  }
};

export default config;
