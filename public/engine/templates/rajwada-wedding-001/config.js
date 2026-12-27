import { weddingSchema } from '../../library/wedding.js';
// Template: Rajwada · राजवाड़ा, "the royal quarter" (rajwada-wedding-001). A complete wedding website, not a card.
// The guest rings a temple bell and receives Ganesh ji's blessing; two garlands tie over the names and the palace opens.
// One long website follows, with a name bar, announcements, a ribbon, a door menu, a bottom bar and a footer:
//   Home (the darbar: couple, monogram, date, live countdown, RSVP) · Events (a turning chakra of celebrations) ·
//   Families (each side on its own revolving gallery, then both together) · Gallery (an exhibition wall + the celebration
//   in real time from guests) · More (our story, the guest journal, venue, RSVP, live updates, wishes, contact, FAQs).
// Every word is the couple's own content; empty parts hide themselves. RSVP, guest links, wishes and guest photos use the
// engine's own backend (rsvp.js, guest-extras.js): nothing here pretends to save.
// ARTWORK: the owner's illustrated artwork goes in `rajwada.art` (one path per slot). An empty slot falls back to drawn
// CSS/SVG ornament (never a stand-in face). The couple's own photos always come first. See docs/rajwada.md.
const A = '/engine/templates/rajwada-wedding-001/assets';
export const config = {
  id: 'rajwada-wedding-001',
  name: 'Rajwada',
  occasion: 'wedding',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',

  catalogue: {
    opening: 'moment', opens: 'Ring the temple bell: Ganesh ji appears in gold light, two garlands tie over your names, and the palace opens', palette: 'rich', style: 'Royal',
    cover: '/img/designs/rajwada',
    summary: 'A complete wedding website. The guest rings a temple bell, Ganesh ji appears in gold light and two garlands tie over your names. Then the guest walks through a palace door at dusk into the couple’s own website: their names at the top, announcements, a live countdown, a turning wheel of celebrations, both families in revolving galleries, a photo exhibition, RSVP, directions, questions, contacts and wishes.',
    formats: ['Invitation website'],
    features: ['Temple-bell opening with Ganesh ji’s blessing', 'Two garlands that tie over your names', 'Your names at the top, an announcement bar and a satin ribbon', 'A palace at dusk that opens as guests scroll', 'Palace-door menu and full footer', 'Live countdown', 'Turning wheel of celebrations', 'Every celebration with time, venue, dress code, map and calendar', 'Bride’s and groom’s families in revolving 3D galleries', 'The bride and the groom: four stories each', 'The little things that make us, us', 'Photo exhibition with full-screen viewing', 'Guest journal: dress code, travel, stay, food, gifts and more', 'Venue with live map and directions', 'Guest RSVP', 'Wishes for the couple', 'Guests share photos, shown after you approve them', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/rajwada-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400;0,6..96,500;0,6..96,600;1,6..96,400;1,6..96,500&family=Pinyon+Script&family=Mulish:wght@300;400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { ivory: '#F8F3E8', maroon: '#74182B', champagne: '#C5A15B', antique: '#A88745', blush: '#E8C8C5', sage: '#A7AD91', ink: '#33231F' }
  },

  dressDots: true,
  own: true,
  opening: { type: 'own', prompt: 'Ring the bell to open your invitation', label: 'Invitation: ring the temple bell for Ganesh ji’s blessing' },
  envelope: { seal: '/seal.webp', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },   // unused fallback
  music: { mood: 'romantic', volume: .35, fadeInMs: 2500 },
  rajwada: {
    // The owner's artwork, one file per slot (transparent PNG or WebP). Empty = the drawn fallback.
    // The owner's artwork (batches of 27 Dec 2026; originals and register in design-library/originals/rajwada). Faces that stand beside
    // a person's name (portraits, family groups) are shown in the demo only: on a real invitation the family's own photos go there.
    art: {
      ganesha: '/engine/templates/rajwada-wedding-001/assets/ganesha.webp',          // opening: the gold line drawing becomes this; the welcome
      couple: '/engine/templates/rajwada-wedding-001/assets/couple-namaste.webp',    // Home, unless the family has added its own photo
      palace: '/engine/templates/rajwada-wedding-001/assets/palace.webp',            // Home, behind the couple
      toran: '/engine/templates/rajwada-wedding-001/assets/toran.webp', lantern: '/engine/templates/rajwada-wedding-001/assets/lantern.webp', petals: '/engine/templates/rajwada-wedding-001/assets/petal-set.webp',
      divider: '/engine/templates/rajwada-wedding-001/assets/orn-lotus.webp',
      bride: '/engine/templates/rajwada-wedding-001/assets/bride.webp', groom: '/engine/templates/rajwada-wedding-001/assets/groom.webp',                 // Our story (demo)
      brideFamily: '/engine/templates/rajwada-wedding-001/assets/bride-family.webp', groomFamily: '/engine/templates/rajwada-wedding-001/assets/groom-family.webp', bothFamilies: '', // Families (demo)
      people: { bride: { father: '/engine/templates/rajwada-wedding-001/assets/bride-father.webp', mother: '/engine/templates/rajwada-wedding-001/assets/bride-mother.webp', grandfather: '/engine/templates/rajwada-wedding-001/assets/bride-grandfather.webp', grandmother: '/engine/templates/rajwada-wedding-001/assets/bride-grandmother.webp', brother: '/engine/templates/rajwada-wedding-001/assets/bride-brother.webp', sister: '/engine/templates/rajwada-wedding-001/assets/bride-sister.webp' },
        groom: { father: '/engine/templates/rajwada-wedding-001/assets/groom-father.webp', mother: '/engine/templates/rajwada-wedding-001/assets/groom-mother.webp', grandfather: '/engine/templates/rajwada-wedding-001/assets/groom-grandfather.webp', grandmother: '/engine/templates/rajwada-wedding-001/assets/groom-grandmother.webp', brother: '/engine/templates/rajwada-wedding-001/assets/groom-brother.webp', sister: '/engine/templates/rajwada-wedding-001/assets/groom-sister.webp' } },
      // Events, by kind of celebration
      events: { roka: '/engine/templates/rajwada-wedding-001/assets/ev-roka.webp', rings: '/engine/templates/rajwada-wedding-001/assets/ev-rings.webp', haldi: '/engine/templates/rajwada-wedding-001/assets/ev-haldi.webp', mehendi: '/engine/templates/rajwada-wedding-001/assets/ev-mehendi.webp', music: '/engine/templates/rajwada-wedding-001/assets/ev-music.webp', cocktail: '/engine/templates/rajwada-wedding-001/assets/ev-lounge.webp',
        dhol: '/engine/templates/rajwada-wedding-001/assets/ev-dhol.webp', garland: '/engine/templates/rajwada-wedding-001/assets/ev-garland.webp', fire: '/engine/templates/rajwada-wedding-001/assets/ev-fire.webp', doli: '/engine/templates/rajwada-wedding-001/assets/ev-doli.webp', griha: '/engine/templates/rajwada-wedding-001/assets/ev-mandir.webp', glasses: '/engine/templates/rajwada-wedding-001/assets/ev-glasses.webp' },
      emblem: { guide: '/engine/templates/rajwada-wedding-001/assets/peacock.webp', families: '/engine/templates/rajwada-wedding-001/assets/kalash.webp', rsvp: '/engine/templates/rajwada-wedding-001/assets/thali.webp', wishes: '/engine/templates/rajwada-wedding-001/assets/diya.webp', live: '/engine/templates/rajwada-wedding-001/assets/conch.webp', contact: '/engine/templates/rajwada-wedding-001/assets/bells.webp' }, // above a chapter's title
      venue: '/engine/templates/rajwada-wedding-001/assets/courtyard.webp',          // Venue
      ring: '/engine/templates/rajwada-wedding-001/assets/ring.webp', ribbon: '/engine/templates/rajwada-wedding-001/assets/ribbon.webp', tender: '/engine/templates/rajwada-wedding-001/assets/couple-tender.webp', // Our story: the couple in a floral ring
      cloudPalace: '/engine/templates/rajwada-wedding-001/assets/cloud-palace.webp', // before the countdown
      trail: '/engine/templates/rajwada-wedding-001/assets/trail.webp', sparks: '/engine/templates/rajwada-wedding-001/assets/sparks.webp', doves: '/engine/templates/rajwada-wedding-001/assets/doves.webp', // light over the events; the closing
      floral: '/engine/templates/rajwada-wedding-001/assets/floral-l.webp',          // corners of the welcome and the story
      farewell: '/engine/templates/rajwada-wedding-001/assets/couple-walk.webp', farewellArch: '/engine/templates/rajwada-wedding-001/assets/flower-arch.webp' // footer
    }
  },
  countdownReveal: 'scratch',   // gold foil over the countdown tiles; remove this line to show the numbers at once
  sectionOrder: ['cover', 'invite', 'countdown', 'couple', 'family', 'events', 'gallery', 'info', 'venue', 'stay', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  eyebrows: { rsvp: 'RSVP' },
  assets: {
    'art-mandap': { alt: 'Painted sample scene: a flower-covered mandap at sunset', w: 1200, h: 1500 },
    'art-pool': { alt: 'Painted sample scene: a palace garden with a reflecting pool', w: 1200, h: 1500 },
    'art-arches': { alt: 'Painted sample scene: arches covered in bougainvillea', w: 1200, h: 1500 },
    'art-lanterns': { alt: 'Painted sample scene: golden lanterns under blossoms', w: 1200, h: 1500 },
    'art-palace': { alt: 'Painted sample scene: a pavilion beside the water', w: 1200, h: 1500 },
    'art-diyas': { alt: 'Painted sample scene: lotus pool with lit diyas', w: 1200, h: 1500 }
  },
  schema: weddingSchema({ defaults: {
    'cover.heading': 'Two souls. One beautiful journey.', 'invite.connector': '&', 'countdown.title': 'Until we say forever', 'countdown.style': 'classic',
    'couple.title': 'Meet the couple', 'family.title': 'Two families, one celebration', 'events.title': 'Our wedding celebrations', 'events.layout': 'spotlight', 'events.timer': 'none',
    'venue.title': 'Venue & location', 'gallery.title': 'Our memories', 'info.title': 'Good to know', 'rsvp.title': 'Will you join us?', 'closing.title': 'With love and gratitude'
  } }),
  demo: {
    cover: { partnerA: 'Janaki', partnerB: 'Amit', heading: 'Two souls. One beautiful journey.', message: 'With the blessings of our families, we invite you to celebrate our wedding', date: '2027-01-29', time: '19:30', city: 'Jaipur, Rajasthan', familyLine: 'The Tiwari and Saxena families (demo)' },
    invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'Smt. & Shri Tiwari and Smt. & Shri Saxena (demo)',
      request: 'request the pleasure of your company at the wedding of their children', connector: '&',
      verse: 'वक्रतुण्ड महाकाय सूर्यकोटि समप्रभ।\nनिर्विघ्नं कुरु मे देव सर्वकार्येषु सर्वदा॥',
      message: 'Our families have waited for this day with full hearts. Come and bless the beginning of a new life together.' },
    countdown: { show: true, title: 'Until we say forever', style: 'classic' },
    couple: { show: true, title: 'Meet the couple',
      nameA: 'Janaki', nicknameA: 'Janu (demo)', bioA: 'Paediatric doctor who paints on Sundays (demo).',
      rootsA: 'Born in Varanasi, raised in Jaipur by a family of teachers. Her grandmother’s courtyard is her favourite place on earth (demo).',
      journeyA: 'MBBS from Jaipur, residency in Delhi, and back home to open a small children’s clinic (demo).',
      worldA: 'Watercolours, old Lata songs, long walks around Jal Mahal and anything with mango in it (demo).',
      secretsA: 'Cries at every film, even comedies. Has named every plant on her balcony (demo).', messageA: 'He makes the busiest day feel calm (demo).',
      nameB: 'Amit', nicknameB: 'Golu (demo)', bioB: 'Civil engineer, weekend cook and the family’s best storyteller (demo).',
      rootsB: 'From Lucknow, the youngest of three, in a joint family where dinner is never for fewer than twelve (demo).',
      journeyB: 'Engineering in Roorkee, bridges in the hills, and now building homes in Jaipur (demo).',
      worldB: 'Cricket at dawn, kebabs at midnight, Kishore Kumar in the car and long drives with the windows down (demo).',
      secretsB: 'Practised his proposal for weeks and still forgot the ring in the car (demo).', messageB: 'She laughed at my worst joke, and I knew (demo).',
      story: 'A wedding in Jaipur, a borrowed umbrella, and a conversation that never really ended (demo).',
      littleThings: [
        { label: 'Favourite food', a: 'Aam ras', b: 'Galouti kebab' },
        { label: 'Song on repeat', a: 'Lag jaa gale', b: 'Pal pal dil ke paas' },
        { label: 'Hobby', a: 'Watercolours', b: 'Cooking for everyone' },
        { label: 'Dream', a: 'A clinic in every village', b: 'A house by the hills' },
        { label: 'Funny fact', a: 'Always early', b: 'Always ten minutes late' } ] },
    family: { show: true, title: 'Two families, one celebration', intro: 'The people who raised us, taught us and will cheer the loudest (demo).',
      brideTitle: 'The bride’s family', brideFamily: 'The Tiwari family of Jaipur (demo)', groomTitle: 'The groom’s family', groomFamily: 'The Saxena family of Lucknow (demo)',
      members: [
        { side: 'bride', relation: 'Father', name: 'Shri Alok Tiwari (demo)', photo: '' },
        { side: 'bride', relation: 'Mother', name: 'Smt. Meera Tiwari (demo)', photo: '' },
        { side: 'bride', relation: 'Grandfather', name: 'Shri Ramesh Tiwari (demo)', photo: '' },
        { side: 'bride', relation: 'Grandmother', name: 'Smt. Kamla Tiwari (demo)', photo: '' },
        { side: 'bride', relation: 'Brother', name: 'Kunal Tiwari (demo)', photo: '' },
        { side: 'bride', relation: 'Sister', name: 'Ritika Tiwari (demo)', photo: '' },
        { side: 'groom', relation: 'Father', name: 'Shri Vivek Saxena (demo)', photo: '' },
        { side: 'groom', relation: 'Mother', name: 'Smt. Sunita Saxena (demo)', photo: '' },
        { side: 'groom', relation: 'Grandfather', name: 'Shri Mohan Saxena (demo)', photo: '' },
        { side: 'groom', relation: 'Grandmother', name: 'Smt. Shanti Saxena (demo)', photo: '' },
        { side: 'groom', relation: 'Brother', name: 'Rahul Saxena (demo)', photo: '' },
        { side: 'groom', relation: 'Sister', name: 'Neha Saxena (demo)', photo: '' } ],
      message: 'Two families. One beautiful bond.' },
    events: { show: true, title: 'Our wedding celebrations', layout: 'spotlight', timer: 'none', items: [
      { name: 'Haldi', date: '2027-01-27', start: '10:00', end: '13:00', venue: 'Tiwari family home, Jaipur (demo)', description: 'Turmeric, marigolds, folk songs and a lot of laughter.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Shades of yellow' },
      { name: 'Mehendi', date: '2027-01-27', start: '16:00', end: '20:00', venue: 'The garden courtyard (demo)', description: 'Henna, dholak and chai as the sun goes down.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Greens and pastels' },
      { name: 'Sangeet', date: '2027-01-28', start: '19:30', end: '', venue: 'The durbar hall (demo)', description: 'Two families, one dance floor, and performances we have practised for weeks.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Glamorous evening wear' },
      { name: 'Baraat', date: '2027-01-29', start: '18:30', end: '', venue: 'From the palace gate (demo)', description: 'Dhol, dancing and the groom’s grand arrival.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Bright safas and festive colours' },
      { name: 'Jaimala & Pheras', date: '2027-01-29', start: '20:30', end: '', venue: 'The lotus mandap (demo)', description: 'Garlands, seven promises and the sacred fire.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Traditional Indian' },
      { name: 'Vidaai', date: '2027-01-30', start: '06:30', end: '', venue: 'Palace courtyard (demo)', description: 'A tender farewell at dawn.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Soft pastels' },
      { name: 'Reception', date: '2027-01-31', start: '19:30', end: '', venue: 'The palace terrace (demo)', description: 'Dinner, music and celebration under the stars.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Maroon, ivory and gold' } ]},
    venue: { show: true, title: 'Venue & location', showMap: true, name: 'A palace in Jaipur (demo venue)', address: 'Amer Road, Jaipur, Rajasthan', landmark: 'Opposite Jal Mahal (demo)',
      parking: 'Valet at the main gate; parking for 200 cars (demo).', valet: true, transport: 'Shuttles from the guest hotels every 30 minutes (demo).', publicTransport: 'Jaipur Junction is 25 minutes by car; Jaipur airport 35 minutes (demo).', note: 'The venue in this demo is illustrative.' },
    stay: { show: true, title: 'Your stay', intro: 'Rooms are held for our guests (demo).', hotels: [
        { name: 'The palace guest wing (demo)', address: 'Amer Road, Jaipur', rooms: 'Rooms held for wedding guests', checkIn: '14:00', checkOut: '12:00', note: 'Mention the Tiwari–Saxena wedding when you book (demo).' } ],
      pickup: 'Airport and railway station pickups on 26–29 January (demo).', shuttles: [{ route: 'Jaipur airport → venue (demo)', times: 'Every hour, 26–29 Jan' }], contacts: [] },
    gallery: { show: true, title: 'Our memories', items: [
      { photo: 'asset:art-pool', caption: 'Where it began · sample artwork', album: 'The Beginning' },
      { photo: 'asset:art-arches', caption: 'Our first walk · sample artwork', album: 'The Beginning' },
      { photo: 'asset:art-lanterns', caption: 'Festival nights · sample artwork', album: 'Beautiful Memories' },
      { photo: 'asset:art-diyas', caption: 'Diwali together · sample artwork', album: 'Pre-wedding Moments' },
      { photo: 'asset:art-palace', caption: 'The promise · sample artwork', album: 'Engagement' },
      { photo: 'asset:art-mandap', caption: 'Forever begins · sample artwork', album: 'Forever Together' } ]},
    info: { show: true, title: 'Good to know', intro: 'Everything you need, one page at a time.', items: [
      { icon: 'food', title: 'Food & dining', text: 'A vegetarian Rajasthani and Awadhi buffet, chaat counters and a mithai table, with Jain options on request (demo).' },
      { icon: 'weather', title: 'Travel & weather', text: 'Sunny days and cold nights in January. Bring a warm shawl or jacket for the evenings (demo).' },
      { icon: 'gift', title: 'Gifts', text: 'Your presence is our present. If you wish to bless us, a card is more than enough (demo).' },
      { icon: 'info', title: 'Special requests', text: 'Tell us about accessibility or dietary needs in your RSVP and we will take care of it (demo).' } ]},
    contacts: { show: true, title: 'We are here to help', intro: 'Lost, late or simply excited? Call or message us (demo numbers).', items: [
      { name: 'Kunal Tiwari (demo)', role: 'Bride’s brother', phone: '+91 00000 00001', whatsapp: true },
      { name: 'Rahul Saxena (demo)', role: 'Groom’s brother', phone: '+91 00000 00002', whatsapp: true },
      { name: 'Hospitality desk (demo)', role: 'Travel and rooms', phone: '+91 00000 00003', whatsapp: true } ]},
    faq: { show: true, title: 'Everything you may ask', items: [
      { q: 'How do I tell you I am coming?', a: 'Tap RSVP, choose the celebrations you will join and tell us how many of you are coming (demo).' },
      { q: 'What should I wear?', a: 'Every celebration has its own colours. You will find them on its ticket and in the guest notebook (demo).' },
      { q: 'Can I bring my children?', a: 'Of course. Please add them to your RSVP so we can plan seating and food (demo).' },
      { q: 'Is there a place to change at the venue?', a: 'Yes, changing rooms are kept near the main hall for every function (demo).' },
      { q: 'What time should I arrive for the pheras?', a: 'Please be seated by 8:15 PM; the muhurat is at 8:45 PM (demo).' },
      { q: 'May I take photos?', a: 'Please do. On the wedding day you can add them from your personal link (demo).' } ] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Will you join us?', note: 'Please let us know by 15 January.', deadline: '2027-01-15', allowGuestCount: true, maxGuests: 6, askEvents: true, askDiet: true },
    closing: { show: true, title: 'With love and gratitude', monogram: 'J & A', message: 'Some celebrations last a day. Beautiful memories last forever.', coupleMessage: 'We can’t wait to celebrate with you.', signature: 'Janaki & Amit' }
  }
};
export default config;
