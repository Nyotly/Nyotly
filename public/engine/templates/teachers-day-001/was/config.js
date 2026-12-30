// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Teachers' Day: a green chalkboard with a morning's lesson on it. One tap: the duster wipes the sums away, the chalk lifts from the
// ledge and draws five flowers growing out of an open book. Art and drawing order: scripts/art/d_teachers_day.py.
// Teachers' Day in India: 5 September, birthday of Dr Sarvepalli Radhakrishnan. In 2027 it is a Sunday.
export const config = design({
  id: 'teachers-day-001', name: 'Chalk Garden', occasion: 'education', for: ['teachers-day'], titleSuffix: 'Teachers’ Day invitation',
  words: { name: 'Class or school name', sub: 'Line below (e.g. invites its teachers)', date: 'Teachers’ Day date', time: 'Starts at' },
  card: { opens: 'Tap to clear the board', style: 'Playful', palette: 'light',
    summary: 'A Teachers’ Day invitation: guests tap, a duster wipes the lesson off the chalkboard, and the chalk draws thank-you flowers growing from a book.',
    features: ['Chalkboard opening that draws itself', 'Original chalk artwork', 'Programme laid out like a timetable', 'Notes for guests', 'Countdown to the day', 'Map and directions', 'Guest RSVP'] },
  fonts: ['Cabin Sketch:wght@400;700', 'Cabin:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { board: '#22654C', chalk: '#F7F5EC', yellow: '#FFE07A', pink: '#FF9DB9', mint: '#EFF9F2', wood: '#CE8D49' }, coverWide: 'wide.svg',
  look: { foot: 'wide', cover: 'frame', cards: 'list', count: 'line', info: 'notes', head: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 420, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'One lesson is left', sayKick: 'With thanks from', prompt: 'Tap to wipe the board', label: 'Invitation: Teachers’ Day at school',
    steps: [[1500, 'thx']], nameAt: 3000, leaveAt: 7000, bits: { n: 16, cls: 'cdust' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The bell rings in', events: 'Today’s timetable', venue: 'Which room', info: 'Notes for our teachers', rsvp: 'Shall we mark you present?' },
  demo: {
    cover: { partnerA: 'Class 11, Boat Lane School', subtitle: 'invites its teachers for Teachers’ Day', heading: 'Thank you, teachers', message: 'You have stood at the board all year. For one morning, please take our seats.', date: '2027-09-05', time: '10:00', city: 'Visakhapatnam' },
    invite: { greeting: 'Respected teachers', hosts: 'The students of Class 11 (demo)', request: 'invite you, and all who have taught here before, to a thank-you morning by', message: 'Teachers’ Day falls on a Sunday this year, so there are no bells and no registers. We have cooked, rehearsed and cleaned the classroom ourselves. You only have to sit down.' },
    events: [['Coffee and a welcome', '10:00', '10:30', 'Filter coffee at the door, and a flower for each of you from the junior classes.'], ['The lesson in reverse', '10:30', '11:45', 'Students teach, teachers answer. Then two songs and a short film of old photographs.'], ['Lunch in the hall', '12:00', '13:30', 'Pulihora, pesarattu, vegetable pulao and payasam, served by Class 11.', 'Whatever is comfortable']],
    venue: ['Boat Lane School, Room 11 A (demo)', 'MVP Colony, Visakhapatnam, Andhra Pradesh', 'First floor, above the library (demo)'],
    info: [['gift', 'No presents', 'Please bring nothing. This one is from us to you.'], ['info', 'Retired teachers', 'You are the guests we most hope to see.'], ['camera', 'Old photographs', 'Send us one from your first year here.'], ['parking', 'Parking', 'The front ground is open for cars and scooters.']],
    rsvp: 'Please reply so we can put your name on a chair.', deadline: '2027-09-01', closing: ['Class dismissed, with love', 'Everything we know how to do, somebody here showed us first.', 'Class 11']
  }
});
export default config;
