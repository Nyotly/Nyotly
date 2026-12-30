// The look this design had until 2026-12-30T00:06:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Onam: one tap lays a pookalam ring by ring, from the small Atham circle to all ten, while a chundan vallam comes down the backwater
// and the nilavilakku are lit. The page opens on a sadya, its leaf laid with the narrow end to the guest's left.
// Art: scripts/art/d_onam.py. Thiruvonam 2027: Sunday 12 September (Drik Panchang, Prokerala; central holiday list).
export const config = design({
  id: 'onam-001', name: 'Pathu Naal Pookalam', occasion: 'festivals', for: ['onam'], titleSuffix: 'Onam invitation',
  words: { name: 'Family, flat or association name', sub: 'Line below (e.g. invites you for Onasadya)', date: 'Thiruvonam or gathering date', time: 'Start time' },
  card: { opens: 'Ten rings of flowers grow', style: 'Traditional', palette: 'light',
    summary: 'An Onam invitation: guests tap to lay a pookalam ring by ring, a snake boat glides past, and your family invites them to the sadya.',
    features: ['Ten-ring pookalam opening', 'Original snake boat, lamp and sadya art', 'Pookalam, sadya and games timings', 'Countdown to Thiruvonam', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Gilda Display', 'Albert Sans:wght@400;600;700', 'Noto Serif Malayalam:wght@600;700'],
  palette: { kasavu: '#FFFDF6', zari: '#C99A2E', leaf: '#0F5A43', vadamalli: '#A81E72', jamanthi: '#F08A14' },
  look: { foot: 'scene', cover: 'card', cards: 'panel', count: 'big', info: 'chips' },
  live: true, acts: { leave: [200, 540, 2.4], rsvp: { cam: [200, 560, 400], ar: 1 } },
  opening: { act: 'tap', kickerHi: 'ഓണാശംസകൾ', kickerLang: 'ml', kicker: 'The flowers are ready', sayKick: 'Onam at home with', prompt: 'Tap to lay the flowers', label: 'Invitation: Onam',
    steps: [[50, 'lay'], [1900, 'lamps']], nameAt: 2300, leaveAt: 5600, bits: { n: 24, cls: 'on-petals' } },
  music: { mood: 'festive' },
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
export default config;
