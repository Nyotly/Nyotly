// The look this design had until 2026-12-30T01:07:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Bhajan Sandhya: a lakeside veranda at dusk. The guest plays sa, re, ga, ma, pa on the harmonium; the last three notes follow by
// themselves. Every note rises and becomes a flower on the garland, then the lanterns brighten and the name appears.
// Art: scripts/art/d_bhajan_sandhya.py. No fixed festival date: a Saturday evening, 20 November 2027.
export const config = design({
  id: 'bhajan-sandhya-001', name: 'Sargam Sandhya', occasion: 'puja', for: ['bhajan-sandhya'], titleSuffix: 'Bhajan Sandhya invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. an evening of bhajans)', date: 'Date of the evening', time: 'First bhajan at' },
  card: { opens: 'Play five notes on the harmonium', style: 'Traditional', palette: 'royal',
    summary: 'A bhajan evening invitation: guests play sa, re, ga, ma, pa on a harmonium, each note becomes a flower on the garland, and the lanterns glow.',
    features: ['Harmonium you can play', 'Original dusk veranda with tabla and tanpura', 'Singers and bhajan programme', 'Countdown to the first bhajan', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Amita:wght@400;700', 'Hind:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { lilac: '#F3EAF8', plum: '#5B2470', rose: '#E8709A', brass: '#F2C14E', ink: '#2F1740' },
  look: { foot: 'scene', cover: 'card', cards: 'tag', count: 'strip', info: 'notes' },
  live: true, acts: { leave: [200, 480, 2.4], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 260, kickerHi: 'भजन संध्या', kicker: 'An evening of song', sayKick: 'Come and sing with', prompt: 'Play sa re ga ma pa', label: 'Invitation: Bhajan Sandhya',
    steps: [[60, 'dha'], [330, 'ni'], [600, 'sa'], [1000, 'glow']], nameAt: 1900, bits: { n: 18, cls: 'bs-petals' } },
  music: { mood: 'devotional' },
  titles: { countdown: 'The first bhajan in', events: 'The evening', venue: 'Where we will sing', info: 'Before you come', rsvp: 'Will you sing with us?' },
  demo: {
    cover: { partnerA: 'The Purohit Family', subtitle: 'invites you to a Bhajan Sandhya', heading: 'An evening of bhajans', message: 'Songs of Meera, Kabir and Surdas on our terrace by the lake. Listen, clap or sing along.', date: '2027-11-20', time: '18:30', city: 'Udaipur, Rajasthan' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear friends of music', hosts: 'Kamla & Girdhari Purohit (demo)', request: 'invite you to an evening of bhajans at our home', message: 'Dadi has sung with this harmonium for forty years. This time the whole lane is singing with her.' },
    events: [['Lamp lighting & Ganesh vandana', '18:30', '19:00', 'We light the lamp together and begin with a prayer to Ganesh ji.', 'Light traditional wear'], ['Bhajans of Meera & Kabir', '19:00', '20:45', 'Harmonium, tabla, tanpura and manjira. Song sheets are on every mat.'], ['Your bhajan', '20:45', '21:15', 'The mat is open. Sing one bhajan you love.'], ['Aarti & prasadi', '21:15', '22:00', 'Aarti, then a simple dinner on the terrace.']],
    venue: ['Purohit Haveli (demo)', 'Old City, Udaipur, Rajasthan', 'Lane beside the lake steps (demo)'],
    info: [['etiquette', 'Seating', 'We sit on floor mats. Chairs are kept for elders.'], ['info', 'Shoes', 'Please leave them at the rack by the gate.'], ['food', 'Dinner', 'Vegetarian, without onion or garlic.'], ['gift', 'Want to sing?', 'Tell us your bhajan and your scale.']],
    rsvp: 'Tell us how many mats to spread, and who will sing.', deadline: '2027-11-16', closing: ['See you at sandhya', 'Come a little early. The lake is lovely when the lamps are lit.', 'The Purohits']
  }
});
export default config;
