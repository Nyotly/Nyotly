// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { celebrationSchema } from '../../../library/celebration.js';
// Template: Midnight Lanterns v2 (midnight-lanterns-birthday-001) — Birthday, cinematic. Premium pass, Dec 2026.
// "Lanterns over the lake": light the wick, the sky lantern lifts over a lake palace at night; the invitation reads like a
// night-sky programme — a single lit lantern on the cover, moon-phase countdown, lantern-numbered plan. v1 kept as config-v1.js.
// Artwork: original NYOTLY vector drawings in ./assets (lantern, cake, stars & crescent).

export const config = {
  id: 'midnight-lanterns-birthday-001',
  name: 'Midnight Lanterns',
  occasion: 'birthday',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'birthday', titleSuffix: 'Birthday invitation',

  catalogue: {
    opening: 'sky', palette: 'midnight', style: 'Cinematic',
    cover: '/img/designs/cinematic-birthday',
    summary: 'A night by the lake — light the wick and watch a sky lantern lift over a lit palace, then the whole sky follows.',
    formats: ['Invitation website'],
    features: ['Light-the-lantern opening', 'Lake palace night artwork', 'Birthday countdown', 'Party programme', 'Venue with Google Maps', 'Photo gallery', 'Guest RSVP', 'Good to know', 'Background music'],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/midnight-lanterns-birthday-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..700;1,6..96,400..600&family=Jost:wght@400;500;600&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { night: '#0F1A38', navy: '#14203F', gold: '#E2B862', glow: '#FFC25A', ivory: '#FFF8EC' }
  },

  look: { foot: 'wide', cover: 'full', cards: 'path', count: 'round', info: 'chips' },   // layout choices of the design kit (kit.css)
  decor: { cover: [{ cls: 'k-art k-tall', src: '/engine/templates/midnight-lanterns-birthday-001/assets/stage.svg' }, { cls: 'k-art k-wide', src: '/engine/templates/midnight-lanterns-birthday-001/assets/wide.svg' }] },
  live: true, acts: { leave: [200, 640, 2.4], rsvp: { cam: [200, 600, 400], ar: 1 } },
  opening: {
    type: 'scene', act: 'tap', scene: '/engine/templates/midnight-lanterns-birthday-001/assets/scene.svg',
    kicker: 'One lantern · one wish', kickerHi: 'Light it for the birthday star', kickerLang: 'en', sayKick: 'Light a wish for',
    prompt: 'Tap to light the lantern', label: 'Birthday invitation',
    steps: [[900, 'lit']], nameAt: 2300, leaveAt: 6300
  },
  music: { mood: 'festive', volume: .35, fadeInMs: 2500 },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'venue', 'gallery', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Save the date', events: 'The plan', venue: 'Where', gallery: 'Memories', info: 'Good to know', family: 'With love', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: {},

  schema: celebrationSchema({
    cover: { nameLabel: 'Birthday star’s name', subtitleLabel: 'Line below the name (e.g. turns 30)', dateLabel: 'Party date', timeLabel: 'Party time' },
    defaults: { 'cover.heading': 'You are invited to celebrate', 'cover.subtitle': 'turns 30', 'countdown.title': 'The party begins in', 'countdown.style': 'rings',
      'events.title': 'The evening', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'The venue', 'gallery.title': 'Moments',
      'info.title': 'Good to know', 'family.title': 'Hosted with love by', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you join us?', 'closing.title': 'See you under the lanterns' } }),

  demo: {
    cover: { partnerA: 'Suhana', partnerB: '', subtitle: 'turns 30', heading: 'You are invited to celebrate', message: 'An evening of lanterns, music and the people she loves most.', date: '2027-04-17', time: '19:30', city: 'Udaipur, Rajasthan' },
    invite: { show: true, greeting: 'Dear friends & family', hosts: 'Sumit & family (demo)', request: 'request the pleasure of your company at a surprise-free birthday dinner', message: 'Dress up, bring your best stories, and help us light the sky for Suhana.' },
    countdown: { show: true, title: 'The party begins in', style: 'classic' },
    events: { show: true, title: 'The evening', layout: 'spotlight', timer: 'none', items: [
      { name: 'Welcome drinks', date: '2027-04-17', start: '19:30', end: '', venue: 'Rooftop terrace (demo)', description: 'Mocktails, music and the lake at sunset.', style: 'classic', tone: 'auto', dressCode: 'Midnight blue & gold' },
      { name: 'Lantern lighting & cake', date: '2027-04-17', start: '20:30', end: '', venue: 'Lakeside lawn (demo)', description: 'We release the wish lanterns and cut the cake together.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Dinner & dance', date: '2027-04-17', start: '21:15', end: '23:30', venue: 'Rooftop terrace (demo)', description: 'Dinner under the stars, then the dance floor opens.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'The venue', showMap: true, locations: [{ label: 'Party', name: 'Lakeside terrace (demo venue)', address: 'Lake Pichola, Udaipur, Rajasthan', mapsUrl: '' }], note: 'The venue in this demo is illustrative.' },
    gallery: { show: false, title: 'Moments', items: [] },
    info: { show: true, title: 'Good to know', intro: 'A few details for a perfect evening.', items: [
      { icon: 'dress', title: 'Dress code', text: 'Midnight blue, black or gold.' },
      { icon: 'parking', title: 'Parking', text: 'Valet parking at the entrance.' },
      { icon: 'gift', title: 'Gifts', text: 'Your presence is the gift — truly.' } ]},
    family: { show: false, title: 'Hosted with love by', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you join us?', note: 'Please let us know by 10 April.', deadline: '2027-04-10', allowGuestCount: true, maxGuests: 4, askDiet: true },
    closing: { show: true, title: 'See you under the lanterns', message: 'Thank you for being part of Suhana’s story.', signature: 'Sumit' }
  }
};

export default config;
