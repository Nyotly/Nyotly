import { weddingSchema } from '../../library/wedding.js';
// Template: Swarn Sutra · स्वर्ण सूत्र, "the golden thread" (swarn-sutra-wedding-001). The NYOTLY wedding experience.
// One golden thread runs through the whole invitation: it ties the envelope, turns the wheel of celebrations, hangs the
// framed memories, binds the wedding journal, and at the end ties the two names together.
//   Opening (own.js): a velvet night with drifting gold dust; an embossed champagne envelope floats in and leans toward the
//   guest's finger; the gold wax seal carries the couple's initials. Tap it → the seal splits, the flap turns back on its
//   maroon-and-gold lining, the card rises out and fills the screen.
//   Page (own.js): main invitation · Two souls, two stories · families in a 3D coverflow · the wheel of celebrations ·
//   memories hanging on golden strings · the wedding journal (sticky notes) · RSVP · a closing that fades to gold.
// Every word is live text from the content; empty parts hide themselves. Nothing here invents photos: the demo gallery
// uses painted sample scenes (labelled) and portraits fall back to monograms.
// Artwork: scripts/art/swarn_sutra.py, from NYOTLY library pieces (ivory-floral-wedding, royal-mirror-garden) + code.
const A = '/engine/templates/swarn-sutra-wedding-001/assets';
const LIB = '/library';
export const config = {
  id: 'swarn-sutra-wedding-001',
  name: 'Swarn Sutra',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',

  catalogue: {
    opening: 'envelope', opens: 'Tap the gold wax seal, the envelope opens and the card rises out', palette: 'rich', style: 'Royal',
    cover: '/img/designs/swarn-sutra',
    summary: 'The NYOTLY wedding experience. A golden thread ties an embossed envelope under a gold wax seal with your initials; tap it and the envelope opens into a palace-window invitation, a wheel of celebrations in their own colours, families in 3D, memories that glide past as you scroll, and everything guests need, from dress code and map to stay and wishes.',
    formats: ['Invitation website'],
    features: ['Full-screen envelope tied with a golden thread', 'Gold wax seal with your initials', 'Palace-window invitation with a swinging medallion', 'Shri Ganesh invitation with a lotus halo', 'Scratch the gold coin to reveal the date', 'Temple-bell countdown', 'Wheel of celebrations, each in its own colour', 'Two souls, two stories: tap to discover the couple', 'Families in a 3D gallery', 'Memories that glide past as you scroll', 'Dress code for every celebration', 'Venue map with live Google Map', 'Parking & travel', 'Stay with check-in times', 'Good-to-know notes', 'Wishes for the couple', 'Directions & add to calendar', 'Guest RSVP', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/swarn-sutra-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Pinyon+Script&family=Jost:wght@300;400;500;600&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { maroon: '#5C1220', night: '#2A0A12', gold: '#C9A24E', champagne: '#EAD9B8', ivory: '#FBF6EC', blush: '#E8C4C0', sage: '#9FAE93', ink: '#3B2A24' }
  },

  dressDots: true,
  own: true,   // a new design: no former look to keep (no 'since')
  opening: { type: 'own', prompt: 'Tap the seal to open your invitation', label: 'Invitation: an embossed envelope sealed with gold wax',
    art: { inside: `${A}/inside.webp`, pocket: `${A}/pocket.webp`, flap: `${A}/flap.webp`, flapin: `${A}/flapin.webp`, seal: `${A}/seal.webp`, card: `${A}/card-800.webp` } },
  envelope: { seal: `${A}/seal.webp`, timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },   // unused fallback
  music: { mood: 'romantic', volume: .35, fadeInMs: 2500 },
  swarn: {   // the page's own art (own.js)
    card: `${A}/card`, frame: `${LIB}/royal-mirror-garden/frames/rmg-029-frame-portrait-v1.webp`, oval: `${LIB}/royal-mirror-garden/extras/rmg-x35-frame-oval-lotus-v1.webp`,
    string: `${LIB}/royal-mirror-garden/frames/rmg-032-hanging-string-01-v1.webp`, divider: `${LIB}/royal-mirror-garden/extras/rmg-x04-divider-lotus-gold-v1.webp`,
    medallion: `${LIB}/royal-mirror-garden/extras/rmg-x02-medallion-maroon-v1.webp`, corner: `${LIB}/royal-mirror-garden/florals/rmg-010-corner-01-v1-800.webp`,
    icons: { 'haldi': 'haldi', 'mehendi|mehndi': 'mehendi', 'sangeet|cocktail|music': 'sangeet', 'phera|vivah|wedding|shaadi|mandap|jaimala|varmala': 'vivah', 'reception|party': 'reception', 'dinner|lunch|bhoj|feast': 'dinner', 'baraat|vidaai|vidai|doli': 'baraat' }
  },
  eventIcons: { 'haldi': `${LIB}/ivory-floral-wedding/icons/ivory-icon-haldi-v1.webp` },
  sectionOrder: ['cover', 'invite', 'countdown', 'couple', 'family', 'events', 'gallery', 'info', 'venue', 'stay', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { countdown: 'Counting the moments', couple: 'Meet the couple', family: 'Meet our families', events: 'The celebrations', gallery: 'Our memories', info: 'Good to know', faq: 'Questions', rsvp: 'RSVP' },
  assets: {
    'art-mandap': { alt: 'Painted sample scene: a flower-covered mandap at sunset', w: 1200, h: 1500 },
    'art-pool': { alt: 'Painted sample scene: a palace garden with a reflecting pool', w: 1200, h: 1500 },
    'art-arches': { alt: 'Painted sample scene: arches covered in bougainvillea', w: 1200, h: 1500 },
    'art-lanterns': { alt: 'Painted sample scene: golden lanterns under blossoms', w: 1200, h: 1500 },
    'art-palace': { alt: 'Painted sample scene: a pavilion beside the water', w: 1200, h: 1500 },
    'art-diyas': { alt: 'Painted sample scene: lotus pool with lit diyas', w: 1200, h: 1500 }
  },
  schema: weddingSchema({ defaults: {
    'cover.heading': 'Together with their families', 'invite.connector': 'weds', 'countdown.title': 'Counting every moment until', 'countdown.style': 'classic',
    'couple.title': 'Two souls, two stories', 'family.title': 'Meet our families', 'events.title': 'The wheel of celebrations', 'events.layout': 'spotlight', 'events.timer': 'none',
    'venue.title': 'The venue', 'gallery.title': 'Our memories', 'info.title': 'The wedding journal', 'rsvp.title': 'Will you join us?', 'closing.title': 'Thank you for being part of our story'
  } }),
  demo: {
    cover: { partnerA: 'Janaki', partnerB: 'Amit', heading: 'Together with their families', message: 'invite you to celebrate their wedding', date: '2027-02-19', time: '19:00', city: 'Udaipur, Rajasthan', familyLine: 'Daughter of the Sharma family · Son of the Verma family (demo)' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'The Sharma and Verma families (demo)',
      request: 'request the honour of your presence at the wedding of their children', connector: 'weds',
      verse: 'वक्रतुण्ड महाकाय सूर्यकोटि समप्रभ।\nनिर्विघ्नं कुरु मे देव सर्वकार्येषु सर्वदा॥',
      message: 'Two families, one golden thread. Your blessings will make our celebration complete.' },
    countdown: { show: true, title: 'Counting every moment until', style: 'classic' },
    couple: { show: true, title: 'Two souls, two stories',
      nameA: 'Janaki', nicknameA: 'Jaanu (demo)', bioA: 'Architect, dreamer and the family’s unofficial DJ (demo).',
      rootsA: 'Grew up in Jaipur with her parents and a younger brother. The family’s roots are in a small village near Ajmer (demo).',
      eduA: 'B.Arch, School of Planning and Architecture (demo)', workA: 'Conservation architect (demo)', journeyA: 'Restored her first haveli at 26 (demo).',
      hobbiesA: 'Sketching old doorways, ghazals and long train journeys', worldA: 'Loves monsoon evenings, masala chai and a well-organised bookshelf (demo).',
      secretsA: 'Still sleeps with the light on during thunderstorms. Dreams of opening a tiny bookshop café (demo).', messageA: 'He makes ordinary days feel like festivals (demo).',
      nameB: 'Amit', nicknameB: 'Bittu (demo)', bioB: 'Engineer by day, cook by night, storyteller always (demo).',
      rootsB: 'From Lucknow, with two older sisters and a house full of cousins. Ancestral home in Barabanki (demo).',
      eduB: 'B.Tech, IIT Kanpur (demo)', workB: 'Product engineer (demo)', journeyB: 'Ran his first full marathon last winter (demo).',
      hobbiesB: 'Cooking biryani, cricket on Sundays and old Hindi films', worldB: 'Will stop for every street-food stall and every sunset (demo).',
      secretsB: 'Practised his proposal in front of the mirror for a month. Dreams of a road trip across the Himalayas (demo).', messageB: 'She laughed at my worst joke, and I knew (demo).',
      story: 'Two cities, two families and one golden thread that kept pulling us closer (demo).',
      littleThings: [
        { label: 'Favourite food', a: 'Dal baati churma', b: 'Lucknowi biryani' },
        { label: 'Song on repeat', a: 'Old ghazals', b: '90s Bollywood' },
        { label: 'Dream destination', a: 'Kyoto in spring', b: 'Ladakh by road' },
        { label: 'Always late for', a: 'Nothing, ever', b: 'Everything, sorry' },
        { label: 'Funny habit', a: 'Names every plant', b: 'Hums while cooking' } ] },
    family: { show: true, title: 'Meet our families', intro: 'Two families, one celebration (demo).',
      brideTitle: 'The bride’s family', brideFamily: 'Smt. & Shri Sharma (demo)', groomTitle: 'The groom’s family', groomFamily: 'Smt. & Shri Verma (demo)',
      members: [
        { side: 'bride', relation: 'Parents', name: 'Smt. & Shri Sharma (demo)', photo: '' },
        { side: 'bride', relation: 'Grandparents', name: 'Smt. & Shri Sharma (demo)', photo: '' },
        { side: 'bride', relation: 'Brother', name: 'Rohan Sharma (demo)', photo: '' },
        { side: 'groom', relation: 'Parents', name: 'Smt. & Shri Verma (demo)', photo: '' },
        { side: 'groom', relation: 'Grandmother', name: 'Smt. Verma (demo)', photo: '' },
        { side: 'groom', relation: 'Sisters', name: 'Neha & Pooja Verma (demo)', photo: '' },
        { side: 'both', relation: 'Both families', name: 'The Sharma & Verma families (demo)', photo: '' } ],
      message: 'With love and blessings from both families.' },
    events: { show: true, title: 'The wheel of celebrations', layout: 'spotlight', timer: 'none', items: [
      { name: 'Roka', date: '2027-02-15', start: '18:00', end: '', venue: 'Sharma family home (demo)', description: 'The families exchange blessings and sweets.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Festive pastels' },
      { name: 'Haldi', date: '2027-02-17', start: '10:00', end: '', venue: 'Courtyard of the haveli (demo)', description: 'Turmeric, marigolds and a lot of laughter.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Shades of yellow' },
      { name: 'Mehendi', date: '2027-02-17', start: '16:00', end: '', venue: 'Lakeside lawn (demo)', description: 'Henna, folk songs and sunset by the water.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Greens and pastels' },
      { name: 'Sangeet', date: '2027-02-18', start: '19:30', end: '', venue: 'The durbar hall (demo)', description: 'Two families, one dance floor.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Glamorous evening wear' },
      { name: 'Baraat', date: '2027-02-19', start: '17:30', end: '', venue: 'From the palace gate (demo)', description: 'Dhol, dancing and the groom’s grand arrival.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Bright safas and festive colours' },
      { name: 'Jaimala & Pheras', date: '2027-02-19', start: '19:00', end: '', venue: 'Mandap by the lake (demo)', description: 'Garlands, seven promises and the sacred fire.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Traditional Indian' },
      { name: 'Vidaai', date: '2027-02-20', start: '06:00', end: '', venue: 'Palace courtyard (demo)', description: 'A tender farewell at dawn.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Soft whites and pastels' },
      { name: 'Reception', date: '2027-02-20', start: '20:00', end: '', venue: 'Palace terrace (demo)', description: 'Dinner, toasts and celebration.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Maroon, ivory and gold' } ]},
    venue: { show: true, title: 'The venue', showMap: true, name: 'Lakeside palace (demo venue)', address: 'Lake Pichola, Udaipur, Rajasthan', landmark: 'Near the city palace ghats (demo)',
      parking: 'Valet parking at the main gate (demo).', valet: true, transport: 'Shuttles from the guest hotels every 30 minutes (demo).', note: 'The venue in this demo is illustrative.' },
    stay: { show: true, title: 'Your stay', intro: 'Rooms are held for our guests (demo).', hotels: [
        { name: 'Lakeside palace guest wing (demo)', address: 'Lake Pichola, Udaipur', rooms: 'Rooms held for wedding guests', checkIn: '14:00', checkOut: '12:00', note: 'Mention the Sharma–Verma wedding when you book (demo).' } ],
      pickup: 'Airport and railway station pickups on 17–19 February (demo).', shuttles: [{ route: 'Udaipur airport → venue (demo)', times: 'Every hour, 17–19 Feb' }], contacts: [] },
    gallery: { show: true, title: 'Our memories', items: [
      { photo: 'asset:art-pool', caption: 'Where it began · sample artwork', album: 'The Beginning' },
      { photo: 'asset:art-arches', caption: 'The first walk · sample artwork', album: 'The Beginning' },
      { photo: 'asset:art-lanterns', caption: 'Festival nights · sample artwork', album: 'Beautiful Memories' },
      { photo: 'asset:art-diyas', caption: 'Diwali together · sample artwork', album: 'Beautiful Memories' },
      { photo: 'asset:art-palace', caption: 'The promise · sample artwork', album: 'Forever Together' },
      { photo: 'asset:art-mandap', caption: 'Forever begins · sample artwork', album: 'Forever Together' } ]},
    info: { show: true, title: 'The wedding journal', intro: 'Everything you need, one note at a time.', items: [
      { icon: 'dress', title: 'Dress code', text: 'Each celebration has its own colours. Turn the wheel to see them.' },
      { icon: 'food', title: 'Food & dining', text: 'Vegetarian Rajasthani and Awadhi menus, with Jain options on request (demo).' },
      { icon: 'weather', title: 'Weather', text: 'Pleasant days and cool evenings, 12–26 °C. Bring a light shawl for the lakeside (demo).' },
      { icon: 'gift', title: 'Gifts', text: 'Your presence is our present. If you wish to bless us, a card is more than enough (demo).' },
      { icon: 'info', title: 'Special requests', text: 'Tell us about accessibility or dietary needs in your RSVP and we will take care of it (demo).' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: false, title: 'Questions', items: [] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Will you join us?', note: 'Please let us know by 1 February.', deadline: '2027-02-01', allowGuestCount: true, maxGuests: 6, askEvents: true, askDiet: true },
    closing: { show: true, title: 'Thank you for being part of our story', monogram: 'J & A', message: 'Some celebrations last a day. Beautiful memories last forever. Thank you for being part of our story.', coupleMessage: 'We can’t wait to celebrate with you.', signature: 'Janaki & Amit' }
  }
};
export default config;
