// The look this design had until 2026-12-30T04:21:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Barbecue: a lime-green kettle grill in a night garden. The guest pulls the lid up; it tips back on its hinge, the coals catch and the
// paneer skewers and corn are ready. Art: scripts/art/d_bbq_party.py.
// Demo date: Saturday 20 March 2027 (free choice), the weekend before Holi (22 March 2027) and after Eid al-Fitr. Bhutta = roasted corn.
export const config = design({
  id: 'bbq-party-001', name: 'Smoke and Lime', occasion: 'parties', for: ['bbq-party'], titleSuffix: 'Barbecue party invitation', single: true,
  words: { name: 'Party name or host', sub: 'Line below the name', date: 'Barbecue date', time: 'Coals lit at' },
  card: { opens: 'Lift the grill lid', style: 'Modern', palette: 'dark',
    summary: 'A barbecue invitation: guests pull open the lid of a lime-green grill, the coals glow, and paneer skewers and corn are already sizzling.',
    features: ['Lift-the-lid opening', 'Original grill, skewers and corn artwork', 'What is on the fire, by time', 'Countdown to the first skewer', 'Garden address with map', 'Vegetarian and allergy notes', 'Guest RSVP'] },
  fonts: ['Passion One:wght@700;900', 'Barlow:wght@400;500;600;700'],
  palette: { charcoal: '#1A1C1A', lime: '#C3E83C', ember: '#FF7A3D', paneer: '#FFDDA0', ash: '#F4F1E6' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'strip', info: 'grid', head: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 460, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 190, dir: -1 }, kicker: 'Something is on the fire', sayKick: 'Come hungry to', prompt: 'Push the lid up', label: 'Invitation: a barbecue party',
    steps: [[60, 'open'], [350, 'fire'], [700, 'smoke']], nameAt: 1500, leaveAt: 5000, bits: { n: 28, cls: 'bqSpark' } },
  music: { mood: 'cheerful' },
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
export default config;
