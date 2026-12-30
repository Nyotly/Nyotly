import { design } from '../../kit.js';
// Winter camp in the hills: one marshmallow on a stick and a bonfire. The guest holds it over the fire until it goes golden, and the campers come running (own.js). Camp and people are invented.
// Artwork: lit deodars, camp house, snowman, mittens and campers made by scripts/art/lit/himachal.py. No fixed date; the sample runs Monday 27 to Thursday 30 December 2027.
export const config = design({
  id: 'winter-camp-001', name: 'Snow Globe Camp', occasion: 'education', for: ['winter-camp'], titleSuffix: 'Winter camp invitation',
  words: { name: 'Camp name', sub: 'Line below (e.g. ages and days)', date: 'First day', time: 'Reporting time' },
  card: { opens: 'Toast a marshmallow', style: 'Playful', palette: 'light',
    summary: 'A winter camp invitation: one marshmallow on a stick and a bonfire in the snow. Your guest holds it over the fire until it goes golden, and the campers come running.',
    features: ['A marshmallow to toast', 'Snowballs to throw at the camp house', 'Your words framed in knitting', 'Days on a snowman’s belly', 'Soup, animal tracks, a pom-pom and a circle dance', 'Photos in snow globes', 'An auto to the bus point', 'Mittens for your notes', 'The child’s name on a woven tape', 'A glove looking for its owner'] },
  fonts: ['Sansita:wght@700;800', 'Nunito Sans:wght@400;600;700;800'],
  palette: { frost: '#D5EAF8', cranberry: '#A8183C', navy: '#1D3F63', deodar: '#2F6E6A', ember: '#FFB347' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T10:06:00Z',
  opening: { kicker: 'Hold it still', sayKick: 'It is time for', prompt: 'Hold it over the fire', label: 'Invitation: winter camp' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Days until the hills', events: 'Four days up there', venue: 'Where we meet', info: 'Keeping them warm', rsvp: 'Is your child coming?' },
  demo: {
    cover: { partnerA: 'Deodar Winter Camp', subtitle: 'Four days in Chail for ages 10 to 14', heading: 'Winter camp 2027', message: 'Cold noses, hot soup, a bonfire every night, and snow if the sky agrees.', date: '2027-12-27', time: '06:30', city: 'Chandigarh to Chail' },
    invite: { greeting: 'Dear parents', hosts: 'Tenzin Negi and Harpreet Gill, camp leads', request: 'invite your child to four winter days in the hills', message: 'Thirty children stay in a warm stone house among the deodars. Eight adults are with them day and night.' },
    events: { show: true, title: 'Four days up there', layout: 'spotlight', timer: 'none', items: [
      ['First bonfire', '2027-12-27', '18:30', '20:30', 'Tomato soup, rajma chawal, and a round of names and songs.'],
      ['Deodar forest walk', '2027-12-28', '10:00', '13:00', 'Bird calls, animal tracks, and tea from a flask at the top.'],
      ['Wool workshop', '2027-12-29', '15:00', '17:00', 'Everyone knits a small square and makes one pom-pom.'],
      ['Nati night', '2027-12-29', '18:30', '20:30', 'A Himachali folk dance in one big circle, then hot siddu with ghee.']
    ].map(([name, date, start, end, description]) => ({ name, date, start, end, description, venue: 'Deodar Camp House, Chail', style: 'classic', tone: 'auto', dressCode: '' })) },
    venue: ['Bus point, Sector 17', 'Chandigarh', 'Bus leaves 6:45 AM Monday, back by 6 PM Thursday'],
    info: [['dress', 'Layers', 'Two sweaters, one thick jacket, thermals, cap and gloves.'], ['essentials', 'Feet', 'Four pairs of woollen socks and shoes that keep water out.'], ['medical', 'Health', 'A nurse stays with us. Please send medicines in a named pouch.'], ['stay', 'Rooms', 'Heated dormitories, separate for girls and boys, with quilts.']],
    rsvp: 'Thirty places. Reply with your child’s name and age and we will send the form.', deadline: '2027-12-05', closing: ['We will send them back rosy', 'With one pom-pom, a new song, and possibly somebody else’s left glove.', 'The Deodar Camp team']
  }
});
config.demo.gallery = { show: true, title: 'Shake to see', items: [{ photo: 'asset:kabir', caption: 'Kabir, first to find the stream' }, { photo: 'asset:meher', caption: 'Meher, and a camper with no tent' }] };
config.assets = {
  kabir: { src: '/assets/nyotly-birthday/02-children/boy-explorer-d.webp', alt: 'A sample photograph of a boy with binoculars' },
  meher: { src: '/assets/nyotly-birthday/02-children/girl-teddy-hug-a.webp', alt: 'A sample photograph of a girl hugging a teddy' }
};
export default config;
