// The look this design had until 2026-12-29T22:17:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Vishu: the Vishukkani. The guest comes with eyes closed, as everyone in a Kerala home does; one touch opens them, and the
// uruli with konna, kani vellari, valkannadi, coconut, fruit and gold is the first sight of the new year.
// Art: scripts/art/d_vishu.py. Vishu 2027 (1 Medam): Thursday 15 April 2027 (Prokerala, Office Holidays). The sun enters Mesha on the
// afternoon of 14 April, so in Kerala the kani is seen before dawn on the 15th.
export const config = design({
  id: 'vishu-001', name: 'First Sight', occasion: 'festivals', for: ['vishu'], titleSuffix: 'Vishu invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for Vishukkani and sadya)', date: 'Vishu date', time: 'Kani time' },
  card: { opens: 'Open your eyes to the kani', style: 'Traditional', palette: 'dark',
    summary: 'A Vishu invitation: guests begin with eyes closed. One touch opens them on the golden kani, and the lamps burn while your family’s name appears.',
    features: ['Opening-eyes moment', 'Original Vishukkani in a bell-metal uruli', 'Kani, kaineettam and sadya timings', 'Countdown to Vishu morning', 'Venue with Google Maps', 'Guest RSVP', 'Background music'] },
  fonts: ['Manjari:wght@400;700', 'Mulish:wght@400;600;700', 'Noto Serif Malayalam:wght@500;600'],
  palette: { teak: '#2A130A', konna: '#FFD23F', kasavu: '#FFF9EA', bronze: '#C08A2A', leaf: '#3F7A2E' },
  look: { foot: 'wide', cover: 'full', cards: 'list', count: 'round', info: 'chips' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 440, 2.2], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'tap', kickerHi: 'വിഷുക്കണി', kickerLang: 'ml', kicker: 'Keep your eyes closed', sayKick: 'Happy Vishu from', prompt: 'Now open your eyes', label: 'Invitation: Vishu at home',
    steps: [[1000, 'lit'], [1500, 'gold']], nameAt: 2400, leaveAt: 6200, bits: { n: 20, cls: 'vsPetals' } },
  music: { mood: 'devotional' },
  blessingLang: 'ml',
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
export default config;
