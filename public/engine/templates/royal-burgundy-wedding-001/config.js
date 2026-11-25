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
  { key: 'photo', label: 'Photo (optional)', type: 'image' }
];

export const config = {
  id: 'royal-burgundy-wedding-001',
  name: 'Royal Burgundy',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',

  // How this design appears on the website catalogue.
  catalogue: {
    style: 'Royal',
    cover: '/img/designs/royal-wedding',
    summary: 'A deep burgundy envelope with a gold wax seal opens in golden light to reveal your wedding invitation.',
    formats: ['Invitation website'],
    features: ['Animated envelope opening', 'Live countdown', 'Multi-function schedule', 'Venue with Google Maps', 'Photo gallery', 'Guest RSVP', 'Family & blessings', 'Edit any time after purchase'],
    price: 499 // set when pricing is approved
  },

  theme: {
    stylesheet: '/engine/templates/royal-burgundy-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Pinyon+Script&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Manrope:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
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
  sectionOrder: ['cover', 'countdown', 'events', 'venue', 'gallery', 'family', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Save the date', events: 'The celebrations', venue: 'Where we celebrate', gallery: 'Moments', family: 'With love', rsvp: 'RSVP' },

  // Built-in artwork customers may use (served from ./assets/<name>.webp and <name>-800.webp).
  assets: {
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
        { key: 'partnerA', label: 'First name', type: 'text', max: 30, required: true, placeholder: 'Aarav' },
        { key: 'partnerB', label: 'Second name', type: 'text', max: 30, required: true, placeholder: 'Meera' },
        { key: 'heading', label: 'Opening line', type: 'text', max: 80, default: 'Together with their families' },
        { key: 'message', label: 'Invitation message', type: 'textarea', max: 300 },
        { key: 'date', label: 'Wedding date', type: 'date', required: true },
        { key: 'time', label: 'Wedding time', type: 'time', required: true },
        { key: 'city', label: 'City', type: 'text', max: 60 }
      ]},
      { key: 'countdown', label: 'Countdown', toggleable: true, fields: [
        { key: 'title', label: 'Heading', type: 'text', max: 60, default: 'The celebration begins in' }
      ]},
      { key: 'events', label: 'Wedding events', toggleable: true, fields: [
        { key: 'title', label: 'Heading', type: 'text', max: 60, default: 'Schedule of events' },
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
      { key: 'family', label: 'Family details', toggleable: true, fields: [
        { key: 'blessing', label: 'Blessing (optional)', type: 'text', max: 80, placeholder: '॥ श्री गणेशाय नमः ॥' },
        { key: 'title', label: 'Heading', type: 'text', max: 60, default: 'With the blessings of' },
        { key: 'brideTitle', label: "Bride's family heading", type: 'text', max: 60, default: "Bride's family" },
        { key: 'brideFamily', label: "Bride's family", type: 'textarea', max: 300 },
        { key: 'groomTitle', label: "Groom's family heading", type: 'text', max: 60, default: "Groom's family" },
        { key: 'groomFamily', label: "Groom's family", type: 'textarea', max: 300 },
        { key: 'message', label: 'Family message', type: 'textarea', max: 300 }
      ]},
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
      partnerA: 'Aarav', partnerB: 'Meera', heading: 'Together with their families',
      message: 'With the blessings of our families, we invite you to celebrate the beginning of our forever.',
      date: '2027-02-20', time: '17:00', city: 'Jaipur, Rajasthan'
    },
    countdown: { show: true, title: 'The celebration begins in' },
    events: { show: true, title: 'Schedule of events', items: [
      { name: 'Mehendi', date: '2027-02-19', start: '17:00', end: '', venue: 'Demo venue, Jaipur', description: 'An afternoon of henna, music and marigolds.', photo: '' },
      { name: 'Sangeet', date: '2027-02-19', start: '19:00', end: '', venue: 'Demo venue, Jaipur', description: 'An evening of song and dance with both families.', photo: '' },
      { name: 'Wedding Ceremony', date: '2027-02-20', start: '17:00', end: '', venue: 'Demo venue, Jaipur', description: 'The pheras at golden hour.', photo: '' },
      { name: 'Reception', date: '2027-02-20', start: '20:00', end: '', venue: 'Demo venue, Jaipur', description: 'Dinner and celebration under the stars.', photo: '' }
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
    rsvp: { show: true, title: 'Kindly respond', note: 'Please let us know if you can join us.', deadline: '2027-02-05', allowGuestCount: true, maxGuests: 5 },
    closing: { show: true, title: 'We hope to see you there', message: 'Thank you for being part of our story.', signature: 'Aarav & Meera' }
  }
};

export default config;
