// The look this design had until 2026-12-30T10:01:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { celebrationSchema } from '../../../library/celebration.js';
// Template: Kantha (kantha-baby-001) — Baby & children celebrations. Design studio batch 4, 19 Dec 2026.
// Concept: a grandmother's kantha. The cloth is plain until the guest runs a finger over it; the running stitches come up behind, until two fish and a lotus swim in a ring
// (own.js). Below: a stitched handkerchief, a pincushion, patches of old sarees, quilt pockets, a cotton reel, a button tin, a sewn-in label, and a quilt to fold.
// Artwork: original NYOTLY drawings; the medallion is motif.json, stitched live.


export const config = {
  id: 'kantha-baby-001',
  name: 'Kantha',
  occasion: 'baby-shower',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'celebration', titleSuffix: 'Baby celebration invitation',

  catalogue: {
    opening: 'moment', opens: 'Run a finger over the cloth', palette: 'pastel', style: 'Traditional',
    cover: '/img/designs/kantha-baby',
    summary: 'A grandmother’s kantha quilt: the cloth is plain until your guest runs a finger over it. Stitches come up wherever it goes, until two fish and a lotus are swimming in a ring.',
    formats: ['Invitation website'],
    features: ['Stitches that follow a finger', 'Small motifs to add', 'Letter on a stitched handkerchief', 'Days on a pincushion', 'Patches of old sarees for every hour', 'Photos in quilt pockets', 'A cotton reel that unrolls to the house', 'Buttons to turn over', 'A sewn-in label with the guest’s name', 'A quilt to fold away'],
    price: 499   // placeholder, same as Moon Cradle; the owner sets the real price (a site-wide override may apply)
  },

  theme: {
    stylesheet: '/engine/templates/kantha-baby-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Young+Serif&family=Nunito:ital,wght@0,400;0,600;0,700;0,800;1,400&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { cotton: '#F7EFE2', indigo: '#2F3E73', madder: '#C2473B', marigold: '#E2A23B', leaf: '#5E8A5A', blush: '#E7A9A0' }
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:51:00Z',
  live: true,
  opening: { type: 'own', kickerHi: 'शुभ आगमन', kicker: 'Thread by thread, for you', sayKick: 'With love for', prompt: 'Run a finger over the cloth', label: 'Invitation: a quilt that is stitched by hand' },
  music: { mood: 'cheerful', volume: .3, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the days', events: 'The day', venue: 'Where', family: 'With love', gallery: 'Little moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
  assets: { mother: { src: '/assets/nyotly-birthday/32-family-moments/family-mother-hug.webp', alt: 'A sample photograph of a mother and child' }, elder: { src: '/assets/nyotly-birthday/32-family-moments/family-grandparents-blessing.webp', alt: 'A sample photograph of a family with grandparents' } },

  schema: celebrationSchema({
    cover: { nameLabel: 'Little one’s name (e.g. Mishti)', subtitleLabel: 'The celebration (e.g. Annaprashan)', dateLabel: 'Date', timeLabel: 'Time' },
    defaults: { 'cover.heading': 'With love and blessings', 'countdown.title': 'Until the first spoonful',
      'events.title': 'The day', 'events.layout': 'spotlight', 'events.timer': 'none', 'venue.title': 'Where', 'family.title': 'With love from',
      'gallery.title': 'Little moments', 'info.title': 'Good to know', 'contacts.title': 'For any help', 'faq.title': 'Questions & answers', 'rsvp.title': 'Will you come and bless her?', 'closing.title': 'Thank you for your blessings' } }),

  demo: {
    cover: { partnerA: 'Mishti', partnerB: '', subtitle: 'Annaprashan · her first rice', heading: 'With love and blessings', message: 'Six months old, and ready for her first spoonful of payesh. Come and bless her.', date: '2027-05-16', time: '11:00', city: 'Kolkata, West Bengal' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Tara & Kabir Sen', request: 'invite you to the Annaprashan of their daughter', message: 'Her thakuma has finished the kantha, the payesh is on the stove, and Mishti has two teeth ready for the occasion.' },
    countdown: { show: true, title: 'Until the first spoonful', style: 'classic' },
    events: { show: true, title: 'The day', layout: 'spotlight', timer: 'none', items: [
      { name: 'Annaprashan puja', date: '2027-05-16', start: '11:00', end: '', venue: 'Our home', description: 'A small puja with the family priest; Mishti sits on her mamu’s lap.', style: 'classic', tone: 'auto', dressCode: 'Traditional, soft colours' },
      { name: 'Mukhe Bhaat, the first rice', date: '2027-05-16', start: '12:00', end: '', venue: 'Our home', description: 'Her first taste of payesh, and the little tray of things she might pick for her future.', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Lunch', date: '2027-05-16', start: '12:45', end: '15:30', venue: 'The terrace', description: 'Bhaat, dal, five kinds of bhaja, fish and mishti doi.', style: 'classic', tone: 'auto', dressCode: '' } ]},
    venue: { show: true, title: 'Where', showMap: true, locations: [{ label: 'Home', name: 'Sen Bari', address: 'Jodhpur Park, Kolkata, West Bengal', landmark: 'Near the lake', mapsUrl: '' }], parking: 'Parking on the lane outside.', note: 'The address shown here is illustrative.' },
    family: { show: false, title: 'With love from', blessing: '', brideTitle: 'Grandparents', brideFamily: '', groomTitle: '', groomFamily: '', message: '' },
    gallery: { show: true, title: 'Kept in the pockets', items: [{ photo: 'asset:elder', caption: 'The hands that stitched it' }, { photo: 'asset:mother', caption: 'Mine was the blue one' }] },
    info: { show: true, title: 'Good to know', intro: 'A few gentle notes for the day.', items: [
      { icon: 'clock', title: 'Timing', text: 'The puja begins at 11; the first rice is at noon.' },
      { icon: 'gift', title: 'Gifts', text: 'Your blessings are all she needs.' },
      { icon: 'food', title: 'Lunch', text: 'Fish and vegetarian dishes; tell us about allergies.' },
      { icon: 'info', title: 'Little ones', text: 'Children are welcome; there is a quiet room for naps.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    stay: { show: false, title: 'Stay', hotels: [], shuttles: [], contacts: [] },
    rsvp: { show: true, title: 'Will you come and bless her?', note: 'Please let us know by 9 May.', deadline: '2027-05-09', allowGuestCount: true, maxGuests: 6 },
    closing: { show: true, title: 'Thank you for your blessings', message: 'She is lucky to have every one of you.', signature: 'Tara, Kabir & Mishti' }
  }
};

export default config;
