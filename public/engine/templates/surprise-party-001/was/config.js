// The look this design had until 2026-12-30T05:04:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Surprise party: a secret dossier on a teal desk. The guest turns over four clues, red string joins them, the map tears open and the
// front door is waiting under a balloon arch. Deliberately not a birthday, so it suits a homecoming, a new job or a farewell.
// Art: scripts/art/d_surprise_party.py. No fixed date in the year. Demo: Saturday, 3 April 2027.
export const config = design({
  id: 'surprise-party-001', name: 'Operation Welcome Home', occasion: 'parties', for: ['surprise-party'], titleSuffix: 'Surprise party invitation',
  words: { name: 'Who is the surprise for?', sub: 'Line below the name (e.g. lands at five and knows nothing)', date: 'Party date', time: 'Be in place by' },
  card: { opens: 'Turn over the clues', style: 'Playful', palette: 'festive',
    summary: 'A surprise party invitation: guests turn over four clues on a secret map, red string joins them, and the map tears open to a front door under a balloon arch.',
    features: ['Touch-the-clues opening', 'Original dossier and map artwork', 'Minute-by-minute secret plan', 'Rules for keeping quiet', 'Countdown to the party', 'Map and directions', 'Guest RSVP', 'Lively party music'] },
  fonts: ['Stardos Stencil:wght@700', 'IBM Plex Sans:wght@400;500;600;700'],
  palette: { manila: '#F2DDB0', red: '#C2272D', teal: '#0F6466', deep: '#0B4A4C', yolk: '#FFD069' },
  look: { foot: 'scene', cover: 'split', cards: 'tag', count: 'strip', info: 'notes', head: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 800, kicker: 'For your eyes only', sayKick: 'Top secret: a party for', prompt: 'Turn over the four clues', label: 'Invitation: surprise party',
    steps: [[60, 'tear'], [500, 'party']], nameAt: 1300, leaveAt: 4900, bits: { n: 32, cls: 'spy-bits' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Stay quiet for', events: 'The secret plan', venue: 'The meeting point', info: 'Rules of the operation', rsvp: 'Are you in?' },
  demo: {
    cover: { partnerA: 'Leena', subtitle: 'lands at five and knows nothing', heading: 'A surprise party for', message: 'Three years in Toronto, and she thinks only Basil is meeting her. We have other plans.', date: '2027-04-03', time: '18:30', city: 'Panampilly Nagar, Kochi' },
    invite: { greeting: 'Dear accomplice', hosts: 'Basil & Reema Kurian (demo)', request: 'need your help, and your silence, to welcome home', message: 'Her flight, her route and her spare key are all taken care of. We only need the people she has missed.' },
    events: [['Everyone in place', '18:30', '19:15', 'Use the back gate. Leave your shoes in the store room, not at the front door.'], ['She turns the key', '19:30', '', 'Basil will say he left the lights off. Wait for the second click of the lock.', 'Something she will recognise you in'], ['Dinner and three years of news', '20:00', '23:00', 'Appam and stew, meen pollichathu, a vegetarian table, and the cake we hid next door.']],
    venue: ['Kurian house, 14 Canal Lane (demo)', 'Panampilly Nagar, Kochi, Kerala', 'Back gate opens from the park side'],
    info: [['parking', 'Hide your car', 'Park beside the playground. She knows every car we own.'], ['camera', 'No posts', 'Please share nothing until she has walked in.'], ['clock', 'Running late?', 'After 7:15, wait at the tea shop until we call.'], ['contact', 'Cover story', 'If she asks, Saturday is just a quiet dinner at home.']],
    rsvp: 'Reply here only. The family group is not safe, she still reads it.', deadline: '2027-03-28', closing: ['Not a word to Leena', 'If she calls you this week, you have not seen this page.', 'Basil & Reema']
  }
});
export default config;
