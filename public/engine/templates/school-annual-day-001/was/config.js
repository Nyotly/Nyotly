// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// School annual day: a theatre made of cut paper. The guest pulls the rope, the curtain goes up, the children's cardboard set
// drops and pops into place, five paper children in costume take the stage and the lights come on.
// Art: scripts/art/d_school_annual_day.py. No fixed date in the year; the demo uses Saturday, 18 December 2027.
export const config = design({
  id: 'school-annual-day-001', name: 'Paper Theatre', occasion: 'education', for: ['school-annual-day'], titleSuffix: 'School Annual Day invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. your school’s name)', date: 'Annual day date', time: 'Curtain time' },
  card: { opens: 'Pull the rope, raise the curtain', style: 'Playful', palette: 'festive',
    summary: 'A school annual day invitation: guests pull a rope, a paper curtain rises, and children in costume take the stage between a cut-out sun and rainbow.',
    features: ['Pull-the-rope curtain opening', 'Original paper-craft stage and children', 'Reporting, show and prize timings', 'Notes for parents', 'Countdown to the show', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Lilita One', 'Nunito:wght@400;600;700;800'],
  palette: { sky: '#E6F5FD', cobalt: '#1E4FA8', tomato: '#C92A24', sun: '#FFC52E', ink: '#14264D' },
  look: { foot: 'scene', cover: 'card', cards: 'ticket', count: 'strip', info: 'notes' },
  live: true, acts: { leave: [200, 480, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 190, dir: 1 }, kicker: 'The show is about to begin', sayKick: 'Please take your seats for', prompt: 'Pull the rope down', label: 'Invitation: School Annual Day',
    steps: [[80, 'set'], [850, 'kids'], [1450, 'lights']], nameAt: 1700, bits: { n: 24, cls: 'sad-conf' } },
  music: { mood: 'cheerful' },
  titles: { invite: 'Dear parents', countdown: 'Curtain up in', events: 'The evening', venue: 'Find the auditorium', info: 'Notes for parents', rsvp: 'Shall we save your seats?' },
  demo: {
    cover: { partnerA: 'Rang Manch 2027', subtitle: 'The Annual Day of Palash Grove School', heading: 'Our children are on stage', message: 'They have built the sets, learnt the songs and practised for eight weeks. Now they need an audience.', date: '2027-12-18', time: '16:30', city: 'Bhopal, Madhya Pradesh' },
    invite: { greeting: 'Dear parents and grandparents', hosts: 'Principal Meenakshi Shrivastava and the staff', request: 'invite you to our Annual Day', message: 'This year’s show is “The Boy Who Borrowed the Rain”, a musical play by Classes 1 to 8. Every child has a part, on the stage or behind it.' },
    events: [['Children report', '15:00', '15:45', 'Please bring your child in costume to the green room, Gate 2.', 'Costume'], ['Welcome & class awards', '16:30', '17:15', 'A song by the junior choir, the year’s report and prizes for each class.'], ['The musical play', '17:20', '18:50', 'Dance, drama and a live school band. There is a ten-minute interval.'], ['Tea & tasty things', '18:50', '19:30', 'Meet the teachers and take photographs on the set.']],
    venue: ['Palash Grove School Auditorium', 'Arera Colony, Bhopal, Madhya Pradesh', 'Enter by the main gate on the garden side'],
    info: [['info', 'Your seats', 'Please be seated by 4:20 PM. Doors close when the show begins.'], ['kids', 'After the show', 'Collect your child from the class teacher with the ID card.'], ['camera', 'Photographs', 'The school will share pictures with parents only. Please keep the aisles free.'], ['parking', 'Parking', 'On the school football ground, Gate 3.']],
    rsvp: 'Tell us how many of you are coming. We keep up to four seats for each family.', deadline: '2027-12-10', closing: ['See you in the front row', 'Clap loudly. They will be looking for you.', 'All of us at Palash Grove School']
  }
});
export default config;
