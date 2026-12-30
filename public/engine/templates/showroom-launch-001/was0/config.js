// The look this design had until 2026-12-30T03:40:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Showroom Launch: a dark showroom with one spotlight on a car under crimson silk. The guest draws the silk away; the ring light,
// the wall niches and the headlamps come on and the showroom's name appears. The car is an invented shape, no real maker's model.
// Art: scripts/art/d_showroom_launch.py. Demo date: Friday 12 March 2027.
export const config = design({
  id: 'showroom-launch-001', name: 'Under the Silk', occasion: 'housewarming', for: ['showroom-launch'], titleSuffix: 'Showroom Launch invitation',
  words: { name: 'Showroom name', sub: 'Line below the name', date: 'Launch date', time: 'Launch time' },
  card: { opens: 'Draw the crimson silk away', summary: 'Draw a sheet of crimson silk off the car waiting in the spotlight, and the whole showroom lights up. Below: the unveiling, preview slots, valet details, map and RSVP.', style: 'Luxury', palette: 'dark' },
  fonts: ['Tenor Sans', 'Jost:wght@400;500;600;700'], palette: ['#151012', '#A3142B', '#F3C9B8', '#DDD6D5'],
  look: { foot: 'wide', cover: 'full', cards: 'panel', count: 'big', info: 'grid' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 560, 1.8], rsvp: { cam: [200, 560, 400], ar: 1.3 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 230, dir: 1 }, kicker: 'One evening, one unveiling', sayKick: 'You are invited as', prompt: 'Draw the silk to the right', label: 'Invitation: Showroom Launch',
    steps: [[60, 'off'], [550, 'lit']], nameAt: 1300 },
  music: { mood: 'elegant' },
  titles: { countdown: 'The evening begins in', events: 'The evening', venue: 'The showroom', rsvp: 'Reserve your preview' },
  demo: {
    cover: { partnerA: 'Vrinda Motors', subtitle: 'opens its new showroom', heading: 'Showroom Launch', message: 'One evening before the doors open to the city, we would like you to see it first.', date: '2027-03-12', time: '18:30', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: '', greeting: 'Dear customers and partners', hosts: 'Hetal & Dhruv Parikh, Vrinda Motors (demo)', request: 'invite you to the launch of our new showroom', message: 'Six cars on the floor, a quiet lounge, and a service bay you can look into. Our team will give each guest unhurried time.' },
    events: [['Arrival & lounge', '18:30', '19:15', 'Kesar lemonade, small plates and a first walk around the floor.', 'Smart evening wear'], ['The unveiling', '19:15', '19:45', 'The ribbon is cut and the silk comes off the centre car.'], ['Private previews', '19:45', '21:30', 'Fifteen-minute slots with one of our advisers. Choose yours in your reply.']],
    venue: ['Vrinda Motors (demo)', 'SG Highway, Ahmedabad, Gujarat', 'Glass front with the red doors (demo)'],
    info: [['parking', 'Valet', 'Hand over your keys at the main porch.'], ['clock', 'Preview slots', 'Write the time you prefer in your reply.'], ['food', 'Dinner', 'Vegetarian and Jain counters, open until 9:30 PM.'], ['camera', 'Photographs', 'Welcome after the unveiling.']],
    rsvp: 'Tell us how many are coming and which preview time suits you.', deadline: '2027-03-06', closing: ['The spotlight is on', 'Thank you for driving with us this far. We look forward to welcoming you.', 'Team Vrinda']
  }
});
export default config;
