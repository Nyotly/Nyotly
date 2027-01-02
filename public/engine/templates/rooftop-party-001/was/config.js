// The look this design had until 2026-12-30T11:38:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Rooftop party: a city terrace at blue hour with the black water tank. One end of the bulb wire is loose; the guest carries it across to the far pole and the bulbs come on (own.js).
// Artwork: original NYOTLY drawings, in own.js. Demo date: Saturday 23 January 2027 (free choice, before Ramzan).
export const config = design({
  id: 'rooftop-party-001', name: 'Blue Hour', occasion: 'parties', for: ['rooftop-party'], titleSuffix: 'Rooftop party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Party date', time: 'Start time' },
  card: { opens: 'Carry the bulbs across', style: 'Modern', palette: 'dark',
    summary: 'A rooftop party invitation: a terrace at blue hour with one end of the bulb wire loose. Your guest carries it across to the far pole, hooks it on and the bulbs light up.',
    features: ['Bulbs to hang by hand', 'Neighbours to wave to', 'Letter let down in a basket', 'Days as water in the tank', 'A charpai for every hour', 'Photos behind window shutters', 'A pigeon that knows the way', 'Cold bottles on ice for your notes', 'The guest’s name in neon', 'A speaker to turn down for the neighbours'] },
  fonts: ['Unbounded:wght@600;700;800', 'Albert Sans:wght@400;500;600;700'],
  palette: { midnight: '#12143F', indigo: '#2C318F', violet: '#5F4CB4', amber: '#FFC25C', tangerine: '#FF8A3D' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T03:40:00Z',
  opening: { kicker: 'The terrace is open', sayKick: 'Come upstairs for', prompt: 'Hang the bulbs up', label: 'Invitation: a rooftop party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Bulbs on in', events: 'From sunset', venue: 'Which terrace', info: 'Before you climb', rsvp: 'Are you coming up?' },
  demo: {
    cover: { partnerA: 'Blue Hour', subtitle: 'one terrace, one long evening', heading: 'Rhea and Kunal are on the roof', message: 'The sky does something good at half past six. We have the bulbs, the speaker and a charpai with your name on it.', date: '2027-01-23', time: '18:00', city: 'Bandra West, Mumbai' },
    invite: { greeting: 'Hello from the seventh floor', hosts: 'Rhea Fernandes & Kunal Bhatia', request: 'would like you on their terrace for', message: 'Friends, neighbours and the friend you always bring along are all welcome.' },
    events: [['Sky watching', '18:00', '19:00', 'Cold drinks and salted peanuts by the parapet while the light goes.'], ['Bulbs on', '19:00', '20:30', 'Pav bhaji off the big tawa, paneer rolls and prawn koliwada.', 'Something you can sit on the floor in'], ['Low volume, long talk', '20:30', '23:00', 'The speaker goes down at ten for the neighbours. The chai does not.']],
    venue: ['Terrace, Sea Breeze Building', 'Off Hill Road, Bandra West, Mumbai', 'The building with the blue gate'],
    info: [['accessible', 'Lift', 'Up to the 7th floor, then twelve steps with a rail.'], ['weather', 'Bring a layer', 'It gets windy after eight. We have a few shawls.'], ['parking', 'Parking', 'None in the lane. An auto or a cab is easier.'], ['kids', 'Children', 'Welcome, with a grown-up near the parapet.']],
    rsvp: 'Tell us how many are coming so we can borrow enough cushions.', deadline: '2027-01-19', closing: ['See you above the traffic', 'Come before half past six if you can. The best part is free and lasts twenty minutes.', 'Rhea & Kunal']
  }
});
config.demo.gallery = { show: true, title: 'Across the lane', items: [{ photo: 'asset:rhea', caption: 'Rhea, who carried the ice up' }, { photo: 'asset:kunal', caption: 'Kunal, who carried the speaker' }] };
config.assets = {
  rhea: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  kunal: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man in a denim shirt' }
};
export default config;
