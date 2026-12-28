// The look this design had until 2026-12-28T02:59:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Sangeet: a dholak on a round stage before a peacock fan. The guest plays both heads and shakes the ghungroo; each beat lights
// one row of feathers and bulbs, then a bandhani dupatta swirls in. Art: scripts/art/d_sangeet.py.
// Demo date: Friday 19 February 2027, the evening before the wedding (a sangeet has no fixed calendar date).
export const config = design({
  id: 'sangeet-001', name: 'Dholak & Peacock', occasion: 'engagement', for: ['sangeet'], titleSuffix: 'Sangeet invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Sangeet date', time: 'Start time' },
  card: { opens: 'Play the dholak and ghungroo', style: 'Luxury', palette: 'royal',
    summary: 'A sangeet invitation: guests play a dholak and a string of ghungroo, each beat lights a row of a great peacock fan, and a dupatta swirls onto the stage.',
    features: ['Play-the-dholak opening', 'Original peacock fan and dholak artwork', 'Evening running order with dress code', 'Song requests with the reply', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Rozha One', 'Hind:wght@400;600;700'],
  palette: { plum: '#4B0B3A', magenta: '#D81E72', peacock: '#0A5A62', bulb: '#FFD166', saffron: '#FF7A3A' },
  look: { foot: 'scene', cover: 'poster', cards: 'ticket', count: 'tiles', info: 'list' },
  live: true, acts: { leave: [200, 460, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'The dholak is waiting', sayKick: 'Come sing and dance for', prompt: 'Play the dholak and ghungroo', label: 'Invitation: a sangeet evening',
    steps: [[150, 'halo'], [350, 'dup']], nameAt: 1700, leaveAt: 5000, bits: { n: 26, cls: 'sgSeq' } },
  music: { mood: 'festive' },
  titles: { countdown: 'First beat in', events: 'The running order', venue: 'Find the stage', info: 'Before you dance', rsvp: 'Will you take the floor?' },
  demo: {
    cover: { partnerA: 'Simran', partnerB: 'Kunal', subtitle: 'are having their sangeet', heading: 'An evening of song and dance', message: 'Both families have been rehearsing in secret. Come and see who remembers the steps.', date: '2027-02-19', time: '19:00', city: 'Chandigarh' },
    invite: { greeting: 'Dear family and friends', hosts: 'The Ahluwalias & the Mehras (demo)', request: 'invite you to the sangeet of', message: 'We begin the old way, with a dholak, a steel spoon and our aunties’ wedding songs. The dance floor opens after dinner.', connector: '&' },
    events: [['Dholak & family songs', '19:00', '20:00', 'Suhaag for the bride and ghodiyan for the groom, led by both grandmothers. Song sheets on every chair.', 'Peacock blue, magenta or gold'], ['The family performances', '20:00', '21:15', 'Six dances, one duet and a surprise from the cousins.'], ['Dinner & open floor', '21:15', '23:30', 'Live counters and kulfi. From ten the DJ plays indoors, in the garden hall.']],
    venue: ['Mor Bagh Lawns (demo)', 'Sector 26, Chandigarh', 'Opposite the plant nursery (demo)'],
    info: [['dress', 'What to wear', 'Anything you can spin in. Bring flat shoes for later.'], ['food', 'Dinner', 'Vegetarian and non-vegetarian counters are separate.'], ['kids', 'Children', 'A mehendi corner and quiet room are open all evening.'], ['transport', 'Going home', 'Shared cabs leave the main gate every half hour from 10 PM.']],
    rsvp: 'Tell us you are coming, and name the one song that gets you dancing.', deadline: '2027-02-10', closing: ['See you on the dance floor', 'No perfect steps needed. Only you, and a little noise.', 'Simran & Kunal']
  }
});
export default config;
