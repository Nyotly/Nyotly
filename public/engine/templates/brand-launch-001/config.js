import { design } from '../../kit.js';
// Brand launch: the new sign has gone up crooked. The guest turns it by hand until the bubble in the spirit level sits between the lines (own.js). The brand is invented; its mark is a round and a
// square block. Artwork: lit pieces made by scripts/art/lit/takhta.py. Demo date: Thursday 10 June 2027.
export const config = design({
  id: 'brand-launch-001', name: 'Four Pieces', occasion: 'corporate', for: ['brand-launch'], titleSuffix: 'Brand launch invitation',
  words: { name: 'Brand, event or company name', sub: 'Line below the name', date: 'Launch date', time: 'Doors open at' },
  card: { opens: 'Straighten the new sign', style: 'Modern', palette: 'light',
    summary: 'A brand launch invitation: the new sign has gone up crooked. Your guest turns it by hand until the bubble in the spirit level sits between the lines, and then it is straight for good.',
    features: ['A crooked sign to straighten', 'Four blocks that build furniture', 'Letter in a flat pack box', 'Days on the end of a tape', 'Stool, screwdriver and vada pav', 'Photos that go from round to square', 'A wooden train to the door', 'Screws to tighten for your notes', 'A plank with the guest’s name burnt in', 'An umbrella for June'] },
  fonts: ['Jost:wght@400;600;700', 'Work Sans:wght@400;600;700'],
  palette: { paper: '#F6F5F0', red: '#E0301E', blue: '#1646C8', yellow: '#FFC21A', ink: '#16161A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T05:46:00Z',
  opening: { kicker: 'That is not straight', sayKick: 'Say hello to', prompt: 'Straighten the sign', label: 'Invitation: brand launch' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'Round, then square', items: [{ photo: 'asset:zenobia', caption: 'Zenobia, who says round' }, { photo: 'asset:nikhil', caption: 'Nikhil, who says square' }] };
config.assets = {
  zenobia: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  nikhil: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man in a denim shirt' }
};
export default config;
