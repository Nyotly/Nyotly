import { design } from '../../kit.js';
// Barbecue: a lime-green kettle grill at dusk with coals that are only half awake. The guest waves the cane fan; the coals go orange, sparks go up and the skewers begin to spit (own.js).
// Bhutta = roasted corn. Artwork: original NYOTLY drawings, in own.js. Demo date: Saturday 20 March 2027 (free choice), the weekend before Holi (22 March 2027) and after Eid al-Fitr.
export const config = design({
  id: 'bbq-party-001', name: 'Smoke and Lime', occasion: 'parties', for: ['bbq-party'], titleSuffix: 'Barbecue party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Barbecue date', time: 'Coals lit at' },
  card: { opens: 'Fan the coals', style: 'Playful', palette: 'dark',
    summary: 'A barbecue invitation: a lime-green grill at dusk and coals that have not made up their mind. Your guest waves the cane fan, the grey goes orange, sparks go up and the skewers begin to spit.',
    features: ['Coals to fan awake', 'Skewers to turn', 'Letter branded into a board', 'Days on the lid thermometer', 'Sauce on a plate for every hour', 'Photos behind the smoke', 'A dog who has the corn', 'Limes to squeeze for your notes', 'A flag in a bun with the guest’s name', 'One more log on the fire'] },
  fonts: ['Passion One:wght@700;900', 'Barlow:wght@400;500;600;700'],
  palette: { charcoal: '#1A1C1A', lime: '#C3E83C', ember: '#FF7A3D', paneer: '#FFDDA0', ash: '#F4F1E6' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Something is on the fire', sayKick: 'Come hungry to', prompt: 'Wave the fan', label: 'Invitation: a barbecue party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'First skewer in', events: 'On the grill', venue: 'Follow the smoke', info: 'Tongs and rules', rsvp: 'How hungry are you?' },
  demo: {
    cover: { partnerA: 'Smoke and Lime', subtitle: 'a backyard barbecue with the Gills', heading: 'The coals go on at six', message: 'Paneer is in the marinade, the bhutta is on the counter and the chairs do not match.', date: '2027-03-20', time: '18:00', city: 'Sector 8, Chandigarh' },
    invite: { greeting: 'Dear hungry people', hosts: 'Harleen & Jobanjeet Gill (demo)', request: 'are lighting the big green grill for', message: 'One last cool evening before the heat arrives. Come in old jeans, stand near the fire and eat with your hands.' },
    events: [['Coals and coolers', '18:00', '19:00', 'Kanji, shikanji and masala peanuts while the fire settles.', 'Cotton, nothing precious'], ['Skewers, first round', '19:00', '20:30', 'Paneer tikka, soya chaap, mushrooms and bhutta with lime and masala.'], ['Second round and sweet', '20:30', '22:00', 'Hot kulchas off the grill, grilled pineapple and kulfi.']],
    venue: ['The Gill backyard (demo)', 'Sector 8, Chandigarh', 'Side gate on the garden lane (demo)'],
    info: [['food', 'Vegetarian first', 'The green grill is only vegetarian. Chicken has its own grill and tongs.'], ['medical', 'Allergies', 'Marinades have curd and mustard. Tell us before.'], ['kids', 'Children', 'The fire has a rope around it. Badminton is on the lawn.'], ['weather', 'Evening air', 'It cools down after nine. Bring one layer.']],
    rsvp: 'Tell us how many are coming. We plan five skewers each.', deadline: '2027-03-17', closing: ['Bring your appetite', 'We have the charcoal, the limes and too much chutney.', 'Harleen & Jobanjeet']
  }
});
config.demo.gallery = { show: true, title: 'Seen through the smoke', items: [{ photo: 'asset:harleen', caption: 'Harleen, guarding the chutney' }, { photo: 'asset:joban', caption: 'Joban, who says it is not burnt' }] };
config.assets = {
  harleen: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  joban: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
