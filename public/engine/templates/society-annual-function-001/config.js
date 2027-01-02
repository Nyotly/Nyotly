import { design } from '../../kit.js';
// Society annual function: a basket on a rope. The guest lets it down floor by floor; every flat it passes switches on and puts something in (own.js). Society and people are invented.
// Artwork: lit balconies, water tank, tall lamp and pav bhaji made by scripts/art/lit/colony.py. No fixed date; sample date Saturday, 18 December 2027.
export const config = design({
  id: 'society-annual-function-001', name: 'Lights in Every Flat', occasion: 'parties', for: ['society-annual-function'], titleSuffix: 'Society annual function invitation',
  words: { name: 'Name of the function or society', sub: 'Line below (e.g. your society’s name)', date: 'Function date', time: 'Function starts at' },
  card: { opens: 'Let the basket down', style: 'Playful', palette: 'dark',
    summary: 'A housing society invitation: a basket on a rope, the way vegetables have always come up. Your guest lets it down floor by floor, and every flat it passes switches on and puts something in.',
    features: ['A basket to let down', 'Four doorbells to ring', 'Your words on a notice in the lift', 'Days on the water tank', 'A tall lamp, a quiz, a garland and pav bhaji', 'Photos through the peephole', 'A dog on his evening round', 'Switches for your notes', 'The guest’s name engraved on a steel plate', 'A lift with one neighbour too many'] },
  fonts: ['Bagel Fat One', 'Hind:wght@400;500;600;700'],
  palette: { night: '#123A86', sky: '#EAF2FF', bulb: '#FFC21F', coral: '#E4603A', white: '#FFFFFF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T10:06:00Z',
  opening: { kicker: 'Is everybody home?', sayKick: 'The whole building invites you to', prompt: 'Let the rope down', label: 'Invitation: society annual function' },
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Stage lights in', events: 'Tonight in the courtyard', venue: 'Come downstairs', info: 'For all residents', rsvp: 'How many from your flat?', closing: 'See you downstairs' },
  demo: {
    cover: { partnerA: 'Courtyard Night', subtitle: 'Annual function of Nilgiri Court', heading: 'A, B and C wing, all floors', message: 'One stage, ninety-six flats and a great deal of hidden talent. Take the lift down and bring your own cushion.', date: '2027-12-18', time: '18:00', city: 'Thane, Maharashtra' },
    invite: { greeting: 'Dear residents and families', hosts: 'The Managing Committee & cultural team', request: 'invite you, your children and your parents to', message: 'Rehearsals have been going on in the clubhouse, the car park and somebody’s kitchen. Come and see what your neighbours have been up to.' },
    events: [['Lamp & welcome', '18:00', '18:20', 'Our oldest and youngest residents light the lamp together.'], ['On our stage', '18:20', '20:00', 'Children’s dances, the C wing band, a short play and the famous uncles’ quiz.', 'Bright and festive'], ['Thank you round', '20:00', '20:20', 'Prizes for the garden team, and a big hand for our security and housekeeping staff.'], ['Dinner together', '20:20', '22:00', 'Pav bhaji, pulao, jalebi and long tables in the driveway.']],
    venue: ['Nilgiri Court courtyard', 'Ghodbunder Road, Thane, Maharashtra', 'Between B and C wing'],
    info: [['parking', 'Move your car', 'Please empty the courtyard bays by 2 PM. Use basement 2.'], ['kids', 'Performers', 'Report to the clubhouse by 5:15 PM, dressed and fed.'], ['diet', 'Food', 'All vegetarian. A Jain counter is near the lift lobby.'], ['clock', 'Sound off at ten', 'Loudspeakers stop at 10 PM. Babies and exams come first.']],
    rsvp: 'One reply from each flat is enough. It helps us count the dinner plates.', deadline: '2027-12-12', closing: ['See you downstairs', 'We share a gate, a lift and a water tank. One evening a year, we share a stage too.', 'Your committee']
  }
});
config.demo.gallery = { show: true, title: 'Look who is at the door', items: [{ photo: 'asset:mehta', caption: 'Mrs Mehta, B 304. She has the keys' }, { photo: 'asset:fernandes', caption: 'Mr Fernandes, A 101. Final round, quiz' }] };
config.assets = {
  mehta: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman in a magenta saree' },
  fernandes: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man in a cream shirt' }
};
export default config;
