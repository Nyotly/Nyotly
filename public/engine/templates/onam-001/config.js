import { design } from '../../kit.js';
// Onam: the guest's finger goes round and the pookalam grows ring by ring, from the small Atham circle to all ten (own.js).
// Art: scripts/art/d_onam.py and puja_pieces.py. Thiruvonam 2027: Sunday 12 September (Drik Panchang, Prokerala; central holiday list).
export const config = design({
  id: 'onam-001', name: 'Pathu Naal Pookalam', occasion: 'festivals', for: ['onam'], titleSuffix: 'Onam invitation',
  words: { name: 'Family, flat or association name', sub: 'Line below (e.g. invites you for Onasadya)', date: 'Thiruvonam or gathering date', time: 'Start time' },
  card: { opens: 'Lay ten rings, round and round', style: 'Traditional', palette: 'dark',
    summary: 'An Onam invitation: your guest’s finger goes round on the courtyard floor and the pookalam grows, ring by ring, from Atham to Thiruvonam.',
    features: ['Pookalam laid by finger', 'Rings that turn against each other', 'Letter on a kasavu cloth', 'Snake boat under the days', 'Banana leaves for the programme', 'Photos on the oonjal', 'A boat through the canals', 'Leaf laid with the guest’s name', 'A tug of war to win'] },
  fonts: ['Gilda Display', 'Albert Sans:wght@400;600;700', 'Noto Serif Malayalam:wght@600;700'],
  palette: { kasavu: '#FFFDF6', zari: '#C99A2E', leaf: '#0F5A43', vadamalli: '#A81E72', jamanthi: '#F08A14' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'ഓണാശംസകൾ', kickerLang: 'ml', kicker: 'The flowers are ready', sayKick: 'Onam at home with', prompt: 'Go round and round', label: 'Invitation: Onam' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Thiruvonam is in', events: 'Our Thiruvonam day', venue: 'Veettilekku swagatham', info: 'Before you come', rsvp: 'Shall we lay a leaf for you?' },
  demo: {
    cover: { partnerA: 'The Variyath Family', subtitle: 'invites you for Onasadya', heading: 'Thiruvonam at home', message: 'Come early for the pookalam, stay for the sadya and the games.', date: '2027-09-12', time: '09:00', city: 'Thrissur, Kerala' },
    invite: { blessing: 'ഏവർക്കും ഓണാശംസകൾ', greeting: 'Dear family & friends', hosts: 'Sreeja & Unnikrishnan (demo)', request: 'invite you to spend Thiruvonam with', message: 'It is said that Mahabali comes home to see his people today. We would like the house to be full when he does.' },
    events: [['Pookalam', '09:00', '10:30', 'All ten rings, laid together. Bring flowers from your garden if you can.', 'Kasavu or anything festive'], ['Onasadya', '12:00', '14:30', 'Served on banana leaves in two sittings, with two payasams.'], ['Onakkalikal', '15:30', '17:30', 'Uriyadi, tug of war and Thiruvathira in the courtyard.']],
    venue: ['Variyath Veedu (demo)', 'Punkunnam, Thrissur, Kerala', 'Behind the temple pond (demo)'],
    info: [['food', 'The sadya', 'Fully vegetarian. We eat with our hands, spoons are there too.'], ['kids', 'Children', 'A swing is tied on the mango tree.'], ['gift', 'Gifts', 'Please bring only flowers and an appetite.'], ['parking', 'Parking', 'Along the pond road. Rajan uncle will guide you.']],
    rsvp: 'Tell us how many are eating, and which sitting you prefer.', deadline: '2027-09-08', closing: ['Onashamsakal', 'May your home have plenty all year. See you on Thiruvonam.', 'Sreeja, Unnikrishnan & family']
  }, blessingLang: 'ml'
});
config.demo.gallery = { show: true, title: 'Last Onam', items: [{ photo: 'asset:photo', caption: 'Before the sadya' }, { photo: 'asset:kids', caption: 'On the swing till dark' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
