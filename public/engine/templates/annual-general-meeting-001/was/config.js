// The look this design had until 2026-12-30T06:58:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Annual General Meeting: a white notice on a green desk. The guest presses and holds the embosser; the brass scale fills, the
// press slides away and leaves the seal in the paper, and the company's name stands at the head of the sheet.
// This is an invitation, not the statutory notice: the demo says so plainly and makes no legal statement.
// Art: scripts/art/d_annual_general_meeting.py. No fixed date in the year; the demo uses Thursday, 12 August 2027.
export const config = design({
  id: 'annual-general-meeting-001', name: 'Under Seal', occasion: 'corporate', for: ['annual-general-meeting'], titleSuffix: 'Annual General Meeting invitation',
  words: { name: 'Company or meeting name', sub: 'Line below (e.g. which annual meeting)', date: 'Meeting date', time: 'Meeting starts at' },
  card: { opens: 'Press and hold the seal', style: 'Minimal', palette: 'light',
    summary: 'An Annual General Meeting invitation on white paper: guests press and hold a desk embosser, it leaves a green seal, and your company’s name appears.',
    features: ['Press-and-hold seal opening', 'Original embosser and certificate border', 'Order of the day with timings', 'Entry and document notes', 'Countdown to the meeting', 'Venue with Google Maps', 'Attendance by RSVP', 'Quiet background music'] },
  fonts: ['Source Serif 4:opsz,wght@8..60,400;8..60,600', 'IBM Plex Sans:wght@400;600;700'],
  palette: { paper: '#FDFDFB', green: '#14503B', deep: '#0B3325', mist: '#EDF4EF', brass: '#B7923F' },
  look: { foot: 'wide', cover: 'frame', cards: 'list', count: 'line', info: 'list', head: 'left' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 546, 2.4], rsvp: { cam: [200, 545, 320], ar: 1.05 } },
  opening: { act: 'hold', holdMs: 1500, kicker: 'For the attention of members', sayKick: 'You are invited to the meeting of', prompt: 'Press and hold the seal', label: 'Invitation: Annual General Meeting',
    steps: [[250, 'lift']], nameAt: 1100, leaveAt: 4600 },
  music: { mood: 'elegant', volume: .25 },
  titles: { countdown: 'Time to the meeting', events: 'Order of the day', venue: 'Place of meeting', info: 'Notes for members', rsvp: 'Will you attend?', closing: 'We look forward to your presence' },
  demo: {
    cover: { partnerA: 'Nilavara Papers Limited', subtitle: 'Eighteenth Annual General Meeting (demo)', heading: 'Invitation to members', message: 'The Board of Directors requests the pleasure of your company.', date: '2027-08-12', time: '11:00', city: 'Coimbatore, Tamil Nadu' },
    invite: { greeting: 'Dear member', hosts: 'The Board of Directors (demo)', request: 'invites you to the annual meeting of', message: 'We will present the year’s work and accounts, answer your questions and share our plans for the mill. Tea is served from ten o’clock.' },
    events: [['Registration and tea', '10:00', '10:50', 'Please sign in at the desk in the foyer and collect your folder.'], ['The meeting', '11:00', '12:30', 'Welcome by the Chairperson, the year in review, the business of the meeting and members’ questions.'], ['Lunch with the directors', '12:45', '14:00', 'A vegetarian lunch. The directors and the mill team will be at the tables.']],
    venue: ['Kongu Hall, Hotel Sirumalai (demo)', 'Avinashi Road, Coimbatore, Tamil Nadu', 'First floor (demo)'],
    info: [['info', 'About this page', 'This is only an invitation, not the statutory notice under the Companies Act, 2013. The notice, proxy form and annual report come to you separately.'], ['essentials', 'Please bring', 'A photo ID and your folio or client number.'], ['contact', 'Questions', 'Send them to the secretarial team before the day, so that we can answer fully.'], ['accessible', 'Easy access', 'Lift, ramp and reserved front seats. Tell us in your reply.']],
    rsvp: 'Your reply helps us arrange seats and lunch. It does not register a vote.', deadline: '2027-08-05', closing: ['We look forward to your presence', 'Thank you for your trust through the year.', 'For the Board, Nilavara Papers (demo)']
  }
});
export default config;
