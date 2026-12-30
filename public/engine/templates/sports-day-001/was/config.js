// The look this design had until 2026-12-30T09:26:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Sports day: the school track seen from straight above. The guest presses and holds; four children, one from each house, run up
// their lanes with batons, leave a stripe of house colour behind them and break the ribbon together.
// Art: scripts/art/d_sports_day.py. No fixed date in the year; the demo uses Saturday, 27 November 2027.
export const config = design({
  id: 'sports-day-001', name: 'Four Lanes', occasion: 'education', for: ['sports-day'], titleSuffix: 'Sports Day invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. your school’s name)', date: 'Sports day date', time: 'Start time' },
  card: { opens: 'Hold to run to the ribbon', style: 'Modern', palette: 'festive',
    summary: 'A school sports day invitation: guests press and hold, four children seen from above run their lanes with batons, and the finish ribbon breaks.',
    features: ['Hold-to-run opening', 'Original top-view track and runners', 'Race timings by class', 'What to bring list', 'Big day countdown', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Big Shoulders Display:wght@800;900', 'Barlow:wght@400;500;600;700'],
  palette: { sky: '#EAF6FE', tartan: '#DA4C37', turf: '#2B8039', royal: '#1D5FC2', ink: '#13233F' },
  look: { foot: 'wide', cover: 'frame', cards: 'list', count: 'big', info: 'grid', head: 'left' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 400, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 1700, kicker: 'On your marks', sayKick: 'Come and cheer at', prompt: 'Press and hold to run', label: 'Invitation: School Sports Day',
    steps: [[0, 'snap'], [500, 'rest']], nameAt: 900, leaveAt: 4100, bits: { n: 26, cls: 'spd-conf' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Days of practice left', events: 'Order of events', venue: 'The ground', info: 'Pack for the sun', rsvp: 'Coming to cheer?' },
  demo: {
    cover: { partnerA: 'Sports Day 2027', subtitle: 'Saptaparni Valley School', heading: 'On your marks, parents', message: 'Four houses, one track and a lot of shouting. Come and cheer for every child.', date: '2027-11-27', time: '08:00', city: 'Dehradun, Uttarakhand' },
    invite: { greeting: 'Dear parents', hosts: 'Coach Harpreet Gill and the sports team', request: 'invite you to our Sports Day', message: 'Every child from Nursery to Class 8 will run, jump or balance a lemon. The march past begins at eight sharp.' },
    events: [['March past & oath', '08:00', '08:30', 'Children report by 7:30. The four houses march in with the school band, and the captains take the oath.', 'House T-shirt'], ['Little ones first', '08:40', '09:40', 'Nursery to Class 2: frog jump, lemon and spoon, and a sack race.'], ['Track races', '09:50', '11:20', 'Classes 3 to 8: 50 m, 100 m and the 4 × 100 m house relay.'], ['Parents’ race & medals', '11:30', '12:15', 'Wear shoes you can run in. Then we give the medals and the house trophy.']],
    venue: ['Saptaparni Valley School Ground', 'Rajpur Road, Dehradun, Uttarakhand', 'Enter by the pavilion gate'],
    info: [['weather', 'Sun and shade', 'Bring a cap. Tents are set up along the home straight.'], ['food', 'Water and fruit', 'Water points on both sides. Oranges and bananas for all runners.'], ['medical', 'First aid', 'A doctor and nurse will be at the red tent all morning.'], ['kids', 'Going home', 'Take your child from the class tent after the medals.']],
    rsvp: 'Tell us how many will come, and if you will run the parents’ race.', deadline: '2027-11-22', closing: ['See you at the finish line', 'Bring your loudest voice.', 'Team Saptaparni']
  }
});
export default config;
