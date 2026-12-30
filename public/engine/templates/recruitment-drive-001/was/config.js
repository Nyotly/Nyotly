// The look this design had until 2026-12-30T04:21:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Recruitment drive: a bright corridor with four closed doors. The guest opens each one and finds a different kind of work
// behind it: the kitchen, the desk, the stores, the lab. Careful wording: no promise of a job, no fee, what to bring.
// Art: scripts/art/d_recruitment_drive.py. Demo date: Saturday 20 February 2027 (free choice; no fixed observance).
export const config = design({
  id: 'recruitment-drive-001', name: 'Open Doors', occasion: 'corporate', for: ['recruitment-drive'], titleSuffix: 'Recruitment drive invitation',
  words: { name: 'Event or company name', sub: 'Line below (roles or teams)', date: 'Date of the drive', time: 'Doors open at' },
  card: { opens: 'Open four doors', style: 'Modern', palette: 'light',
    summary: 'A recruitment drive invitation: guests open four doors on a bright corridor and see the work behind each one, then the day plan, what to bring and how to register.',
    features: ['Four doors opening', 'Day plan as token slips', 'What to bring list', 'Countdown to the drive', 'Venue with Google Maps', 'Registration by RSVP'] },
  fonts: ['Familjen Grotesk:wght@500;600;700', 'Figtree:wght@400;600;700'],
  palette: { mint: '#D3F3E3', green: '#0B6346', navy: '#14305C', yellow: '#FFC845', coral: '#FF7A59' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'strip', info: 'list', head: 'left', side: 'right' },
  live: true, acts: { leave: [200, 470, 2.2], rsvp: { cam: [200, 470, 390], ar: 1 } },
  opening: { act: 'each', eachWait: 750, kicker: 'Four doors, four teams', sayKick: 'Come and meet', prompt: 'Tap to open each door', label: 'Invitation to a recruitment drive',
    steps: [[50, 'full']], nameAt: 900 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Doors open in', events: 'How the day goes', venue: 'Where to come', info: 'Please bring', rsvp: 'Save your place', closing: 'See you there' },
  demo: {
    cover: { partnerA: 'Kopai Kitchens', subtitle: 'Cooks, planners, store staff and food testers', heading: 'Walk-in recruitment drive', message: 'We are opening a second kitchen in June and looking for 40 people to run it with us.', date: '2027-02-20', time: '09:30', city: 'Bhubaneswar, Odisha' },
    invite: { blessing: '', greeting: 'Dear applicant', hosts: 'The people team, Kopai Kitchens (demo)', request: 'invites you to a day of short, friendly interviews at', message: 'Freshers are welcome. You will meet the person you would work with, see the kitchen and get an answer by email within ten days.' },
    events: [['Register', '09:30', '14:00', 'Collect a token at the front desk. Tea is on the left.'], ['See the kitchen', '10:00', '15:00', 'A short walk with the head cook, every half hour.', 'Closed shoes, please'], ['Meet your team', '10:30', '16:00', 'One conversation of about 20 minutes, in Odia, Hindi or English.']],
    venue: ['Kopai Kitchens, Unit 1 (demo)', 'Mancheswar Industrial Estate, Bhubaneswar, Odisha', 'Green gate, next to the water tank (demo)'],
    info: [['essentials', 'Your papers', 'Two copies of your résumé and one photo ID.'], ['clock', 'About two hours', 'Come at any time before two o’clock.'], ['accessible', 'Step-free entry', 'Tell us if you need help on the day.'], ['info', 'No fee, ever', 'We never ask for money. Attending does not guarantee a job.']],
    rsvp: 'Register now for a shorter wait. You can also just walk in.', deadline: '2027-02-18', closing: ['Come as you are', 'Bring your questions too. We like people who ask them.', 'The people team, Kopai Kitchens']
  }
});
export default config;
