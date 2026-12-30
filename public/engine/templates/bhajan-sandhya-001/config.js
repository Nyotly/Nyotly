import { design } from '../../kit.js';
// Bhajan Sandhya: a lakeside veranda at dusk. The guest draws a finger across the strings of a tanpura; with each of three strokes
// the lanterns and the town across the water light up, then the name appears (own.js). The harmonium is played on the first screen.
// Art: scripts/art/d_bhajan_sandhya.py and puja_pieces.py. No fixed festival date: a Saturday evening, 20 November 2027.
export const config = design({
  id: 'bhajan-sandhya-001', name: 'Sargam Sandhya', occasion: 'puja', for: ['bhajan-sandhya'], titleSuffix: 'Bhajan Sandhya invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. an evening of bhajans)', date: 'Date of the evening', time: 'First bhajan at' },
  card: { opens: 'Draw a finger across the strings', style: 'Traditional', palette: 'royal',
    summary: 'A bhajan evening invitation: your guest draws a finger across the strings of a tanpura. The strings shiver, and with every stroke the lanterns and the town across the lake light up.',
    features: ['Tanpura strings that shiver', 'A harmonium to play', 'Letter woven in a dhurrie', 'Days on a tabla', 'The evening on manjira', 'Photos in jharokhas', 'A tune that leaves flowers', 'Guest’s name on an old radio', 'Eight bowls of water to play'] },
  fonts: ['Rozha One', 'Hind:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { lilac: '#F3EAF8', plum: '#5B2470', rose: '#E8709A', brass: '#F2C14E', ink: '#2F1740' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T01:07:00Z',
  opening: { kickerHi: 'भजन संध्या', kicker: 'An evening of song', sayKick: 'Come and sing with', prompt: 'Draw a finger across the strings', label: 'Invitation: Bhajan Sandhya' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'The last sandhya', items: [{ photo: 'asset:elder', caption: 'Dadi, and her harmonium' }, { photo: 'asset:mother', caption: 'The youngest listener' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' },
  mother: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and child' }
};
export default config;
