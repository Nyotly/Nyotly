// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Farewell party before a move abroad: a packed suitcase by the airport window. The guest turns over three luggage tags, each with a small
// wish (eat well, call home, come back); then a paper plane folded from an airmail letter loops through the sky.
// Art: scripts/art/d_farewell_party.py. No fixed date. Demo: Saturday, 28 August 2027, three days before a flight for the September term.
export const config = design({
  id: 'farewell-party-001', name: 'Three Luggage Tags', occasion: 'birthday', for: ['farewell-party'], titleSuffix: 'Farewell Party invitation',
  words: { name: 'Name of the person leaving', sub: 'Line below (e.g. is moving to Dublin)', date: 'Party date', time: 'Doors open at' },
  card: { opens: 'Turn over three luggage tags', style: 'Playful', palette: 'light',
    summary: 'A farewell party invitation: guests turn over three luggage tags to find small wishes, and a paper plane folded from an airmail letter loops into the sky.',
    features: ['Three-luggage-tags opening', 'Original airport and window-seat artwork', 'Boarding-pass programme', 'Gift notes that respect the baggage limit', 'Countdown to the party', 'Map and directions', 'Guest RSVP'] },
  fonts: ['Caprasimo', 'Public Sans:wght@400;500;600;700'],
  palette: { sky: '#CBDFF4', blue: '#24509E', red: '#D5332B', navy: '#14264F', sun: '#FFC94D' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'strip', info: 'grid' },
  live: true, acts: { leave: [200, 520, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'One bag, three tags', sayKick: 'Come and wave off', prompt: 'Turn over the three tags', label: 'Invitation: farewell party', eachWait: 900,
    steps: [[50, 'fly'], [500, 'pole']], nameAt: 2300, leaveAt: 5800 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Boarding begins in', events: 'Before the airport run', venue: 'Departure lounge', info: 'Baggage rules', rsvp: 'Are you on the list?' },
  demo: {
    cover: { partnerA: 'Tanvi', subtitle: 'is moving to Dublin', heading: 'Farewell party', message: 'One suitcase, twenty-three kilos, and far too many people to hug. Come early.', date: '2027-08-28', time: '17:00', city: 'Guwahati, Assam' },
    invite: { greeting: 'Dear friends, cousins and neighbours', hosts: 'Rupam & Mitali Borgohain (demo)', request: 'invite you to spend one more evening with', message: 'Our daughter flies on Tuesday, 31 August, to begin her master’s in food science. The house is about to get very quiet. Please help us keep it loud till then.' },
    events: [['Tea and open house', '17:00', '19:00', 'Drop in when you can. Tanvi will be on the verandah.'], ['Dinner from our kitchen', '19:30', '21:00', 'Joha rice, masor tenga, aloo pitika and a vegetarian table.'], ['One line each', '21:00', '22:00', 'Write her a postcard. She opens them on the plane, not before.']],
    venue: ['Borgohain home (demo)', 'Uzan Bazar, Guwahati, Assam', 'Near the riverside park (demo)'],
    info: [['gift', 'Gifts', 'Nothing over 200 grams, please. The bag is full.'], ['food', 'Pickles', 'Only sealed jars. One each, and yes, we are counting.'], ['camera', 'Photos', 'Bring one old picture for her new wall.'], ['transport', 'Airport', 'We leave home at 6 AM on Tuesday. Waving is welcome.']],
    rsvp: 'Tell us if you are coming, and add a line of advice for her first winter.', deadline: '2027-08-24', closing: ['Not goodbye', 'She will be back for Bihu, with stories and an empty suitcase.', 'Rupam, Mitali and Tanvi']
  }
});
export default config;
