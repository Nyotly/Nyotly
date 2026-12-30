// The look this design had until 2026-12-30T04:21:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Team building: the seven tangram pieces float on the sea. Touched one by one they slide together into a sailing boat,
// and the crew climbs in with their oars. The boat is a true tangram: all seven pieces, nothing left over.
// Art: scripts/art/d_team_building.py. Demo date: Saturday 20 March 2027 (after Ramzan, because the day includes a shared lunch).
export const config = design({
  id: 'team-building-001', name: 'Seven Pieces', occasion: 'corporate', for: ['team-building'], titleSuffix: 'Team building invitation',
  words: { name: 'Event or company name', sub: 'Line below (e.g. which team)', date: 'Date of the outing', time: 'Start time' },
  card: { opens: 'Put seven pieces together', style: 'Playful', palette: 'festive',
    summary: 'A team building invitation: guests touch seven floating tangram pieces, the pieces make a sailing boat, and the crew climbs in with their oars.',
    features: ['Tangram boat opening', 'Outing plan with timings', 'Countdown to the trip', 'Meeting point with Google Maps', 'Packing notes', 'Team RSVP', 'Cheerful music'] },
  fonts: ['Lilita One', 'Lexend:wght@400;600;700'],
  palette: { sea: '#0F6E9B', orange: '#F26A1B', sun: '#FFC765', coral: '#F7595F', foam: '#E8F6F8' },
  look: { foot: 'wide', cover: 'full', cards: 'path', count: 'tiles', info: 'grid', side: 'right' },
  coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 470, 2], rsvp: { cam: [200, 470, 380], ar: 1.1 } },
  opening: { act: 'each', eachWait: 800, kicker: 'Our boat is in seven pieces', sayKick: 'Come aboard for', prompt: 'Touch all seven pieces', label: 'Invitation to a team building day',
    steps: [[50, 'mast'], [350, 'crew'], [900, 'oars']], nameAt: 1700, leaveAt: 5200 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'We set off in', events: 'The day’s plan', venue: 'Where the boats are', info: 'Pack light', rsvp: 'Are you in the boat?' },
  demo: {
    cover: { partnerA: 'All in One Boat', subtitle: 'The design and support teams’ day out', heading: 'Team building day', message: 'No slides, no targets. One beach, six boats and a lunch we cook together.', date: '2027-03-20', time: '09:30', city: 'Alibag, Maharashtra' },
    invite: { blessing: '', greeting: 'Hello, crew', hosts: 'Blue Kettle Software (demo)', request: 'is taking you out of the office for a day', message: 'You will be in a boat with people you do not usually work with. That is the whole idea.' },
    events: [['Poha, chai and crews', '09:30', '10:00', 'The office bus leaves at six. Here you find out who is in your boat.'], ['Build and row', '10:00', '12:30', 'Six crews, six boats, one lap around the buoy. Guides are with every crew.', 'Clothes that can get wet'], ['Cook lunch together', '13:00', '15:00', 'Each crew makes one dish. The dishwashing is decided by the race.'], ['Beach games, then home', '15:30', '17:30', 'Lagori, a long walk or a nap under a tree. All three count.']],
    venue: ['Casuarina Beach Camp (demo)', 'Nagaon Beach, Alibag, Maharashtra', 'Follow the orange flags from the road (demo)'],
    info: [['essentials', 'Bring', 'Towel, spare clothes, cap and sunscreen.'], ['medical', 'Safety', 'Life jackets for all. No need to swim.'], ['food', 'Food', 'Vegetarian and fish. Tell us your allergies.'], ['accessible', 'Not rowing?', 'We need timekeepers and a loud cheering crew.']],
    rsvp: 'Please reply in time so that we can make fair crews.', deadline: '2027-03-15', closing: ['See you on deck', 'Seven pieces look like nothing much until someone puts them together.', 'Farhan, Lisa and the outing committee']
  }
});
export default config;
