// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Company Annual Day: the LED wall on the stage. One touch and its tiles turn over in a wave, from dark to a dotted picture in
// violet and teal; the company's evening is announced on the wall itself.
// Art: scripts/art/d_annual_function.py. No fixed date in the year; the demo uses Friday, 26 November 2027.
export const config = design({
  id: 'annual-function-001', name: 'The Wall Turns', occasion: 'corporate', for: ['annual-function'], titleSuffix: 'Annual Day invitation',
  words: { name: 'Event or company name', sub: 'Line below (e.g. company name)', date: 'Annual Day date', time: 'Doors open at' },
  card: { opens: 'Touch the wall, tiles turn over', style: 'Modern', palette: 'dark',
    summary: 'A company Annual Day invitation: one touch sends a wave across the LED wall, its tiles turn over and the name of your event appears on the stage.',
    features: ['LED wall opening', 'Original stage and tile artwork', 'Programme with timings', 'Countdown to the evening', 'Dress, shuttle and family notes', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Unbounded:wght@500;600;700', 'Be Vietnam Pro:wght@400;600;700'],
  palette: { night: '#160A33', violet: '#6A34D9', lilac: '#CDB4FF', teal: '#0FB3A3', mint: '#B4F5E8' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'tiles', info: 'grid', head: 'left' },
  live: true, acts: { leave: [200, 400, 2.6], rsvp: { cam: [200, 460, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'The stage is ready', sayKick: 'You are invited to', prompt: 'Touch the wall', label: 'Invitation: company Annual Day',
    steps: [[900, 'lit']], nameAt: 1500, leaveAt: 4900 },
  music: { mood: 'festive' },
  titles: { countdown: 'Doors open in', events: 'On stage', venue: 'The hall', info: 'Before you come', rsvp: 'Keep a seat for me', closing: 'See you in the front rows' },
  demo: {
    cover: { partnerA: 'Annual Day 2027', subtitle: 'Meruvane Systems', heading: 'For our teams and their families', message: 'One evening for the year we built together. Awards, music from our own people, and a long dinner.', date: '2027-11-26', time: '17:30', city: 'Hyderabad, Telangana' },
    invite: { greeting: 'Dear colleagues', hosts: 'The People Team, Meruvane Systems', request: 'invites you and your family to', message: 'Work stops at three on Friday. Come early, find your team’s row and cheer for the people you sit next to every day.' },
    events: [['Tea and the photo corner', '17:30', '18:15', 'Collect your seat band and take a team photo before the hall fills.'], ['Awards of the year', '18:15', '19:30', 'Eleven awards, chosen by your colleagues. Service awards for five and ten years.', 'Smart evening wear'], ['Our own show', '19:45', '21:00', 'The office band, a short play by the support team and one dance nobody will explain yet.'], ['Dinner', '21:00', '22:30', 'Hyderabadi and pan-Indian buffet, with a children’s table.']],
    venue: ['The Violet Hall', 'Madhapur, Hyderabad, Telangana', 'Gate 2, ground floor'],
    info: [['kids', 'Family', 'Two guests for each employee. Children are welcome.'], ['transport', 'Shuttles', 'Buses leave the office at 4:30 PM and return at 10:30 PM.'], ['essentials', 'Bring', 'Your employee ID for the seat band.'], ['food', 'Food', 'Vegetarian, Jain and non-vegetarian counters.']],
    rsvp: 'Tell us how many seats you need, so that every family sits together.', deadline: '2027-11-18', closing: ['See you in the front rows', 'Thank you for this year. Come and hear it said aloud.', 'Everyone at Meruvane']
  }
});
export default config;
