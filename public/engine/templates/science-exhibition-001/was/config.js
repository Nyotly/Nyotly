// The look this design had until 2026-12-30T04:21:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// School science exhibition: a small experiment on the lab bench. The guest presses and holds to heat the round flask; steam runs
// through three coloured glass tubes, turns a turbine, and the turbine lights the bulb.
// Art: scripts/art/d_science_exhibition.py. The demo uses Saturday, 27 February 2027, the day before National Science Day (28 February).
export const config = design({
  id: 'science-exhibition-001', name: 'Light the Bulb', occasion: 'education', for: ['science-exhibition'], titleSuffix: 'Science Exhibition invitation',
  words: { name: 'Exhibition or school name', sub: 'Line below (e.g. your school’s name)', date: 'Exhibition date', time: 'Doors open at' },
  card: { opens: 'Heat the flask, light the bulb', style: 'Modern', palette: 'dark',
    summary: 'A science exhibition invitation: guests press and hold to heat a flask, steam rushes through coloured tubes, spins a turbine and lights a bulb.',
    features: ['Working-experiment opening', 'Original lab and exhibit drawings', 'Hall opening, demos and prizes', 'Notes for families', 'Countdown to the doors', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Unbounded:wght@600;700;800', 'Sora:wght@400;500;600;700'],
  palette: { navy: '#17307A', cyan: '#35E0F2', magenta: '#FF5FB8', yellow: '#FFD93B', mint: '#6BEF8F' },
  look: { foot: 'wide', cover: 'full', cards: 'tag', count: 'round', info: 'grid' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 300, 2.4], rsvp: { cam: [200, 450, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 2400, kicker: 'Science exhibition', sayKick: 'Bright ideas at', prompt: 'Hold to heat the flask', label: 'Invitation: school science exhibition',
    steps: [[150, 'lit'], [700, 'rays']], nameAt: 900, leaveAt: 4300 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Doors open in', events: 'What you will see', venue: 'Find the exhibition', info: 'For families', rsvp: 'Are you curious?' },
  demo: {
    cover: { partnerA: 'Spark 2027', subtitle: 'Science Exhibition, Honge Grove School', heading: 'Sixty young scientists', message: 'Forty working models, built by Classes 5 to 10. Please touch, ask and test.', date: '2027-02-27', time: '10:00', city: 'Mysuru, Karnataka' },
    invite: { greeting: 'Dear parents and friends', hosts: 'Shruthi Nanjundaswamy, Head of Science (demo)', request: 'invites you to the school science exhibition', message: 'We hold it on the eve of National Science Day. Each team has two minutes to explain its model to you, and they love difficult questions.' },
    events: [['Exhibition opens', '10:00', '13:00', 'Robots, water filters, a small volcano and a lamp that runs on lemons.'], ['Live experiments', '11:00', '11:40', 'Three safe demonstrations on the lab stage. Children sit in front, behind the safety line.'], ['Prizes and juice', '12:30', '13:00', 'Visitors vote for the best question of the day. The winners are read out in the hall.']],
    venue: ['Honge Grove School, Science Block (demo)', 'Kuvempunagar, Mysuru, Karnataka', 'Ground floor, behind the library (demo)'],
    info: [['kids', 'Little ones', 'Children under eight need an adult with them near the stalls.'], ['clock', 'Best time', 'Ten to eleven is quiet and good for long talks.'], ['camera', 'Photographs', 'Yes, please. Ask the team before you film their model.'], ['parking', 'Parking', 'Use the playground side. Scooters go near Gate 2.']],
    rsvp: 'Tell us how many are coming, so every group gets a student guide.', deadline: '2027-02-22', closing: ['Come with a question', 'If they do not know the answer, they will find out with you.', 'The Spark 2027 teams']
  }
});
export default config;
