// The look this design had until 2026-12-30T05:46:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Brand launch: four cut pieces (half-disc, disc, square, arc) lie on a designer's bench. Each one the guest touches snaps into its
// place on the drawing wall; together they make an abstract mark that belongs to no company, and the wall becomes a poster.
// Art: scripts/art/d_brand_launch.py. Brand, people and venue are invented. Demo date: Thursday 10 June 2027.
export const config = design({
  id: 'brand-launch-001', name: 'Four Pieces', occasion: 'corporate', for: ['brand-launch'], titleSuffix: 'Brand launch invitation',
  words: { name: 'Brand, event or company name', sub: 'Line below the name', date: 'Launch date', time: 'Doors open at' },
  card: { opens: 'Place four shapes, make one mark', style: 'Minimal', palette: 'light',
    summary: 'A brand launch invitation: guests place four cut shapes on a drawing wall, they become one mark, and the evening’s plan and reply form follow.',
    features: ['Build-the-mark opening', 'Original geometric poster art', 'Programme for the evening', 'Countdown to the launch', 'Venue with Google Maps', 'Guest and press RSVP'] },
  fonts: ['Jost:wght@400;600;700', 'Work Sans:wght@400;600;700'],
  palette: { paper: '#F6F5F0', red: '#E0301E', blue: '#1646C8', yellow: '#FFC21A', ink: '#16161A' },
  look: { foot: 'scene', cover: 'split', cards: 'tag', count: 'tiles', info: 'grid', head: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 650, kicker: 'A new name is ready', sayKick: 'Say hello to', prompt: 'Place the four pieces', label: 'Invitation: brand launch',
    steps: [[60, 'snap'], [450, 'poster']], nameAt: 1100 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Doors open in', events: 'The evening', venue: 'Where', info: 'Good to know', rsvp: 'Are you coming?', closing: 'See you at the wall' },
  demo: {
    cover: { partnerA: 'Gol Chaukor', subtitle: 'Furniture for small homes', heading: 'Brand launch', message: 'Round tables, square stools and a new name on the door. Come and meet the brand before it opens to everyone.', date: '2027-06-10', time: '18:00', city: 'Mumbai, Maharashtra' },
    invite: { greeting: 'Hello neighbour', hosts: 'Zenobia Daruwala & Nikhil Sawant (demo)', request: 'invite you to the launch of their new brand', message: 'We have been building for friends since 2021. Now the workshop has a name, a mark and a first collection of nine pieces.' },
    events: [['Open house', '18:00', '18:45', 'Sit on everything. That is what it is for.'], ['The name on the wall', '19:00', '19:30', 'We put up the mark and tell you how it was drawn.'], ['Workshop tour & supper', '19:45', '21:30', 'Small groups, short tours, and vada pav from next door.']],
    venue: ['Shed No. 4 (demo)', 'Byculla, Mumbai, Maharashtra', 'Yellow gate, inside the mill lane (demo)'],
    info: [['weather', 'June rain', 'The shed is covered. Umbrella stand at the gate.'], ['transport', 'By train', 'Byculla station is eight minutes on foot.'], ['camera', 'Photos', 'Take as many as you like.'], ['kids', 'Children', 'Welcome. There is a table of blocks to build with.']],
    rsvp: 'Tell us how many, and we will set out enough stools.', deadline: '2027-06-04', closing: ['See you at the wall', 'The mark goes up at seven. Come a little early and help us hold the ladder.', 'Zenobia, Nikhil & the workshop']
  }
});
export default config;
