// The look this design had until 2026-12-27T23:10:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { weddingSchema } from '../../../library/wedding.js';
import { countdownStyle, eventDesignFields, eventLayoutFields, sections as shared, ICON_OPTIONS as SHARED_ICONS } from '../../../fields.js';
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
  layout: 'story',

  catalogue: {
    opening: 'doors',   // finder: envelope · doors · curtain
    palette: 'sunlit',   // finder: jewel · sunlit · midnight
    style: 'Traditional',
    cover: '/img/designs/mandir-bagh',
    summary: 'Turn a brass key, open a carved door and walk into a dawn temple garden — an illustrated, scroll-told wedding journey.',
    formats: ['Invitation website'],
    features: ['Key & door opening', 'Scroll-told illustrated scenes', 'Invitation card with blessing', 'Function timeline', 'Meet the couple', 'Photo gallery', 'Venues with map & tabs', 'Guest RSVP', 'Things to know', 'Live countdown', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/temple-dawn-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,400&family=Manrope:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { saffron: '#E07A2E', ivory: '#FBF6EC', rose: '#A2463A', gold: '#B78A42', leaf: '#4E7A3E' }
  },

  opening: {
    type: 'door',
    frame: 'door-frame', left: 'door-left', right: 'door-right',
    doorway: [10, 27.3, 80, 72.7],          // the opening inside the frame image, in %
    view: ['dawn-sky', 'dawn-hills', 'dawn-temple'],
    kicker: 'An invitation awaits',
    prompt: 'Turn the key to enter',
    wall: '#5A1A0E'
  },
  envelope: { seal: '/seal.webp', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },  // unused fallback

  music: { mood: 'romantic', volume: .35, fadeInMs: 2500 },
  gallery: { variant: 'arc' },

  scenes: [
    { id: 'dawn', preset: 'zoom-into', mode: 'backdrop', glow: true, zoom: 1.8, focus: '50% 70%', sections: ['cover'],
      layers: [{ src: 'dawn-sky', depth: 0, className: 'sky' }, { src: 'dawn-hills', depth: 1 }, { src: 'dawn-temple', depth: 2 }, { src: 'dawn-front', depth: 3 },
               { src: 'garland', depth: 0, className: 'overlay garland-l', sizes: '40vw' }, { src: 'garland', depth: 0, className: 'overlay garland-r', sizes: '40vw' }] },
    { id: 'garden', preset: 'push-through', mode: 'banner', sections: ['events'],
      layers: [{ src: 'garden-back', depth: 0 }, { src: 'garden-front', depth: 1 }] },
    { id: 'mandap', preset: 'rise', mode: 'banner', sections: ['couple'], layers: [{ src: 'mandap', depth: 0 }] },
    { id: 'blossom', preset: 'frame-in', mode: 'frame', sections: ['countdown'],
      layers: [{ src: 'branch-left', className: 'side-l', sizes: '40vw' }, { src: 'branch-right', className: 'side-r', sizes: '40vw' }] },
    { id: 'pond', preset: 'settle', mode: 'finale', sections: ['closing'], layers: [{ src: 'pond', depth: 0 }] }
  ],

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
    cover: { partnerA: 'Arjun', partnerB: 'Diya', heading: 'Together with their families', message: 'invite you to celebrate their wedding', date: '2027-02-14', time: '18:30', city: 'Varanasi, Uttar Pradesh' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', hosts: 'Mrs. & Mr. Mishra and Mrs. & Mr. Iyer (demo)',
      request: 'request the honour of your presence at the wedding celebration of their children', connector: 'weds',
      message: 'With the blessings of the Almighty and our elders, two families become one.' },
    events: { show: true, title: 'Wedding Celebration Timeline', items: [
      { name: 'Haldi', date: '2027-02-13', start: '10:00', end: '', venue: 'Courtyard (demo)', description: 'Turmeric, laughter and marigolds.' },
      { name: 'Mehendi', date: '2027-02-13', start: '16:00', end: '', venue: 'Garden terrace (demo)', description: 'Henna, music and chai.' },
      { name: 'Sangeet', date: '2027-02-13', start: '20:00', end: '', venue: 'Lawn (demo)', description: 'Both families on the dance floor.' },
      { name: 'Wedding', date: '2027-02-14', start: '18:30', end: '', venue: 'Temple garden (demo)', description: 'Pheras under the evening sky.' },
      { name: 'Reception', date: '2027-02-15', start: '19:30', end: '', venue: 'Ballroom (demo)', description: 'Dinner and celebration.' }
    ]},
    couple: { show: true, title: 'Meet the Bride & Groom', photoA: 'asset:portrait-a', bioA: 'Architect · loves old ghats and older songs', photoB: 'asset:portrait-b', bioB: 'Classical dancer · tea over coffee, always',
      story: 'We met on the ghats of Varanasi during Dev Deepawali, both trying to photograph the same row of lamps.\nSix years, two cities and countless cups of chai later, we are ready to begin our forever.\nCome, celebrate with us.' },
    gallery: { show: true, title: 'Almost time to celebrate', items: [
      { photo: 'asset:gallery-4', caption: 'Looking forward to seeing you' }, { photo: 'asset:gallery-1', caption: 'Marigolds' }, { photo: 'asset:gallery-3', caption: 'Golden hour' },
      { photo: 'asset:gallery-5', caption: 'Diyas' }, { photo: 'asset:gallery-2', caption: 'Rings' }, { photo: 'asset:gallery-6', caption: 'Petals' } ]},
    venue: { show: true, title: 'Looking forward to seeing you', showMap: true, locations: [
      { label: 'Wedding', name: 'Assi Ghat (demo venue)', address: 'Assi Ghat, Varanasi, Uttar Pradesh', mapsUrl: '' },
      { label: 'Reception', name: 'Varanasi city centre (demo venue)', address: 'Godowlia, Varanasi, Uttar Pradesh', mapsUrl: '' }
    ], note: 'All venues in this demo are illustrative.' },
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & answers', items: [] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Kindly respond', note: 'Please let us know if you can join us.', deadline: '2027-01-31', allowGuestCount: true, maxGuests: 5 },
    info: { show: true, title: 'Things to know', intro: 'A few thoughtful details to help you enjoy every moment of the celebrations.', items: [
      { icon: 'dress', title: 'Dress code', text: 'Festive Indian — pastels for Haldi, colour for Sangeet.' },
      { icon: 'weather', title: 'Weather', text: 'Pleasant days, cool evenings (12–24 °C). Bring a shawl.' },
      { icon: 'stay', title: 'Stay', text: 'Rooms are held near the ghats — ask the family.' },
      { icon: 'transport', title: 'Travel', text: 'Varanasi airport is 25 km away; cabs will be arranged.' } ]},
    family: { show: false, title: 'With the blessings of', brideTitle: "Bride's family", brideFamily: '', groomTitle: "Groom's family", groomFamily: '', message: '' },
    countdown: { show: true, title: 'The countdown begins' },
    closing: { show: true, title: 'We can’t wait to celebrate with you', message: 'Thank you for being part of our story.', signature: 'Arjun & Diya' }
  }
};

export default config;
