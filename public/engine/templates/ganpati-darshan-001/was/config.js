// The look this design had until 2026-12-29T23:44:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Ganpati Darshan: a mandal's public pandal by night. One ring of the big bell and the strings of bulbs switch on row by row,
// until Ganpati shines at the far end of the queue. Art: scripts/art/d_ganpati_darshan.py.
// Ganeshotsav 2027: Saturday 4 September to Anant Chaturdashi, Tuesday 14 September (Drik Panchang, Hindutone).
export const config = design({
  id: 'ganpati-darshan-001', name: 'Mandal Lights', occasion: 'puja', for: ['ganpati-darshan'], titleSuffix: 'Ganpati Darshan invitation',
  words: { name: 'Mandal or host name', sub: 'Line below (e.g. invites you for darshan)', date: 'First day of darshan', time: 'Lights and aarti time' },
  card: { opens: 'Ring the bell at the gate', style: 'Modern', palette: 'dark',
    summary: 'A pandal waits in the dark. Guests ring the big bell, strings of bulbs switch on row by row, and Ganpati appears at the end of the queue.',
    features: ['Ring-the-bell opening', 'Bulbs that light row by row', 'Darshan and aarti timings', 'Countdown to the lights', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Khand:wght@500;600;700', 'Mukta:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { night: '#0B1238', bulb: '#FFC24A', pink: '#FF4F8B', aqua: '#2FD6C0', royal: '#1D2A72' },
  look: { foot: 'scene', cover: 'full', cards: 'ticket', count: 'strip', info: 'grid' },
  live: true, acts: { leave: [200, 570, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'tap', kickerHi: 'गणपती बाप्पा मोरया', kicker: 'The queue starts here', sayKick: 'Come for darshan at', prompt: 'Ring the big bell', label: 'Invitation: Ganpati Darshan at the mandal',
    steps: [[350, 'r0'], [650, 'r1'], [950, 'r2'], [1250, 'r3'], [1550, 'r4'], [1900, 'lit']], nameAt: 2500, leaveAt: 5800 },
  music: { mood: 'festive' },
  titles: { countdown: 'Lights come on in', events: 'Darshan passes', venue: 'Find the pandal', info: 'For an easy darshan', rsvp: 'When are you coming?', closing: 'Ganpati Bappa Morya!' },
  demo: {
    cover: { partnerA: 'Vatsalya Nagar Mitra Mandal', subtitle: 'invites you for Ganpati darshan', heading: 'Sarvajanik Ganeshotsav', message: 'Our children built Bappa a palace.', date: '2027-09-04', time: '19:00', city: 'Dadar, Mumbai' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear neighbours, old and new', hosts: 'Rohan Kadam, for the committee (demo)', request: 'invites you and your family for darshan', message: 'Our lane has kept this festival since 1974. The pandal is open every day until the visarjan on 14 September.' },
    events: [['Lights and first aarti', '19:00', '20:00', 'The bell rings, the bulbs come on and we sing together.'], ['Darshan every day', '07:00', '22:00', 'Aarti at 8 in the morning and 7.30 in the evening.', '', '2027-09-05'], ['Children’s evening', '17:30', '19:30', 'Drawing, a small play and modak for every child.', '', '2027-09-11'], ['Visarjan procession', '15:00', '20:00', 'We walk with Bappa to the sea, with dhol and lezim.', '', '2027-09-14']],
    venue: ['Mandal ground (demo)', 'Vatsalya Nagar, Dadar West, Mumbai', 'Behind the vegetable market (demo)'],
    info: [['clock', 'Shortest queue', 'Before ten in the morning.'], ['accessible', 'Easy access', 'A side gate for wheelchairs and elders.'], ['transport', 'By train', 'Seven minutes on foot from Dadar.'], ['food', 'Prasad', 'Modak and sheera, all vegetarian.']],
    rsvp: 'Tell us your evening and how many you are. Our volunteers will look out for you.', deadline: '2027-09-03', closing: ['Ganpati Bappa Morya!', 'Come once for the lights, and once in the quiet morning.', 'Vatsalya Nagar Mitra Mandal']
  }
});
export default config;
