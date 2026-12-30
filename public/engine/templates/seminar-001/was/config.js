// The look this design had until 2026-12-30T04:21:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Seminar: a lectern microphone on a quiet stage. One tap switches it on; rings of sound spread and five topics settle on them.
// Art: scripts/art/d_seminar.py. Demo date: Friday 19 March 2027 (any date works).
export const config = design({
  id: 'seminar-001', name: 'First Word', occasion: 'corporate', for: ['seminar'], titleSuffix: 'Seminar invitation',
  words: { name: 'Seminar title or company name', sub: 'Subject or theme', date: 'Seminar date', time: 'Start time' },
  card: { opens: 'Switch on the microphone', style: 'Minimal', palette: 'light',
    summary: 'A seminar invitation: guests tap the lectern microphone, rings of sound spread across the stage and five topics settle on them before the title appears.',
    features: ['Microphone opening', 'Session programme', 'Countdown to the first talk', 'Venue with Google Maps', 'Seat registration', 'Soft background music'] },
  fonts: ['Instrument Serif', 'Instrument Sans:wght@400;600;700'],
  palette: { burgundy: '#7E1F38', wine: '#4B0E20', grey: '#ECE9E8', paper: '#FFFFFF', ink: '#2B2527' },
  look: { foot: 'scene', cover: 'split', cards: 'list', count: 'strip', info: 'list', head: 'left' },
  live: true, acts: { leave: [200, 470, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'The hall is ready', sayKick: 'You are invited to', prompt: 'Tap to switch on the mic', label: 'Invitation to a seminar',
    steps: [[60, 'mic'], [250, 'rings'], [1000, 'topics']], nameAt: 1900 },
  music: { mood: 'elegant' },
  eyebrows: { events: 'From start to finish' },
  titles: { countdown: 'The first word is in', events: 'How the day runs', venue: 'The hall', info: 'Before you come', rsvp: 'Keep a seat for me' },
  demo: {
    cover: { partnerA: 'Cities That Listen', subtitle: 'A seminar on quieter, kinder streets', heading: 'One-day seminar', message: 'Planners, doctors and shopkeepers share what they hear, and what can be done about it.', date: '2027-03-19', time: '10:00', city: 'Kolkata, West Bengal' },
    invite: { blessing: '', greeting: 'Dear colleague', hosts: 'Alipore Urban Study Circle (demo)', request: 'invites you to a day of short talks and long questions', message: 'Each talk is twenty minutes. The same time again is kept for your questions, so bring a few.' },
    events: [['Opening talk', '10:00', '10:45', 'What a street sounds like at six in the morning. Dr. Madhumita Sanyal.'], ['Three short talks', '11:15', '13:00', 'Hospitals, markets and schools: three places, three small fixes.'], ['Open discussion', '14:00', '15:30', 'Tables of eight, one question each. Every table reports back in two minutes.'], ['Closing notes & tea', '15:45', '16:30', 'A one-page summary to take home, and time to meet the speakers.']],
    venue: ['Gangetic Hall (demo)', 'Alipore, Kolkata, West Bengal', 'Second gate, first floor (demo)'],
    info: [['clock', 'Registration', 'The desk opens at 9:15. Please be seated by 9:50.'], ['food', 'Lunch and tea', 'Vegetarian and fish options. Tell us about allergies.'], ['accessible', 'Easy access', 'Lift, ramp and front-row wheelchair places.'], ['essentials', 'Bring', 'A notebook. Slides will be sent to you afterwards.']],
    rsvp: 'The hall has 120 seats. Please reply so that we can keep one for you.', deadline: '2027-03-12', closing: ['We are all ears', 'Come with a question. Leave with a few people to ask it with.', 'Alipore Urban Study Circle']
  }
});
export default config;
