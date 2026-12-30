import { design } from '../../kit.js';
// Wedding anniversary: a rough grey plank. The guest pushes a wood plane along it three times, the shavings curl away, and there are two woods in one heart (own.js). Works for any number of years.
// Artwork: lit twisted trees in four seasons, plane, planks, birdhouse and hill train made by scripts/art/lit/kaath.py. Sample date Saturday, 22 January 2028.
export const config = design({
  id: 'wedding-anniversary-001', name: 'Grown Together', occasion: 'anniversary', for: ['wedding-anniversary'], titleSuffix: 'Wedding anniversary invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Celebration date', time: 'Start time' },
  card: { opens: 'Plane the plank', style: 'Luxury', palette: 'light',
    summary: 'A wedding anniversary invitation for any number of years: a rough grey plank and a wood plane. Your guest pushes it along three times, the shavings curl away, and there are two woods in one heart.',
    features: ['A plank to plane smooth', 'Two trees and four seasons', 'Your words framed in wood inlay', 'Days on a slice of trunk', 'Plum cake, a sapling and supper by the fire', 'Photos under wooden blocks', 'The blue hill train', 'Birdhouses for your notes', 'The guest’s name in letter tiles', 'Two rocking chairs to bring into step'] },
  fonts: ['Gloock', 'Nunito Sans:wght@400;600;700'],
  palette: { maple: '#F0DDBB', walnut: '#4A2817', moss: '#55632C', amber: '#C98A2E', cherry: '#8C3A1C' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T10:37:00Z',
  opening: { kicker: 'There is something in the wood', sayKick: 'Still growing together', prompt: 'Push the plane along', label: 'Invitation: a wedding anniversary' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the next ring', events: 'An afternoon outdoors', venue: 'Under these trees', info: 'Before you come', rsvp: 'Will you sit with us?' },
  demo: {
    cover: { partnerA: 'Shalini', partnerB: 'Varun', subtitle: 'are celebrating twelve years', heading: 'Our wedding anniversary', message: 'Twelve monsoons, two cities, one very old dog. Come and spend an afternoon with us in the hills.', date: '2028-01-22', time: '15:30', city: 'Coonoor, Tamil Nadu' },
    invite: { greeting: 'Dear family and friends', hosts: 'With our children, Ved and Tara', request: 'we invite you to the anniversary of', message: 'Many of you danced at our wedding. Some of you have joined our lives since. We would love to have you all at one long table.', connector: '&' },
    events: [['Tea on the lawn', '15:30', '16:45', 'Nilgiri tea, plum cake and banana fritters. Children can hunt for pine cones.', 'Warm, easy clothes'], ['We plant a tree', '17:00', '17:30', 'A young shola tree goes in beside the gate. Everyone adds a handful of soil.'], ['Supper by the fire', '18:30', '21:30', 'Soup, stew and appam, old songs and older photos.']],
    venue: ['Fernhollow Estate', 'Coonoor, Nilgiris, Tamil Nadu', 'Green gate past the tea factory'],
    info: [['weather', 'It gets cold', 'Evenings are near 10 degrees. Bring a shawl or a jacket.'], ['stay', 'Staying the night', 'We have held rooms nearby. Tell us in your reply and we will write to you.'], ['gift', 'No gifts, please', 'If you like, bring a sapling or a story we have forgotten.'], ['transport', 'Getting here', 'A car leaves Coonoor station at 2:45 PM.']],
    rsvp: 'We are laying one long table, so please tell us how many you are.', deadline: '2028-01-10', closing: ['Come and grow old with us', 'Thank you for the rain, the shade and the company of these years.', 'Shalini & Varun']
  }
});
config.demo.gallery = { show: true, title: 'Turn the blocks', items: [{ photo: 'asset:lawn', caption: 'The lawn, the year of the big rain' }, { photo: 'asset:gate', caption: 'By the gate, before the dog ran off' }] };
config.assets = {
  lawn: { src: '/assets/nyotly-birthday/05-couples/couple-forties-maroon-c.webp', alt: 'A sample photograph of a couple smiling' },
  gate: { src: '/assets/nyotly-birthday/05-couples/couple-forties-pink-saree-a.webp', alt: 'A sample photograph of a couple laughing' }
};
export default config;
