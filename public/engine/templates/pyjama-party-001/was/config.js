// The look this design had until 2026-12-30T05:38:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Pyjama party: a tower of patterned pillows in a striped bedroom. One tap and the top pillow bursts; feathers fly and the cat behind it is caught
// wide awake. Art: scripts/art/d_pyjama_party.py. Demo date: Friday 14 May 2027 (free choice, summer holidays).
export const config = design({
  id: 'pyjama-party-001', name: 'Pillow Fight', occasion: 'parties', for: ['pyjama-party'], titleSuffix: 'Pyjama party invitation', single: true,
  words: { name: 'Child or party name', sub: 'Line below the name', date: 'Party date', time: 'Start time' },
  card: { opens: 'Tap the top pillow', style: 'Playful', palette: 'pastel',
    summary: 'A pyjama party invitation: guests tap the top pillow of a tall stack, it bursts into feathers, and a very surprised cat looks out.',
    features: ['Bursting pillow opening', 'Original bedroom and cat artwork', 'Plan from evening to breakfast', 'Packing list for the night', 'Pick-up time for parents', 'Google Maps venue', 'Guest RSVP'] },
  fonts: ['Cherry Bomb One', 'Quicksand:wght@500;600;700'],
  palette: { lavender: '#D9CCF8', cream: '#FFF8E7', violet: '#6B4CC2', butter: '#FFD66B', candy: '#FFA9C4', mint: '#A6E0CF' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'round', info: 'chips' },
  live: true, acts: { leave: [200, 500, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Shh. Is everybody asleep?', sayKick: 'Nobody sleeps at', prompt: 'Tap the top pillow', label: 'Invitation: a pyjama party',
    steps: [[20, 'squash'], [260, 'burst'], [700, 'wake']], nameAt: 1300, leaveAt: 4800, bits: { n: 18, cls: 'ppBits' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Lights out in', events: 'One long night', venue: 'Where the pillows are', info: 'Pack your bag', rsvp: 'Are you staying over?', closing: 'Good night, sort of' },
  demo: {
    cover: { partnerA: 'Anvi’s Sleepover', subtitle: 'pyjamas, popcorn and a pillow fort', heading: 'Holidays have started', message: 'Come in your favourite pyjamas. We have eleven pillows, one tent and a cat who does not know yet.', date: '2027-05-14', time: '18:30', city: 'Kothrud, Pune' },
    invite: { greeting: 'Hello, night owls', hosts: 'Ketaki & Sameer Joglekar, and Anvi (demo)', request: 'would love to have you stay for', message: 'For Anvi’s friends from Class 4. Parents, please come up for chai when you drop them.' },
    events: [['Build the fort', '18:30', '20:00', 'Every pillow and bedsheet in the house, plus two chairs we may need back.', 'Pyjamas from the start'], ['Dinner on the floor', '20:00', '21:00', 'Mini pizzas, sweetcorn, fruit and one very large bowl of popcorn.'], ['Film, stories, lights out', '21:00', '22:30', 'One film, one ghost story that is not scary, then whispering only. Both parents are at home all night.'], ['Pancakes and pick-up', '08:30', '10:00', 'Breakfast for everybody. Collect by ten, and tell us who is coming to the door.', '', '2027-05-15']],
    venue: ['Joglekar home, Flat 402 (demo)', 'Kothrud, Pune, Maharashtra', 'Third lane after the bakery (demo)'],
    info: [['essentials', 'Bring', 'Toothbrush, water bottle and a light blanket.'], ['kids', 'One soft toy', 'It gets its own place in the fort.'], ['medical', 'Tell us', 'Allergies, medicines and anything that helps at bedtime.'], ['contact', 'Homesick?', 'We will call you at any hour. No problem at all.']],
    rsvp: 'Tell us if your child is staying the night or only until dinner.', deadline: '2027-05-10', closing: ['Good night, sort of', 'Breakfast is at half past eight. Nobody will be fully awake.', 'Anvi, Ketaki & Sameer']
  }
});
export default config;
