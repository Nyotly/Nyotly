// The look this design had until 2026-12-30T05:23:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Picnic gathering: a wool tartan folded on a meadow. The guest pulls the corner down; the blanket opens and basket, mangoes, tiffin,
// cards and sandwiches land on it. Art: scripts/art/d_picnic_gathering.py.
// Demo date: Sunday 25 April 2027 (free choice): late April is mango season on the Konkan coast; the picnic is early because of the heat.
export const config = design({
  id: 'picnic-gathering-001', name: 'Mango Tree Blanket', occasion: 'parties', for: ['picnic-gathering'], titleSuffix: 'Picnic invitation', single: true,
  words: { name: 'Picnic name or host', sub: 'Line below the name', date: 'Picnic date', time: 'Meet at' },
  card: { opens: 'Unfold the picnic blanket', style: 'Playful', palette: 'festive',
    summary: 'A picnic invitation: guests pull a corner to unfold a red tartan blanket, then the basket, mangoes, cards and sandwiches land on it.',
    features: ['Unfold-the-blanket opening', 'Original basket and mango artwork', 'Morning plan on a dotted path', 'Countdown to the picnic', 'Meeting point with map', 'What to bring, heat notes', 'Guest RSVP'] },
  fonts: ['Grandstander:wght@700;800;900', 'Karla:wght@400;500;600;700'],
  palette: { mango: '#FFDC70', tartan: '#B3211A', meadow: '#1F5B33', cream: '#FFFBEF', navy: '#1E2F5C' },
  look: { foot: 'scene', cover: 'card', cards: 'path', count: 'line', info: 'chips' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 240, dir: 1 }, kicker: 'We found a shady spot', sayKick: 'Room on the blanket for you', prompt: 'Pull the corner down', label: 'Invitation: a picnic',
    steps: [[120, 'land'], [900, 'fly']], nameAt: 1700, leaveAt: 5200 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'We pack the basket in', events: 'On the blanket', venue: 'Under which tree', info: 'In your bag', rsvp: 'Shall we pack for you?' },
  demo: {
    cover: { partnerA: 'Mango Tree Picnic', subtitle: 'one blanket, all our friends', heading: 'Sunday, before it gets hot', message: 'The Alphonsos are ripe, the grass is dry and the sea is a short walk away.', date: '2027-04-25', time: '07:30', city: 'Nagaon, Alibaug' },
    invite: { greeting: 'Dear sleepyheads', hosts: 'Mugdha & Kedar Sathe (demo)', request: 'want you out of bed early for the', message: 'Two crates of mangoes, four badminton rackets and no plan after eleven. We will be home before the sun gets serious.' },
    events: [['Tea on the grass', '07:30', '08:15', 'Ginger tea from the flask, and a warm bun maska for the drivers.', 'Hat, cotton, easy sandals'], ['Badminton, badly', '08:15', '09:30', 'Doubles, no umpire. Cards on the blanket for everyone else.'], ['The basket opens', '09:30', '11:00', 'Batata vada, chutney sandwiches, dadpe pohe and as many mangoes as you can eat. All vegetarian.']],
    venue: ['Sathe orchard (demo)', 'Nagaon, Alibaug, Maharashtra', 'Third mango tree from the well (demo)'],
    info: [['essentials', 'Bring', 'A water bottle, a hat and a small towel. Mangoes drip.'], ['weather', 'Heat', 'There is shade all morning. We pack up by eleven.'], ['kids', 'Children', 'The well is covered. A swing hangs on the second tree.'], ['transport', 'Getting here', 'From Mumbai, come on Saturday. The jetty is an hour from here.']],
    rsvp: 'Tell us how many are coming, and if anyone cannot eat nuts.', deadline: '2027-04-21', closing: ['Leave only footprints', 'We carry every wrapper home. The peels go to the cow next door.', 'Mugdha & Kedar']
  }
});
export default config;
