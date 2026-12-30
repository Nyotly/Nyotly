// The look this design had until 2026-12-30T11:20:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Picnic gathering: a branch heavy with ripe mangoes and an empty basket under it. The guest shakes the branch and they come down (own.js). Artwork: lit pieces made by
// scripts/art/lit/picnic.py. Demo date: Sunday 25 April 2027 (free choice): late April is mango season on the Konkan coast; the picnic is early because of the heat.
export const config = design({
  id: 'picnic-gathering-001', name: 'Mango Tree Blanket', occasion: 'parties', for: ['picnic-gathering'], titleSuffix: 'Picnic invitation', single: true,
  words: { name: 'Picnic name or host', sub: 'Line below the name', date: 'Picnic date', time: 'Meet at' },
  card: { opens: 'Shake the mango branch', style: 'Playful', palette: 'festive',
    summary: 'A picnic invitation: a branch heavy with ripe mangoes and an empty basket. Your guest shakes the branch, five mangoes come down, and the name comes with them.',
    features: ['A mango branch to shake', 'A basket with surprises', 'Letter rolled in a tartan blanket', 'Days on a badminton racket', 'A playing card for every hour', 'Photos on a swing', 'Ants who know the way', 'Mangoes to cut for your notes', 'An enamel mug with the guest’s name', 'A cow who likes the peels'] },
  fonts: ['Grandstander:wght@700;800;900', 'Karla:wght@400;500;600;700'],
  palette: { mango: '#FFDC70', tartan: '#B3211A', meadow: '#1F5B33', cream: '#FFFBEF', navy: '#1E2F5C' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T05:23:00Z',
  opening: { kicker: 'They are ripe', sayKick: 'Room on the blanket at', prompt: 'Shake the branch', label: 'Invitation: a picnic' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'We pack the basket in', events: 'On the blanket', venue: 'Under which tree', info: 'In your bag', rsvp: 'Shall we pack for you?' },
  demo: {
    cover: { partnerA: 'Mango Tree Picnic', subtitle: 'one blanket, all our friends', heading: 'Sunday, before it gets hot', message: 'The Alphonsos are ripe, the grass is dry and the sea is a short walk away.', date: '2027-04-25', time: '07:30', city: 'Nagaon, Alibaug' },
    invite: { greeting: 'Dear sleepyheads', hosts: 'Mugdha & Kedar Sathe', request: 'want you out of bed early for the', message: 'Two crates of mangoes, four badminton rackets and no plan after eleven. We will be home before the sun gets serious.' },
    events: [['Tea on the grass', '07:30', '08:15', 'Ginger tea from the flask, and a warm bun maska for the drivers.', 'Hat, cotton, easy sandals'], ['Badminton, badly', '08:15', '09:30', 'Doubles, no umpire. Cards on the blanket for everyone else.'], ['The basket opens', '09:30', '11:00', 'Batata vada, chutney sandwiches, dadpe pohe and as many mangoes as you can eat. All vegetarian.']],
    venue: ['Sathe orchard', 'Nagaon, Alibaug, Maharashtra', 'Third mango tree from the well'],
    info: [['essentials', 'Bring', 'A water bottle, a hat and a small towel. Mangoes drip.'], ['weather', 'Heat', 'There is shade all morning. We pack up by eleven.'], ['kids', 'Children', 'The well is covered. A swing hangs on the second tree.'], ['transport', 'Getting here', 'From Mumbai, come on Saturday. The jetty is an hour from here.']],
    rsvp: 'Tell us how many are coming, and if anyone cannot eat nuts.', deadline: '2027-04-21', closing: ['Leave only footprints', 'We carry every wrapper home. The peels go to the cow next door.', 'Mugdha & Kedar']
  }
});
config.demo.gallery = { show: true, title: 'First come, first swing', items: [{ photo: 'asset:mugdha', caption: 'Mugdha, who woke everybody up' }, { photo: 'asset:kedar', caption: 'Kedar, who climbs' }] };
config.assets = {
  mugdha: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  kedar: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man in a denim shirt' }
};
export default config;
