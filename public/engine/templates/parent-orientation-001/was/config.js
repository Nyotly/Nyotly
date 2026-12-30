// The look this design had until 2026-12-30T12:39:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Parent orientation: a kraft folder opens on a map; the route draws itself from April to March, one pin for each part of the
// school year. Art: scripts/art/d_parent_orientation.py. The school sets the date; the demo uses Saturday 3 April 2027, the first
// weekend of the April to March session followed by CBSE and many other Indian schools.
export const config = design({
  id: 'parent-orientation-001', name: 'Map of the Year', occasion: 'education', for: ['parent-orientation'], titleSuffix: 'Parent Orientation invitation',
  words: { name: 'School or event name', sub: 'Line below (e.g. Parent Orientation, Class 1)', date: 'Orientation date', time: 'Starts at' },
  card: { opens: 'Drive the school bus to the gate', style: 'Modern', palette: 'pastel',
    summary: 'A parent orientation invitation: guests drive the school bus along the road, past every stop, up to the gate. Inside is a school diary with coloured tabs to jump by.',
    features: ['A bus guests drive by hand', 'A diary with tabs to jump by', 'Programme with timings', 'What to bring and gate details', 'Map and directions', 'Parent RSVP'] },
  fonts: ['Zilla Slab:wght@500;600;700', 'Work Sans:wght@400;500;600;700'],
  palette: { lagoon: '#C5EBE4', teal: '#12686A', kraft: '#D9AE76', route: '#E2553D', ink: '#123F45' },
  look: { foot: 'scene', cover: 'card', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T21:59:00Z',
  live: true,
  opening: { kicker: 'First day, first ride', sayKick: 'Parents, start here with', prompt: 'Drive the bus to school', label: 'Invitation: parent orientation' },
  music: { mood: 'cheerful' },
  titles: { countdown: 'We begin in', events: 'The morning, stop by stop', venue: 'Where to come', info: 'Pack for the day', rsvp: 'Will you be there?' },
  demo: {
    cover: { partnerA: 'Little Banyan School', subtitle: 'Parent Orientation, Class 1', heading: 'Session 2027–28', message: 'One morning to meet the teachers, see the classroom and learn how the year will go.', date: '2027-04-03', time: '09:00', city: 'Coimbatore, Tamil Nadu' },
    invite: { greeting: 'Dear parents of Class 1', hosts: 'Ms Revathi Sundaram, Headmistress', request: 'invites you to the orientation morning at', message: 'Lessons begin on Monday. Before that, we would like you to know the people, the timetable and the plan for the year. Please come without your child this time, so that we can talk freely.' },
    events: [['Welcome & the year plan', '09:00', '09:40', 'The Headmistress walks you through the calendar, from April to March.'], ['Your child’s classroom', '09:45', '10:30', 'Meet the class teacher. See the timetable, the books and the bag weight rule.'], ['Desks for your questions', '10:30', '11:30', 'Transport, uniform, lunch, health and the school app. Coffee and vadai at the back.']],
    venue: ['Little Banyan School', 'Trichy Road, Singanallur, Coimbatore, Tamil Nadu', 'Main hall, first building on the left'],
    info: [['info', 'Carry', 'The admission slip, a pen, and any medical note about your child.'], ['clock', 'Reach by 8:45', 'Collect your folder and name badge at the hall door.'], ['transport', 'Bus parents', 'Bring your stop name. Bus cards are given on the same day.'], ['parking', 'Parking', 'Two-wheelers inside Gate 1, cars on the playground.']],
    rsvp: 'One reply for each family is enough. We keep a folder ready with your child’s name.', deadline: '2027-03-31', closing: ['See you at the first stop', 'You know your child best. We look forward to planning this year with you.', 'Little Banyan School']
  }
});
export default config;
