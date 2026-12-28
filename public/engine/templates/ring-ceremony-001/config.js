import { design } from '../../kit.js';
// Ring ceremony: a diamond that really bends light, on bottle-green velvet, above the bay at Worli. The guest brings one light to it and it wakes
// (own.js; the ring and its photographs: scripts/art/gem3d). Demo date: Saturday 4 December 2027 (a weekend; no ritual date claimed).
export const config = design({
  id: 'ring-ceremony-001', name: 'Solitaire', occasion: 'engagement', for: ['ring-ceremony'], titleSuffix: 'Ring ceremony invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Ring ceremony date', time: 'Arrival time' },
  card: { opens: 'Bring a light to the stone', style: 'Minimal', palette: 'dark',
    summary: 'A ring ceremony invitation around one diamond: guests bring a light to it, it wakes, and its colours lead them through the evening.',
    features: ['A diamond that bends real light', 'Turn it with a finger', 'Your names engraved inside a turning ring', 'The evening on a cutter’s drawing', 'One small stone for every day left', 'Photographs seen by torchlight', 'A prism that opens the notes', 'The bay at night with your venue lit', 'A yes sets the stone in its ring', 'Elegant music'] },
  fonts: ['Italiana', 'Jost:wght@400;500;600;700'],
  palette: { velvet: '#0B3234', champagne: '#E6CDA6', ice: '#DDF1EF', gold: '#C88F3A', ivory: '#F4EDDF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'Bring it a little light', prompt: 'Hold the light to the stone', label: 'Invitation: a ring ceremony' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'events', 'couple', 'countdown', 'gallery', 'info', 'story', 'family', 'venue', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Stone by stone', events: 'The evening', venue: 'The terrace', info: 'Details', rsvp: 'Can you make it?' },
  demo: {
    cover: { partnerA: 'Anaya', partnerB: 'Neel', subtitle: 'are exchanging rings', heading: 'An evening above the city', message: 'Twenty floors up, two rings, and the people we love most.', date: '2027-12-04', time: '19:30', city: 'Worli, Mumbai' },
    invite: { greeting: 'Dear friends and family', hosts: 'Anaya, Neel and their parents', request: 'would love you to be there for the ring ceremony of', message: 'We are keeping it short and close. One ceremony, one long dinner, and the sea below us.', connector: '&' },
    events: [['Arrivals', '19:30', '20:15', 'Fresh lime, cold brew and small plates on the terrace.', 'Black, ivory or metallics'], ['The rings', '20:30', '21:00', 'We will dim the lights for this. Please keep your phones away for ten minutes.'], ['Dinner and jazz', '21:00', '23:30', 'A sit-down dinner with a live trio.']],
    venue: ['The Twentieth', 'Worli Sea Face, Mumbai, Maharashtra', 'Lift lobby B'],
    info: [['dress', 'Dress', 'Evening wear. The terrace can be breezy, so carry a wrap.'], ['camera', 'Photos', 'Our photographer will share every picture by Monday.'], ['parking', 'Arrival', 'Valet at the main porch from 7 PM.'], ['diet', 'Dinner', 'Vegetarian, Jain and vegan menus on request.']],
    rsvp: 'Seats are limited on the terrace. Please tell us who is coming.', deadline: '2027-11-22', closing: ['See you at the top', 'Thank you for making time for us. It means a great deal.', 'Anaya & Neel']
  }
});
Object.assign(config.demo, {
  couple: { show: true, title: 'Two bands', nameA: 'Anaya', bioA: 'Draws bridges for a living. Never late, never early.', workA: 'Structural engineer', nameB: 'Neel', bioB: 'Cooks when he is nervous. There has been a lot of food lately.', workB: 'Heart surgeon' },
  gallery: { show: true, title: 'In the dark', items: [{ photo: 'asset:photo-solo', caption: 'The one she tried on twice' }, { photo: 'asset:photo-bands', caption: 'His and hers' }, { photo: 'asset:photo-box', caption: 'Hidden in the rice tin for a month' }] },
  faq: { title: 'Before you come', search: false, items: [{ category: '', q: 'May we bring the children?', a: 'Please do. There is a quiet room beside the terrace.' }, { category: '', q: 'What if it rains?', a: 'December is dry, and the dining room has the same view.' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Rhea', role: 'Guests and parking', phone: '+91 98765 43210' }] }
});
config.assets = { 'photo-solo': { alt: 'A diamond ring on green velvet', w: 1200, h: 1200 }, 'photo-bands': { alt: 'Two linked rings on green velvet', w: 1200, h: 1200 }, 'photo-box': { alt: 'A ring in an open green box', w: 1200, h: 1200 } };
export default config;
