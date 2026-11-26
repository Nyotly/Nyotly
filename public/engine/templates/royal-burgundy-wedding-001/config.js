import { countdownStyle, eventDesignFields, eventLayoutFields, sections as shared } from '../../fields.js';

// Template: Royal Burgundy Wedding (royal-burgundy-wedding-001)
// Everything visual or structural about this design lives here or in theme.css.
// Customer content is NOT stored here — only the demo sample shown in previews.

const ev = [
  { key: 'name', label: 'Function name', type: 'text', max: 60, required: true, placeholder: 'e.g. Sangeet' },
  { key: 'date', label: 'Date', type: 'date', required: true },
  { key: 'start', label: 'Start time', type: 'time', required: true },
  { key: 'end', label: 'End time (optional)', type: 'time' },
  { key: 'venue', label: 'Venue', type: 'text', max: 120 },
  { key: 'description', label: 'Description', type: 'textarea', max: 300 },
  { key: 'photo', label: 'Photo (optional)', type: 'image' },
  ...eventDesignFields
];

export const config = {
  id: 'royal-burgundy-wedding-001',
  name: 'Royal Burgundy',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',

  // How this design appears on the website catalogue.
  catalogue: {
    opening: 'envelope',   // finder: envelope · doors · curtain
    palette: 'jewel',   // finder: jewel · sunlit · midnight
    style: 'Royal',
    cover: '/img/designs/royal-wedding',
    summary: 'A deep burgundy envelope with a gold wax seal opens in golden light to reveal your wedding invitation.',
    formats: ['Invitation website'],
    features: ['Animated envelope opening', 'Live countdown', 'Multi-function schedule', 'Venue with Google Maps', 'Photo gallery', 'Guest RSVP', 'Family & blessings', 'Edit any time after purchase'],
    price: 499 // set when pricing is approved
  },

  theme: {
    stylesheet: '/engine/templates/royal-burgundy-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Pinyon+Script&family=Mukta:wght@400;500;600&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Manrope:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { burgundy: '#650D25', plum: '#24152F', gold: '#B78A42', goldLight: '#F2B84B', ivory: '#F7F3EE' }
  },

  envelope: {
    style: 'full-screen-four-flap',
    render3d: true, // real-time 3D opening on capable devices (CSS version is the fallback)
    seal: '/seal.webp',
    prompt: 'Tap the seal to open',
    // Milliseconds. Mobile uses mobileScale. Reduced motion skips straight to the reveal.
    timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 },
    mobileScale: 0.85
  },

  // Background music (engine standard). 'mood' picks from the NYOTLY library; owners can change the track.
  music: { mood: 'romantic', volume: .35, fadeInMs: 2500 },

  // Order of sections on the invitation page. Cover is always first and always shown.
  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'couple', 'venue', 'gallery', 'info', 'family', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eventsLayout: 'spotlight', countdownStyle: 'flap',
  eyebrows: { countdown: 'Save the date', events: 'The celebrations', couple: 'The couple', venue: 'Where we celebrate', gallery: 'Moments', info: 'For our guests', family: 'With love', contacts: 'Need anything?', faq: 'Good to know', rsvp: 'RSVP' },

  // Built-in artwork customers may use (served from ./assets/<name>.webp and <name>-800.webp).
  assets: {
    'portrait-a': { alt: 'Illustrated portrait of the groom (demo)', w: 800, h: 1000 },
    'portrait-b': { alt: 'Illustrated portrait of the bride (demo)', w: 800, h: 1000 },
    'venue-palace': { alt: 'Illustration of a palace courtyard at dusk', w: 1600, h: 1067 },
    'gallery-1': { alt: 'Marigold garlands and brass lamps', w: 1600, h: 2000 },
    'gallery-2': { alt: 'Two gold rings on burgundy velvet', w: 1600, h: 1600 },
    'gallery-3': { alt: 'Lotus pond at golden hour', w: 1600, h: 1067 },
    'gallery-4': { alt: 'Carved jharokha window with lanterns', w: 1600, h: 2000 },
    'gallery-5': { alt: 'A row of glowing diyas', w: 1600, h: 1067 },
    'gallery-6': { alt: 'Rose petals in gold light', w: 1600, h: 1600 }
  },

  schema: {
    sections: [
      { key: 'cover', label: 'Main details', fields: [
        { key: 'partnerA', label: 'First name', type: 'text', max: 30, required: true, placeholder: 'Amit' },
        { key: 'partnerB', label: 'Second name', type: 'text', max: 30, required: true, placeholder: 'Janaki' },
        { key: 'heading', label: 'Opening line', type: 'text', max: 80, default: 'Together with their families' },
        { key: 'message', label: 'Invitation message', type: 'textarea', max: 300 },
        { key: 'date', label: 'Wedding date', type: 'date', required: true },
        { key: 'time', label: 'Wedding time', type: 'time', required: true },
        { key: 'city', label: 'City', type: 'text', max: 60 }
      ]},
      shared.invite(),
      { key: 'countdown', label: 'Countdown', toggleable: true, fields: [
        { key: 'title', label: 'Heading', type: 'text', max: 60, default: 'The celebration begins in' },
        countdownStyle('flap')
      ]},
      { key: 'events', label: 'Wedding events', toggleable: true, fields: [
        { key: 'title', label: 'Heading', type: 'text', max: 60, default: 'Schedule of events' },
        ...eventLayoutFields('spotlight'),
        { key: 'items', label: 'Functions', type: 'list', maxItems: 10, itemLabel: 'Function', itemFields: ev }
      ]},
      { key: 'venue', label: 'Venue', toggleable: true, fields: [
        { key: 'title', label: 'Heading', type: 'text', max: 60, default: 'The venue' },
        { key: 'name', label: 'Venue name', type: 'text', max: 100 },
        { key: 'address', label: 'Address', type: 'textarea', max: 250 },
        { key: 'mapsUrl', label: 'Google Maps link', type: 'url', help: 'Open the place in Google Maps, tap Share, and paste the link here.' },
        { key: 'photo', label: 'Venue photo', type: 'image' },
        { key: 'note', label: 'Note for guests', type: 'textarea', max: 200 }
      ]},
      { key: 'gallery', label: 'Gallery', toggleable: true, fields: [
        { key: 'title', label: 'Heading', type: 'text', max: 60, default: 'Our moments' },
        { key: 'items', label: 'Photos', type: 'list', maxItems: 12, itemLabel: 'Photo', itemFields: [
          { key: 'photo', label: 'Photo', type: 'image', required: true },
          { key: 'caption', label: 'Caption', type: 'text', max: 80 }
        ]}
      ]},
      shared.couple(),
      shared.info(),
      { key: 'family', label: 'Family details', toggleable: true, fields: [
        { key: 'blessing', label: 'Blessing (optional)', type: 'text', max: 80, placeholder: '॥ श्री गणेशाय नमः ॥' },
        { key: 'title', label: 'Heading', type: 'text', max: 60, default: 'With the blessings of' },
        { key: 'brideTitle', label: "Bride's family heading", type: 'text', max: 60, default: "Bride's family" },
        { key: 'brideFamily', label: "Bride's family", type: 'textarea', max: 300 },
        { key: 'groomTitle', label: "Groom's family heading", type: 'text', max: 60, default: "Groom's family" },
        { key: 'groomFamily', label: "Groom's family", type: 'textarea', max: 300 },
        { key: 'message', label: 'Family message', type: 'textarea', max: 300 }
      ]},
      shared.contacts(),
      shared.faq(),
      shared.custom(),
      { key: 'rsvp', label: 'RSVP settings', toggleable: true, fields: [
        { key: 'title', label: 'Heading', type: 'text', max: 60, default: 'Kindly respond' },
        { key: 'note', label: 'Note', type: 'textarea', max: 200 },
        { key: 'deadline', label: 'Respond by (optional)', type: 'date' },
        { key: 'allowGuestCount', label: 'Ask how many guests are coming', type: 'toggle', default: true },
        { key: 'maxGuests', label: 'Maximum guests per reply', type: 'number', min: 1, max: 20, default: 5 }
      ]},
      { key: 'closing', label: 'Closing message', toggleable: true, fields: [
        { key: 'title', label: 'Heading', type: 'text', max: 60, default: 'We hope to see you there' },
        { key: 'message', label: 'Message', type: 'textarea', max: 300 },
        { key: 'signature', label: 'Signed', type: 'text', max: 80 }
      ]}
    ]
  },

  // Fictional sample. Shown in previews and the public demo; always labelled as a demo.
  demo: {
    cover: {
      partnerA: 'Amit', partnerB: 'Janaki', heading: 'Together with their families',
      message: 'With the blessings of our families, we invite you to celebrate the beginning of our forever.',
      date: '2027-02-20', time: '17:00', city: 'Jaipur, Rajasthan'
    },
    countdown: { show: true, title: 'The celebration begins in', style: 'flap' },
    events: { show: true, title: 'The celebrations', layout: 'spotlight', timer: 'minimal', items: [
      { name: 'Mehendi', date: '2027-02-19', start: '16:00', end: '19:00', venue: 'Demo venue, Jaipur', description: 'An afternoon of henna, music and marigolds.', photo: 'asset:gallery-1', style: 'photo', tone: 'auto', dressCode: 'Shades of green', mapsUrl: '' },
      { name: 'Sangeet', date: '2027-02-19', start: '20:00', end: '', venue: 'Demo venue, Jaipur', description: 'An evening of song and dance with both families.', photo: 'asset:gallery-5', style: 'arch', tone: 'auto', dressCode: 'Indo-western glam', mapsUrl: '' },
      { name: 'Wedding Ceremony', date: '2027-02-20', start: '17:00', end: '', venue: 'Demo venue, Jaipur', description: 'The pheras at golden hour.', photo: 'asset:gallery-2', style: 'classic', tone: 'auto', dressCode: 'Traditional Indian', mapsUrl: '' },
      { name: 'Reception', date: '2027-02-20', start: '20:30', end: '', venue: 'Demo venue, Jaipur', description: 'Dinner and celebration under the stars.', photo: '', style: 'minimal', tone: 'auto', dressCode: '', mapsUrl: '' }
    ]},
    venue: {
      show: true, title: 'The venue', name: 'Demo Venue (fictional)',
      address: 'Jaipur, Rajasthan — a sample location for this demo invitation.',
      mapsUrl: 'https://www.google.com/maps/search/?api=1&query=Jaipur%2C%20Rajasthan',
      photo: 'asset:venue-palace', note: 'This venue is fictional. The map opens Jaipur city.'
    },
    gallery: { show: true, title: 'Our moments', items: [
      { photo: 'asset:gallery-1', caption: 'Marigolds & brass' },
      { photo: 'asset:gallery-2', caption: 'Two rings' },
      { photo: 'asset:gallery-3', caption: 'Golden hour' },
      { photo: 'asset:gallery-4', caption: 'Pink City windows' },
      { photo: 'asset:gallery-5', caption: 'Diyas' },
      { photo: 'asset:gallery-6', caption: 'Petals' }
    ]},
    family: {
      show: true, blessing: '॥ श्री गणेशाय नमः ॥', title: 'With the blessings of',
      brideTitle: "Bride's family", brideFamily: 'Mrs. & Mr. Sharma (demo)\nGrandparents, uncles, aunts and cousins',
      groomTitle: "Groom's family", groomFamily: 'Mrs. & Mr. Mehta (demo)\nGrandparents, uncles, aunts and cousins',
      message: 'Your presence will make our celebration complete.'
    },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', hosts: 'Mrs. & Mr. Sharma and Mrs. & Mr. Mehta (demo)', request: 'request the pleasure of your company at the wedding celebrations of their children', connector: 'weds', message: '' },
    couple: { show: true, title: 'About the bride & groom', photoA: 'asset:portrait-a', bioA: 'Architect from Jaipur who loves old havelis and older songs.', photoB: 'asset:portrait-b', bioB: 'Kathak dancer and chai enthusiast who never misses a sunrise.',
      story: 'We met at a friend’s Diwali party and talked until the last diya burnt out.\nFive years, two cities and many cups of chai later, we are ready for forever.\nWe would love you to be there.' },
    info: { show: true, title: 'Good to know', intro: 'A few details to help you enjoy every moment.', items: [
      { icon: 'dress', title: 'Dress code', text: 'Festive Indian. Each function has its own colour — see the event cards.' },
      { icon: 'parking', title: 'Parking', text: 'Valet parking at the main gate. Free for all guests.' },
      { icon: 'stay', title: 'Stay', text: 'Rooms are reserved for outstation guests — ask the family.' },
      { icon: 'weather', title: 'Weather', text: 'Pleasant days, cool evenings (12–24 °C). Carry a shawl.' } ]},
    contacts: { show: true, title: 'For any help', items: [
      { name: 'Rohit (demo)', role: 'Bride’s brother', phone: '+91 00000 00001', whatsapp: true },
      { name: 'Kavya (demo)', role: 'Hospitality & travel', phone: '+91 00000 00002', whatsapp: true } ]},
    faq: { show: true, title: 'Questions & answers', items: [
      { q: 'Can I bring my children?', a: 'Of course — little ones are very welcome at every function.' },
      { q: 'Is there a gift registry?', a: 'Your presence is the greatest gift. Blessings only, please.' } ]},
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Kindly respond', note: 'Please let us know if you can join us.', deadline: '2027-02-05', allowGuestCount: true, maxGuests: 5 },
    closing: { show: true, title: 'We hope to see you there', message: 'Thank you for being part of our story.', signature: 'Amit & Janaki' }
  }
};

export default config;
