import { celebrationSchema } from '../../library/celebration.js';
// Template: Midnight Lanterns (midnight-lanterns-birthday-001), one lantern's flight from the lake to the morning: hold it until it glows, let go, and the
// page is the sky it climbs through (own.js).

const LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'midnight-lanterns-birthday-001',
  name: 'Midnight Lanterns',
  occasion: 'birthday',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'birthday', titleSuffix: 'Birthday invitation',

  catalogue: {
    opening: 'moment', opens: 'Hold a lantern, then let go', palette: 'midnight', style: 'Cinematic',
    cover: '/img/designs/cinematic-birthday',
    summary: 'A birthday told as the flight of one paper lantern: hold it until it glows, let it go over the lake palace, and climb with it past the moon and the stars to the morning.',
    formats: ['Invitation website'],
    features: ['A lantern to light and release', 'Send up more lights with a touch', 'A sky that rises as you scroll', 'A portrait in the moon', 'The evening on hanging lanterns', 'Days left written in stars', 'Photographs on a lantern that turns', 'A lamp that floats to the venue', 'Notes on passing clouds', 'Your name on the last lantern'],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/midnight-lanterns-birthday-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Forum&family=Mulish:wght@500..800&display=swap',
    palette: { night: '#0F1A38', navy: '#14203F', gold: '#E2B862', glow: '#FFC25A', ivory: '#FFF8EC' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Someone is about to be wished', prompt: 'Hold the lantern', label: 'Invitation: a paper lantern to light and let go' },
  music: { mood: 'festive', optIn: true, volume: .35, fadeInMs: 2500 },

  sectionOrder: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Save the date', events: 'The plan', venue: 'Where', gallery: 'Memories', info: 'Good to know', family: 'With love', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: {
    suhana: { src: `${LIB}04-adults/woman-gold-saree-laughing-a.webp`, alt: 'A sample portrait' },
    blessing: { src: `${LIB}32-family-moments/family-mother-hug.webp`, alt: 'A mother hugging her daughter' },
    friends: { src: `${LIB}23-birthday-moments/moment-confetti-poppers.webp`, alt: 'Friends with confetti' },
    cake: { src: `${LIB}23-birthday-moments/moment-cake-cutting.webp`, alt: 'A cake being cut' },
    elders: { src: `${LIB}32-family-moments/family-three-generations.webp`, alt: 'Three generations together' }
  },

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
    star: { show: true, title: 'Thirty, over the moon', photo: 'asset:suhana', line: 'She makes a wish on anything that glows.', text: '', facts: [{ k: 'First wish', v: 'A dog. Still pending.' }, { k: 'Best wish so far', v: 'That everyone would live nearby' }, { k: 'This year', v: 'She will not say' }] },
    gallery: { show: true, title: 'By lantern light', items: [{ photo: 'asset:friends', caption: 'The ones who never went home' }, { photo: 'asset:blessing', caption: 'With Ma, the first to call' }, { photo: 'asset:cake', caption: 'Last April, one candle short' }, { photo: 'asset:elders', caption: 'Three generations of early risers' }] },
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
