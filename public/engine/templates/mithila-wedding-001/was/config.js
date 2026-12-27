// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { weddingSchema } from '../../../library/wedding.js';
// Template: Mithila Wedding — Madhubani Heritage (mithila-wedding-001)
// Kohbar door opening → painted cover frame → invitation card → the couple (Mithila portraits or the couple's photos)
// → our story → roots & traditions (gotra, mool, ancestral village) → celebrations (Tilak … Reception, each with its own
// artwork) → the sacred fire (mandap) → venue → gallery → good to know (Mithila icons) → RSVP → closing.
// Artwork: NYOTLY Design Library · Mithila Wedding (design-library/mithila-wedding, catalogue.json). This template keeps a
// versioned snapshot in ./assets (scripts/art/mithila_template.py) so published invitations never change unexpectedly.

export const config = {
  id: 'mithila-wedding-001',
  name: 'Mithila Wedding',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',

  catalogue: {
    opening: 'doors',     // finder: envelope · doors · curtain
    palette: 'sunlit',    // finder: jewel · sunlit · midnight  (vermilion, turmeric and ivory)
    style: 'Traditional',
    cover: '/img/designs/mithila-wedding',
    summary: 'Open painted Kohbar doors into a Madhubani wedding — fish, peacocks, lotus and bamboo, with Tilak to Kohbar and your family roots.',
    formats: ['Invitation website'],
    features: ['Kohbar door opening', 'Madhubani painted cover', 'Meet the couple', 'Our story', 'Roots: gotra, mool & village', 'Tilak to Kohbar timeline', 'Sacred fire section', 'Venue & directions', 'Photo gallery', 'Good to know', 'Guest RSVP with dietary needs', 'Live countdown', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/mithila-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Manrope:wght@400;500;600;700&family=Tiro+Devanagari+Hindi:ital@0;1&display=swap',
    palette: { vermilion: '#C62828', turmeric: '#F2C94C', leaf: '#477A42', ivory: '#FFF5E5', ink: '#1B1715', gold: '#B68A3A' }
  },

  // Kohbar doors (Design Library: mithila-wedding-entrance) open onto the mandap (mithila-wedding-mandap).
  opening: {
    type: 'door',
    frame: 'door-frame', left: 'door-left', right: 'door-right',
    doorway: [14.51, 25.66, 71.21, 64.08],
    view: ['mandap-view'],
    kicker: 'शुभ विवाह · You are invited',
    prompt: 'Turn the key to open the Kohbar doors',
    wall: '#7A1A12'
  },
  envelope: { seal: '/seal.webp', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },   // unused fallback

  music: { mood: 'romantic', volume: .35, fadeInMs: 2500 },
  gallery: { variant: 'grid' },

  sectionOrder: ['cover', 'invite', 'couple', 'story', 'roots', 'family', 'countdown', 'events', 'custom', 'venue', 'stay', 'gallery', 'info', 'contacts', 'faq', 'rsvp', 'closing'],
  eyebrows: { couple: 'वर · वधू', story: 'Our journey', roots: 'मिथिला', family: 'आशीर्वाद', countdown: 'शुभ मुहूर्त', events: 'The celebrations', venue: 'Where we celebrate', stay: 'For our guests', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },

  assets: {
    'bride': { alt: 'Mithila illustration of the bride (demo)', w: 614, h: 768 },
    'groom': { alt: 'Mithila illustration of the groom (demo)', w: 672, h: 840 },
    'couple': { alt: 'Bride and groom together, Mithila painting', w: 659, h: 824 },
    'kohbar': { alt: 'The couple at the sacred fire under bamboo, sun and moon', w: 764, h: 764 },
    'mandap': { alt: 'Mithila wedding mandap with the sacred fire', w: 781, h: 838 },
    'havan': { alt: 'Havan and pheras, Mithila painting', w: 753, h: 503 },
    'mehendi': { alt: 'Bridal mehendi hands, Mithila painting', w: 780, h: 503 },
    'doli': { alt: 'Wedding doli, Mithila painting', w: 753, h: 494 },
    'baraat': { alt: 'Baraat procession, Mithila painting', w: 780, h: 494 },
    'ev-tilak': { alt: 'Puja thali for Tilak', w: 189, h: 142 },
    'ev-haldi': { alt: 'Haldi bowl with marigolds', w: 185, h: 139 },
    'ev-matkor': { alt: 'Kalash for Matkor', w: 201, h: 151 },
    'ev-kohbar': { alt: 'Kohbar motif with bamboo, sun and moon', w: 185, h: 139 },
    'ev-reception': { alt: 'Sweets for the reception', w: 181, h: 136 },
    'peacock': { alt: 'Mithila peacock', w: 652, h: 652 },
    'fish': { alt: 'Mithila fish pair with lotus', w: 780, h: 520 }
  },

  // Content fields come from the shared Wedding library; this design only sets its default headings.
  schema: weddingSchema({ defaults: {
    'cover.heading': 'With the blessings of our elders', 'invite.connector': 'weds', 'invite.blessing': '॥ श्री गणेशाय नमः ॥',
    'couple.title': 'The Bride & the Groom', 'story.title': 'Our Story', 'roots.title': 'Our Roots & Traditions', 'family.title': 'With the blessings of',
    'countdown.title': 'The auspicious day draws near', 'countdown.style': 'classic', 'events.title': 'Wedding Celebrations', 'events.layout': 'spotlight', 'events.timer': 'minimal',
    'venue.title': 'Venue & Directions', 'stay.title': 'Stay & Travel', 'gallery.title': 'Moments', 'info.title': 'Good to Know', 'contacts.title': 'For any help',
    'faq.title': 'Questions & Answers', 'rsvp.title': 'Kindly Respond', 'closing.title': 'With Love & Blessings'
  } }),

  demo: {
    cover: { partnerA: 'Gauri', partnerB: 'Shashank', heading: 'With the blessings of our elders', message: 'invite you to celebrate their wedding', date: '2027-02-26', time: '19:00', city: 'Madhubani, Bihar' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends',
      verse: 'मंगलम् भगवान विष्णुः मंगलम् गरुडध्वजः।\nमंगलम् पुण्डरीकाक्षः मंगलाय तनो हरिः॥',
      hosts: 'Smt. & Shri Jha and Smt. & Shri Mishra (demo)', request: 'request the pleasure of your company at the wedding of their children', connector: 'weds',
      message: 'In the tradition of Mithila, two families come together under the Kohbar — and we would love you to be there.' },
    couple: { show: true, title: 'The Bride & the Groom',
      photoA: 'asset:bride', nameA: 'Gauri', bioA: 'Daughter of Smt. & Shri Jha (demo) · teaches Madhubani painting to children', langsA: 'Maithili, Hindi, English', messageA: 'Every fish and lotus I paint now has a little more meaning.',
      photoB: 'asset:groom', nameB: 'Shashank', bioB: 'Son of Smt. & Shri Mishra (demo) · civil engineer who loves old village roads', langsB: 'Maithili, Hindi, English', messageB: 'I came to Madhubani for a project and found my home.' },
    story: { show: true, title: 'Our Story', intro: 'A painting, a festival and two families who already felt like one.',
      firstMet: 'We met at the Sama-Chakeva festival in Madhubani, when Shashank asked Gauri what the clay birds meant — and stayed for the whole story.',
      milestones: [
        { title: 'The first painting', when: 'Kartik 2023', text: 'Gauri painted a pair of fish for Shashank. He still keeps it by his desk.', photo: 'asset:fish' },
        { title: 'The families meet', when: 'Spring 2025', text: 'Tea, laughter and a long conversation about gotra and mool.', photo: 'asset:peacock' }
      ],
      engagement: 'Our families sealed the match with the Tilak ceremony, surrounded by everyone we love.', coupleMessage: 'Two lives, one painting — come, add your colour to it.' },
    roots: { show: true, title: 'Our Roots & Traditions', intro: 'Both our families come from Mithila, the land of Sita, Madhubani painting and Maithili songs.',
      sides: [
        { label: 'The bride’s family', village: 'Ranti (demo)', district: 'Madhubani', state: 'Bihar', gotra: 'Kashyap (demo)', matrigotra: 'Shandilya (demo)', mool: 'Sodarpur (demo)', heritage: 'Painters and teachers for four generations.' },
        { label: 'The groom’s family', village: 'Saurath (demo)', district: 'Madhubani', state: 'Bihar', gotra: 'Vatsa (demo)', matrigotra: 'Bharadwaj (demo)', mool: 'Khauaal (demo)', heritage: 'Farmers and engineers who never miss the Saurath Sabha.' }
      ],
      traditions: [
        { title: 'Kohbar', text: 'The painted bridal chamber — lotus, bamboo, fish and the sun and moon bless the couple.' },
        { title: 'Matkor', text: 'Women of the family bring sacred earth and sing to invite blessings.' },
        { title: 'Chaturthi', text: 'Four days of rituals after the wedding that welcome the couple home.' }
      ] },
    family: { show: true, title: 'With the blessings of', brideTitle: 'The bride’s family', brideFamily: 'Smt. & Shri Jha (demo)\nGrandparents: Smt. & Shri Jha (demo)', groomTitle: 'The groom’s family', groomFamily: 'Smt. & Shri Mishra (demo)\nGrandparents: Smt. & Shri Mishra (demo)', message: '' },
    countdown: { show: true, title: 'The auspicious day draws near', style: 'classic' },
    events: { show: true, title: 'Wedding Celebrations', layout: 'spotlight', timer: 'minimal', items: [
      { name: 'Tilak', date: '2027-02-22', start: '11:00', end: '', venue: 'Bride’s home, Madhubani (demo)', description: 'The bride’s family welcomes the groom with tilak and blessings.', photo: 'asset:ev-tilak', style: 'classic', tone: 'auto', dressCode: 'Traditional — dhoti or kurta, sari' },
      { name: 'Haldi', date: '2027-02-24', start: '10:00', end: '', venue: 'Courtyard (demo)', description: 'Turmeric, songs and marigolds.', photo: 'asset:ev-haldi', style: 'classic', tone: 'haldi', dressCode: 'Yellow' },
      { name: 'Mehendi', date: '2027-02-24', start: '16:00', end: '', venue: 'Garden terrace (demo)', description: 'Henna, Maithili folk songs and chai.', photo: 'asset:mehendi', style: 'arch', tone: 'mehendi', dressCode: 'Shades of green' },
      { name: 'Matkor', date: '2027-02-25', start: '17:00', end: '', venue: 'Village pond (demo)', description: 'Sacred earth, the kalash and songs of the women of the family.', photo: 'asset:ev-matkor', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Vivah', date: '2027-02-26', start: '19:00', end: '', venue: 'Mandap, Madhubani (demo)', description: 'Kanyadaan and the sacred pheras around the fire.', photo: 'asset:havan', style: 'arch', tone: 'wedding', dressCode: 'Red, gold and ivory' },
      { name: 'Kohbar', date: '2027-02-27', start: '10:00', end: '', venue: 'Bride’s home (demo)', description: 'The couple’s first rituals in the painted Kohbar room.', photo: 'asset:ev-kohbar', style: 'classic', tone: 'auto', dressCode: '' },
      { name: 'Reception', date: '2027-03-01', start: '19:30', end: '', venue: 'Darbhanga (demo)', description: 'Dinner, music and celebration with everyone.', photo: 'asset:ev-reception', style: 'classic', tone: 'auto', dressCode: 'Festive' }
    ]},
    custom: { show: true, items: [
      { title: 'The Sacred Fire', photo: 'asset:mandap', text: 'Under the painted mandap, before Agni, Gauri and Shashank will take seven steps together.\n॥ सप्तपदी ॥ — seven promises, one journey.' }
    ]},
    venue: { show: true, title: 'Venue & Directions', showMap: true, locations: [
      { label: 'Wedding', name: 'Madhubani (demo venue)', address: 'Madhubani, Bihar', mapsUrl: '' },
      { label: 'Reception', name: 'Darbhanga (demo venue)', address: 'Darbhanga, Bihar', mapsUrl: '' }
    ], parking: 'Parking is available beside the venue (demo).', note: 'All venues in this demo are illustrative.' },
    stay: { show: false, title: 'Stay & Travel', hotels: [], shuttles: [], contacts: [] },
    gallery: { show: true, title: 'Moments', items: [
      { photo: 'asset:couple', caption: 'Gauri & Shashank' }, { photo: 'asset:kohbar', caption: 'Kohbar' }, { photo: 'asset:baraat', caption: 'Baraat' },
      { photo: 'asset:mehendi', caption: 'Mehendi' }, { photo: 'asset:havan', caption: 'Pheras' }, { photo: 'asset:doli', caption: 'Vidaai' } ]},
    info: { show: true, title: 'Good to Know', intro: 'A few thoughtful details to help you enjoy every celebration.', items: [
      { icon: 'dress', title: 'Dress code', text: 'Traditional Indian — red and yellow are always welcome.' },
      { icon: 'weather', title: 'Weather', text: 'Pleasant days and cool evenings (12–26 °C). Bring a shawl.' },
      { icon: 'stay', title: 'Stay', text: 'Rooms are held in Madhubani town — ask the family.' },
      { icon: 'transport', title: 'Travel', text: 'Darbhanga airport is about 40 km away; cabs will be arranged.' },
      { icon: 'food', title: 'Food', text: 'Traditional Maithil vegetarian feast at every function.' },
      { icon: 'parking', title: 'Parking', text: 'Free parking beside each venue.' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions & Answers', items: [] },
    rsvp: { show: true, title: 'Kindly Respond', note: 'Please let us know if you can join us.', deadline: '2027-02-10', allowGuestCount: true, maxGuests: 6, askEvents: true, askDiet: true, askStay: true, askTransport: true },
    closing: { show: true, title: 'With Love & Blessings', monogram: 'G & S', message: 'Thank you for being part of our story.',
      blessings: 'May the sun and moon of the Kohbar bless this union forever.', coupleMessage: 'We can’t wait to celebrate with you.', signature: 'Gauri & Shashank' }
  }
};

export default config;
