// The look this design had until 2026-12-30T06:58:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Board Meeting: the boardroom from above. One touch and the chairs roll in to the walnut table, the folders, pens and water are
// set, and the meeting is named. Demo note: agenda papers go to directors separately; nothing here is a statutory notice.
// Art: scripts/art/d_board_meeting.py. No fixed date in the year; the demo uses Thursday, 22 July 2027.
export const config = design({
  id: 'board-meeting-001', name: 'The Long Table', occasion: 'corporate', for: ['board-meeting'], titleSuffix: 'Board Meeting invitation',
  words: { name: 'Meeting or company name', sub: 'Line below (e.g. company and quarter)', date: 'Meeting date', time: 'Meeting starts at' },
  card: { opens: 'Touch, and the chairs roll in', style: 'Minimal', palette: 'dark',
    summary: 'A Board Meeting invitation seen from above: one touch rolls eleven chairs in to a walnut table, folders and water are set, and the meeting is named.',
    features: ['Boardroom opening', 'Original walnut table artwork', 'Schedule of the day', 'Notes on papers, calls and stay', 'Countdown to the meeting', 'Venue with Google Maps', 'Attendance by RSVP', 'Quiet background music'] },
  fonts: ['Red Hat Display:wght@500;600;700', 'Red Hat Text:wght@400;600;700'],
  palette: { charcoal: '#26282B', walnut: '#6B4129', copper: '#D98A4E', ivory: '#F3EFE8', stone: '#A9A69F' },
  look: { foot: 'scene', cover: 'split', cards: 'panel', count: 'strip', info: 'list', head: 'left', side: 'right' },
  live: true, acts: { leave: [200, 480, 2.4], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'The room is ready', sayKick: 'You are invited to the', prompt: 'Touch to take your seats', label: 'Invitation: Board Meeting',
    steps: [[1250, 'set'], [1500, 'light']], nameAt: 2000, leaveAt: 5400 },
  music: { mood: 'elegant', volume: .22 },
  titles: { countdown: 'The meeting begins in', events: 'The day', venue: 'The boardroom', info: 'For directors', rsvp: 'Please confirm', closing: 'Your chair is ready' },
  demo: {
    cover: { partnerA: 'Quarterly Board Meeting', subtitle: 'Tamrakar Tools Private Limited (demo)', heading: 'For directors and invitees', message: 'A working day around one table, with time to talk before and after.', date: '2027-07-22', time: '10:30', city: 'Pune, Maharashtra' },
    invite: { greeting: 'Dear directors', hosts: 'Revati Paranjape, Chairperson (demo)', request: 'requests your presence at the', message: 'Please read the board papers before you travel. We would like to spend the hours in the room on questions, not on slides.' },
    events: [['Arrival and coffee', '10:00', '10:30', 'Coffee is served in the lounge beside the boardroom.'], ['Board meeting', '10:30', '13:00', 'The agenda follows the papers sent to you. We stop for ten minutes at noon.'], ['Lunch', '13:00', '14:00', 'A vegetarian lunch in the garden room.'], ['Walk through the new workshop', '14:15', '15:15', 'With the plant head. Safety shoes will be kept in your size.']],
    venue: ['Boardroom, Tamrakar House (demo)', 'Senapati Bapat Road, Pune, Maharashtra', 'Fourth floor (demo)'],
    info: [['info', 'About this page', 'This is only an invitation, not the formal notice under the Companies Act, 2013. The notice, agenda and board papers come to you separately.'], ['contact', 'Joining by video', 'Tell us in your reply and we will send you a link.'], ['transport', 'Travel', 'A car will meet you at the station or the airport.'], ['stay', 'Overnight stay', 'Rooms are held for directors from outside Pune.']],
    rsvp: 'Tell us if you will be in the room, and about any food or travel needs.', deadline: '2027-07-15', closing: ['Your chair is ready', 'Thank you for giving us the day.', 'Office of the Chairperson']
  }
});
export default config;
