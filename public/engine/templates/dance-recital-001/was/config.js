// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Dance recital: the guest pulls a ribbon tied with ghungroo bells; it winds up around a Kathak dancer into the lifted hand
// while the stage turns from aubergine to coral. The page opens on a contemporary dancer in the same ribbon.
// Art and ribbon path: scripts/art/d_dance_recital.py. Demo date: International Dance Day, 29 April (fixed date; a Thursday in 2027).
export const config = design({
  id: 'dance-recital-001', name: 'Ribbon and Ghungroo', occasion: 'education', for: ['dance-recital'], titleSuffix: 'Dance recital invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. annual dance recital)', date: 'Recital date', time: 'Curtain time' },
  card: { opens: 'Pull the ribbon across', style: 'Modern', palette: 'festive',
    summary: 'A dance recital invitation: guests pull a ribbon and it winds around a Kathak dancer while the dark stage turns coral. Then the programme, venue and RSVP.',
    features: ['Pull-the-ribbon opening', 'Original dancer and ghungroo artwork', 'Programme as stage tickets', 'Notes for parents of performers', 'Countdown to curtain time', 'Map and directions', 'Seat RSVP'] },
  fonts: ['Yeseva One', 'Figtree:wght@400;500;600;700'],
  palette: { aubergine: '#3B1238', plum: '#7A2A5E', coral: '#F2644B', peach: '#FFE1D2', bell: '#E9B244' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'line', info: 'list' },
  live: true, acts: { leave: [200, 460, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 210, dir: 1 }, kicker: 'The stage is waiting', sayKick: 'You are invited to', prompt: 'Pull the ribbon to the right', label: 'Invitation: school dance recital',
    steps: [[250, 'bow']], nameAt: 1100, leaveAt: 4700, bits: { n: 16, cls: 'dr-pet' } },
  music: { mood: 'festive' },
  titles: { countdown: 'Until the curtain', events: 'On the stage', venue: 'The auditorium', info: 'For families', rsvp: 'Shall we keep your seats?' },
  demo: {
    cover: { partnerA: 'Taal & Tarang', subtitle: 'The dance recital of Kaveri Vidyalaya', heading: 'Classes 3 to 12 · 84 dancers', message: 'Kathak, Bharatanatyam and contemporary dance, all on one evening, on International Dance Day.', date: '2027-04-29', time: '17:30', city: 'Bengaluru, Karnataka' },
    invite: { greeting: 'Dear parents and friends', hosts: 'The dance department, Kaveri Vidyalaya (demo)', request: 'invites you to our annual dance recital', message: 'Your children have practised since January, and through the first weeks of the summer holidays. Please come and clap for every one of them.' },
    events: [['Kathak and Bharatanatyam', '17:30', '18:20', 'Alarippu, a tarana, and first steps by our youngest dancers.'], ['Contemporary and folk', '18:35', '19:25', 'A piece about the monsoon, then a Kolata with sticks.'], ['Teachers’ thank you', '19:25', '19:45', 'Flowers for the gurus and musicians, and one group photo.']],
    venue: ['School auditorium (demo)', 'Jayanagar, Bengaluru, Karnataka', 'Use the side gate near the basketball court (demo)'],
    info: [['info', 'Dancers arrive by 3:30 PM', 'Costume and make-up are done at school. Send hair pins and safety pins.'], ['food', 'Before they dance', 'A light lunch and plenty of water, please.'], ['info', 'Photos', 'No flash during the dances. We will share our pictures with parents only.'], ['parking', 'Parking', 'On the playground, open from 4:45 PM.']],
    rsvp: 'Each family has three seats. Tell us how many you will use.', deadline: '2027-04-24', closing: ['See you in the front rows', 'Doors close at 5:25 PM so the first dancers can begin in silence.', 'Kaveri Vidyalaya dance department']
  }
});
export default config;
