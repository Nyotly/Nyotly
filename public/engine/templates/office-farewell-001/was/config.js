// The look this design had until 2026-12-30T06:12:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Office farewell: a colleague's last afternoon. The guest packs the five things left on the desk into a cardboard box, and the
// team's doodles and signatures appear on it. Different from the travel suitcase of farewell-party: this one stays at the desk.
// Art: scripts/art/d_office_farewell.py. Demo date: Friday 25 June 2027 (free choice; a last working day).
export const config = design({
  id: 'office-farewell-001', name: 'Last Box, Lots of Love', occasion: 'corporate', for: ['office-farewell'], titleSuffix: 'Office farewell invitation',
  words: { name: 'Name of the colleague', sub: 'Line below the name', date: 'Farewell date', time: 'Start time' },
  card: { opens: 'Pack five desk things', style: 'Playful', palette: 'light',
    summary: 'An office farewell invitation: guests pack the last five things from the desk into a cardboard box, then the whole team’s doodles and signatures appear on it.',
    features: ['Pack the box opening', 'Signed card cover', 'Programme for the last day', 'Countdown to the farewell', 'Venue with Google Maps', 'Team RSVP'] },
  fonts: ['Shantell Sans:wght@500;600;700', 'Karla:wght@400;600;700'],
  palette: { teal: '#11696D', kraft: '#E3B27A', coral: '#E8674A', aqua: '#BFE5E0', white: '#FFFFFF' },
  look: { foot: 'scene', cover: 'poster', cards: 'plain', count: 'line', info: 'notes' },
  live: true, acts: { leave: [200, 460, 2.4], rsvp: { cam: [200, 480, 390], ar: 1 } },
  opening: { act: 'each', eachWait: 900, kicker: 'The desk is almost empty', sayKick: 'One more round of tea with', prompt: 'Tap to pack each thing', label: 'Invitation to an office farewell',
    steps: [[50, 'full'], [250, 'signed']], nameAt: 1700, leaveAt: 5100 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Left on the calendar', events: 'The last afternoon', venue: 'Same floor as always', info: 'Before you come', rsvp: 'Will you be there to wave?' },
  demo: {
    cover: { partnerA: 'Nilofar Kazi', subtitle: 'leaves us after nine years at desk 14', heading: 'Office farewell', message: 'Nilofar taught most of us the filing system and all of us how to make proper tea. Come and say thank you.', date: '2027-06-25', time: '16:30', city: 'Pune, Maharashtra' },
    invite: { blessing: '', greeting: 'Dear colleagues, past and present', hosts: 'The accounts team, Banyan & Reed (demo)', request: 'invite you to a small farewell for', message: 'Nilofar is starting her own bookkeeping practice in July. This is her last day at the desk by the window.' },
    events: [['Tea by the window', '16:30', '17:00', 'Nilofar makes the first round. After that it is our turn.'], ['Nine years, nine stories', '17:00', '18:00', 'Two minutes each. Embarrassing photographs are allowed.'], ['Bun maska and goodbyes', '18:00', '19:00', 'We walk her box down to the gate together.']],
    venue: ['Third floor, Banyan & Reed (demo)', 'Shivajinagar, Pune, Maharashtra', 'The desk by the big window (demo)'],
    info: [['etiquette', 'Sign the card', 'It is with Rohan at the front desk until noon on Friday.'], ['camera', 'Old photographs', 'Send them to the team by Wednesday.'], ['gift', 'One gift from all', 'Please add to the envelope, only if you like.'], ['contact', 'Working from home', 'Reply here and we will send a video link.']],
    rsvp: 'Former colleagues are very welcome. Just tell us your name for the gate pass.', deadline: '2027-06-23', closing: ['Not far away', 'Her new office is two bus stops from here. The tea will continue.', 'Rohan, Sayali, Imtiaz and the accounts team']
  }
});
export default config;
