// The look this design had until 2026-12-30T03:40:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Press conference: a dark briefing room with a bank of microphones. One touch, three camera flashes go off one after another
// and the room turns into a printed front page with the name as its headline. The channel marks are invented shapes.
// Host, speakers and venue are invented. Art: scripts/art/d_press_conference.py. Demo date: Tuesday 9 February 2027.
export const config = design({
  id: 'press-conference-001', name: 'Cameras Ready', occasion: 'corporate', for: ['press-conference'], titleSuffix: 'Press conference invitation',
  words: { name: 'Headline or organisation', sub: 'Line below the headline', date: 'Conference date', time: 'Start time' },
  card: { opens: 'Tap to fire the flashes', style: 'Modern', palette: 'light',
    summary: 'A press conference invitation: one tap sets off the camera flashes, the dark room turns into a front page, and media see the briefing plan.',
    features: ['Camera-flash opening', 'Briefing plan with timings', 'Countdown to the briefing', 'Accreditation and camera notes', 'Venue with Google Maps', 'Media RSVP with crew count'] },
  fonts: ['Anton', 'Newsreader:wght@400;600;700'],
  palette: { paper: '#F7F4EC', ink: '#141313', red: '#C20F1B', grey: '#C9C2B5', white: '#FFFFFF' },
  look: { foot: 'scene', cover: 'poster', cards: 'plain', count: 'line', info: 'grid', head: 'left' },
  live: true, acts: { leave: [200, 460, 2.2], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Cameras ready', sayKick: 'Media are invited to', prompt: 'Tap to fire the flashes', label: 'Invitation: press conference',
    steps: [[0, 'flash'], [120, 'light']], nameAt: 1500, leaveAt: 4700 },
  music: { mood: 'elegant' },
  titles: { countdown: 'The briefing begins in', events: 'Order of the briefing', venue: 'Briefing room', info: 'For the media', rsvp: 'Accredit your team', closing: 'See you in the front row' },
  demo: {
    cover: { partnerA: 'The River Report', subtitle: 'What 40 riverside towns told us', heading: 'Press conference', message: 'A sample study, read out in plain numbers. The full report will be handed over at the end.', date: '2027-02-09', time: '11:00', city: 'Nashik, Maharashtra' },
    invite: { greeting: 'To the editor and the city desk', hosts: 'Nirmal Tat Foundation (demo)', request: 'invites your reporter and photographer to the release of', message: 'Dr. Meenal Gokhale and the field team will present the findings and take questions in Marathi, Hindi and English.' },
    events: [['Media check-in', '10:30', '11:00', 'Collect your pass and press kit. Camera teams can set up from 10:00.'], ['The findings', '11:00', '11:30', 'A short presentation by Dr. Meenal Gokhale and two field officers.'], ['Questions', '11:30', '12:10', 'Open to all accredited media. Please say your name and publication.'], ['One-to-one interviews', '12:10', '13:00', 'Ten minutes each. Book a slot at the desk. Tea is served outside.']],
    venue: ['Tarangini Sabhagruha (demo)', 'College Road, Nashik, Maharashtra', 'Hall 2, ground floor (demo)'],
    info: [['camera', 'Cameras', 'A raised platform at the back, with power points.'], ['essentials', 'Audio', 'A sound feed is ready at the desk. Bring an XLR cable.'], ['contact', 'Press kit', 'Report, data tables and photographs on a link.'], ['parking', 'OB vans', 'Two bays on the east side. Call us to hold one.']],
    rsvp: 'Tell us how many are in your crew, and we will keep the passes ready.', deadline: '2027-02-07', closing: ['See you in the front row', 'Nothing in this note is for publication before 11:00 on the day. Thank you.', 'Media desk, Nirmal Tat Foundation']
  }
});
export default config;
