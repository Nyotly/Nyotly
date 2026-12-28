import { design } from '../../kit.js';
// Renovated home: the guest rolls new paint across the old room, or back again; the page is walls, tins, stencils and shade cards. A party for a home
// everybody already knew. The former looks stay in was0/ and was/ for invitations already made.
// Art of the opening: scripts/art/d_renovated_home_celebration.py. Demo date: Sunday 24 October 2027 (free choice; no fixed observance, no puja claimed).
export const config = design({
  id: 'renovated-home-celebration-001', name: 'Under the Old Paper', occasion: 'housewarming', for: ['renovated-home-celebration'], titleSuffix: 'Renovated home invitation',
  words: { name: 'Family or house name', sub: 'Line below the name', date: 'Date', time: 'Start time' },
  card: { opens: 'Roll the new paint on', style: 'Playful', palette: 'festive',
    summary: 'Guests roll new paint across the old room, or back again to compare. Then there is a wall to paint in any colour, old paper that peels, tins that pop open, photographs before and after, and a last wall for handprints.',
    features: ['Before and after, with a paint roller', 'A wall to paint in any colour', 'Old wallpaper that peels away', 'Paint tins for every part of the day', 'A stencil that counts the days', 'Photographs before and after', 'A lane where you paint the right house', 'Shade cards for the notes', 'A reply with your hand', 'A wall for handprints', 'Venue with Google Maps', 'RSVP with guest count'] },
  fonts: ['Chango', 'Albert Sans:wght@400;600;700', 'Noto Serif Bengali:wght@500'],
  palette: { butter: '#FFE7B0', coral: '#F2684A', tangerine: '#FF8A3D', aubergine: '#4F1740', sky: '#3FA7C9' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T23:22:00Z', first: '2026-12-25T20:35:15Z', live: true,
  opening: { sayKick: 'Come and see the new', prompt: 'Roll the new paint across', label: 'Invitation to celebrate a renovated home' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Paint dries in', events: 'The day', venue: 'Same old address', info: 'House notes', rsvp: 'Coming to see it?' },
  demo: {
    cover: { partnerA: 'Dutta Bari', subtitle: 'Same address, brand new kitchen', heading: 'Our home is new again', message: 'Five months, two leaks and eleven shades of yellow later, the house is ready for you.', date: '2027-10-24', time: '11:30', city: 'Kolkata, West Bengal' },
    invite: { blessing: 'স্বাগতম', greeting: 'Dear family, friends and patient neighbours', hosts: 'Sharmila, Partha and Tuli Dutta', request: 'invite you to see what became of', message: 'Dida’s almirah has stayed, and so has the mango tree. Almost everything else has a new coat of colour.' },
    events: [['The before and after tour', '11:30', '12:30', 'Tuli is the guide. Old photographs hang in each room.'], ['Lunch', '12:30', '14:30', 'Luchi, chholar dal, fish fry, pulao and nolen gur sandesh.'], ['Leave a handprint', '14:30', '15:30', 'One wall on the terrace is still empty. It is for you.', 'Not your best white shirt']],
    venue: ['Dutta Bari (demo)', 'Lake Gardens, Kolkata, West Bengal', 'The house with the orange gate (demo)'],
    info: [['parking', 'Parking', 'On the main road, please. The lane is narrow.'], ['kids', 'Children', 'Paint and old shirts are ready on the terrace.'], ['food', 'Food', 'A full vegetarian lunch is served too.'], ['gift', 'Gifts', 'No gifts, please. A cutting from your plant is lovely.']],
    rsvp: 'Tell us how many are coming, so we can fry enough luchi.', deadline: '2027-10-20', closing: ['Come home again', 'Thank you for putting up with the drilling. The first cup of tea is owed to you.', 'Sharmila, Partha and Tuli']
  }, blessingLang: 'bn'
});
Object.assign(config.demo, {
  gallery: { show: true, title: 'Before and after', items: [{ photo: 'asset:us', caption: 'Us, before the drilling and after it' }, { photo: 'asset:tuli', caption: 'Tuli, your guide for the tour' }, { photo: 'asset:dida', caption: 'Dida, who kept the almirah' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  us: { src: `${LIB}05-couples/couple-forties-pink-saree-a.webp`, alt: 'A sample photograph of a couple' },
  tuli: { src: `${LIB}32-family-moments/family-flowers-girl.webp`, alt: 'A sample photograph of a girl with flowers' },
  dida: { src: `${LIB}32-family-moments/family-grandparents-blessing.webp`, alt: 'A sample photograph of grandparents' }
};
export default config;
