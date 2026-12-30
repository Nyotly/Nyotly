// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Studio opening: a lump of clay waits on the potter's wheel. The guest presses and holds, and it rises into a vase;
// then it is glazed in indigo and filled with dried flowers. The shelves also hold ghungroo, a camera and yoga mats.
// Art: scripts/art/d_studio_opening.py. Demo date: Sunday 7 February 2027 (any date works).
export const config = design({
  id: 'studio-opening-001', name: 'On the Wheel', occasion: 'housewarming', for: ['studio-opening'], titleSuffix: 'Studio opening invitation',
  words: { name: 'Studio name', sub: 'What you teach or make', date: 'Opening date', time: 'Doors open at' },
  card: { opens: 'Hold to shape the vase', style: 'Modern', palette: 'royal',
    summary: 'A studio opening invitation: guests press and hold to raise a vase on the potter’s wheel, then it is glazed in indigo and your studio’s name appears.',
    features: ['Potter’s wheel opening', 'Open-day programme', 'Suits pottery, dance, yoga and photography', 'Countdown to the first class', 'Venue with Google Maps', 'Guest RSVP', 'Background music'] },
  fonts: ['Young Serif', 'Karla:wght@400;600;700'],
  palette: { indigo: '#2B3578', clay: '#D98258', terracotta: '#9A4526', mist: '#EEF0F9', sand: '#F6E3D6' },
  look: { foot: 'scene', cover: 'card', cards: 'plain', count: 'round', info: 'chips' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 1900, kicker: 'A new studio is taking shape', sayKick: 'Come to the opening of', prompt: 'Press and hold to shape the clay', label: 'Invitation to a studio opening',
    steps: [[250, 'glaze'], [900, 'stems']], nameAt: 1700 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The kiln is lit in', events: 'Open day', venue: 'Find the studio', info: 'Come as you are', rsvp: 'Shall we keep you a stool?' },
  demo: {
    cover: { partnerA: 'Ghadulo Studio', subtitle: 'Pottery, dance, yoga and photography', heading: 'Studio opening', message: 'One bright room, four things to learn. Come and try the wheel, the floor and the darkroom door.', date: '2027-02-07', time: '10:00', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: '', greeting: 'Dear friends & neighbours', hosts: 'Hetal Vyas & Nirav Dholakia (demo)', request: 'invite you to the first day of their new studio', message: 'Everything is free to try on opening day. Children are welcome at the clay table with a grown-up beside them.' },
    events: [['Doors & chai', '10:00', '11:00', 'We untie the ribbon, pour the chai and show you around.'], ['Try the wheel', '11:00', '13:00', 'Ten minutes each with Hetal. We fire your bowl and you collect it later.', 'Clothes that can meet clay'], ['Dance & slow yoga', '16:00', '18:00', 'A short Kathak demonstration, then half an hour of gentle stretching for everyone.']],
    venue: ['Ghadulo Studio (demo)', 'Navrangpura, Ahmedabad, Gujarat', 'Blue door, top floor (demo)'],
    info: [['dress', 'Wear', 'Easy cotton. Aprons are on the hook.'], ['kids', 'Children', 'The low clay table is for them.'], ['parking', 'Parking', 'Two-wheelers inside, cars on the lane.'], ['gift', 'No gifts', 'Bring a friend who likes making things.']],
    rsvp: 'Tell us how many of you are coming so that we can wedge enough clay.', deadline: '2027-02-03', closing: ['Come and make something', 'The first pots will be wobbly. We like them that way.', 'Hetal & Nirav']
  }
});
export default config;
