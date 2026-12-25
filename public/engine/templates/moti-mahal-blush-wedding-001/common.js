import { weddingSchema } from '../../library/wedding.js';
// Moti Mahal ("pearl palace"): the shared base of two colourways.
//   A · moti-mahal-blush-wedding-001 — blush pearl with rose gold
//   B · moti-mahal-ivory-wedding-001 — ivory pearl with antique gold
// The whole screen is a carved mother-of-pearl envelope (lotus, kalka and mango-leaf relief) sealed with wax pressed
// with the couple's initials, tied with a satin ribbon. Pull the ribbon → the bow unties and slides off; tap the seal →
// it cracks into shards, the flap turns open, the card rises out and the names write in (openings/moti.js) → the same carved card is the cover → a pearl invitation with
// pearl-string dividers, carved corners, an oval pearl frame for portraits and the celebrations strung like pearls.
// Artwork: NYOTLY originals drawn in code (scripts/art/moti_mahal.py), plus shared library pieces reused by reference:
// celebration icons and gold foil (ivory-floral-wedding), rose petals (royal-mirror-garden). Every word is live text.
const LIB = '/library';
const ICONS = { 'haldi': 'haldi', 'mehendi|mehndi': 'mehendi', 'sangeet|cocktail': 'sangeet', 'phera|vivah|wedding|shaadi|mandap': 'vivah', 'reception|dinner': 'dinner', 'baraat': 'baraat' };
export function motiConfig({ id, name, variant, palette, summary }) {
  const A = `/img/moti-mahal/${variant}`;
  return {
    id, name, occasion: 'wedding', version: 1, timezoneOffset: '+05:30', layout: 'classic',
    catalogue: {
      opening: 'envelope', opens: 'Break the wax seal, open the pearl envelope', palette: variant === 'blush' ? 'pastel' : 'light', style: 'Floral',
      cover: `/img/designs/${id.replace(/-wedding-001$/, '')}`,
      summary,
      formats: ['Invitation website'],
      features: ['Carved pearl envelope that catches the light', 'Satin ribbon you pull to untie', 'Wax seal with your initials that cracks open', 'Names written in gold foil', 'Falling rose petals', 'Scratch to reveal the date', 'Live countdown', 'Portraits that turn over', 'Our story', 'Family blessings', 'Celebrations with dress-code colours', 'Venue & directions', 'Stay & travel', 'Photo gallery', 'Questions & answers', 'Guest RSVP', 'Background music'],
      price: 999
    },
    theme: {
      stylesheet: '/engine/templates/moti-mahal-blush-wedding-001/theme.css',
      fonts: 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Pinyon+Script&family=Manrope:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
      palette
    },
    opening: {
      type: 'moti',
      art: { ...Object.fromEntries(['back', 'card', 'pocket', 'flap', 'flapin', 'ribbonl', 'ribbonr', 'bow', 'seal', 'paper'].map(k => [k, `${A}/${k}.webp`])),
        bowParts: Object.fromEntries(['loopl', 'loopr', 'knot', 'taill', 'tailr'].map(k => [k, `${A}/bow-${k}.webp`])),
        petals: (variant === 'blush' ? [1, 2, 4, 5] : [3, 6, 2]).map(n => `${LIB}/royal-mirror-garden/motion/rmg-020-petal-0${n}-v1-128.webp`) },
      ribbonPrompt: 'Pull the ribbon to open', prompt: 'Now tap the seal', label: 'Invitation: a carved pearl envelope tied with a satin ribbon and sealed with wax'
    },
    envelope: { seal: `${A}/seal.webp`, timing: { seal: 320, glow: 450, flap: 850, card: 650, light: 600, fade: 650 }, mobileScale: .85 },   // unused fallback
    decor: {
      countdown: [{ src: `${A}/divider.webp`, cls: 'mm-divider' }],
      couple: [{ src: `${A}/divider.webp`, cls: 'mm-divider' }],
      events: [{ src: `${A}/divider.webp`, cls: 'mm-divider' }],
      venue: [{ src: `${A}/divider.webp`, cls: 'mm-divider' }],
      rsvp: [{ src: `${A}/divider.webp`, cls: 'mm-divider' }],
      closing: [{ src: `${A}/corner.webp`, cls: 'mm-corner mm-corner-t' }, { src: `${A}/corner.webp`, cls: 'mm-corner mm-corner-b' }]
    },
    music: { mood: 'romantic', volume: .35, fadeInMs: 2500 },
    scratchDate: { foil: variant === 'blush' ? `${A}/foil.webp` : `${LIB}/ivory-floral-wedding/textures/ivory-gold-foil-v1-800.webp` },
    dressDots: true, coupleFlip: true,
    eventIcons: Object.fromEntries(Object.entries(ICONS).map(([k, v]) => [k, `${LIB}/ivory-floral-wedding/icons/ivory-icon-${v}-v1.webp`])),
    gallery: { variant: 'grid' },
    sectionOrder: ['cover', 'invite', 'countdown', 'couple', 'story', 'family', 'events', 'venue', 'stay', 'gallery', 'info', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
    eyebrows: { countdown: 'Save the date', couple: 'The couple', story: 'Our story', family: 'With blessings', events: 'The celebrations', venue: 'Where', stay: 'For our guests', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
    assets: {
      'cameo-bride': { alt: 'Carved pearl cameo of a bride (demo portrait)', w: 1600, h: 2000 },
      'cameo-groom': { alt: 'Carved pearl cameo of a groom (demo portrait)', w: 1600, h: 2000 },
      'tile-pond': { alt: 'Carved pearl panel: lotus pond under the moon', w: 1600, h: 1200 },
      'tile-rings': { alt: 'Carved pearl panel: two rings and a pearl string', w: 1600, h: 1200 },
      'tile-mandap': { alt: 'Carved pearl panel: mandap with a toran and diyas', w: 1600, h: 1200 },
      'tile-jaali': { alt: 'Carved pearl panel: jaali window', w: 1600, h: 1200 }
    },
    schema: weddingSchema({ defaults: {
      'cover.heading': 'Together with their families', 'invite.connector': 'weds', 'countdown.title': 'Until we say “yes”', 'countdown.style': 'classic',
      'couple.title': 'The Bride & Groom', 'story.title': 'Our Story', 'family.title': 'With the blessings of', 'events.title': 'The Celebrations', 'events.layout': 'spotlight', 'events.timer': 'none',
      'venue.title': 'Venue & Directions', 'gallery.title': 'Moments', 'info.title': 'Good to Know', 'rsvp.title': 'Kindly Respond', 'closing.title': 'With Love & Gratitude'
    } }),
    demo: {
      cover: { partnerA: 'Amit', partnerB: 'Janaki', heading: 'Together with their families', message: 'invite you to celebrate their wedding', date: '2027-02-19', time: '19:00', city: 'Udaipur, Rajasthan', familyLine: 'With the blessings of both families (demo)' },
      invite: { show: true, blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family & friends', hosts: 'The families of the bride and groom (demo)',
        request: 'request the pleasure of your company at the wedding of their children', connector: 'weds', message: 'Like pearls on one thread, two families come together. We would love you there.' },
      countdown: { show: true, title: 'Until we say “yes”', style: 'classic' },
      couple: { show: true, title: 'The Bride & Groom', photoA: 'asset:cameo-groom', nameA: 'Amit', bioA: 'Plans every trip down to the last chai stop (demo).', messageA: 'I knew on our first walk by the lake (demo).',
        photoB: 'asset:cameo-bride', nameB: 'Janaki', bioB: 'Has a song for every moment (demo).', messageB: 'He laughed at all my terrible jokes (demo).' },
      story: { show: true, title: 'Our Story', intro: 'A slow walk by a lake, and two families who already felt like one (demo).',
        firstMet: 'We met at a friend’s wedding in Udaipur and talked until the last song (demo).',
        milestones: [
          { title: 'The first walk', when: 'Winter 2023', text: 'A long walk round the lake at sunset (demo).', photo: 'asset:tile-pond' },
          { title: 'The families meet', when: 'Spring 2025', text: 'Tea, laughter and far too many sweets (demo).', photo: 'asset:tile-jaali' },
          { title: 'The ring', when: 'Diwali 2025', text: 'A quiet question under the lamps (demo).', photo: 'asset:tile-rings' }
        ], coupleMessage: 'Two pearls, one thread. Come and celebrate with us.' },
      family: { show: true, title: 'With the blessings of', brideTitle: 'The bride’s family', brideFamily: 'Smt. & Shri Sharma (demo)\nGrandparents: Smt. & Shri Sharma (demo)', groomTitle: 'The groom’s family', groomFamily: 'Smt. & Shri Verma (demo)\nGrandparents: Smt. & Shri Verma (demo)', message: 'With love and blessings from both families.' },
      events: { show: true, title: 'The Celebrations', layout: 'spotlight', timer: 'none', items: [
        { name: 'Haldi', date: '2027-02-17', start: '10:00', end: '', venue: 'Courtyard of the haveli (demo)', description: 'Turmeric, marigolds and a lot of laughter.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Shades of yellow' },
        { name: 'Mehendi', date: '2027-02-17', start: '16:00', end: '', venue: 'Lakeside lawn (demo)', description: 'Henna, folk songs and sunset by the water.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Greens and pastels' },
        { name: 'Sangeet', date: '2027-02-18', start: '19:30', end: '', venue: 'The pearl hall (demo)', description: 'Two families, one dance floor.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Glamorous evening wear' },
        { name: 'Pheras', date: '2027-02-19', start: '19:00', end: '', venue: 'Mandap by the lake (demo)', description: 'Seven promises under the stars.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Traditional Indian' },
        { name: 'Reception', date: '2027-02-20', start: '20:00', end: '', venue: 'Palace terrace (demo)', description: 'Dinner, toasts and celebration.', photo: '', style: 'classic', tone: 'auto', dressCode: variant === 'blush' ? 'Blush, ivory and rose gold' : 'Ivory and gold' } ]},
      venue: { show: true, title: 'Venue & Directions', showMap: true, locations: [{ label: 'Wedding', name: 'Lakeside palace (demo venue)', address: 'Lake Pichola, Udaipur, Rajasthan', mapsUrl: '' }], parking: 'Valet parking at the main gate (demo).', note: 'The venue in this demo is illustrative.' },
      stay: { show: true, title: 'Stay & Travel', intro: 'Rooms are held for our guests (demo).', hotels: [
          { name: 'Lakeside palace guest wing (demo)', address: 'Lake Pichola, Udaipur', rooms: 'Rooms held for wedding guests', checkIn: '14:00', checkOut: '12:00', note: 'Mention the wedding when you book (demo).' } ],
        shuttles: [{ route: 'Udaipur airport → venue (demo)', times: 'Every hour, 17–19 Feb' }], contacts: [] },
      gallery: { show: true, title: 'Moments', items: [
        { photo: 'asset:tile-pond', caption: 'Lotus pond' }, { photo: 'asset:tile-rings', caption: 'Two rings' }, { photo: 'asset:tile-mandap', caption: 'The mandap' }, { photo: 'asset:tile-jaali', caption: 'Jaali window' } ]},
      info: { show: true, title: 'Good to Know', intro: 'A few details for a perfect celebration.', items: [
        { icon: 'dress', title: 'Dress code', text: 'Each celebration has its own colours. See them under The Celebrations.' },
        { icon: 'weather', title: 'Weather', text: 'Pleasant days and cool evenings (12–26 °C).' } ]},
      contacts: { show: false, title: 'For any help', items: [] },
      faq: { show: true, title: 'Questions & Answers', items: [
        { q: 'Can I bring children?', a: 'Of course. Little ones are very welcome (demo).' },
        { q: 'What should I wear?', a: 'Each celebration has its own colours, shown as little dots under The Celebrations.' },
        { q: 'Is there parking?', a: 'Yes, valet parking at the main gate (demo).' } ]},
      custom: { show: false, items: [] },
      rsvp: { show: true, title: 'Kindly Respond', note: 'Please let us know by 1 February.', deadline: '2027-02-01', allowGuestCount: true, maxGuests: 5, askEvents: true, askDiet: true },
      closing: { show: true, title: 'With Love & Gratitude', monogram: 'A & J', message: 'Thank you for being part of our story.', coupleMessage: 'We can’t wait to celebrate with you.', signature: 'Amit & Janaki' }
    }
  };
}
