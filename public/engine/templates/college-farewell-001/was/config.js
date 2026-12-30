// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// College farewell: a hostel terrace on the last evening. The guest draws the sun down behind the water tanks; the city windows come on,
// then the string of bulbs, over tea, a guitar and a mat. Hosted by the juniors, as is usual on campus.
// Art: scripts/art/d_college_farewell.py. No fixed date in the year; farewells are held before the final exams. Demo: Saturday, 22 April 2028.
export const config = design({
  id: 'college-farewell-001', name: 'Last Evening on the Terrace', occasion: 'education', for: ['college-farewell'], titleSuffix: 'College Farewell invitation',
  words: { name: 'Batch or department name', sub: 'Line below (e.g. a farewell by the third years)', date: 'Farewell date', time: 'Starts at' },
  card: { opens: 'Pull the sun down', style: 'Modern', palette: 'dark',
    summary: 'A college farewell invitation: guests pull the sun down over a hostel terrace, the city windows light up, and a string of bulbs glows over tea and a guitar.',
    features: ['Pull-the-sunset opening', 'Original terrace artwork, day and night', 'Evening plan with timings', 'Notes for hostellers and day scholars', 'Countdown to the evening', 'Map and directions', 'Guest RSVP', 'Slow, warm music'] },
  fonts: ['Shrikhand', 'Rubik:wght@400;500;600;700'],
  palette: { night: '#1A1740', peach: '#FFB48A', bulb: '#FFE29A', rose: '#C2405A', teal: '#2B9E95' },
  look: { foot: 'wide', cover: 'full', cards: 'path', count: 'round', info: 'grid' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [220, 360, 2.2], rsvp: { cam: [210, 610, 380], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 230, dir: 1 }, kicker: 'One last sunset', sayKick: 'This one is for', prompt: 'Pull the sun down', label: 'Invitation: college farewell',
    steps: [[80, 'city'], [650, 'bulbs']], nameAt: 1700, leaveAt: 5200 },
  music: { mood: 'romantic' },
  titles: { countdown: 'The kettle goes on in', events: 'Till someone finds the switch', venue: 'Up the stairs', info: 'Before you climb up', rsvp: 'Shall we keep you a glass?' },
  demo: {
    cover: { partnerA: 'The Final Years', subtitle: 'A farewell by the third years, Mechanical', heading: 'College farewell', message: 'Four years, one terrace, and a guitar that never stayed in tune.', date: '2028-04-22', time: '17:45', city: 'Pune, Maharashtra' },
    invite: { greeting: 'Dear seniors', hosts: 'The third years, Karvanda Engineering College', request: 'want one more evening with', message: 'You taught us which mess to avoid, which professor to trust and how to pass Thermodynamics in two nights. Come up before you pack.' },
    events: [['Tea at sunset', '17:45', '19:00', 'Cutting chai, bun maska and the good corner of the parapet.'], ['Open terrace', '19:00', '20:30', 'Songs, a short film from four years of phone videos, and the awards nobody wants.', 'Easy to sit on the floor in'], ['Dinner and the long goodbye', '20:30', '22:30', 'Pav bhaji, tawa pulao and kulfi. Then one song, all together.']],
    venue: ['Hostel 5 terrace, Karvanda Engineering College', 'Shivajinagar, Pune, Maharashtra', 'Take the stairs beside the mess'],
    info: [['essentials', 'Bring', 'One thing you want to leave for a junior.'], ['camera', 'Photos', 'Batch photo at 6:30 PM, before the light goes.'], ['transport', 'Day scholars', 'The college bus leaves at 10:45 PM.'], ['etiquette', 'Be safe', 'Please stay off the parapet and the tank.']],
    rsvp: 'Tell us you are coming, so your award is ready and the tea does not run out.', deadline: '2028-04-17', closing: ['Leave the lights on', 'We will look after the terrace. Come back and check on it.', 'Your juniors, third year Mechanical']
  }
});
export default config;
