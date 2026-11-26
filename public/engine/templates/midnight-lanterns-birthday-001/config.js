import { celebrationSchema } from '../../library/celebration.js';
// Template: Midnight Lanterns (midnight-lanterns-birthday-001) — Birthday, cinematic.
// A navy envelope with a gold seal opens under a night sky; paper lanterns rise slowly behind every section.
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
    opening: 'envelope', palette: 'midnight', style: 'Cinematic',
    cover: '/img/designs/cinematic-birthday',
    summary: 'A night-sky celebration — open a navy envelope and watch paper lanterns rise around the birthday star.',
    formats: ['Invitation website'],
    features: ['Envelope opening', 'Rising lanterns', 'Birthday countdown', 'Party programme', 'Venue with Google Maps', 'Photo gallery', 'Guest RSVP', 'Good to know', 'Background music'],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/midnight-lanterns-birthday-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Great+Vibes&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Manrope:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { night: '#0F1A38', navy: '#14203F', gold: '#E2B862', glow: '#FFC25A', ivory: '#FFF8EC' }
  },

  envelope: { style: 'full-screen-four-flap', seal: '/seal.webp', prompt: 'Tap the seal to open', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },
  music: { mood: 'festive', volume: .35, fadeInMs: 2500 },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'venue', 'gallery', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Save the date', events: 'The plan', venue: 'Where', gallery: 'Memories', info: 'Good to know', family: 'With love', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: {},

  schema: celebrationSchema({
    cover: { nameLabel: 'Birthday star’s name', subtitleLabel: 'Line below the name (e.g. turns 30)', dateLabel: 'Party date', timeLabel: 'Party time' },
    defaults: { 'cover.heading': 'You are invited to celebrate', 'cover.subtitle': 'turns 30', 'countdown.title': 'The party begins in', 'countdown.style': 'flip',
      'events.title': 'The evening', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'The venue', 'gallery.title': 'Moments',
      'info.title': 'Good to know', 'family.title': 'Hosted with love by', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you join us?', 'closing.title': 'See you under the lanterns' } }),

  demo: {
    cover: { partnerA: 'Aanya', partnerB: '', subtitle: 'turns 30', heading: 'You are invited to celebrate', message: 'An evening of lanterns, music and the people she loves most.', date: '2027-04-17', time: '19:30', city: 'Udaipur, Rajasthan' },
    invite: { show: true, greeting: 'Dear friends & family', hosts: 'Rohan, Mum & Dad (demo)', request: 'request the pleasure of your company at a surprise-free birthday dinner', message: 'Dress up, bring your best stories, and help us light the sky for Aanya.' },
    countdown: { show: true, title: 'The party begins in', style: 'flip' },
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
    closing: { show: true, title: 'See you under the lanterns', message: 'Thank you for being part of Aanya’s story.', signature: 'Aanya' }
  }
};

export default config;
