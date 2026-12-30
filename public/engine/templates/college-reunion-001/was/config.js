// The look this design had until 2026-12-30T10:06:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// College reunion: a mixtape, wound back with a pencil the way everyone did it, then played on the canteen's tape recorder.
// Art: scripts/art/d_college_reunion.py. No fixed date in the year. Demo: Saturday, 11 December 2027.
export const config = design({
  id: 'college-reunion-001', name: 'Canteen Mixtape', occasion: 'parties', for: ['college-reunion'], titleSuffix: 'College reunion invitation',
  words: { name: 'Batch or group name', sub: 'Line below (e.g. commerce, canteen and cricket)', date: 'Reunion date', time: 'Starts at' },
  card: { opens: 'Hold to rewind the tape', style: 'Modern', palette: 'festive',
    summary: 'A college reunion invitation: guests hold to rewind a cassette with a pencil, it drops into the canteen tape recorder, and old campus photos slide out.',
    features: ['Rewind-the-tape opening', 'Original cassette and canteen artwork', 'Side A and Side B programme', 'Travel and stay notes', 'Countdown to the reunion', 'Map and directions', 'Guest RSVP', 'Warm retro music'] },
  fonts: ['Righteous', 'Work Sans:wght@400;500;600;700'],
  palette: { cream: '#F8ECD2', rust: '#A63A16', orange: '#E88A2E', mustard: '#F2BE4A', teal: '#0F4A4E' },
  look: { foot: 'scene', cover: 'card', cards: 'list', count: 'line', info: 'grid' },
  live: true, acts: { leave: [200, 360, 2.4], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 1900, kicker: 'Side A, track one', sayKick: 'Now playing', prompt: 'Hold to rewind the tape', label: 'Invitation: college reunion',
    steps: [[60, 'eject'], [350, 'drop'], [1150, 'play'], [1350, 'snaps']], nameAt: 2100, leaveAt: 5800 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Press play in', events: 'The track list', venue: 'The old campus', info: 'Notes on the inlay card', rsvp: 'Shall we save you a samosa?' },
  demo: {
    cover: { partnerA: 'Batch of 1999', subtitle: 'Commerce, canteen and cricket', heading: 'College reunion', message: 'Twenty-eight years later, the canteen has agreed to open an account for us again.', date: '2027-12-11', time: '10:30', city: 'Fatehgunj, Vadodara' },
    invite: { greeting: 'Dear batchmate', hosts: 'The canteen committee: Hetal, Rustom, Parag & Salma', request: 'are rewinding one Saturday for the', message: 'If you sat on the steps, copied the accounts journal or recorded songs off the radio, this one is for you.' },
    events: [['Attendance on the steps', '10:30', '11:30', 'Side A. Name badges with your college photo, and tea.'], ['Campus walk', '11:30', '13:00', 'The reading room, Hall 6, the cycle stand and the banyan.'], ['Canteen lunch', '13:00', '15:00', 'Samosa, sev usal, Gujarati thali. Jain food at a separate counter.', 'One thing from the nineties'], ['Mixtape hour', '16:00', '18:30', 'Side B. Send one song each. No skipping, no matter whose it is.']],
    venue: ['Vishwamitri Commerce College', 'Fatehgunj, Vadodara, Gujarat', 'Main gate, beside the cycle stand'],
    info: [['camera', 'Old photos', 'Scan and send by 1 December for the canteen wall.'], ['transport', 'From the station', 'A mini bus leaves at 9:45 AM from platform 1 exit.'], ['stay', 'Staying over', 'Rooms held at two hotels nearby until 25 November.'], ['kids', 'Families', 'Bring them. Someone has to hear your side of the story.']],
    rsvp: 'Reply with your name as it was in the muster roll, and how many are coming.', deadline: '2027-11-30', closing: ['Do not press stop', 'If you are still in touch with someone from the last bench, please send this to them.', 'The canteen committee']
  }
});
export default config;
