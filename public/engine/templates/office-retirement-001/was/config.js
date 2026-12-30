// The look this design had until 2026-12-30T05:23:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Office retirement: a formal, dignified send-off. The guest holds to wind a gold wristwatch; when it is wound, the olive office
// door with its brass plate opens on a garden with a bench, a champa (frangipani) tree and a watering can.
// Art: scripts/art/d_office_retirement.py. Demo date: Friday 30 April 2027 (last day of the month, the usual last working day at superannuation).
export const config = design({
  id: 'office-retirement-001', name: 'Time Well Kept', occasion: 'corporate', for: ['office-retirement'], titleSuffix: 'Retirement ceremony invitation',
  words: { name: 'Name of the person retiring', sub: 'Post and years of service', date: 'Date of the ceremony', time: 'Start time' },
  card: { opens: 'Hold to wind the watch', style: 'Luxury', palette: 'dark',
    summary: 'An office retirement invitation: guests hold to wind a gold wristwatch, then the office door opens on a garden bench under a champa tree in evening light.',
    features: ['Gold watch opening', 'Garden at dusk cover', 'Programme for the ceremony', 'Countdown to the evening', 'Venue with Google Maps', 'RSVP for colleagues and family'] },
  fonts: ['Marcellus', 'Mulish:wght@400;600;700'],
  palette: { olive: '#262B14', moss: '#4B5424', gold: '#E6C878', leather: '#6A3D20', ivory: '#F4EFD9' },
  look: { foot: 'wide', cover: 'full', cards: 'path', count: 'big', info: 'list' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 300, 2.4], rsvp: { cam: [200, 360, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 2000, kicker: 'A working life, on time', sayKick: 'With gratitude to', prompt: 'Hold to wind the watch', label: 'Invitation to an office retirement ceremony',
    steps: [[250, 'open'], [500, 'rest']], nameAt: 1700, leaveAt: 5200 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Days until the ceremony', events: 'Order of the evening', venue: 'Where we gather', family: 'With the family', info: 'Kindly note', rsvp: 'Will you honour us?' },
  demo: {
    cover: { partnerA: 'Vasudha Kelkar', subtitle: 'Chief Accounts Officer, retiring after 34 years', heading: 'Retirement ceremony', message: 'You are requested to join us as we thank a colleague whose word and whose figures were always right.', date: '2027-04-30', time: '16:00', city: 'Nagpur, Maharashtra' },
    invite: { blessing: '', greeting: 'Respected colleagues and friends', hosts: 'The Director and staff, Vainganga Seeds Institute (demo)', request: 'request the pleasure of your company at the retirement ceremony of', message: 'Smt. Kelkar joined as a junior clerk in 1993 and trained almost every one of us who followed. Her husband Shrikant and their daughters will be with us.' },
    events: [['Welcome', '16:00', '16:20', 'The Director receives Smt. Kelkar and her family.'], ['Felicitation', '16:20', '17:30', 'Shawl, shriphal and a citation, then words from colleagues and from Smt. Kelkar.', 'Formal or traditional'], ['High tea in the garden', '17:30', '19:00', 'Sabudana vada, orange barfi, tea and cool panha on the lawn.']],
    venue: ['Seminar Hall, Vainganga Seeds Institute (demo)', 'Seminary Hills, Nagpur, Maharashtra', 'Entry from the garden gate (demo)'],
    info: [['accessible', 'Easy seating', 'Front rows are kept for seniors. The hall is step-free.'], ['gift', 'Farewell gift', 'One gift is being given by all departments together.'], ['camera', 'Photographs', 'A group photograph at 5:30 on the front steps.'], ['parking', 'Parking', 'Behind the library, with help at the gate.']],
    rsvp: 'Please reply so that we can keep a seat for you and your family.', deadline: '2027-04-24', closing: ['With respect and thanks', 'The office will open on Monday as it always does. It will feel different.', 'The Director and staff']
  }
});
export default config;
