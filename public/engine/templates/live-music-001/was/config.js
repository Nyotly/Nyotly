// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Live music: a small cafe gig. The guest turns the big volume dial of a valve amp from 0 to 11; the pilot lamp, the bulbs and
// the speakers wake up and the room gets warm.
// Art: scripts/art/d_live_music.py. No fixed date in the year. Demo: Friday, 16 July 2027 (monsoon in Kochi). Cafe and musicians are invented.
export const config = design({
  id: 'live-music-001', name: 'Up to Eleven', occasion: 'entertainment', for: ['live-music'], titleSuffix: 'Live Music invitation',
  words: { name: 'Gig or band name', sub: 'Line below (e.g. who is playing and where)', date: 'Gig date', time: 'Doors open at' },
  card: { opens: 'Turn the amp to eleven', style: 'Modern', palette: 'festive',
    summary: 'A live music invitation: guests turn the dial of an old valve amp from 0 to 11, the speakers hum, bulbs warm a brick café wall and the gig’s name appears.',
    features: ['Turn-the-dial opening', 'Original café stage artwork', 'Set times for each act', 'Table, food and open mic details', 'Countdown to doors', 'Venue with Google Maps', 'Table count by RSVP', 'Your own recording as music'] },
  fonts: ['Caprasimo', 'Karla:wght@400;500;600;700;800'],
  palette: { cream: '#FBF1E0', rust: '#B5451F', brown: '#3B1D12', amber: '#FFB454', leaf: '#5E7A5A' },
  look: { foot: 'scene', cover: 'card', cards: 'ticket', count: 'tiles', info: 'notes' },
  live: true, acts: { leave: [200, 480, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 200, dir: -1 }, kicker: 'It is a little quiet in here', sayKick: 'Pull up a chair for', prompt: 'Drag up to turn it up', label: 'Invitation: live music evening',
    steps: [[60, 'loud'], [380, 'bulbs']], nameAt: 1400, leaveAt: 4800 },
  music: { mood: 'romantic' },
  titles: { countdown: 'Doors open in', events: 'Who plays when', venue: 'Find the room', info: 'House notes', rsvp: 'Save me a table' },
  demo: {
    cover: { partnerA: 'Rain on Tin', subtitle: 'an unplugged night at Kappi House (demo)', heading: 'Forty chairs, two guitars', message: 'New songs in Malayalam and English, played close enough to hear the fingers on the strings.', date: '2027-07-16', time: '18:30', city: 'Fort Kochi, Kerala' },
    invite: { greeting: 'Dear friends and good listeners', hosts: 'Ann Mariam Tharakan & Nikhil Varrier (demo)', request: 'are playing a small set they call', message: 'We wrote most of these songs on one verandah during last year’s monsoon. Your table is held till seven.' },
    events: [['Doors and filter coffee', '18:30', '19:00', 'Find your table and order before the first song.'], ['Open mic', '19:00', '19:40', 'Five names, one song each. Sign up at the counter.'], ['Rain on Tin', '20:00', '21:30', 'Ann on vocals and guitar, Nikhil on guitar and tabla.']],
    venue: ['Kappi House, back room (demo)', 'Princess Street, Fort Kochi, Kerala', 'The rust-red door beside the bookshop (demo)'],
    info: [['food', 'Food', 'Appam, stew and banana fritters. Veg and non-veg.'], ['gift', 'Entry', 'Free. A hat goes round for the players.'], ['etiquette', 'Quiet, please', 'Phones on silent. Talk between songs.'], ['weather', 'It will rain', 'There is a stand for wet umbrellas.']],
    rsvp: 'The room seats forty. Tell us how many chairs to keep.', deadline: '2027-07-14', closing: ['One more song?', 'Ask us after the last set. We usually say yes.', 'Ann & Nikhil']
  }
});
export default config;
