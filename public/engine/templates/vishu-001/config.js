import { design } from '../../kit.js';
// Vishu: everyone in a Kerala home comes to the Vishukkani with closed eyes. The guest lifts their own eyelids and the kani is the first sight (own.js).
// Art: scripts/art/d_vishu.py and puja_pieces.py. Vishu 2027 (1 Medam): Thursday 15 April 2027 (Prokerala, Office Holidays). The sun enters Mesha on the
// afternoon of 14 April, so in Kerala the kani is seen before dawn on the 15th.
export const config = design({
  id: 'vishu-001', name: 'First Sight', occasion: 'festivals', for: ['vishu'], titleSuffix: 'Vishu invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for Vishukkani and sadya)', date: 'Vishu date', time: 'Kani time' },
  card: { opens: 'Lift your eyelids to the kani', style: 'Traditional', palette: 'dark',
    summary: 'A Vishu invitation: guests come with closed eyes, lift their eyelids, and the golden kani slowly comes into focus with your family’s name above it.',
    features: ['Opening-eyes moment', 'A kani that names what you touch', 'Kasavu cloth that unfolds', 'Konna tree that fills until the day', 'A window for each hour of the day', 'Photos in the valkannadi', 'Canoe up the canal to the venue', 'Crackers with notes', 'A leaf laid with the guest’s name', 'Kaineettam at the end'] },
  fonts: ['Manjari:wght@400;700', 'Mulish:wght@400;600;700', 'Noto Serif Malayalam:wght@500;600'],
  palette: { teak: '#2A130A', konna: '#FFD23F', kasavu: '#FFF9EA', bronze: '#C08A2A', leaf: '#3F7A2E' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-29T22:17:00Z',
  opening: { kickerHi: 'വിഷുക്കണി', kickerLang: 'ml', kicker: 'Your eyes are closed', sayKick: 'Happy Vishu from', prompt: 'Slide up to open them', label: 'Invitation: Vishu at home' },
  blessingLang: 'ml',
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until Vishu morning', events: 'From kani to sadya', venue: 'Our house', info: 'Before you come', rsvp: 'Shall we lay a leaf for you?' },
  demo: {
    cover: { partnerA: 'The Puthenveettil Family', subtitle: 'invites you for Vishukkani and sadya', heading: 'Vishu 2027', message: 'Let the first thing you see this year be konna flowers, a lit lamp and people who are happy you came.', date: '2027-04-15', time: '05:00', city: 'Thrissur, Kerala' },
    invite: { blessing: 'വിഷു ആശംസകൾ', greeting: 'Dear family and friends', hosts: 'Sreelatha & Unnikrishnan (demo)', request: 'invite you to spend Vishu day with', message: 'Ammamma sets the kani the night before and lets nobody peep. Come sleepy, come early, and we will lead you to it by the hand.' },
    events: [['Vishukkani', '05:00', '06:30', 'We bring you in with your eyes closed. The lamps are already lit.', 'Kasavu or anything gold'], ['Kaineettam & breakfast', '07:00', '08:30', 'The elders give everyone a coin. Then hot Vishu katta with jaggery.'], ['Vishu sadya', '12:30', '14:30', 'A full vegetarian meal on a plantain leaf, with two payasams.']],
    venue: ['Puthenveettil house (demo)', 'Ayyanthole, Thrissur, Kerala', 'The lane beside the temple pond (demo)'],
    info: [['clock', 'Coming at five', 'Ring once. Someone will meet you at the gate.'], ['stay', 'Stay the night', 'Tell us by Monday and we will keep a room.'], ['food', 'Food', 'Everything is vegetarian.'], ['parking', 'Parking', 'Inside the compound, under the konna tree.']],
    rsvp: 'Tell us how many, and if you will come for the kani, the sadya or both.', deadline: '2027-04-12', closing: ['Happy Vishu', 'May the year be as full as the uruli.', 'Everyone at Puthenveettil']
  }
});
config.demo.gallery = { show: true, title: 'In the mirror, last year', items: [{ photo: 'asset:elder', caption: 'Ammamma, who sets the kani' }, { photo: 'asset:kids', caption: 'Two who tried to peep' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of grandparents giving a blessing' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
