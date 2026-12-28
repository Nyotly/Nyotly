import { celebrationSchema } from '../../library/celebration.js';
// Template: Neel (neel-housewarming-001) — Housewarming / Griha Pravesh. Design studio batch 3, 19 Dec 2026.
// A length of cloth, printed by hand: press the block, dip it in the vat, watch it turn blue. The page is that cloth. The former look, a small book with
// pages to turn, stays in was/ for invitations already made.

const A = '/engine/templates/neel-housewarming-001/assets/', LIB = '/assets/nyotly-birthday/';

export const config = {
  id: 'neel-housewarming-001',
  name: 'Neel',
  occasion: 'housewarming',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'griha-pravesh', titleSuffix: 'Housewarming invitation',

  catalogue: {
    opening: 'moment', opens: 'Print the cloth, dip it in indigo', palette: 'sunlit', style: 'Traditional',   // finder buckets; the opening is a book cover
    cover: '/img/designs/neel-housewarming',
    summary: 'Press a carved block into the cloth, five times. Then the whole length goes down into the indigo vat, comes up green, and turns blue while your names appear in white. After that, guests make a pattern of their own.',
    formats: ['Invitation website'],
    features: ['Print the cloth by hand', 'An indigo vat that turns green, then blue', 'A pattern each guest can make', 'A border that prints as you read', 'Pictures printed in three colours', 'A cloth dipped for the countdown', 'Photographs on a drying line', 'A printed map', 'Carved blocks for the notes', 'Your guest’s name in print', 'Venue with Google Maps', 'Guest RSVP'],
    price: 499   // placeholder, same as Green Threshold; the owner sets the real price (a site-wide override may apply)
  },

  theme: {
    stylesheet: '/engine/templates/neel-housewarming-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Rakkas&family=Sen:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { indigo: '#1F2D5A', indigoDeep: '#141D3B', paper: '#F4ECDC', madder: '#B4432F', mustard: '#D8A23E' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Print us a cloth for the new house', sayKick: 'It is ready, from the home of', prompt: 'Press the block on the cloth', label: 'Invitation: print the cloth' },
  music: { mood: 'festive', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'The day', venue: 'The way home', family: 'With blessings', gallery: 'Our home', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { us: { src: `${LIB}05-couples/couple-navy-lilac-b.webp`, alt: 'A sample photograph of a couple' }, boy: { src: `${LIB}32-family-moments/family-children-bubbles.webp`, alt: 'A sample photograph of children' }, dadi: { src: `${LIB}06-seniors/couple-seniors-gold-d.webp`, alt: 'A sample photograph of grandparents' }, rosette: { src: A + 'rosette.svg', alt: '' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Your names or family name (e.g. Ananya & Dev)', subtitleLabel: 'Line below (e.g. Our first home)', dateLabel: 'Date', timeLabel: 'Time' },
    defaults: { 'cover.heading': 'A housewarming', 'cover.subtitle': 'Our first home', 'invite.blessing': '॥ श्री गणेशाय नमः ॥', 'countdown.title': 'Until we open the door',
      'events.title': 'The day at home', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Our new address', 'family.title': 'With the blessings of',
      'gallery.title': 'Our home', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you come home?', 'closing.title': 'Come home soon' } }),

  demo: {
    cover: { partnerA: 'Ananya & Dev', partnerB: '', subtitle: 'Our first home', heading: 'A housewarming', message: 'We have a door of our own now. Come through it, eat with us, and bless the house.', date: '2027-12-05', time: '10:30', city: 'Jaipur, Rajasthan' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Ananya & Dev Mathur (demo)', request: 'invite you to the Griha Pravesh puja and lunch at their new home', message: 'The kalash is ready, the pressure cooker is louder than the doorbell, and there is a chair with your name on it.' },
    countdown: { show: true, title: 'Until we open the door', style: 'classic' },
    events: { show: true, title: 'The day at home', layout: 'spotlight', timer: 'none', items: [
      { name: 'Griha Pravesh puja', date: '2027-12-05', start: '10:30', end: '', venue: 'At the front door (demo)', description: 'We step in with the kalash and begin with Ganesh ji.', style: 'classic', tone: 'auto', dressCode: 'Traditional, something blue' },
      { name: 'Lunch at the new table', date: '2027-12-05', start: '12:30', end: '', venue: 'The dining room (demo)', description: 'Dal baati, gatte and far too many sweets.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'House tour & chai', date: '2027-12-05', start: '15:00', end: '17:00', venue: 'The terrace (demo)', description: 'Every room, every plant, and the view at sunset.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Our new address', showMap: true, locations: [{ label: 'Home', name: 'B-14, Indigo Lane (demo)', address: 'Malviya Nagar, Jaipur, Rajasthan', landmark: 'Two doors after the neem tree (demo)', mapsUrl: '' }], note: 'The address in this demo is illustrative.' },
    family: { show: false, title: 'With the blessings of', blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'Out to dry', items: [{ photo: 'asset:us', caption: 'Us, before the first coat of paint' }, { photo: 'asset:boy', caption: 'The inspectors of the terrace' }, { photo: 'asset:dadi', caption: 'Dadi chose the blue' }] },
    info: { show: true, title: 'Good to know', intro: 'A few things before you ring the bell.', items: [
      { icon: 'clock', title: 'Puja time', text: 'Please come by 10:15 for the puja.' },
      { icon: 'parking', title: 'Parking', text: 'Street parking on Indigo Lane.' },
      { icon: 'gift', title: 'Gifts', text: 'A plant for the balcony, if anything.' },
      { icon: 'food', title: 'Food', text: 'Vegetarian lunch; tell us about allergies.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you come home?', note: 'Please let us know by 28 November.', deadline: '2027-11-28', allowGuestCount: true, maxGuests: 6, askDiet: true },
    closing: { show: true, title: 'Come home soon', message: 'Thank you for helping a house become a home.', signature: 'Ananya & Dev' }
  }
};

export default config;
