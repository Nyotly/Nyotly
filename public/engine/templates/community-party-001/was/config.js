// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Community party: a lane of painted Goan houses in true perspective. The guest pulls the rope; five strings of bunting rise from house
// to house, windows light and the long table fills with everyone's dishes. Art: scripts/art/d_community_party.py.
// Demo date: Saturday 20 November 2027 (free choice, dry season in Goa). Vegetarian and other dishes are kept on separate, labelled ends.
export const config = design({
  id: 'community-party-001', name: 'Bunting Lane', occasion: 'parties', for: ['community-party'], titleSuffix: 'Community party invitation', single: true,
  words: { name: 'Party or lane name', sub: 'Line below the name', date: 'Party date', time: 'Starts at' },
  card: { opens: 'Raise the bunting', style: 'Playful', palette: 'festive',
    summary: 'A community party invitation: guests pull a rope, bunting rises from house to house, windows light up and one long table fills with food.',
    features: ['Pull-the-rope opening', 'Original lane of painted houses', 'Evening plan for all ages', 'Countdown on four front doors', 'Lane address with map', 'What each house can bring', 'RSVP by household'] },
  fonts: ['Bungee', 'Figtree:wght@400;500;600;700;800'],
  palette: { sun: '#FFC928', cobalt: '#2B3FA8', red: '#C22A35', green: '#1F7540', lime: '#FFFBEC' },
  look: { foot: 'scene', cover: 'poster', cards: 'tag', count: 'tiles', info: 'notes' },
  live: true, acts: { leave: [200, 460, 2.6], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 170, dir: 1 }, kicker: 'The whole lane is coming', sayKick: 'Shut the gate, bring a chair', prompt: 'Pull the rope down', label: 'Invitation: a community party',
    steps: [[60, 'up'], [350, 'lit'], [600, 'food']], nameAt: 1500, leaveAt: 5000, bits: { n: 26, cls: 'cpPap' } },
  music: { mood: 'festive' },
  titles: { countdown: 'We close the lane in', events: 'The evening', venue: 'Which lane', info: 'House to house', rsvp: 'Is your house coming?' },
  demo: {
    cover: { partnerA: 'Lane Four Party', subtitle: 'every house, one long table', heading: 'Neighbours, come out', message: 'No cars, no speeches. Forty chairs, eleven kitchens and one very long tablecloth.', date: '2027-11-20', time: '17:00', city: 'Altinho, Panaji' },
    invite: { greeting: 'Dear neighbours, old and new', hosts: 'The Lane Four families (demo)', request: 'are pulling their tables together for the', message: 'If you moved in last week, this is the easiest way to learn all our names. If you have lived here forty years, please bring the stories.' },
    events: [['Tables out, bunting up', '17:00', '18:00', 'Bring one chair per person. Children are in charge of the bunting.'], ['Games in the lane', '18:00', '19:30', 'Lagori, a sack race, and carrom under the street lamp.', 'Shoes you can run in'], ['One long dinner', '19:30', '21:30', 'Every house brings one dish. Vegetarian dishes have their own end of the table.'], ['Music, then sweeping', '21:30', '22:00', 'Two guitars and a dholak. We finish at ten and clean up together.']],
    venue: ['Lane Four (demo)', 'Altinho, Panaji, Goa', 'Start at the blue house on the corner (demo)'],
    info: [['food', 'One dish', 'Enough for eight. Write what is in it on a card.'], ['parking', 'Cars', 'Please move them by four. The school ground is open.'], ['weather', 'If it rains', 'We shift to the hall next to the bakery.'], ['essentials', 'Less rubbish', 'Bring your own plate and glass.']],
    rsvp: 'One reply for each house is enough. Tell us how many chairs.', deadline: '2027-11-14', closing: ['See you outside', 'Just follow the flags.', 'Ninette, Suresh & Farida, for Lane Four']
  }
});
export default config;
