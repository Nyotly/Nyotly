// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Sundarkand & Hanuman Chalisa: the Chalisa has forty chaupais, so forty lamps stand round the gada. The guest holds a finger down
// and they catch fire one after another. Sindoor, boondi laddoos and aak flowers are what people offer to Hanuman ji.
// Art: scripts/art/d_hanuman_chalisa.py. Demo date: the first Bada Mangal (Tuesday of Jyeshtha) in Lucknow, 25 May 2027
// (bhaktibharat.com; Jyeshtha 2027 starts after Buddha Purnima on 20 May).
export const config = design({
  id: 'hanuman-chalisa-001', name: 'Chalis Deep', occasion: 'puja', for: ['hanuman-chalisa'], titleSuffix: 'Sundarkand & Hanuman Chalisa invitation',
  words: { name: 'Family, group or host name', sub: 'Line below (e.g. Hanuman Chalisa path)', date: 'Date of the path', time: 'Path begins at' },
  card: { opens: 'Hold to light forty lamps', style: 'Modern', palette: 'dark',
    summary: 'A Sundarkand and Hanuman Chalisa invitation: guests press and hold, and forty lamps, one for each chaupai, light up around a golden gada.',
    features: ['Press-and-hold ring of forty lamps', 'Original gada, sindoor and laddoo art', 'Path, aarti and bhandara timings', 'Countdown to the path', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Khand:wght@500;600;700', 'Khula:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { green: '#0E3324', sindoor: '#EE4F14', flame: '#FFB03A', brass: '#F9DE8C', cream: '#FFF1DC' },
  look: { foot: 'scene', cover: 'poster', cards: 'ticket', count: 'tiles', info: 'chips', head: 'badge' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 460, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 2600, kickerHi: '॥ श्री हनुमते नमः ॥', kicker: 'Forty chaupais, forty lamps', sayKick: 'Sundarkand & Hanuman Chalisa with', prompt: 'Hold to light forty lamps', label: 'Invitation: Sundarkand and Hanuman Chalisa',
    steps: [[80, 'full'], [500, 'rays']], nameAt: 1100, bits: { n: 22, cls: 'hc-sparks' } },
  music: { mood: 'devotional' },
  titles: { countdown: 'We begin in', events: 'The programme', venue: 'Where to come', info: 'Please note', rsvp: 'Will you be there?' },
  demo: {
    cover: { partnerA: 'The Awasthi Family', subtitle: 'invites you to Sundarkand & Hanuman Chalisa', heading: 'First Bada Mangal', message: 'One Sundarkand, eleven Hanuman Chalisas and a bhandara for the whole mohalla.', date: '2027-05-25', time: '17:30', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: 'जय बजरंगबली', greeting: 'Dear neighbours and friends', hosts: 'Sadhana & Vinay Awasthi (demo)', request: 'invite you to a Sundarkand Path and Hanuman Chalisa', message: 'Our family has put up a sharbat stall every Bada Mangal since 1984. This year we also read together in the evening.' },
    events: [['Bhandara', '11:00', '15:00', 'Puri, aloo sabzi, boondi and cold sharbat for everyone who passes by.'], ['Sundarkand Path', '17:30', '19:45', 'Sung with dholak and manjira. Gutkas are on every seat.', 'Red, orange or yellow'], ['Hanuman Chalisa, 11 times', '19:45', '21:00', 'You will know it by heart by the end.'], ['Aarti & prasad', '21:00', '21:30', 'Boondi laddoo and tulsi for each family.']],
    venue: ['Awasthi house (demo)', 'Aliganj, Lucknow, Uttar Pradesh', 'Two lanes from the Hanuman mandir (demo)'],
    info: [['info', 'It is hot in May', 'The hall is cooled. Water and sharbat are always out.'], ['etiquette', 'Shoes', 'Please leave them on the racks at the gate.'], ['food', 'Food', 'Vegetarian, without onion or garlic.'], ['parking', 'Parking', 'On the ground behind the school (demo).']],
    rsvp: 'Tell us how many of you will sit for the path.', deadline: '2027-05-22', closing: ['Jai Bajrangbali!', 'Come hungry, sing loudly, and take a laddoo home.', 'The Awasthis']
  }
});
export default config;
