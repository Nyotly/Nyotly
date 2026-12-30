import { design } from '../../kit.js';
// Garden party: a glass jug of lemonade and an empty glass on a lawn, wisteria overhead. The guest tips the jug and pours until the glass is full (own.js). Artwork: lit pieces made by
// scripts/art/lit/garden.py. Demo date: Sunday 4 April 2027 (free choice, wisteria season). Pukhlein is a Khasi sweet of rice flour and jaggery, fried; sha is tea.
// A Khasi couple does not share a clan name (marriage within the clan is taboo), so the hosts have two surnames.
export const config = design({
  id: 'garden-party-001', name: 'Wisteria Gate', occasion: 'parties', for: ['garden-party'], titleSuffix: 'Garden party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Party date', time: 'Gate opens at' },
  card: { opens: 'Pour the lemonade', style: 'Floral', palette: 'pastel',
    summary: 'A garden party invitation: a glass jug, an empty glass and wisteria overhead. Your guest tips the jug, pours until the glass is full, and the butterflies come out.',
    features: ['A jug of lemonade to pour', 'A border that flowers as you touch it', 'Letter under a straw hat', 'Days on a dandelion clock', 'A pot that grows for every hour', 'Photos behind two leaves', 'A bee that knows the way', 'Croquet balls for your notes', 'A deck chair with the guest’s name', 'Ice cubes to drop'] },
  fonts: ['Rozha One', 'Alegreya Sans:wght@400;500;700;800'],
  palette: { leaf: '#2C6B41', lilac: '#BF9BEB', violet: '#5E3A9E', petal: '#FBF8FF', lemon: '#FFD84D' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T05:04:00Z',
  opening: { kicker: 'Nothing to hurry for', sayKick: 'Come and sit outside for', prompt: 'Tip the jug and pour', label: 'Invitation: a garden party' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The gate opens in', events: 'Along the path', venue: 'The garden', info: 'Before you wander in', rsvp: 'Will you come and sit outside?' },
  demo: {
    cover: { partnerA: 'Lemonade on the Lawn', subtitle: 'a garden party with Daphi and Banri', heading: 'The wisteria is out', message: 'It flowers for two weeks and it seems a pity to look at it alone.', date: '2027-04-04', time: '14:00', city: 'Laitumkhrah, Shillong' },
    invite: { greeting: 'Dear friends and neighbours', hosts: 'Daphi Lyngdoh & Banri Nongrum (demo)', request: 'invite you into the garden for', message: 'There will be chairs in the shade, a long jug of lemonade and nothing at all to hurry for.' },
    events: [['Lemonade under the arch', '14:00', '15:00', 'Pick a glass, pick a straw hat, find your chair.', 'Florals, linen, flat shoes'], ['Croquet and cuttings', '15:00', '16:15', 'A slow game on the lawn. Banri will pot a cutting for everyone to take home.'], ['Tea and cake', '16:15', '17:30', 'Lemon cake, cucumber sandwiches, warm pukhlein and a big pot of sha (tea).']],
    venue: ['The Lyngdoh garden (demo)', 'Laitumkhrah, Shillong, Meghalaya', 'White gate past the old post box (demo)'],
    info: [['dress', 'Shoes', 'The lawn is soft. Heels will sink.'], ['weather', 'If it showers', 'We carry the cake to the verandah.'], ['kids', 'Children', 'A treasure hunt starts at three.'], ['medical', 'Bees and pollen', 'Tell us of allergies. We will seat you indoors.']],
    rsvp: 'Tell us how many chairs to carry out.', deadline: '2027-03-30', closing: ['Mind the daisies', 'Come through the white gate and follow the sound of ice in glasses.', 'Daphi & Banri']
  }
});
config.demo.gallery = { show: true, title: 'Behind the leaves', items: [{ photo: 'asset:daphi', caption: 'Daphi, who planted all of this' }, { photo: 'asset:banri', caption: 'Banri, who watered some of it' }] };
config.assets = {
  daphi: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  banri: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
