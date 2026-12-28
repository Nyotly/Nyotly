// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { celebrationSchema } from '../../../library/celebration.js';
// Template: Green Threshold (green-threshold-housewarming-001) — Housewarming / Griha Pravesh, traditional.
// v2 (premium pass, Dec 2026) — “The Architect’s Drawing”: the guest taps and the new home is drawn line by line on drafting
// paper, then washed with colour; the invitation reads like a set of drawings (title block, numbered notes, an architect's stamp).
// v1 is kept in config-v1.js / theme-v1.css. Artwork: original NYOTLY drawings in ./assets (facade, kalash; v1: toran, house, rangoli).

export const config = {
  id: 'green-threshold-housewarming-001',
  name: 'Green Threshold',
  occasion: 'housewarming',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'griha-pravesh', titleSuffix: 'Griha Pravesh invitation',

  catalogue: {
    opening: 'blueprint', palette: 'sunlit', style: 'Modern editorial',
    cover: '/img/designs/griha-pravesh',
    summary: 'Tap and your new home is drawn line by line on drafting paper — an editorial Griha Pravesh invitation in ink, sage and terracotta, with puja timings and directions.',
    formats: ['Invitation website'],
    features: ['Draw-the-house opening', 'Architectural elevation artwork', 'Puja programme', 'Countdown to the muhurat', 'Venue with Google Maps', 'Photo gallery', 'Guest RSVP', 'Good to know', 'Background music'],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/green-threshold-housewarming-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;0,6..72,500;1,6..72,400&family=Hanken+Grotesk:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { leaf: '#3F7A35', leafDeep: '#2E5A2B', marigold: '#F5A623', terracotta: '#B5452E', ivory: '#FFF8EA' }
  },

  look: { foot: 'scene', cover: 'poster', cards: 'tag', count: 'line', info: 'grid', head: 'left' },   // layout choices of the design kit (kit.css)
  decor: { cover: [{ cls: 'k-art', src: '/engine/templates/green-threshold-housewarming-001/assets/stage.svg' }] },
  live: true, acts: { leave: [200, 600, 2.6], rsvp: { cam: [200, 580, 400], ar: 1 } },
  opening: {
    type: 'scene', act: 'tap', scene: '/engine/templates/green-threshold-housewarming-001/assets/scene.svg',
    kicker: 'Sheet 01 · Front elevation', kickerHi: 'A new home is being drawn', kickerLang: 'en', sayKick: 'You are invited to',
    prompt: 'Tap to draw our new home', label: 'Invitation: draw our new home',
    steps: [[1350, 'fin']], nameAt: 2100, leaveAt: 5900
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
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Ritu & Sandeep Sharma (demo)', request: 'request your gracious presence at the Griha Pravesh puja of our new home', message: 'Your blessings will make this house a home.' },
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
