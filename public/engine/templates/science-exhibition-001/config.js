import { design } from '../../kit.js';
// School science exhibition: a hand dynamo on the lab bench, two wires and a bulb. The guest turns the handle; the needle climbs and the bulb lights (own.js). Artwork: original NYOTLY
// drawings, in own.js. The demo uses Saturday, 27 February 2027, the day before National Science Day (28 February).
export const config = design({
  id: 'science-exhibition-001', name: 'Light the Bulb', occasion: 'education', for: ['science-exhibition'], titleSuffix: 'Science Exhibition invitation',
  words: { name: 'Exhibition or school name', sub: 'Line below (e.g. your school’s name)', date: 'Exhibition date', time: 'Doors open at' },
  card: { opens: 'Turn the dynamo, light the bulb', style: 'Modern', palette: 'dark',
    summary: 'A science exhibition invitation: a hand dynamo, two wires and one bulb. Your guest turns the handle, the needle climbs, and when it is quick enough the bulb comes on.',
    features: ['A dynamo to turn by hand', 'A volcano in four colours', 'Letter in invisible ink', 'Days as an element', 'A beaker for every hour', 'Photos split by a prism', 'A robot on its line', 'Litmus strips for your notes', 'A display board with the guest’s name', 'A lamp that runs on lemons'] },
  fonts: ['Unbounded:wght@600;700;800', 'Sora:wght@400;500;600;700'],
  palette: { navy: '#17307A', cyan: '#35E0F2', magenta: '#FF5FB8', yellow: '#FFD93B', mint: '#6BEF8F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Science exhibition', sayKick: 'Bright ideas at', prompt: 'Turn the handle', label: 'Invitation: school science exhibition' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Doors open in', events: 'What you will see', venue: 'Find the exhibition', info: 'For families', rsvp: 'Are you curious?' },
  demo: {
    cover: { partnerA: 'Spark 2027', subtitle: 'Science Exhibition, Honge Grove School', heading: 'Sixty young scientists', message: 'Forty working models, built by Classes 5 to 10. Please touch, ask and test.', date: '2027-02-27', time: '10:00', city: 'Mysuru, Karnataka' },
    invite: { greeting: 'Dear parents and friends', hosts: 'Shruthi Nanjundaswamy, Head of Science (demo)', request: 'invites you to the school science exhibition', message: 'We hold it on the eve of National Science Day. Each team has two minutes to explain its model to you, and they love difficult questions.' },
    events: [['Exhibition opens', '10:00', '13:00', 'Robots, water filters, a small volcano and a lamp that runs on lemons.'], ['Live experiments', '11:00', '11:40', 'Three safe demonstrations on the lab stage. Children sit in front, behind the safety line.'], ['Prizes and juice', '12:30', '13:00', 'Visitors vote for the best question of the day. The winners are read out in the hall.']],
    venue: ['Honge Grove School, Science Block (demo)', 'Kuvempunagar, Mysuru, Karnataka', 'Ground floor, behind the library (demo)'],
    info: [['kids', 'Little ones', 'Children under eight need an adult with them near the stalls.'], ['clock', 'Best time', 'Ten to eleven is quiet and good for long talks.'], ['camera', 'Photographs', 'Yes, please. Ask the team before you film their model.'], ['parking', 'Parking', 'Use the playground side. Scooters go near Gate 2.']],
    rsvp: 'Tell us how many are coming, so every group gets a student guide.', deadline: '2027-02-22', closing: ['Come with a question', 'If they do not know the answer, they will find out with you.', 'The Spark 2027 teams']
  }
});
config.demo.gallery = { show: true, title: 'Red, green and blue make', items: [{ photo: 'asset:shruthi', caption: 'Shruthi ma’am, who says “try it and see”' }, { photo: 'asset:judge', caption: 'The judge, after the volcano' }] };
config.assets = {
  shruthi: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  judge: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
