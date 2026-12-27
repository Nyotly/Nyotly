// The look this design had until 2026-12-27T20:47:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { weddingSchema } from '../../../library/wedding.js';
import { countdownStyle, eventDesignFields, eventLayoutFields, sections as shared, ICON_OPTIONS as SHARED_ICONS } from '../../../fields.js';
// Template: Rangmanch (velvet-stage-wedding-001)
// Glitter & curtain opening: the guest wipes away red glitter, velvet curtains part, spotlights find the
// couple's names written on stage. Then a classic one-page invitation in velvet, gold and ivory.
// All artwork is original NYOTLY work (CSS/canvas, no images copied from references).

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
  id: 'velvet-stage-wedding-001',
  name: 'Rangmanch',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',

  catalogue: {
    opening: 'curtain',   // finder: envelope · doors · curtain
    palette: 'midnight',   // finder: jewel · sunlit · midnight
    style: 'Cinematic',
    cover: '/img/designs/rangmanch',
    summary: 'Wipe away the glitter, watch velvet curtains part and your names appear in the spotlight.',
    formats: ['Invitation website'],
    features: ['Glitter & curtain opening', 'Names written on stage', 'Invitation card with blessing', 'Function timeline', 'Meet the couple', 'Photo gallery', 'Venues with map & tabs', 'Guest RSVP', 'Things to know', 'Live countdown', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/velvet-stage-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Great+Vibes&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,400&family=Manrope:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { velvet: '#8E0F22', night: '#12040A', gold: '#E7C27A', ivory: '#FBF4EA' }
  },

  decor: { cover: [{ cls: 'vs-top', src: '/engine/templates/velvet-stage-wedding-001/assets/valance.svg' }, { cls: 'vs-foot', src: '/engine/templates/velvet-stage-wedding-001/assets/footlights.svg' }] },
  opening: {
    type: 'glitter',
    glitter: ['#B3122E', '#D6283F', '#7E0A1E', '#E0485A'],
    curtain: '#8E0F22', stage: '#12040A',
    kicker: 'An invitation is hiding under the glitter',
    prompt: 'Swipe away the glitter', hint: 'or simply tap',
    line: 'invite you to celebrate their wedding'
  },

  music: { mood: 'romantic', volume: .35, fadeInMs: 2500 },

  sectionOrder: ['cover', 'invite', 'events', 'couple', 'story', 'roots', 'gallery', 'venue', 'stay', 'rsvp', 'info', 'family', 'contacts', 'faq', 'custom', 'countdown', 'closing'],

  assets: {
    'gallery-1': { alt: 'Marigold garlands and brass lamps', w: 1600, h: 2000 },
    'gallery-2': { alt: 'Two gold rings on burgundy velvet', w: 1600, h: 1600 },
    'gallery-3': { alt: 'Lotus pond at golden hour', w: 1600, h: 1067 },
    'gallery-4': { alt: 'Carved jharokha window with lanterns', w: 1600, h: 2000 },
    'gallery-5': { alt: 'A row of glowing diyas', w: 1600, h: 1067 },
    'gallery-6': { alt: 'Rose petals in gold light', w: 1600, h: 1600 },
    'portrait-a': { alt: 'Illustrated portrait of the groom (demo)', w: 800, h: 1000 },
    'portrait-b': { alt: 'Illustrated portrait of the bride (demo)', w: 800, h: 1000 }
  },

  // Content fields come from the shared Wedding library; this design only sets its default headings.
  schema: weddingSchema({ defaults: {"cover.heading": "Together with their families", "invite.connector": "weds", "events.title": "Wedding Celebration Timeline", "events.layout": "timeline", "events.timer": "minimal", "couple.title": "Meet the Bride & Groom", "gallery.title": "Almost time to celebrate", "venue.title": "Looking forward to seeing you", "venue.showMap": true, "contacts.title": "For any help", "faq.title": "Questions & answers", "rsvp.title": "Kindly respond", "rsvp.allowGuestCount": true, "rsvp.maxGuests": 5, "info.title": "Things to know", "family.title": "With the blessings of", "family.brideTitle": "Bride's family", "family.groomTitle": "Groom's family", "countdown.title": "The countdown begins", "countdown.style": "classic", "closing.title": "We can’t wait to celebrate with you", "music.enabled": true, "music.track": "auto"} }),

  demo: {
    cover: { partnerA: 'Kabir', partnerB: 'Anaya', heading: 'Together with their families', message: 'invite you to celebrate their wedding', date: '2027-03-20', time: '19:00', city: 'Jaipur, Rajasthan' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', hosts: 'Mrs. & Mr. Malhotra and Mrs. & Mr. Rao (demo)',
      request: 'request the honour of your presence at the wedding celebration of their children', connector: 'weds',
      message: 'With the blessings of the Almighty and our elders, two families become one.' },
    events: { show: true, title: 'Wedding Celebration Timeline', items: [
      { name: 'Haldi', date: '2027-03-19', start: '10:00', end: '', venue: 'Courtyard (demo)', description: 'Turmeric, laughter and marigolds.' },
      { name: 'Mehendi', date: '2027-03-19', start: '16:00', end: '', venue: 'Garden terrace (demo)', description: 'Henna, music and chai.' },
      { name: 'Sangeet', date: '2027-03-19', start: '20:00', end: '', venue: 'Lawn (demo)', description: 'Both families on the dance floor.' },
      { name: 'Wedding', date: '2027-03-20', start: '19:00', end: '', venue: 'Palace courtyard (demo)', description: 'Pheras under the stars.' },
      { name: 'Reception', date: '2027-03-21', start: '19:30', end: '', venue: 'Ballroom (demo)', description: 'Dinner and celebration.' }
    ]},
    couple: { show: true, title: 'Meet the Bride & Groom', photoA: 'asset:portrait-a', bioA: 'Film editor · knows every Kishore song', photoB: 'asset:portrait-b', bioB: 'Theatre director · never misses a curtain call',
      story: 'We met backstage at a college play — he forgot his lines, she whispered them from the wings.\nEight years and many encores later, we are ready for our favourite scene.\nTake your seats; the show is about to begin.' },
    gallery: { show: true, title: 'Almost time to celebrate', items: [
      { photo: 'asset:gallery-4', caption: 'Looking forward to seeing you' }, { photo: 'asset:gallery-1', caption: 'Marigolds' }, { photo: 'asset:gallery-3', caption: 'Golden hour' },
      { photo: 'asset:gallery-5', caption: 'Diyas' }, { photo: 'asset:gallery-2', caption: 'Rings' }, { photo: 'asset:gallery-6', caption: 'Petals' } ]},
    venue: { show: true, title: 'Looking forward to seeing you', showMap: true, locations: [
      { label: 'Wedding', name: 'Jaipur city palace area (demo venue)', address: 'City Palace, Jaipur, Rajasthan', mapsUrl: '' },
      { label: 'Reception', name: 'Jaipur MI Road (demo venue)', address: 'MI Road, Jaipur, Rajasthan', mapsUrl: '' }
    ], note: 'All venues in this demo are illustrative.' },
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Kindly respond', note: 'Please let us know if you can join us.', deadline: '2027-03-05', allowGuestCount: true, maxGuests: 5 },
    info: { show: true, title: 'Things to know', intro: 'A few thoughtful details to help you enjoy every moment of the celebrations.', items: [
      { icon: 'dress', title: 'Dress code', text: 'Festive Indian — pastels for Haldi, colour for Sangeet.' },
      { icon: 'weather', title: 'Weather', text: 'Warm days, pleasant evenings (18–32 °C).' },
      { icon: 'stay', title: 'Stay', text: 'Rooms are held near the venue — ask the family.' },
      { icon: 'transport', title: 'Travel', text: 'Jaipur airport is 12 km away; cabs will be arranged.' } ]},
    family: { show: false, title: 'With the blessings of', brideTitle: "Bride's family", brideFamily: '', groomTitle: "Groom's family", groomFamily: '', message: '' },
    countdown: { show: true, title: 'The countdown begins' },
    closing: { show: true, title: 'We can’t wait to celebrate with you', message: 'Thank you for being part of our story.', signature: 'Kabir & Anaya' }
  }
};

export default config;
