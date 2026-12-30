import { design } from '../../kit.js';
// Weekend get-together: a shut umbrella in the monsoon. The guest pushes the slider up; it opens and the name stands dry underneath (own.js). Hosts are invented.
// Artwork: lit umbrella, chai and bhaji made by scripts/art/lit/reel.py, with the owner's painted window. No fixed date in the year. Demo: Saturday, 17 July 2027 (monsoon).
export const config = design({
  id: 'get-together-001', name: 'Rain, Chai, Come Over', occasion: 'parties', for: ['get-together'], titleSuffix: 'Get-together invitation',
  words: { name: 'Name of the get-together', sub: 'Line below (e.g. at Mrunal and Sahil\'s place)', date: 'Date', time: 'Come any time after' },
  card: { opens: 'Open the umbrella', style: 'Playful', palette: 'light',
    summary: 'A weekend get-together invitation: rain, and a shut umbrella. Your guest pushes the slider up, the umbrella opens with a snap, and the name stands dry underneath.',
    features: ['An umbrella to open', 'A window seat with rain outside', 'Chai and hot bhaji on the sill', 'Days in a puddle to step in', 'Carrom, glasses and a big bowl', 'Photos behind a wet pane', 'Yellow boots up the lane', 'Banana leaves for your notes', 'A doormat with the guest’s name', 'One last glass of chai'] },
  fonts: ['Chewy', 'Figtree:wght@400;500;600;700'],
  palette: { forest: '#14463A', leaf: '#3F8F62', ginger: '#E07A2B', mist: '#E8F1E7', chilli: '#B5492C' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'It is raining outside', sayKick: 'The kettle is on', prompt: 'Push the umbrella open', label: 'Invitation: weekend get-together' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Water goes on the stove in', events: 'No plan, but roughly', venue: 'Up the wet lane', info: 'Small things', rsvp: 'How many cups?' },
  demo: {
    cover: { partnerA: 'Rain, Chai & All of Us', subtitle: 'at Mrunal and Sahil\'s place', heading: 'A weekend get-together', message: 'No reason at all. It has been raining for a week and we have made too much batter.', date: '2027-07-17', time: '16:30', city: 'Chiplun, Maharashtra' },
    invite: { greeting: 'Dear friends', hosts: 'Mrunal & Sahil Sawant (demo)', request: 'would like you on the verandah for', message: 'Bring an umbrella, a story and an appetite. Leave the office laptop where it is.' },
    events: [['Chai and kanda bhaji', '16:30', '18:00', 'Ginger chai by the kettle. Onion, potato and green chilli bhaji till the batter ends.'], ['Cards, carrom, chatter', '18:00', '20:00', 'On the verandah if the wind is kind, in the hall if it is not.', 'Clothes that can get wet'], ['Something hot for dinner', '20:00', '22:00', 'Pithla bhakri, dal khichdi, and roasted corn for whoever is still here.']],
    venue: ['Sawant house, green gate (demo)', 'Chiplun, Ratnagiri, Maharashtra', 'Second lane after the old banyan'],
    info: [['parking', 'Cars', 'Leave them at the temple ground. The lane is all mud.'], ['weather', 'If it pours', 'We have towels and slippers. On a red alert, stay home. We will pick a new date.'], ['kids', 'Children', 'Paper boats with a grown-up beside them. Send spare clothes.'], ['diet', 'Food', 'All vegetarian. Tell us if you skip onion.']],
    rsvp: 'Just a number is enough, so we buy the right amount of milk.', deadline: '2027-07-15', closing: ['Wipe your feet, come in', 'The door is open from half past four.', 'Mrunal & Sahil']
  }
});
config.demo.gallery = { show: true, title: 'Already at the window', items: [{ photo: 'asset:mrunal', caption: 'Mrunal, ginger, two spoons, no measuring' }, { photo: 'asset:sahil', caption: 'Sahil, on onions since three o’clock' }] };
config.assets = {
  mrunal: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  sahil: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
