// The look this design had until 2026-12-30T03:40:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Restaurant Opening: the chef's pass on the first night. One ring of the counter bell: the tandoor flares, three plates arrive and
// the neon "open" sign comes on. The food is vegetarian (dal makhani, paneer tikka, naan) so any restaurant can use the picture.
// Art: scripts/art/d_restaurant_opening.py. Demo date: Friday 9 April 2027.
export const config = design({
  id: 'restaurant-opening-001', name: 'Ring for Service', occasion: 'housewarming', for: ['restaurant-opening'], titleSuffix: 'Restaurant Opening invitation',
  words: { name: 'Restaurant or café name', sub: 'Line below the name', date: 'Opening date', time: 'First seating' },
  card: { opens: 'Ring the bell on the pass', summary: 'Ring the counter bell: the tandoor flares, three plates slide onto the pass and the neon sign says open. Below: tasting seatings, table replies, food requests and the map.', style: 'Playful', palette: 'festive' },
  fonts: ['Yeseva One', 'Karla:wght@400;600;700'], palette: ['#D9412B', '#7A8436', '#FFF3DC', '#343C1A'],
  look: { foot: 'wide', cover: 'frame', cards: 'list', count: 'round', info: 'notes' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 430, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'The kitchen is ready', sayKick: 'First orders at', prompt: 'Ring the bell for service', label: 'Invitation: Restaurant Opening',
    steps: [[350, 'fire'], [800, 'plates'], [1500, 'neon']], nameAt: 1900 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'First plate goes out in', events: 'Seatings', venue: 'Your way to the table', info: 'Notes for the kitchen', rsvp: 'Shall we lay a place for you?' },
  demo: {
    cover: { partnerA: 'Laal Tamatar', subtitle: 'A tandoor kitchen & café', heading: 'Restaurant Opening', message: 'Eleven months of recipes, four kinds of dal and one stubborn tandoor. Come and eat with us on the first night.', date: '2027-04-09', time: '19:00', city: 'Indiranagar, Bengaluru' },
    invite: { blessing: '', greeting: 'Dear friends who like to eat', hosts: 'Chef Meenakshi Rao & Zubin Daruwalla (demo)', request: 'invite you to the opening night of our restaurant', message: 'Try the smoked tomato shorba, the paneer from our own dairy counter and a naan straight off the clay wall.' },
    events: [['First seating', '19:00', '20:30', 'Tasting menu of seven small plates. Families are welcome early.'], ['Kitchen open house', '20:30', '21:00', 'Step behind the pass, meet the cooks and slap a naan with a cook beside you.'], ['Second seating', '21:00', '22:30', 'The same menu, with filter coffee kulfi to end.']],
    venue: ['Laal Tamatar (demo)', '12th Main, Indiranagar, Bengaluru', 'Olive-green front, tomato-red door (demo)'],
    info: [['diet', 'Food requests', 'Tell us about allergies, Jain or vegan meals in your reply.'], ['clock', 'Your table', 'We hold it for 15 minutes.'], ['parking', 'Parking', 'Valet until 11 PM, or two minutes from the metro.'], ['kids', 'Children', 'High chairs and a plain dal, always.']],
    rsvp: 'We have forty places at each seating. Please tell us which one you prefer.', deadline: '2027-04-05', closing: ['Come hungry', 'After opening night we serve lunch and dinner every day except Monday.', 'The Laal Tamatar kitchen']
  }
});
export default config;
