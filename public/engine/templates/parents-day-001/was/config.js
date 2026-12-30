// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Parents' Day: a hand-print painting. While the guest presses and holds, two big palms and two small ones print in turn; on letting
// go they grow stems and stand as a flower bed. Art: scripts/art/d_parents_day.py.
// Date: National Parents' Day, fourth Sunday of July, as observed by many Indian schools: Sunday 25 July 2027.
export const config = design({
  id: 'parents-day-001', name: 'Big Hands, Small Hands', occasion: 'education', for: ['parents-day'], titleSuffix: 'Parents’ Day invitation',
  words: { name: 'School or class name', sub: 'Line below (e.g. Parents’ Day)', date: 'Parents’ Day date', time: 'Starts at' },
  card: { opens: 'Press and hold to print hands', style: 'Playful', palette: 'light',
    summary: 'A Parents’ Day invitation: guests press and hold, painted hand-prints big and small appear on white paper, and they grow into a flower bed.',
    features: ['Press-and-hold painting opening', 'Original hand-print artwork', 'Programme with timings', 'What to wear and bring', 'Countdown in paint colours', 'Map and directions', 'Family RSVP'] },
  fonts: ['Grandstander:wght@600;700;800', 'Lexend:wght@400;500;600;700'],
  palette: { paper: '#FFFFFF', coral: '#F2543D', blue: '#2B62D9', yellow: '#FFB800', pink: '#E83E8C', leaf: '#23A25A' }, coverWide: 'wide.svg',
  look: { foot: 'wide', cover: 'frame', cards: 'plain', count: 'round', info: 'chips' },
  live: true, acts: { leave: [200, 450, 2.2], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 2000, kicker: 'We made you something', sayKick: 'For the hands that raise us', prompt: 'Press and hold to paint', label: 'Invitation: Parents’ Day at school',
    steps: [[80, 'grow'], [900, 'sun']], nameAt: 1500, leaveAt: 5000 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Not long now', events: 'What we have planned', venue: 'Where to find us', info: 'Come ready', rsvp: 'Who is coming with you?' },
  demo: {
    cover: { partnerA: 'Little Mango School', subtitle: 'Parents’ Day', heading: 'Nursery to Class 2', message: 'The children have painted, practised and kept many secrets. Please come and see.', date: '2027-07-25', time: '10:00', city: 'Kochi, Kerala' },
    invite: { greeting: 'Dear Amma, Achan and family', hosts: 'The children and teachers (demo)', request: 'invite you to spend Parents’ Day at', message: 'This is a day for whoever ties the shoelaces, packs the lunch and waits at the gate: parents, guardians, and the aunt who always comes. Come as you are, and be ready to get paint on your hands.' },
    events: [['Songs from every class', '10:00', '10:45', 'Short songs in Malayalam, Hindi and English, and one surprise.'], ['The big hand-print wall', '10:45', '11:45', 'You print one hand, your child prints one beside it. We keep the wall all year.', 'Clothes that can take paint'], ['Games & snack table', '11:45', '12:30', 'Three-legged race, lemon and spoon, then upma, banana and lime juice.']],
    venue: ['Little Mango School (demo)', 'Panampilly Nagar, Kochi, Kerala', 'Blue gate opposite the children’s park (demo)'],
    info: [['dress', 'Wear', 'Easy clothes. The paint is safe for skin and washes out with soap.'], ['weather', 'Rain plan', 'It is monsoon. Everything is under a roof.'], ['camera', 'Photos', 'Take many of your child. Ask before you post others.'], ['kids', 'Little ones', 'Brothers and sisters are welcome too.']],
    rsvp: 'Tell us how many hands to mix paint for.', deadline: '2027-07-21', closing: ['Thank you for holding our hands', 'We are keeping two seats and one clean wall for you.', 'The children of Little Mango School']
  }
});
export default config;
