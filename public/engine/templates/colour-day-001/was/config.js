// The look this design had until 2026-12-28T09:00:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Colour day: the guest spins a flat colour wheel (eight colours, one sign each). It stops on yellow, yellow floods the screen and a
// grid of yellow things appears. The whole page is then one colour plus navy. The demo is a Yellow Day.
// Art: scripts/art/d_colour_day.py. Demo date: Friday 2 July 2027 (a school's own date; the event has no fixed day).
export const config = design({
  id: 'colour-day-001', name: 'Spin a Colour', occasion: 'education', for: ['colour-day'], titleSuffix: 'Colour Day invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. your school’s name)', date: 'Colour Day date', time: 'Start time' },
  card: { opens: 'Spin the colour wheel', style: 'Playful', palette: 'light',
    summary: 'A Colour Day invitation: guests spin a bold colour wheel, it stops on yellow, and the whole page turns yellow with ducks, mangoes and a bus. Plan, what to send and RSVP.',
    features: ['Spin-the-wheel opening', 'Original flat colour artwork', 'Plan for the morning', 'What to wear and send', 'Large day countdown', 'Map and directions', 'Parent RSVP'] },
  fonts: ['Unbounded:wght@600;800', 'Onest:wght@400;500;600;700'],
  palette: { yellow: '#FFD91F', amber: '#FFAE00', navy: '#1D1B4C', white: '#FFFFFF', blue: '#1F6FEB' }, coverWide: 'wide.svg',
  look: { foot: 'wide', cover: 'full', cards: 'panel', count: 'big', info: 'grid', head: 'left' },
  live: 'wide', acts: { leave: [200, 490, 2], rsvp: { cam: [200, 490, 370], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 170, dir: 1 }, kicker: 'Which colour today?', sayKick: 'Come and enjoy', prompt: 'Drag to spin the wheel', label: 'Invitation: Colour Day at school',
    steps: [[2150, 'flood'], [2550, 'grid']], nameAt: 3000, leaveAt: 6800 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Yellow is coming', events: 'A yellow morning', venue: 'Where to come', info: 'What to send', rsvp: 'Is your child coming?' },
  demo: {
    cover: { partnerA: 'Yellow Day', subtitle: 'at Tiny Kites Nursery School', heading: 'Playgroup to Senior KG', message: 'One colour all morning: on our clothes, in our tiffins and all over our fingers.', date: '2027-07-02', time: '09:00', city: 'Ahmedabad, Gujarat' },
    invite: { greeting: 'Dear parents', hosts: 'The teachers of Tiny Kites Nursery (demo)', request: 'invite you and your child to our', message: 'We learn one colour each month. June was red. July is yellow, the colour of mangoes, marigolds and the school bus.' },
    events: [['Find something yellow', '09:00', '09:40', 'Each child brings one yellow thing from home and tells us its name.'], ['Paint and mix', '09:45', '10:45', 'Sponge prints and sunflowers. Then we add a little red and see what happens.'], ['Yellow tiffin picnic', '10:50', '11:30', 'Parents join us on the mats for tiffin, two songs and a photo.']],
    venue: ['Tiny Kites Nursery (demo)', 'Navrangpura, Ahmedabad, Gujarat', 'Blue gate next to the bakery (demo)'],
    info: [['dress', 'Clothes', 'Anything yellow, even a ribbon or socks. It may get painted.'], ['food', 'Tiffin', 'Dhokla, lemon rice, banana or mango. No nuts, please.'], ['gift', 'One yellow thing', 'Bigger than a fist, safe and named. It goes home the same day.'], ['kids', 'Next colour', 'Green Day is on Friday, 6 August.']],
    rsvp: 'One parent for each child, please. The mats fill up fast.', deadline: '2027-06-28', closing: ['See you in yellow', 'If the yellow shirt is in the wash, come anyway. We have paper crowns.', 'The Tiny Kites teachers']
  }
});
export default config;
