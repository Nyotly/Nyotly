// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// School reunion: a steel tiffin carrier on the last bench. Every tier the guest opens floats up and lets a memory out: idli and podi,
// marbles and a spinning top, a maths-notebook plane, ribbons and chalk. Then the brass gong rings. Uniform blue, white and steel.
// Art: scripts/art/d_school_reunion.py. No fixed date in the year. Demo: Sunday, 23 May 2027 (summer holidays).
export const config = design({
  id: 'school-reunion-001', name: 'What Is in the Tiffin', occasion: 'parties', for: ['school-reunion'], titleSuffix: 'School reunion invitation',
  words: { name: 'Class or batch name', sub: 'Line below (e.g. the batch of 2009, all grown up)', date: 'Reunion date', time: 'Starts at' },
  card: { opens: 'Open every tiffin box', style: 'Playful', palette: 'light',
    summary: 'A school reunion invitation: guests open a steel tiffin box by box, and out come idlis, marbles, a paper plane and hair ribbons, until the school bell rings.',
    features: ['Open-the-tiffin opening', 'Original school-day artwork', 'Timetable for the day', 'Notes for old students and families', 'Countdown to the bell', 'Map and directions', 'Guest RSVP', 'Cheerful school-day music'] },
  fonts: ['Londrina Solid:wght@400;900', 'Nunito Sans:wght@400;600;700;800'],
  palette: { navy: '#16305C', blue: '#2F5FA8', steel: '#C9D2DA', ribbon: '#B52A41', chalk: '#F5C945' },
  look: { foot: 'scene', cover: 'poster', cards: 'list', count: 'tiles', info: 'list' },
  live: true, acts: { leave: [200, 540, 2.4], rsvp: { cam: [200, 560, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 900, kicker: 'Lunch break', sayKick: 'The bell has rung for', prompt: 'Open every tiffin box', label: 'Invitation: school reunion',
    steps: [[60, 'bell'], [350, 'fly']], nameAt: 1100, leaveAt: 4800 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The bell rings in', events: 'The day\'s timetable', venue: 'Same gate', info: 'Diary notes', rsvp: 'Present or absent?' },
  demo: {
    cover: { partnerA: 'Section 10-B', subtitle: 'The batch of 2009, all grown up', heading: 'School reunion', message: 'Same classroom, same benches. This time you may eat in class.', date: '2027-05-23', time: '10:00', city: 'R.S. Puram, Coimbatore' },
    invite: { greeting: 'Dear classmate', hosts: 'Kavin, Yazhini, Shabana & Prakash (demo)', request: 'have asked the watchman to open the gate for', message: 'Our class teacher, Vasantha Miss, will take attendance at ten. She remembers who used to answer for whom.' },
    events: [['Attendance', '10:00', '10:30', 'Sit where you sat in tenth standard. Filter coffee at the back.'], ['A walk around school', '10:30', '12:00', 'The lab, the library, the neem tree, and the wall we painted.'], ['Lunch break', '12:30', '14:00', 'Bring one tiffin box to share. Meals on banana leaf for everyone as well.', 'Something in blue or white'], ['Games period', '14:30', '16:30', 'Marbles, tops, throwball and a slow cycle race. Prizes are pencils.']],
    venue: ['Vaigarai Higher Secondary School (demo)', 'R.S. Puram, Coimbatore, Tamil Nadu', 'Enter by the small gate near the playground'],
    info: [['camera', 'Class photo', 'Bring your copy of the 2009 photo. We will take it again at noon.'], ['kids', 'Children', 'Very welcome. The games period is really for them.'], ['stay', 'Coming from far', 'Prakash has held ten rooms nearby until 10 May.'], ['gift', 'For the library', 'One book each, please, with your name and batch inside.']],
    rsvp: 'Say present, and tell us how many tiffins are coming with you.', deadline: '2027-05-14', closing: ['Do not be late', 'Four of us are still missing from the list. If you have their numbers, please pass this on.', 'Your class leaders, 10-B']
  }
});
export default config;
