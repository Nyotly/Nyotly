// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// School picnic: the guest drives the yellow school bus out of town. The school slides away, mustard fields and date palms arrive,
// then a checked cloth unfolds on the grass and lunch appears. Set in winter Bengal, where December and January are picnic season
// and clay pots on date palms collect the sap for nolen gur. No fixed date. Demo: Saturday 4 December 2027.
// Art: scripts/art/d_school_picnic.py.
// the bus stops are at the school gate, the rest at the farm
const stop = ([name, start, end, description, dressCode], i) => ({ name, date: '2027-12-04', start, end, venue: i % 3 ? 'Khejurtala Farm Garden' : 'School gate', description, style: 'classic', tone: 'auto', dressCode: dressCode || '' });
export const config = design({
  id: 'school-picnic-001', name: 'The Picnic Bus', occasion: 'education', for: ['school-picnic'], titleSuffix: 'School picnic invitation',
  words: { name: 'Class or school name', sub: 'Line below (e.g. where the bus goes)', date: 'Picnic date', time: 'Bus leaves at' },
  card: { opens: 'Drive the bus to the picnic', style: 'Playful', palette: 'light',
    summary: 'A school picnic invitation: guests drag a yellow school bus out of town to the fields, a checked cloth unfolds and lunch is laid on the grass.',
    features: ['Drive-the-bus opening', 'Original countryside artwork', 'Bus and lunch timings', 'Packing list for parents', 'Countdown on wheels', 'Map and directions', 'Reply and headcount'] },
  fonts: ['Titan One', 'Rubik:wght@400;500;600;700'],
  palette: { bus: '#FDBB16', leaf: '#4FA23A', red: '#C92A1E', sky: '#6CCBF3', page: '#F4FBE6', ink: '#1F3A1C' },
  look: { foot: 'scene', cover: 'poster', cards: 'panel', count: 'round', info: 'list' },
  live: true, acts: { leave: [200, 540, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 210, dir: 1 }, kicker: 'Seat belts on', sayKick: 'All aboard with', prompt: 'Drag the bus to the picnic', label: 'Invitation: school picnic',
    steps: [[250, 'cloth'], [900, 'lunch']], nameAt: 1700, leaveAt: 5200, bits: { n: 14, cls: 'spleaf' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The bus leaves in', events: 'The day, stop by stop', venue: 'Where we are going', info: 'Pack this bag', rsvp: 'Save a seat' },
  demo: {
    cover: { partnerA: 'Class 5 Winter Picnic', subtitle: 'Shimul Lane School', heading: 'One bus, one day, no homework', message: 'We are off to the fields for the day. Please read the timings and save your child’s seat.', date: '2027-12-04', time: '08:00', city: 'Kolkata to Baruipur' },
    invite: { greeting: 'Dear parents', hosts: 'The teachers of Class 5, Shimul Lane School', request: 'would like to take your child to the', message: 'Four teachers and two helpers travel with forty children, so nobody is out of sight. The cost is ₹450 for each child, with the bus, lunch and snacks included.' },
    events: { show: true, title: 'The day, stop by stop', layout: 'spotlight', timer: 'none', items: [['Bus leaves the school gate', '08:00', '09:15', 'Please come by 7:45 AM. Banana, boiled egg and cake on the way.'], ['Games and a farm walk', '09:30', '12:30', 'Ducks, date palms, a treasure hunt, and cricket with a tennis ball.', 'School sports uniform'], ['Lunch on the grass', '12:30', '13:45', 'Luchi, alur dom, chicken or paneer curry, oranges and nolen gurer sandesh. The bus starts back at 3 PM.'], ['Back at the gate', '16:30', '17:00', 'We send a message when the bus is fifteen minutes away.']].map(stop) },
    venue: ['Khejurtala Farm Garden', 'Baruipur, South 24 Parganas, West Bengal', 'About 25 km from school'],
    info: [['dress', 'Wear', 'Sports uniform, closed shoes, a cap and a light sweater.'], ['gift', 'In the bag', 'Water bottle, small towel, one change of clothes. No phones, please.'], ['food', 'Food and medicine', 'Tell us about allergies, travel sickness and daily medicine.'], ['info', 'On the day', 'The class teacher’s number is on the consent slip.']],
    rsvp: 'Reply by Monday so that we can fix the seats and the lunch.', deadline: '2027-11-29', closing: ['Window seats go fast', 'Send the reply, sign the slip, and pack a cap.', 'Your Class 5 teachers']
  }
});
export default config;
