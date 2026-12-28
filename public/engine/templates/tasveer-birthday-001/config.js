import { celebrationSchema } from '../../library/celebration.js';
// Template: Tasveer (tasveer-birthday-001), a birthday developed in a darkroom: rock the tray until the picture comes up, find the focus, and walk
// out into daylight at the end (own.js).

const LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'tasveer-birthday-001',
  name: 'Tasveer',
  occasion: 'birthday',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'birthday', titleSuffix: 'Birthday invitation',

  catalogue: {
    opening: 'moment', opens: 'Rock the tray', palette: 'jewel', style: 'Photographic',
    cover: '/img/designs/tasveer-birthday',
    summary: 'A birthday developed in a darkroom: rock the tray until the picture appears, find the focus, look at the photographs through a loupe, and get into the picture.',
    formats: ['Invitation website'],
    features: ['A picture that develops in your hands', 'A focus ring that sharpens the name', 'The party on a strip of film', 'A loupe over the contact sheet', 'A portrait you tint by touch', 'A lens iris for directions', 'A test strip counting down', 'Bottles that hold the notes', 'A camera that takes your reply'],
    price: 499   // same as the other birthday designs; the owner sets the real price (admin Prices may override)
  },

  theme: {
    stylesheet: '/engine/templates/tasveer-birthday-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Young+Serif&family=Instrument+Sans:wght@400..700&display=swap',
    palette: { cream: '#FFF8F1', peach: '#FFD9C7', coral: '#FF6F59', mint: '#7ED6C1', butter: '#FFD36E', lilac: '#B9A6F2', ink: '#2B2B3A' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Something is coming up', word: 'Say cheese', prompt: 'Rock the tray', label: 'Invitation: a photograph to develop' },
  music: { mood: 'cheerful', optIn: true, volume: .3, fadeInMs: 2000 },

  sectionOrder: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'The party', venue: 'Where', family: 'With love from', gallery: 'Snapshots', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: {
    mira: { src: `${LIB}04-adults/woman-floral-top-c.webp`, alt: 'A sample portrait' },
    selfie: { src: `${LIB}23-birthday-moments/moment-group-selfie.webp`, alt: 'Friends taking a picture together' },
    candle: { src: `${LIB}23-birthday-moments/moment-candle-blowing.webp`, alt: 'Candles being blown out' },
    poppers: { src: `${LIB}23-birthday-moments/moment-confetti-poppers.webp`, alt: 'Friends with confetti poppers' },
    twins: { src: `${LIB}32-family-moments/family-siblings-hug.webp`, alt: 'Two children hugging' }
  },

  schema: celebrationSchema({
    cover: { nameLabel: 'Birthday person’s name', subtitleLabel: 'Line below the name (e.g. turns 30)', dateLabel: 'Party date', timeLabel: 'Party time' },
    defaults: { 'cover.heading': 'Smile, you’re invited to', 'cover.subtitle': 'turns 30', 'countdown.title': 'Until the party', 'countdown.style': 'classic',
      'events.title': 'The party', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Where', 'gallery.title': 'Snapshots',
      'info.title': 'Good to know', 'family.title': 'With love from', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you be in the picture?', 'closing.title': 'See you in the photos' } }),

  demo: {
    cover: { partnerA: 'Mira', partnerB: '', subtitle: 'turns 30', heading: 'Smile, you’re invited to', message: 'Thirty years, a hundred thousand photos, and still no good one of her. Come help us fix that.', date: '2027-03-06', time: '19:00', city: 'Dehradun, Uttarakhand' },
    invite: { show: true, blessing: '', greeting: 'Dear friends', hosts: 'Kavya & Siddharth, her oldest friends (demo)', request: 'invite you to celebrate Mira’s thirtieth birthday', message: 'A long dinner, a photo booth with silly props, and a cake that someone will definitely take too many pictures of.' },
    countdown: { show: true, title: 'Until the party', style: 'classic' },
    events: { show: true, title: 'The party', layout: 'spotlight', timer: 'none', items: [
      { name: 'Drinks & photo booth', date: '2027-03-06', start: '19:00', end: '', venue: 'The garden café (demo)', description: 'Props, an instant camera on every table and a wall for the prints.', style: 'classic', tone: 'auto', dressCode: 'Something bright' },
      { name: 'Dinner & cake', date: '2027-03-06', start: '20:30', end: '23:00', venue: 'The garden café (demo)', description: 'A long table under the lights, then thirty candles.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Where', showMap: true, locations: [{ label: 'Party', name: 'A garden café (demo)', address: 'Rajpur Road, Dehradun, Uttarakhand', landmark: '', mapsUrl: '' }], parking: '', note: 'The address in this demo is illustrative.' },
    family: { show: false, title: '', blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    star: { show: true, title: 'One good one', photo: 'asset:mira', line: 'Proof that it can be done.', text: '', facts: [{ k: 'Photographs taken', v: 'About a hundred thousand' }, { k: 'Eyes open in', v: 'Nearly half' }, { k: 'Best side', v: 'Still being discussed' }] },
    gallery: { show: true, title: 'The contact sheet', items: [{ photo: 'asset:selfie', caption: 'Everyone looked at the wrong phone' }, { photo: 'asset:poppers', caption: 'Taken one second too early' }, { photo: 'asset:candle', caption: 'Thirty is a lot of candles' }, { photo: 'asset:twins', caption: 'Mira and her brother, before the argument' }] },
    info: { show: true, title: 'Good to know', intro: 'A few things for a good night.', items: [
      { icon: 'clock', title: 'Timing', text: 'Come at 7 for the photo booth; dinner at 8:30.' },
      { icon: 'dress', title: 'Dress', text: 'Something bright. The photos will thank you.' },
      { icon: 'gift', title: 'Gifts', text: 'No gifts. Bring your best photo of Mira instead.' },
      { icon: 'food', title: 'Food', text: 'Vegetarian and non-vegetarian; tell us about allergies.' } ]},
    contacts: { show: false, title: '', items: [] },
    faq: { show: false, title: '', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you be in the picture?', note: 'Please let us know by 27 February.', deadline: '2027-02-27', allowGuestCount: true, maxGuests: 2, askDiet: true },
    closing: { show: true, title: 'See you in the photos', message: 'Thank you for making Mira’s thirtieth one to remember.', signature: 'Kavya & Siddharth' }
  }
};

export default config;
