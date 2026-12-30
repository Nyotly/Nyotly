// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Fancy dress: a pink costume trunk in a candy-striped tent. One tap: the lid flips back and a turban, a hero's cape, a tiger mask,
// butterfly wings, a top hat and an astronaut's helmet jump out on springs. The page opens on the costume rail.
// Art: scripts/art/d_fancy_dress.py. Demo date: Saturday 17 July 2027 (a school's own date; the event has no fixed day).
export const config = design({
  id: 'fancy-dress-001', name: 'The Costume Trunk', occasion: 'education', for: ['fancy-dress'], titleSuffix: 'Fancy dress invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. fancy dress competition)', date: 'Event date', time: 'Start time' },
  card: { opens: 'Open the costume trunk', style: 'Playful', palette: 'festive',
    summary: 'A fancy dress invitation: guests tap a costume trunk, the lid flips back and wings, hats, a cape and a tiger mask jump out on springs. Theme, rules and timings follow.',
    features: ['Pop-up costume trunk opening', 'Original costume artwork', 'Class-wise stage timings', 'Costume rules for parents', 'Countdown to the show', 'Map and directions', 'Family RSVP'] },
  fonts: ['Shrikhand', 'Nunito:wght@400;600;700;800'],
  palette: { pink: '#FF5FA2', violet: '#5A2FB0', yellow: '#FFC72E', aqua: '#25B7B7', red: '#E93A56' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'round', info: 'notes' },
  live: true, acts: { leave: [200, 540, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Something is wriggling inside', sayKick: 'Dress up and come to', prompt: 'Tap to open the trunk', label: 'Invitation: school fancy dress day',
    steps: [[380, 'lid'], [760, 'pop'], [2100, 'bob']], nameAt: 2000, leaveAt: 5800, bits: { n: 26, cls: 'fd-conf' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Time left to stitch', events: 'Who is on when', venue: 'Find the stage', info: 'Costume rules', rsvp: 'Who will you bring?' },
  demo: {
    cover: { partnerA: 'Little Mango School', subtitle: 'Fancy dress competition', heading: 'Nursery to Class 3', message: 'This year’s theme: “When I grow up, or if I were an animal.” Every child gets a turn and a ribbon.', date: '2027-07-17', time: '10:00', city: 'Nagpur, Maharashtra' },
    invite: { greeting: 'Dear parents', hosts: 'The class teachers of Little Mango School (demo)', request: 'invite you to our fancy dress morning at', message: 'Your child walks on, says one or two lines, and takes a bow. If they forget the lines, a wave is just as good.' },
    events: [['Nursery and KG', '10:00', '10:45', 'Animals, birds, fruit and one or two rain clouds.'], ['Classes 1 to 3', '10:55', '11:55', 'Doctors, farmers, astronauts, tigers and people we admire.'], ['Costume parade', '12:00', '12:30', 'All the children walk round the hall together. Then ribbons, idli and mango ice cream.']],
    venue: ['Little Mango School hall (demo)', 'Dharampeth, Nagpur, Maharashtra', 'Yellow building opposite the post office (demo)'],
    info: [['dress', 'Home-made is best', 'Paper, old dupattas and cardboard. Please do not buy or rent.'], ['weather', 'Keep it light', 'Children wear it for two hours. No heavy masks.'], ['info', 'Stay safe', 'No sharp props, no toy guns, no long trailing cloth.'], ['kids', 'Can’t change alone?', 'One parent may help backstage from 9:15 AM.']],
    rsvp: 'Tell us how many are coming, and your child’s costume in the message.', deadline: '2027-07-12', closing: ['The trunk is open', 'Dig out the old dupattas and start cutting cardboard. We cannot wait to see who walks in.', 'Your friends at Little Mango School']
  }
});
export default config;
