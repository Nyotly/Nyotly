import { design } from '../../kit.js';
// Diwali: an old Maharashtrian lane on the new-moon night. Each touch lights one house (windows, diyas, akash kandil); after the
// fifth, the lamps round the rangoli and the far town answer. No moon is drawn: Diwali is amavasya.
// Art: scripts/art/d_diwali.py. Diwali / Lakshmi Pujan 2027: Friday 29 October (drikpanchang.com, prokerala.com). Amavasya ends 7:05 pm.
export const config = design({
  id: 'diwali-001', name: 'Five Houses, One Night', occasion: 'festivals', for: ['diwali'], titleSuffix: 'Diwali invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you home for Diwali)', date: 'Diwali date', time: 'Time to arrive' },
  card: { opens: 'Carry a flame to the first diya', style: 'Traditional', palette: 'dark',
    summary: 'A Diwali invitation: guests carry a flame to the first diya and it runs from wick to wick up the steps until your name shines. Inside they light the lane, house by house.',
    features: ['A flame guests carry by hand', 'A lane lit house by house', 'Letter on a sparkler-box label', 'Days in a spinning chakri', 'The evening in matchboxes', 'Photos in paper kandils', 'A rocket that finds the house', 'Guest’s name on the door', 'A last diya to keep'] },
  fonts: ['Gloock', 'Figtree:wght@400;500;600;700', 'Tiro Devanagari Marathi'],
  palette: { night: '#1B0F3A', violet: '#4A2468', amber: '#FFC23D', kandil: '#FF7A3D', rose: '#F2549B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T09:00:00Z', first: '2026-12-25T21:35:00Z',
  opening: { kickerHi: 'शुभ दीपावली', kicker: 'One flame is enough to start', sayKick: 'Diwali at home with', prompt: 'Carry the flame to the first diya', label: 'Invitation: Diwali at home' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the first diya', events: 'Diwali evening', venue: 'Follow the lanterns', info: 'Before you come', rsvp: 'Shall we light one for you?' },
  demo: {
    cover: { partnerA: 'The Phatak Family', subtitle: 'invites you home for Diwali', heading: 'Lakshmi Pujan & dinner', message: 'The kandil is up, the faral is fried and the rangoli is almost dry. Come before the lamps are lit.', date: '2027-10-29', time: '18:15', city: 'Satara, Maharashtra' },
    invite: { blessing: 'शुभ दीपावली', greeting: 'Dear friends and neighbours', hosts: 'Medha & Shirish Phatak (demo)', request: 'invite you to spend Diwali evening at our home with', message: 'Every house in our lane hangs its own akash kandil. This year ours was made at the kitchen table by three cousins and a lot of glue.' },
    events: [['Lakshmi Pujan', '18:30', '19:05', 'We do the puja together before amavasya ends, and share the prasad.', 'Traditional'], ['Lamps in the lane', '19:15', '20:00', 'One diya for every guest. The children lead, house by house.'], ['Faral & dinner', '20:00', '22:30', 'Chakli, karanji, laddoos and shankarpali, then a warm vegetarian dinner.']],
    venue: ['Phatak Wada (demo)', 'Yadogopal Peth, Satara, Maharashtra', 'The house with the orange kandil (demo)'],
    info: [['dress', 'Wear', 'Cotton or silk. Please keep long dupattas away from the diyas.'], ['kids', 'Children', 'Sparklers only, in the courtyard, with an adult.'], ['gift', 'Gifts', 'Please bring none. Take a box of faral home instead.'], ['parking', 'Parking', 'By the school gate, three minutes on foot.']],
    rsvp: 'Tell us how many diyas to keep ready for you.', deadline: '2027-10-24', closing: ['Shubh Deepavali', 'May there be light at your door and good company behind it.', 'The Phataks']
  }
});
config.demo.gallery = { show: true, title: 'Last Diwali', items: [{ photo: 'asset:kids', caption: 'Sparkler inspectors' }, { photo: 'asset:elder', caption: 'Faral, before the guests' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' },
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' }
};
export default config;
