import { weddingSchema } from '../../library/wedding.js';
import { countdownStyle, eventDesignFields, eventLayoutFields, sections as shared, ICON_OPTIONS as SHARED_ICONS } from '../../fields.js';
// Template: Mandir Bagh (temple-dawn-wedding-001)
// Scroll-story wedding invitation: carved-door opening → dawn temple → invitation card → peacock garden
// (schedule) → mandap (the couple) → gallery → venues & RSVP → things to know → countdown → lotus-pond finale.
// All artwork is original NYOTLY work (scripts/art/mandir_bagh.py).

const ev = [
  { key: 'name', label: 'Function name', type: 'text', max: 60, required: true, placeholder: 'e.g. Haldi' },
  { key: 'date', label: 'Date', type: 'date', required: true },
  { key: 'start', label: 'Start time', type: 'time', required: true },
  { key: 'end', label: 'End time (optional)', type: 'time' },
  { key: 'venue', label: 'Venue', type: 'text', max: 120 },
  { key: 'description', label: 'Description', type: 'textarea', max: 300 },
  { key: 'photo', label: 'Photo (optional)', type: 'image' },
  ...eventDesignFields
];
const ICON_OPTIONS = [['dress', 'Dress code'], ['weather', 'Weather'], ['parking', 'Parking'], ['stay', 'Stay'], ['transport', 'Travel'], ['food', 'Food'], ['gift', 'Gifts'], ['contact', 'Contact'], ['info', 'Other']];

export const config = {
  id: 'temple-dawn-wedding-001',
  name: 'Mandir Bagh',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  own: true, since: '2026-12-25T20:50:00Z',

  catalogue: {
    opening: 'doors',   // finder: envelope · doors · curtain
    palette: 'sunlit',   // finder: jewel · sunlit · midnight
    style: 'Traditional',
    cover: '/img/designs/mandir-bagh',
    summary: 'Swing the temple bell and the river wakes: a 3D temple on its steps goes from night lamps to sunrise while your guests read by lamplight.',
    formats: ['Invitation website'],
    features: ['A bell your guests swing', '3D temple from night to sunrise', 'A river that moves', 'Invitation read by lamplight', 'Celebrations that arrive by boat', 'Photos over their reflections', 'Four temple bells count the days', 'Baskets of petals for what to wear', 'Milestones to the venue', 'A yes sets a lamp afloat', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/temple-dawn-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Marcellus&family=Hind:wght@400;500;600&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { saffron: '#E07A2E', ivory: '#FBF6EC', rose: '#A2463A', gold: '#B78A42', leaf: '#4E7A3E' }
  },

  opening: { type: 'own', prompt: 'Swing the bell', kicker: 'Wake the river' },
  envelope: { seal: '/seal.webp', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },  // unused fallback

  music: { mood: 'romantic', optIn: true, volume: .35, fadeInMs: 2500 },

  sectionOrder: ['cover', 'invite', 'couple', 'events', 'story', 'countdown', 'family', 'gallery', 'venue', 'stay', 'info', 'contacts', 'faq', 'roots', 'custom', 'rsvp', 'closing'],

  assets: {
    'photo-candle': { alt: 'The couple among lamps', w: 1400, h: 933 }, 'photo-courtyard': { alt: 'A walk through the courtyard', w: 1400, h: 933 },
    'photo-laughing': { alt: 'Laughing together', w: 1400, h: 933 }, 'photo-palace': { alt: 'In the old hall', w: 1400, h: 933 },
    'gallery-1': { alt: 'Marigold garlands and brass lamps', w: 1600, h: 2000 },
    'gallery-2': { alt: 'Two gold rings on burgundy velvet', w: 1600, h: 1600 },
    'gallery-3': { alt: 'Lotus pond at golden hour', w: 1600, h: 1067 },
    'gallery-4': { alt: 'Carved jharokha window with lanterns', w: 1600, h: 2000 },
    'gallery-5': { alt: 'A row of glowing diyas', w: 1600, h: 1067 },
    'gallery-6': { alt: 'Rose petals in gold light', w: 1600, h: 1600 },
    'portrait-a': { alt: 'Illustrated portrait of the groom', w: 800, h: 1000 },
    'portrait-b': { alt: 'Illustrated portrait of the bride', w: 800, h: 1000 }
  },

  // Content fields come from the shared Wedding library; this design only sets its default headings.
  schema: weddingSchema({ defaults: {"cover.heading": "Together with their families", "invite.connector": "weds", "events.title": "Wedding Celebration Timeline", "events.layout": "timeline", "events.timer": "minimal", "couple.title": "Meet the Bride & Groom", "gallery.title": "Almost time to celebrate", "venue.title": "Looking forward to seeing you", "venue.showMap": true, "contacts.title": "For any help", "faq.title": "Questions & answers", "rsvp.title": "Kindly respond", "rsvp.allowGuestCount": true, "rsvp.maxGuests": 5, "info.title": "Things to know", "family.title": "With the blessings of", "family.brideTitle": "Bride's family", "family.groomTitle": "Groom's family", "countdown.title": "The countdown begins", "countdown.style": "classic", "closing.title": "We can’t wait to celebrate with you", "music.enabled": true, "music.track": "auto"} }),

  demo: {
    cover: { partnerA: 'Arjun', partnerB: 'Diya', heading: 'Together with their families', message: 'invite you to celebrate their wedding', date: '2027-02-14', time: '18:30', city: 'Varanasi, Uttar Pradesh' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', hosts: 'Mrs. & Mr. Mishra and Mrs. & Mr. Iyer',
      request: 'request the honour of your presence at the wedding celebration of their children', connector: 'weds',
      message: 'With the blessings of the Almighty and our elders, two families become one.' },
    events: { show: true, title: 'The celebrations', items: [
      { name: 'Haldi', date: '2027-02-13', start: '10:00', end: '', venue: 'Courtyard', description: 'Turmeric, laughter and marigolds.', dressCode: 'Yellow' },
      { name: 'Mehendi', date: '2027-02-13', start: '16:00', end: '', venue: 'Garden terrace', description: 'Henna, music and chai.', dressCode: 'Shades of green' },
      { name: 'Sangeet', date: '2027-02-13', start: '20:00', end: '', venue: 'Lawn', description: 'Both families on the dance floor.', dressCode: 'Bright colours' },
      { name: 'Wedding', date: '2027-02-14', start: '18:30', end: '', venue: 'Temple garden', description: 'Pheras under the evening sky.', dressCode: 'Traditional' },
      { name: 'Reception', date: '2027-02-15', start: '19:30', end: '', venue: 'Ballroom', description: 'Dinner and celebration.', dressCode: 'Evening wear' }
    ]},
    couple: { show: true, title: 'In the morning sun', photoA: '', sideA: 'groom', nameA: 'Arjun', bioA: 'He draws old ghats and hums older songs.', workA: 'Architect', messageA: 'Come for the sunrise. Stay for the kachori.', photoB: '', nameB: 'Diya', bioB: 'She dances, and chooses tea over coffee, always.', workB: 'Kathak dancer', messageB: 'My name means lamp. I did not plan the theme.', },
    story: { show: true, title: 'How we came to the river', intro: '', milestones: [
      { title: 'The same row of lamps', when: 'Dev Deepawali, 2020', text: 'We were both trying to photograph the same lamps, and kept getting into each other’s pictures.', photo: '' },
      { title: 'Countless cups of chai', when: '2021 to 2025', text: 'Two cities, one night train, and a stall at Assi that knows our order.', photo: '' },
      { title: 'One lamp, two names', when: 'Spring 2026', text: 'Arjun set it on the water. Diya read what was written on it.', photo: '' } ], coupleMessage: 'Come and put a lamp on the river with us.' },
    gallery: { show: true, title: 'By the water', items: [{ photo: 'asset:photo-candle', caption: 'Among the lamps' }, { photo: 'asset:photo-courtyard', caption: 'Early, for once' }, { photo: 'asset:photo-laughing', caption: 'The boatman was singing' }, { photo: 'asset:photo-palace', caption: 'After the rain' }] },
    venue: { show: true, title: 'The way to the river', showMap: true, locations: [
      { label: 'Wedding', name: 'Assi Ghat', address: 'Assi Ghat, Varanasi, Uttar Pradesh', mapsUrl: '' },
      { label: 'Reception', name: 'Varanasi city centre', address: 'Godowlia, Varanasi, Uttar Pradesh', mapsUrl: '' }
    ], note: '' },
    contacts: { show: true, title: 'Ask us', items: [{ name: 'Karthik', role: 'Travel and stay', phone: '+91 98765 43210' }] },
    faq: { show: true, title: 'Questions', items: [{ q: 'Can I bring my children?', a: 'Yes, please do. Add them to your count when you reply.' }, { q: 'Will there be boats for elders?', a: 'Yes, with a ramp and a helping hand at both ends.' }] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Set a lamp for us', note: 'Tell us if you can come, and it goes on the river.', deadline: '2027-01-31', allowGuestCount: true, maxGuests: 5 },
    info: { show: true, title: 'Good to know', intro: '', items: [
      { icon: 'dress', title: 'Dress code', text: 'Festive Indian — pastels for Haldi, colour for Sangeet.' },
      { icon: 'weather', title: 'Weather', text: 'Pleasant days, cool evenings (12–24 °C). Bring a shawl.' },
      { icon: 'stay', title: 'Stay', text: 'Rooms are held near the ghats — ask the family.' },
      { icon: 'transport', title: 'Travel', text: 'Varanasi airport is 25 km away; cabs will be arranged.' } ]},
    family: { show: true, title: 'With the blessings of', brideTitle: 'The bride’s family', brideFamily: 'Smt. Lakshmi & Shri Raman Iyer', groomTitle: 'The groom’s family', groomFamily: 'Smt. Sudha & Shri Alok Mishra', message: '', members: [{ name: 'Smt. Kamala Iyer', relation: 'Grandmother of the bride', side: 'bride' }, { name: 'Shri Bholanath Mishra', relation: 'Grandfather of the groom', side: 'groom' }, { name: 'Karthik', relation: 'Brother of the bride', side: 'bride' }, { name: 'Riya', relation: 'Sister of the groom', side: 'groom' }] },
    countdown: { show: true, title: 'Until the bells ring' },
    closing: { show: true, title: 'See you at sunrise', message: 'Thank you for being part of our story.', signature: 'Arjun & Diya' }
  }
};

export default config;
