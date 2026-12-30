// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Kindergarten graduation: three wooden letter blocks lie in front of a child's crayon drawing. The guest touches each one, they
// line up, C hops on top of A and B, and a small graduation cap lands on the stack.
// Art: scripts/art/d_kindergarten_graduation.py. Indian preschools hold it at the end of the school year in March; the demo uses
// Saturday, 13 March 2027 (after Eid al-Fitr, before Holi on 22 March).
export const config = design({
  id: 'kindergarten-graduation-001', name: 'A B Cap', occasion: 'education', for: ['kindergarten-graduation'], titleSuffix: 'Kindergarten Graduation invitation',
  words: { name: 'Event, child or school name', sub: 'Line below (e.g. class and school)', date: 'Graduation date', time: 'Start time' },
  card: { opens: 'Stack the A, B, C blocks', style: 'Playful', palette: 'festive',
    summary: 'A kindergarten graduation invitation: guests touch wooden A, B and C blocks, they stack up in front of a crayon rainbow, and a tiny cap lands on top.',
    features: ['Block-stacking opening', 'Original crayon drawings', 'Morning programme', 'What to bring for your child', 'Countdown to cap day', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Mali:wght@600;700', 'Andika:wght@400;700'],
  palette: { paper: '#FFFFFF', blue: '#1C5FB3', red: '#E8402F', yellow: '#FFC61A', green: '#35A64B', ink: '#22356B' },
  look: { foot: 'scene', cover: 'poster', cards: 'tag', count: 'round', info: 'grid', head: 'center' },
  live: true, acts: { leave: [200, 540, 2.4], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'Somebody small has big news', sayKick: 'Hip hip hooray for', prompt: 'Touch the three blocks', label: 'Invitation: Kindergarten Graduation', eachWait: 750,
    steps: [[50, 'stack'], [750, 'kcap'], [1250, 'stars']], nameAt: 1700 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Sleeps until cap day', events: 'Our big morning', venue: 'Where we play', info: 'For our families', rsvp: 'Will you clap for us?' },
  demo: {
    cover: { partnerA: 'Our Little Graduates', subtitle: 'UKG 2027, Gulmohar Nest Preschool (demo)', heading: 'We finished kindergarten', message: 'We can write our names, tie one shoe and count to a hundred. Come and see.', date: '2027-03-13', time: '10:00', city: 'Kochi, Kerala' },
    invite: { greeting: 'Dear families', hosts: 'Teacher Anju Mathew and Teacher Rekha Nair (demo)', request: 'invite you to celebrate', message: 'Thirty-two children are moving up to Class 1. They will sing, tell you what they want to be, and collect their very first scroll.' },
    events: [['Caps on', '09:30', '09:55', 'Leave your child with the class teacher. We help with gowns and caps.', 'School uniform'], ['Songs & little speeches', '10:00', '10:45', 'Two action songs, then each child says one line at the mike.'], ['Scrolls & the cap toss', '10:45', '11:20', 'Every name is called. Then all the caps go up together.'], ['Snacks & photo corner', '11:20', '12:00', 'Idli, banana chips, juice and a rainbow wall for your photographs.']],
    venue: ['Gulmohar Nest Preschool (demo)', 'Panampilly Nagar, Kochi, Kerala', 'The green gate beside the park (demo)'],
    info: [['kids', 'What to bring', 'A water bottle and one favourite book. We have the caps.'], ['camera', 'Photographs', 'Please photograph only your own child while on stage.'], ['food', 'Allergies', 'Tell us when you reply. All snacks are nut-free.'], ['parking', 'Parking', 'Along the park road. Please keep the gate clear.']],
    rsvp: 'Tell us your child’s name and how many of you will come.', deadline: '2027-03-09', closing: ['Next stop, Class 1', 'Thank you for every packed snack box and every bedtime story.', 'All of us at Gulmohar Nest']
  }
});
export default config;
