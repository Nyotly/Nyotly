import { weddingSchema } from '../../library/wedding.js';
// Template: Rajwada · राजवाड़ा, "the royal quarter" (rajwada-wedding-001). A complete wedding website, not a card.
// The guest is received at the palace: an ivory envelope with four gold-bordered flaps under a gold wax seal opens in 3D,
// the invitation lifts out and becomes the website. Inside, five wings reached from a bottom bar:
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
    opening: 'envelope', opens: 'Tap the gold wax seal: four flaps open in 3D and the invitation becomes the website', palette: 'rich', style: 'Royal',
    cover: '/img/designs/rajwada',
    summary: 'A complete wedding website. A gold wax seal opens an envelope in 3D, and the invitation becomes a palace of five wings: the couple’s home with a live countdown, a turning wheel of celebrations, both families in revolving galleries, a photo exhibition, and everything guests need, from RSVP and directions to wishes and guest photos.',
    formats: ['Invitation website'],
    features: ['Four-flap envelope that opens in 3D', 'Gold wax seal with your initials', 'A website with five wings and a bottom menu', 'Live countdown', 'Turning wheel of celebrations', 'Every celebration with time, venue, dress code, map and calendar', 'Bride’s and groom’s families in revolving 3D galleries', 'The bride and the groom: four stories each', 'The little things that make us, us', 'Photo exhibition with full-screen viewing', 'Guest journal: dress code, travel, stay, food, gifts and more', 'Venue with live map and directions', 'Guest RSVP', 'Wishes for the couple', 'Guests share photos, shown after you approve them', 'Background music'],
    price: 999
  },

  theme: {
    stylesheet: '/engine/templates/rajwada-wedding-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400;0,6..96,500;0,6..96,600;1,6..96,400;1,6..96,500&family=Parisienne&family=Mulish:wght@300;400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
    palette: { ivory: '#F8F3E8', maroon: '#74182B', champagne: '#C5A15B', antique: '#A88745', blush: '#E8C8C5', sage: '#A7AD91', ink: '#33231F' }
  },

  dressDots: true,
  own: true,
  opening: { type: 'own', prompt: 'Tap the gold seal to open your invitation', label: 'Invitation: an ivory envelope sealed with gold wax' },
  envelope: { seal: '/seal.webp', timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },   // unused fallback
  music: { mood: 'romantic', volume: .35, fadeInMs: 2500 },
  rajwada: {
    // The owner's artwork, one file per slot (transparent PNG or WebP). Empty = the drawn fallback.
    art: {
      ganesha: '',      // invocation above the names (Home, invitation card)
      couple: '',       // hero of Home, closing
      bride: '',        // Our story · the bride
      groom: '',        // Our story · the groom
      brideFamily: '',  // Families · the bride's side (opening card)
      groomFamily: '',  // Families · the groom's side (opening card)
      bothFamilies: '', // Families · together
      baraat: '',       // Events · Baraat card
      palace: '',       // Home backdrop, behind the couple
      floralL: '', floralR: '', // Home and envelope, left and right
      toran: '',        // the garland across the top of Home
      envelope: ''      // ornament on the envelope front
    }
  },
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
    cover: { partnerA: 'Janaki', partnerB: 'Amit', heading: 'Two souls. One beautiful journey.', message: 'With the blessings of our families, we invite you to celebrate our wedding', date: '2027-11-26', time: '19:30', city: 'Jaipur, Rajasthan', familyLine: 'The Tiwari and Saxena families (demo)' },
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
        { side: 'bride', relation: 'Parents', name: 'Smt. Meera & Shri Alok Tiwari (demo)', photo: '' },
        { side: 'bride', relation: 'Grandparents', name: 'Smt. Kamla & Shri Ramesh Tiwari (demo)', photo: '' },
        { side: 'bride', relation: 'Brother', name: 'Kunal Tiwari (demo)', photo: '' },
        { side: 'bride', relation: 'Sister', name: 'Ritika Tiwari (demo)', photo: '' },
        { side: 'groom', relation: 'Parents', name: 'Smt. Sunita & Shri Vivek Saxena (demo)', photo: '' },
        { side: 'groom', relation: 'Grandmother', name: 'Smt. Shanti Saxena (demo)', photo: '' },
        { side: 'groom', relation: 'Brother & bhabhi', name: 'Rahul & Priya Saxena (demo)', photo: '' },
        { side: 'groom', relation: 'Sister', name: 'Neha Saxena (demo)', photo: '' } ],
      message: 'Two families. One beautiful bond.' },
    events: { show: true, title: 'Our wedding celebrations', layout: 'spotlight', timer: 'none', items: [
      { name: 'Haldi', date: '2027-11-24', start: '10:00', end: '13:00', venue: 'Tiwari family home, Jaipur (demo)', description: 'Turmeric, marigolds, folk songs and a lot of laughter.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Shades of yellow' },
      { name: 'Mehendi', date: '2027-11-24', start: '16:00', end: '20:00', venue: 'The garden courtyard (demo)', description: 'Henna, dholak and chai as the sun goes down.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Greens and pastels' },
      { name: 'Sangeet', date: '2027-11-25', start: '19:30', end: '', venue: 'The durbar hall (demo)', description: 'Two families, one dance floor, and performances we have practised for weeks.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Glamorous evening wear' },
      { name: 'Baraat', date: '2027-11-26', start: '18:30', end: '', venue: 'From the palace gate (demo)', description: 'Dhol, dancing and the groom’s grand arrival.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Bright safas and festive colours' },
      { name: 'Jaimala & Pheras', date: '2027-11-26', start: '20:30', end: '', venue: 'The lotus mandap (demo)', description: 'Garlands, seven promises and the sacred fire.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Traditional Indian' },
      { name: 'Vidaai', date: '2027-11-27', start: '06:30', end: '', venue: 'Palace courtyard (demo)', description: 'A tender farewell at dawn.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Soft pastels' },
      { name: 'Reception', date: '2027-11-28', start: '19:30', end: '', venue: 'The palace terrace (demo)', description: 'Dinner, music and celebration under the stars.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Maroon, ivory and gold' } ]},
    venue: { show: true, title: 'Venue & location', showMap: true, name: 'A palace in Jaipur (demo venue)', address: 'Amer Road, Jaipur, Rajasthan', landmark: 'Opposite Jal Mahal (demo)',
      parking: 'Valet at the main gate; parking for 200 cars (demo).', valet: true, transport: 'Shuttles from the guest hotels every 30 minutes (demo).', publicTransport: 'Jaipur Junction is 25 minutes by car; Jaipur airport 35 minutes (demo).', note: 'The venue in this demo is illustrative.' },
    stay: { show: true, title: 'Your stay', intro: 'Rooms are held for our guests (demo).', hotels: [
        { name: 'The palace guest wing (demo)', address: 'Amer Road, Jaipur', rooms: 'Rooms held for wedding guests', checkIn: '14:00', checkOut: '12:00', note: 'Mention the Tiwari–Saxena wedding when you book (demo).' } ],
      pickup: 'Airport and railway station pickups on 23–26 November (demo).', shuttles: [{ route: 'Jaipur airport → venue (demo)', times: 'Every hour, 23–26 Nov' }], contacts: [] },
    gallery: { show: true, title: 'Our memories', items: [
      { photo: 'asset:art-pool', caption: 'Where it began · sample artwork', album: 'The Beginning' },
      { photo: 'asset:art-arches', caption: 'Our first walk · sample artwork', album: 'The Beginning' },
      { photo: 'asset:art-lanterns', caption: 'Festival nights · sample artwork', album: 'Beautiful Memories' },
      { photo: 'asset:art-diyas', caption: 'Diwali together · sample artwork', album: 'Pre-wedding Moments' },
      { photo: 'asset:art-palace', caption: 'The promise · sample artwork', album: 'Engagement' },
      { photo: 'asset:art-mandap', caption: 'Forever begins · sample artwork', album: 'Forever Together' } ]},
    info: { show: true, title: 'Good to know', intro: 'Everything you need, one page at a time.', items: [
      { icon: 'food', title: 'Food & dining', text: 'Vegetarian Rajasthani and Awadhi menus, with Jain options on request (demo).' },
      { icon: 'weather', title: 'Travel & weather', text: 'Warm days and cool nights, 12–27 °C. Bring a light shawl for the evenings (demo).' },
      { icon: 'gift', title: 'Gifts', text: 'Your presence is our present. If you wish to bless us, a card is more than enough (demo).' },
      { icon: 'info', title: 'Special requests', text: 'Tell us about accessibility or dietary needs in your RSVP and we will take care of it (demo).' } ]},
    contacts: { show: false, title: 'For any help', items: [] },
    faq: { show: true, title: 'Questions', items: [
      { q: 'Can I bring my children?', a: 'Of course. Please add them to your RSVP so we can plan seating and food (demo).' },
      { q: 'Is there a place to change at the venue?', a: 'Yes, changing rooms are kept near the main hall for every function (demo).' },
      { q: 'What time should I arrive for the pheras?', a: 'Please be seated by 8:15 PM; the muhurat is at 8:45 PM (demo).' } ] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: 'Will you join us?', note: 'Please let us know by 1 November.', deadline: '2027-11-01', allowGuestCount: true, maxGuests: 6, askEvents: true, askDiet: true },
    closing: { show: true, title: 'With love and gratitude', monogram: 'J & A', message: 'Some celebrations last a day. Beautiful memories last forever.', coupleMessage: 'We can’t wait to celebrate with you.', signature: 'Janaki & Amit' }
  }
};
export default config;
