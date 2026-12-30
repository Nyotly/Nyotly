import { design } from '../../kit.js';
// Cultural fest: a cloth puppet lies in a heap on the stage. The guest lifts the strings, he stands up, shakes himself and dances (own.js). Our own puppets; no deity and no one tradition's mask.
// Artwork: lit puppets, horse dancer, printing block and dhol made by scripts/art/lit/mela.py. No fixed date in the year; sample date Saturday, 27 November 2027.
export const config = design({
  id: 'cultural-fest-001', name: 'Block Print Poster', occasion: 'education', for: ['cultural-fest'], titleSuffix: 'Cultural fest invitation',
  words: { name: 'Fest or school name', sub: 'Line below (e.g. school name)', date: 'Fest date', time: 'Gates open' },
  card: { opens: 'Lift the puppet by his strings', style: 'Heritage', palette: 'festive',
    summary: 'A school cultural fest invitation: a cloth puppet lies in a heap on the stage. Your guest lifts the strings, he stands up, shakes himself, and dances.',
    features: ['A puppet to lift', 'A whole troupe on a small stage', 'Your words in a painted scroll border', 'Days on a dancer’s water pot', 'A printing block, a spinning skirt, an open tap and a dhol', 'Photos in mirror work', 'A horse dancer to the school gate', 'Palm fans for your notes', 'The guest’s name in printed letters', 'A drum circle to join'] },
  fonts: ['Rozha One', 'Hind:wght@400;500;600;700'],
  palette: { turmeric: '#FFC93C', indigo: '#23256B', madder: '#A31A28', pink: '#F0467E', leaf: '#157A5A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T09:26:00Z',
  opening: { kicker: 'He is only resting', sayKick: 'Our school celebrates', prompt: 'Lift the strings', label: 'Invitation: school cultural fest' },
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The dhol begins in', events: 'On stage and on the lawn', venue: 'Find us here', info: 'Before you come', rsvp: 'Is your family coming?' },
  demo: {
    cover: { partnerA: 'Rangdhara 2027', subtitle: 'Mango Grove School, Bhubaneswar', heading: 'The school cultural fest', message: 'Fourteen dances, one street play, and a great deal of dhol. All by our students.', date: '2027-11-27', time: '15:00', city: 'Bhubaneswar, Odisha' },
    invite: { greeting: 'Dear parents and grandparents', hosts: 'Itishree Mohapatra, Principal, and the arts teachers', request: 'invite you to an afternoon of dance, music, theatre and craft', message: 'Each class has learnt an art form from one part of India. They have sewn, painted and rehearsed since July.' },
    events: [['Craft lane opens', '15:00', '18:00', 'Pattachitra painting, clay work and block printing. Try your hand at each table.'], ['Dances of India', '16:00', '17:15', 'Odissi, Ghoomar, Bihu and Koli by Classes 3 to 9.', 'Something handloom, if you like'], ['Street play', '17:30', '18:00', 'Class 10 performs “Who Left the Tap Open?” in the courtyard.'], ['Dhol circle', '18:15', '19:00', 'The school percussion group plays. Everyone may join the last round.']],
    venue: ['Mango Grove School', 'Patia, Bhubaneswar, Odisha', 'Main stage behind the library block'],
    info: [['clock', 'Performers', 'Drop your child at the green room by 1:30 PM.'], ['food', 'Food stalls', 'Dahi bara, chaat, idli and lemonade, run by Class 11.'], ['camera', 'Photos', 'Please take them from your seat and not from the aisle.'], ['kids', 'Small guests', 'Little brothers and sisters get their own painting wall.']],
    rsvp: 'Tell us how many are coming, so there is a chair for every grandparent.', deadline: '2027-11-20', closing: ['Come in your brightest', 'The children have been humming these songs for months. Now you will hear them properly.', 'Mango Grove School']
  }
});
config.demo.gallery = { show: true, title: 'In the green room', items: [{ photo: 'asset:ghoomar', caption: 'Class 5, Ghoomar, will not sit down' }, { photo: 'asset:natak', caption: 'Class 10, plays the tap' }] };
config.assets = {
  ghoomar: { src: '/assets/nyotly-birthday/02-children/girl-yellow-flower-crown-d.webp', alt: 'A sample photograph of a girl in a flower crown' },
  natak: { src: '/assets/nyotly-birthday/02-children/boy-suspenders-laughing-a.webp', alt: 'A sample photograph of a boy laughing' }
};
export default config;
