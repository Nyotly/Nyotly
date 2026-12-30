// The look this design had until 2026-12-30T02:51:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Family get-together: a long wooden table seen from above on blue cement tiles. The guest pulls the table runner open; the dishes
// come out one by one behind it, then every plate is filled, the chairs are drawn in and the dice land on the ludo board.
// Art: scripts/art/d_family_get_together.py. Demo date: Sunday 7 February 2027 (chosen freely).
export const config = design({
  id: 'family-get-together-001', name: 'Long Table Sunday', occasion: 'baby-shower', for: ['family-get-together'], titleSuffix: 'Family get-together invitation',
  words: { name: 'Gathering or host name', sub: 'Line below (e.g. come hungry, stay till tea)', date: 'Date', time: 'Lunch or dinner time' },
  card: { opens: 'Pull the table runner open', style: 'Modern', palette: 'festive',
    summary: 'A family get-together invitation: guests pull a runner down a long table, lunch and a ludo board appear, and every steel plate is filled for them.',
    features: ['Unrolling table opening', 'Original family table seen from above', 'Lunch, games and tea timings', 'Countdown to lunch', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Sansita:wght@700;800', 'Mulish:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { blue: '#1E4C96', yellow: '#F6C343', brick: '#D9532C', cream: '#FFF8E3', wood: '#B87536' },
  look: { foot: 'scene', cover: 'split', cards: 'list', count: 'round', info: 'chips' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 300, dir: 1 }, kickerHi: 'आइए, साथ बैठें', kicker: 'There is a chair for you', sayKick: 'Come over for', prompt: 'Pull the runner down', label: 'Invitation: a family get-together',
    steps: [[60, 'laid'], [250, 'serve'], [800, 'sit'], [1050, 'dice']], nameAt: 1400 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Lunch is served in', events: 'How the day goes', venue: 'You know the door', info: 'Small things', rsvp: 'How many plates?' },
  demo: {
    cover: { partnerA: 'Lunch at the Mehrotras', subtitle: 'Come hungry, stay till tea', heading: 'One long table', message: 'No occasion at all. We simply have not eaten together in far too long.', date: '2027-02-07', time: '12:30', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: 'आइए, साथ बैठें', greeting: 'Dear family', hosts: 'Archana & Vivek Mehrotra (demo)', request: 'are putting all the tables together for', message: 'Bade Papa has promised to be on time. The cousins have promised to help wash up. Please come and see both.' },
    events: [['Lunch, all together', '12:30', '14:30', 'Hot puris, rice, dal, matar paneer, raita and Badi Mummy’s green chutney.'], ['Ludo and antakshari', '14:30', '16:30', 'Teams are picked from a bowl, so nobody can choose the champions.', 'Comfortable clothes'], ['Tea and gajar halwa', '16:30', '18:00', 'Adrak chai on the terrace, with the halwa still warm.']],
    venue: ['Mehrotra home (demo)', 'Aliganj, Lucknow, Uttar Pradesh', 'Blue gate, opposite the park (demo)'],
    info: [['food', 'Food', 'All vegetarian. Tell us about allergies in your reply.'], ['kids', 'Children', 'They eat first, and then own the terrace.'], ['gift', 'Please bring', 'Nothing. An old family story will do.'], ['parking', 'Parking', 'Use the lane by the park, not the main road.']],
    rsvp: 'Count everyone, even those who say they are not hungry.', deadline: '2027-02-03', closing: ['Your plate is waiting', 'If you are running late, call. We will keep the puris coming.', 'Archana & Vivek']
  }
});
export default config;
