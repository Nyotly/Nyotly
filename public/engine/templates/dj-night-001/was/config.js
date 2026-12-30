// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// DJ night: the view from the DJ's booth. The guest holds the platter; the record spins up, the pads light and the city behind
// the booth, built from equaliser bars, rises floor by floor.
// Art: scripts/art/d_dj_night.py. No fixed date in the year. Demo: Saturday, 12 June 2027. Club and DJs are invented. The venue is indoors,
// because loudspeakers outdoors are not allowed after 10 PM in most places in India (Noise Pollution Rules, 2000).
export const config = design({
  id: 'dj-night-001', name: 'Level City', occasion: 'entertainment', for: ['dj-night'], titleSuffix: 'DJ Night invitation',
  words: { name: 'Party or DJ name', sub: 'Line below (e.g. the club and the sound)', date: 'Party date', time: 'Doors open at' },
  card: { opens: 'Hold to spin the record', style: 'Modern', palette: 'dark',
    summary: 'A DJ night invitation: guests hold a turntable until the record spins, the pads light up, and a skyline made of equaliser bars rises behind the booth.',
    features: ['Spin-the-record opening', 'Original turntable and equaliser city', 'Set times for every DJ', 'Age, ID and entry rules', 'Countdown to doors', 'Venue with Google Maps', 'Guest list by RSVP', 'A track of your own'] },
  fonts: ['Tilt Neon', 'Red Hat Text:wght@400;500;600;700'],
  palette: { night: '#060A1C', cyan: '#2BE4FF', magenta: '#FF3DBB', violet: '#5A1682', white: '#F1F5FF' },
  look: { foot: 'scene', cover: 'split', cards: 'panel', count: 'strip', info: 'grid' },
  live: true, acts: { leave: [200, 560, 2.4], rsvp: { cam: [200, 560, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 1700, kicker: 'The booth is yours', sayKick: 'You are on the list for', prompt: 'Hold to spin it up', label: 'Invitation: DJ night',
    steps: [[60, 'play'], [250, 'drop']], nameAt: 1100, leaveAt: 4800 },
  music: { mood: 'festive' },
  titles: { countdown: 'Doors in', events: 'Who plays when', venue: 'Find the dance floor', info: 'At the door', rsvp: 'Get on the list', closing: 'Save your knees' },
  demo: {
    cover: { partnerA: 'After Ten', subtitle: 'DJ night at Lower Deck (demo), Pune', heading: 'House, garage and old Bollywood', message: 'Three DJs, one good sound system and a floor with nobody standing at the edge.', date: '2027-06-12', time: '20:30', city: 'Koregaon Park, Pune' },
    invite: { greeting: 'Hey, you', hosts: 'Rhea Kulkarni & Farhan Contractor (demo)', request: 'saved you a spot on the floor for', message: 'We turned thirty this year and we are not doing a quiet dinner. Bring one friend who dances.' },
    events: [['Doors and warm-up', '20:30', '22:00', 'Easy grooves by Tanvi K. Food comes out early, so eat now.'], ['The floor opens', '22:00', '23:30', 'Garage and house from Rehaan B.', 'Something you can move in'], ['After ten', '23:30', '01:00', 'Farhan digs out the Bollywood records. Lights up at one.', '']],
    venue: ['Lower Deck (demo)', 'Lane 7, Koregaon Park, Pune, Maharashtra', 'Blue door, one floor down (demo)'],
    info: [['info', '21 and over', 'Carry a photo ID. Your name is on the list.'], ['food', 'Food and water', 'Rolls till 11. Free water at both ends of the bar.'], ['transport', 'Getting home', 'Cabs wait on the main road. Please do not drink and drive.'], ['contact', 'Need help?', 'Find anyone with a pink band.']],
    rsvp: 'The room holds 150. Reply so the door knows your name.', deadline: '2027-06-09', closing: ['Rest your knees', 'Sleep on Friday. We need you on Saturday.', 'Rhea & Farhan']
  }
});
export default config;
