// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Little Chef Day: a mixing bowl on blue gingham. Press and hold to stir; the batter turns to chocolate, five cookies jump on to
// the tray and each gets a tiny chef's hat. Art: scripts/art/d_little_chef_day.py.
// Demo date: Wednesday 20 October 2027, International Chefs Day (20 October every year, Worldchefs, since 2004).
export const config = design({
  id: 'little-chef-day-001', name: 'Stir, Little Chef', occasion: 'education', for: ['little-chef-day'], titleSuffix: 'Little Chef Day invitation',
  words: { name: 'Event or school name', sub: 'School name or class', date: 'Little Chef Day date', time: 'Start time' },
  card: { opens: 'Hold to stir the batter', style: 'Playful', palette: 'pastel',
    summary: 'A Little Chef Day invitation for schools: guests hold to stir a big bowl, and smiling cookies jump on to the tray and put on chef hats.',
    features: ['Hold-to-stir opening', 'Original cookie and chef hat artwork', 'Cooking stations and timings', 'Allergy and apron notes', 'Countdown', 'School location with Google Maps', 'RSVP for parents'] },
  fonts: ['Titan One', 'Nunito Sans:wght@400;600;700'],
  palette: { butter: '#FFE98F', gingham: '#2F6FC4', tomato: '#E4502E', leaf: '#3AA66B', navy: '#12305E' },
  look: { foot: 'scene', cover: 'poster', cards: 'tag', count: 'tiles', info: 'notes' },
  live: true, acts: { leave: [200, 460, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 2000, kicker: 'Something is cooking at school', sayKick: 'Aprons on for', prompt: 'Press and hold to stir', label: 'Invitation: Little Chef Day',
    steps: [[150, 'pop'], [950, 'hats']], nameAt: 1700, bits: { n: 18, cls: 'lcSugar' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Ready to serve in', events: 'On the menu', venue: 'Find our kitchen', info: 'Before you pack the apron', rsvp: 'Shall we set a plate?' },
  demo: {
    cover: { partnerA: 'Little Chef Day', subtitle: 'Neem Tree Primary School (demo)', heading: 'Nursery to Class 2', message: 'Our youngest cooks will mix, roll and decorate without any fire, and then serve you a plate they made themselves.', date: '2027-10-20', time: '09:30', city: 'Jaipur, Rajasthan' },
    invite: { blessing: '', greeting: 'Dear parents', hosts: 'Kavita Rathore, Primary Coordinator (demo)', request: 'and sixty small cooks invite you to', message: 'We chose International Chefs Day for it. Come hungry, say yes to seconds, and ask your child for the recipe.' },
    events: [['Hands, hats and aprons', '09:30', '10:00', 'Everyone washes hands, puts on a paper chef hat and meets the helpers.', 'Uniform and apron'],
      ['Cooking without fire', '10:00', '11:15', 'Fruit chaat, cucumber sandwiches and bhel at three low tables. Teachers do all the cutting with knives.'],
      ['The tasting table', '11:15', '12:15', 'Parents taste, children explain. Each child takes home a recipe card.']],
    venue: ['Neem Tree Primary School (demo)', 'Bapu Nagar, Jaipur, Rajasthan', 'Activity hall, ground floor'],
    info: [['info', 'Allergies', 'Tell us about any food allergy when you reply.'], ['dress', 'Please send', 'An apron with a name tag and a small towel.'], ['food', 'All vegetarian', 'No nuts and no egg at any table.'], ['parking', 'Drop-off', 'Use the side gate from nine o’clock.']],
    rsvp: 'Tell us who is coming, so our cooks can count the plates.', deadline: '2027-10-15', closing: ['See you at the tasting table', 'Come a little hungry.', 'The Little Chefs']
  }
});
export default config;
