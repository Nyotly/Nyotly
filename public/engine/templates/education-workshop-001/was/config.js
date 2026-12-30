// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Workshop and seminar for teachers or students: a cobalt cutting mat seen from above, with a mess of tools on it. The guest
// touches the ruler, set square, pencil and lens; each slides into its drawn place, then the notes line up and an idea shows in the lens.
// Art: scripts/art/d_education_workshop.py. No fixed date in the year; the demo uses Saturday, 17 July 2027.
export const config = design({
  id: 'education-workshop-001', name: 'Everything in Its Place', occasion: 'education', for: ['education-workshop'], titleSuffix: 'Workshop and Seminar invitation',
  words: { name: 'Workshop or seminar title', sub: 'Line below (e.g. who it is for)', date: 'Workshop date', time: 'Starts at' },
  card: { opens: 'Tidy four tools on a desk', style: 'Modern', palette: 'light',
    summary: 'A workshop and seminar invitation: guests touch a ruler, set square, pencil and lens, each slides into its place on a blue grid, and an idea lights up in the lens.',
    features: ['Tidy-the-desk opening', 'Original drawing-board artwork', 'Session plan with timings', 'What to bring and who it is for', 'Countdown to the day', 'Venue with Google Maps', 'Seat booking by RSVP'] },
  fonts: ['Lexend:wght@500;600;700', 'Atkinson Hyperlegible:wght@400;700'],
  palette: { cobalt: '#1D3FD2', paper: '#F4F7FF', coral: '#F9502F', yellow: '#FFC02B', mint: '#7DF0CF' },
  look: { foot: 'scene', cover: 'split', cards: 'list', count: 'strip', info: 'grid', head: 'left', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 900, kicker: 'A desk full of ideas', sayKick: 'You are invited to', prompt: 'Put the four tools in place', label: 'Invitation: workshop and seminar',
    steps: [[80, 'grid'], [650, 'idea']], nameAt: 1300, leaveAt: 4700 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Pencils ready in', events: 'Plan of the day', venue: 'The room', info: 'Before you come', rsvp: 'Save me a seat' },
  eyebrows: {},
  demo: {
    cover: { partnerA: 'Questions Before Answers', subtitle: 'A one-day workshop for school teachers', heading: 'Workshop and seminar', message: 'Six tables, thirty-six teachers and one idea: a good lesson starts with a good question.', date: '2027-07-17', time: '09:30', city: 'Ahmedabad, Gujarat' },
    invite: { greeting: 'Dear teachers', hosts: 'Saral Learning Centre (demo)', request: 'invites you to a working day on', message: 'Bring one lesson that never quite works. You will take it apart with five other teachers and go home with a version you can teach on Monday.' },
    events: [['Take a lesson apart', '09:30', '11:15', 'Hetal Trivedi opens the day. Each table picks one lesson and finds its real question.'], ['Build it again', '11:30', '13:00', 'Paper, scissors and sticky notes. Rebuild the lesson and test it on the next table.'], ['Seminar: what children ask', '14:00', '15:30', 'Nirav Solanki shares classroom recordings, used with consent. Open discussion and certificates after that.']],
    venue: ['Saral Learning Centre (demo)', 'Navrangpura, Ahmedabad, Gujarat', 'Second floor, Room 4 (demo)'],
    info: [['essentials', 'Bring', 'One lesson plan and your class timetable.'], ['food', 'Lunch', 'Vegetarian lunch and tea are included.'], ['clock', 'Desk opens', '9:00 AM, for name cards and tea.'], ['info', 'Certificate', 'Given to all who stay the full day.']],
    rsvp: 'There are thirty-six seats. Tell us your name and how many are coming from your school.', deadline: '2027-07-10', closing: ['Come with a question', 'Leave with a better one. We will keep the pencils sharp.', 'The team at Saral']
  }
});
export default config;
