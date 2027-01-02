// The look this design had until 2026-12-30T11:23:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Showroom Launch: one spotlight and a car under crimson silk. The guest draws the silk off; it catches on the roof, then the lamps come on (own.js). The car is an invented shape, no real
// maker's model. Artwork: original NYOTLY drawings, in own.js. Demo date: Friday 12 March 2027.
export const config = design({
  id: 'showroom-launch-001', name: 'Under the Silk', occasion: 'housewarming', for: ['showroom-launch'], titleSuffix: 'Showroom Launch invitation',
  words: { name: 'Showroom name', sub: 'Line below the name', date: 'Launch date', time: 'Launch time' },
  card: { opens: 'Draw the silk away', style: 'Luxury', palette: 'dark',
    summary: 'A showroom launch invitation: one spotlight, one shape under crimson silk. Your guest takes hold and draws it off; it slides, it catches on the roof, and then the lamps come on.',
    features: ['Silk that moves with the hand', 'A horn, and colours to try', 'Letter behind a rainy windscreen', 'Days on a speedometer', 'A number plate for every hour', 'Photos in the driving mirror', 'A night drive to the door', 'Dashboard buttons for your notes', 'A plate with the guest’s name', 'A car wash, done properly'] },
  fonts: ['Tenor Sans', 'Jost:wght@400;500;600;700'], palette: ['#151012', '#A3142B', '#F3C9B8', '#DDD6D5'],
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T03:40:00Z',
  opening: { kicker: 'One evening, one unveiling', sayKick: 'You are invited as', prompt: 'Draw the silk to the right', label: 'Invitation: Showroom Launch' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The evening begins in', events: 'The evening', venue: 'The showroom', rsvp: 'Reserve your preview' },
  demo: {
    cover: { partnerA: 'Vrinda Motors', subtitle: 'opens its new showroom', heading: 'Showroom Launch', message: 'One evening before the doors open to the city, we would like you to see it first.', date: '2027-03-12', time: '18:30', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: '', greeting: 'Dear customers and partners', hosts: 'Hetal & Dhruv Parikh, Vrinda Motors', request: 'invite you to the launch of our new showroom', message: 'Six cars on the floor, a quiet lounge, and a service bay you can look into. Our team will give each guest unhurried time.' },
    events: [['Arrival & lounge', '18:30', '19:15', 'Kesar lemonade, small plates and a first walk around the floor.', 'Smart evening wear'], ['The unveiling', '19:15', '19:45', 'The ribbon is cut and the silk comes off the centre car.'], ['Private previews', '19:45', '21:30', 'Fifteen-minute slots with one of our advisers. Choose yours in your reply.']],
    venue: ['Vrinda Motors', 'SG Highway, Ahmedabad, Gujarat', 'Glass front with the red doors'],
    info: [['parking', 'Valet', 'Hand over your keys at the main porch.'], ['clock', 'Preview slots', 'Write the time you prefer in your reply.'], ['food', 'Dinner', 'Vegetarian and Jain counters, open until 9:30 PM.'], ['camera', 'Photographs', 'Welcome after the unveiling.']],
    rsvp: 'Tell us how many are coming and which preview time suits you.', deadline: '2027-03-06', closing: ['The spotlight is on', 'Thank you for driving with us this far. We look forward to welcoming you.', 'Team Vrinda']
  }
});
config.demo.gallery = { show: true, title: 'In the driving mirror', items: [{ photo: 'asset:dhruv', caption: 'Dhruv, who chose the red' }, { photo: 'asset:hetal', caption: 'Hetal, who chose everything else' }] };
config.assets = {
  dhruv: { src: '/assets/nyotly-birthday/04-adults/man-maroon-suit-b.webp', alt: 'A sample photograph of a man in a maroon suit' },
  hetal: { src: '/assets/nyotly-birthday/04-adults/woman-gold-lace-b.webp', alt: 'A sample photograph of a woman smiling' }
};
export default config;
