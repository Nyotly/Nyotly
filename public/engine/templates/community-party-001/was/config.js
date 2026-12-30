// The look this design had until 2026-12-30T11:38:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Community party: two tables in a lane with a gap between them. The guest pushes one across; a cloth runs over both, the dishes land and the flags go up (own.js). The lane and its families are invented.
// Artwork: lit houses, stools, stones and dishes made by scripts/art/lit. Demo date: Saturday, 20 November 2027 (free choice, dry season in Goa).
export const config = design({
  id: 'community-party-001', name: 'Bunting Lane', occasion: 'parties', for: ['community-party'], titleSuffix: 'Community party invitation', single: true,
  words: { name: 'Party or lane name', sub: 'Line below the name', date: 'Party date', time: 'Starts at' },
  card: { opens: 'Push the tables together', style: 'Playful', palette: 'festive',
    summary: 'A community party invitation: two tables in a lane with a gap between them. Your guest pushes one across, a cloth runs over both, eleven kitchens put something down and the flags go up.',
    features: ['Two tables to push together', 'Four houses to knock at', 'Your words under a line of flags', 'Days in a hopscotch square', 'Stools, seven stones and one long dinner', 'Photos behind blue shutters', 'A sack race to the corner house', 'Pots with lids for your notes', 'A hand-painted house tile with the guest’s name', 'A broom for the last one out'] },
  fonts: ['Bungee', 'Figtree:wght@400;500;600;700;800'],
  palette: { sun: '#FFC928', cobalt: '#2B3FA8', red: '#C22A35', green: '#1F7540', lime: '#FFFBEC' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T08:11:00Z',
  opening: { kicker: 'The whole lane is coming', sayKick: 'Bring a chair to the', prompt: 'Push the table across', label: 'Invitation: a community party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'We close the lane in', events: 'The evening', venue: 'Which lane', info: 'House to house', rsvp: 'Is your house coming?' },
  demo: {
    cover: { partnerA: 'Lane Four Party', subtitle: 'every house, one long table', heading: 'Neighbours, come out', message: 'No cars, no speeches. Forty chairs, eleven kitchens and one very long tablecloth.', date: '2027-11-20', time: '17:00', city: 'Altinho, Panaji' },
    invite: { greeting: 'Dear neighbours, old and new', hosts: 'The Lane Four families', request: 'are pulling their tables together for the', message: 'If you moved in last week, this is the easiest way to learn all our names. If you have lived here forty years, please bring the stories.' },
    events: [['Tables out, bunting up', '17:00', '18:00', 'Bring one chair per person. Children are in charge of the bunting.'], ['Games in the lane', '18:00', '19:30', 'Lagori, a sack race, and carrom under the street lamp.', 'Shoes you can run in'], ['One long dinner', '19:30', '21:30', 'Every house brings one dish. Vegetarian dishes have their own end of the table.'], ['Music, then sweeping', '21:30', '22:00', 'Two guitars and a dholak. We finish at ten and clean up together.']],
    venue: ['Lane Four', 'Altinho, Panaji, Goa', 'Start at the blue house on the corner'],
    info: [['food', 'One dish', 'Enough for eight. Write what is in it on a card.'], ['parking', 'Cars', 'Please move them by four. The school ground is open.'], ['weather', 'If it rains', 'We shift to the hall next to the bakery.'], ['essentials', 'Less rubbish', 'Bring your own plate and glass.']],
    rsvp: 'One reply for each house is enough. Tell us how many chairs.', deadline: '2027-11-14', closing: ['See you outside', 'Just follow the flags.', 'Ninette, Suresh & Farida, for Lane Four']
  }
});
config.demo.gallery = { show: true, title: 'Across the lane', items: [{ photo: 'asset:ninette', caption: 'Ninette, blue house, fries everything' }, { photo: 'asset:suresh', caption: 'Suresh, yellow house, owns the speakers' }] };
config.assets = {
  ninette: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' },
  suresh: { src: '/assets/nyotly-birthday/04-adults/man-maroon-suit-b.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
