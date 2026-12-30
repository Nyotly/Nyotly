import { design } from '../../kit.js';
// Product launch: an eclipse. The guest slides a dark disc off the light: a thin ring, one bright bead, then all of it (own.js). The polished sphere is nobody's product; company and venue are
// invented. Artwork: lit pieces made by scripts/art/lit/jyoti.py. Demo date: Wednesday 12 May 2027.
export const config = design({
  id: 'product-launch-001', name: 'First Light', occasion: 'corporate', for: ['product-launch'], titleSuffix: 'Product launch invitation',
  words: { name: 'Event, product or company name', sub: 'Line below the name', date: 'Launch date', time: 'Doors open at' },
  card: { opens: 'Slide the dark away', style: 'Modern', palette: 'dark',
    summary: 'A product launch invitation: a dark disc sits exactly over the light. Your guest slides it away, first a thin ring, then one bright bead, then all of it, and your name stands in the glow.',
    features: ['An eclipse to end by hand', 'A sphere that gives nothing away', 'Letter under the lid of a black box', 'Days in light tubes', 'Pass, clicker and demo table', 'Photos that assemble in layers', 'Streets that light up on the way', 'Touch pads for your notes', 'A plate engraved with the guest’s name', 'A lid to lift, just a little'] },
  fonts: ['Unbounded:wght@400;600;700', 'Hanken Grotesk:wght@400;600;700'],
  palette: { black: '#0A0A0B', graphite: '#17191C', steel: '#5A6068', white: '#F5F7F0', neon: '#C8FF2E' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Something is behind this', sayKick: 'You are invited to meet', prompt: 'Slide the dark away', label: 'Invitation: product launch' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Doors open in', events: 'The evening', venue: 'Where it happens', info: 'Good to know', rsvp: 'Save your place', closing: 'Come and see it first' },
  demo: {
    cover: { partnerA: 'Ujvaren One', subtitle: 'The first public look', heading: 'Product launch', message: 'We have worked on it for three years. On 12 May you can hold it in your hands.', date: '2027-05-12', time: '18:30', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Hello', hosts: 'Ujvaren Labs (demo)', request: 'invites you to the launch of its first product', message: 'The unveiling is at 7:15 PM sharp. After that the demo tables open and the people who built it will answer your questions.' },
    events: [['Doors & welcome', '18:30', '19:10', 'Collect your pass and find a seat.'], ['The unveiling', '19:15', '19:50', 'Kavitha Hegde and the design team on stage.'], ['Hands-on demos', '20:00', '21:30', 'Six tables, ten minutes each. Snacks and coffee all evening.']],
    venue: ['The Old Press Hall (demo)', 'Indiranagar, Bengaluru, Karnataka', 'Lift to the second floor (demo)'],
    info: [['camera', 'Photography', 'Please wait for the unveiling. After that, shoot freely.'], ['contact', 'Press', 'A press kit and a quiet room for interviews are ready.'], ['transport', 'Getting here', 'The metro is a ten-minute walk. Parking is limited.']],
    rsvp: 'Seats are limited to 180. Please reply for each guest.', deadline: '2027-05-05', closing: ['Come and see it first', 'Until then, we are saying nothing more.', 'The team at Ujvaren']
  }
});
config.demo.gallery = { show: true, title: 'Built in layers', items: [{ photo: 'asset:kavitha', caption: 'Kavitha Hegde, who said no 214 times' }, { photo: 'asset:arjun', caption: 'Arjun, who said just one more week' }] };
config.assets = {
  kavitha: { src: '/assets/nyotly-birthday/04-adults/woman-gold-lace-b.webp', alt: 'A sample photograph of a woman smiling' },
  arjun: { src: '/assets/nyotly-birthday/04-adults/man-navy-waistcoat-d.webp', alt: 'A sample photograph of a man in a waistcoat' }
};
export default config;
