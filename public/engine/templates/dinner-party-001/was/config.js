// The look this design had until 2026-12-30T05:04:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Dinner party: the host's long table seen from the head chair, five odd candles, apricots and a handwritten menu. The guest lights
// each candle and the room comes up from dark to warm. Art: scripts/art/d_dinner_party.py. Demo date: Friday 23 April 2027 (free choice).
export const config = design({
  id: 'dinner-party-001', name: 'Five Candles', occasion: 'parties', for: ['dinner-party'], titleSuffix: 'Dinner party invitation', single: true,
  words: { name: 'Dinner name or host', sub: 'Line below the name', date: 'Dinner date', time: 'Come at' },
  card: { opens: 'Light the five candles', style: 'Modern', palette: 'dark',
    summary: 'A dinner party invitation: guests light five odd candles along the host’s table, the room turns warm, and a handwritten menu follows.',
    features: ['Candle-lighting opening', 'Original long-table artwork', 'Handwritten menu page', 'Countdown to dinner', 'Flat number and map', 'RSVP with food notes', 'Background music'] },
  fonts: ['Nanum Pen Script', 'Young Serif', 'Figtree:wght@400;500;600;700'],
  palette: { midnight: '#0F332D', apricot: '#F6A86F', butter: '#F3CF70', raspberry: '#B93A4E', linen: '#FFF3E0' },
  look: { foot: 'scene', cover: 'card', cards: 'plain', count: 'line', info: 'grid' },
  live: true, acts: { leave: [200, 420, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'The table is laid', sayKick: 'Come and sit down at', prompt: 'Light all five candles', label: 'Invitation: a dinner party', eachWait: 700,
    steps: [[100, 'lit']], nameAt: 700, leaveAt: 4200 },
  music: { mood: 'elegant' },
  titles: { countdown: 'We sit down in', events: 'Tonight’s menu', venue: 'Which bell to ring', info: 'From the kitchen', rsvp: 'Shall we lay your place?' },
  demo: {
    cover: { partnerA: 'Supper at 9B', subtitle: 'one long table, ten friends', heading: 'Anju & Thomas are cooking', message: 'The stew goes on at noon. The good plates are out and we borrowed two chairs from next door.', date: '2027-04-23', time: '19:30', city: 'Panampilly Nagar, Kochi' },
    invite: { greeting: 'Dear friend', hosts: 'Anju & Thomas Kurian (demo)', request: 'would love to have you at the table for', message: 'No occasion this time. We only want everyone in one room, eating slowly and arguing about pudding.' },
    events: [['Something to nibble', '19:30', '20:15', 'Banana blossom cutlets, beetroot pachadi on toast, lime and ginger coolers.'], ['The big pot', '20:15', '21:45', 'Appam with meen moilee or vegetable stew, mushroom ularthiyathu, a green mango salad.'], ['Pudding, then coffee', '21:45', '23:00', 'Tender coconut pudding, roast apricots and strong black coffee.']],
    venue: ['Flat 9B, Backwater Court (demo)', 'Panampilly Nagar, Kochi, Kerala', 'Tower 2, ninth floor (demo)'],
    info: [['diet', 'What do you not eat?', 'Vegan, Jain, nuts, shellfish: write it in your reply.'], ['clock', 'We eat at 8:15', 'Appam does not like to wait.'], ['gift', 'Bring nothing', 'Or one candle, the odder the better.'], ['parking', 'Parking', 'Visitor bays 14 and 15, basement one.']],
    rsvp: 'There are ten chairs, so a clear yes or no really helps.', deadline: '2027-04-18', closing: ['Come hungry', 'Ring the bell twice. If nobody answers, we are frying something.', 'Anju & Thomas']
  }
});
export default config;
