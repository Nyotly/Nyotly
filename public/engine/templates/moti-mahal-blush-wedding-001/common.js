import { weddingSchema } from '../../library/wedding.js';
// Moti Mahal ("pearl palace"): the shared base of two colourways.
//   A · moti-mahal-blush-wedding-001 — blush pearl with rose gold
//   B · moti-mahal-ivory-wedding-001 — ivory pearl with antique gold
// The whole screen is a carved mother-of-pearl envelope (lotus, kalka and mango-leaf relief) sealed with wax pressed
// with the couple's initials. Tap the seal → it cracks into shards, the flap turns open, the card rises out, the satin
// bow unties and the names write in (openings/moti.js) → the same carved card is the cover → a pearl invitation with
// pearl-string dividers, carved corners, an oval pearl frame for portraits and the celebrations strung like pearls.
// Artwork: NYOTLY originals drawn in code (scripts/art/moti_mahal.py). Every word is live text; the art carries none.
export function motiConfig({ id, name, variant, palette, summary }) {
  const A = `/img/moti-mahal/${variant}`;
  return {
    id, name, occasion: 'wedding', version: 1, timezoneOffset: '+05:30', layout: 'classic',
    catalogue: {
      opening: 'envelope', opens: 'Break the wax seal, open the pearl envelope', palette: variant === 'blush' ? 'pastel' : 'light', style: 'Floral',
      cover: `/img/designs/${id.replace(/-wedding-001$/, '')}`,
      summary,
      formats: ['Invitation website'],
      features: ['Carved pearl envelope that catches the light', 'Wax seal with your initials', 'Seal that cracks open', 'Satin bow that unties', 'Names written in gold foil', 'Live countdown', 'Meet the couple', 'Wedding celebrations with dress codes', 'Venue & directions', 'Guest RSVP', 'Background music'],
      price: 999
    },
    theme: {
      stylesheet: '/engine/templates/moti-mahal-blush-wedding-001/theme.css',
      fonts: 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Pinyon+Script&family=Manrope:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap',
      palette
    },
    opening: {
      type: 'moti',
      art: Object.fromEntries(['back', 'card', 'pocket', 'flap', 'flapin', 'ribbonl', 'ribbonr', 'bow', 'seal', 'paper'].map(k => [k, `${A}/${k}.webp`])),
      prompt: 'Tap the seal to open', label: 'Invitation: a carved pearl envelope sealed with wax'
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
    gallery: { variant: 'grid' },
    sectionOrder: ['cover', 'invite', 'countdown', 'couple', 'story', 'family', 'events', 'venue', 'stay', 'gallery', 'info', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
    eyebrows: { countdown: 'Save the date', couple: 'The couple', story: 'Our story', family: 'With blessings', events: 'The celebrations', venue: 'Where', stay: 'For our guests', gallery: 'Moments', info: 'Good to know', contacts: 'Need anything?', faq: 'Questions', rsvp: 'RSVP' },
    assets: {},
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
      couple: { show: true, title: 'The Bride & Groom', nameA: 'Amit', bioA: 'Plans every trip down to the last chai stop (demo).', nameB: 'Janaki', bioB: 'Has a song for every moment (demo).' },
      story: { show: false, title: 'Our Story', intro: '', milestones: [], coupleMessage: '' },
      family: { show: false, title: 'With the blessings of', brideTitle: 'The bride’s family', brideFamily: '', groomTitle: 'The groom’s family', groomFamily: '', message: '' },
      events: { show: true, title: 'The Celebrations', layout: 'spotlight', timer: 'none', items: [
        { name: 'Haldi', date: '2027-02-17', start: '10:00', end: '', venue: 'Courtyard of the haveli (demo)', description: 'Turmeric, marigolds and a lot of laughter.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Shades of yellow' },
        { name: 'Mehendi', date: '2027-02-17', start: '16:00', end: '', venue: 'Lakeside lawn (demo)', description: 'Henna, folk songs and sunset by the water.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Greens and pastels' },
        { name: 'Sangeet', date: '2027-02-18', start: '19:30', end: '', venue: 'The pearl hall (demo)', description: 'Two families, one dance floor.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Glamorous evening wear' },
        { name: 'Pheras', date: '2027-02-19', start: '19:00', end: '', venue: 'Mandap by the lake (demo)', description: 'Seven promises under the stars.', photo: '', style: 'classic', tone: 'auto', dressCode: 'Traditional Indian' },
        { name: 'Reception', date: '2027-02-20', start: '20:00', end: '', venue: 'Palace terrace (demo)', description: 'Dinner, toasts and celebration.', photo: '', style: 'classic', tone: 'auto', dressCode: variant === 'blush' ? 'Blush, ivory and rose gold' : 'Ivory and gold' } ]},
      venue: { show: true, title: 'Venue & Directions', showMap: true, locations: [{ label: 'Wedding', name: 'Lakeside palace (demo venue)', address: 'Lake Pichola, Udaipur, Rajasthan', mapsUrl: '' }], parking: 'Valet parking at the main gate (demo).', note: 'The venue in this demo is illustrative.' },
      stay: { show: false, title: 'Stay & Travel', hotels: [], shuttles: [], contacts: [] },
      gallery: { show: false, title: 'Moments', items: [] },
      info: { show: true, title: 'Good to Know', intro: 'A few details for a perfect celebration.', items: [
        { icon: 'dress', title: 'Dress code', text: 'Each celebration has its own colours. See them under The Celebrations.' },
        { icon: 'weather', title: 'Weather', text: 'Pleasant days and cool evenings (12–26 °C).' } ]},
      contacts: { show: false, title: 'For any help', items: [] },
      faq: { show: false, title: 'Questions & Answers', items: [] },
      custom: { show: false, items: [] },
      rsvp: { show: true, title: 'Kindly Respond', note: 'Please let us know by 1 February.', deadline: '2027-02-01', allowGuestCount: true, maxGuests: 5, askEvents: true, askDiet: true },
      closing: { show: true, title: 'With Love & Gratitude', monogram: 'A & J', message: 'Thank you for being part of our story.', coupleMessage: 'We can’t wait to celebrate with you.', signature: 'Amit & Janaki' }
    }
  };
}
