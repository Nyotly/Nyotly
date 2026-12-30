import { design } from '../../kit.js';
// Parents' Day: a small shoe with its lace undone. The guest pulls the loop out to the side and the bow is tied, the way somebody ties it every morning (own.js). School and people are invented; children are drawn.
// Artwork: lit shoe, bag, bottle and painted hands made by scripts/art/lit/joota.py. No fixed school date; the demo uses Sunday, 25 July 2027.
export const config = design({
  id: 'parents-day-001', name: 'Big Hands, Small Hands', occasion: 'education', for: ['parents-day'], titleSuffix: 'Parents’ Day invitation',
  words: { name: 'School or class name', sub: 'Line below (e.g. Parents’ Day)', date: 'Parents’ Day date', time: 'Starts at' },
  card: { opens: 'Tie the lace', style: 'Playful', palette: 'light',
    summary: 'A Parents’ Day invitation: a small shoe with its lace undone. Your guest pulls the loop out, the bow is tied, the shoe stamps its foot and the name appears.',
    features: ['A lace to tie', 'A wall of big and small hands', 'A woven paper letter', 'Days on a school bag', 'Songs, paint and lemon-and-spoon', 'Photos with washi strips', 'Two people hand in hand on the way', 'Painted hands for your notes', 'A bottle labelled with the guest’s name', 'A high five to finish'] },
  fonts: ['Grandstander:wght@600;700;800', 'Lexend:wght@400;500;600;700'],
  palette: { paper: '#FFFFFF', coral: '#F2543D', blue: '#2B62D9', yellow: '#FFB800', pink: '#E83E8C', leaf: '#23A25A' }, coverWide: 'wide.svg',
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Amma, my lace is open', sayKick: 'For the hands that raise us', prompt: 'Pull the loop to tie it', label: 'Invitation: Parents’ Day at school' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Not long now', events: 'What we have planned', venue: 'Where to find us', info: 'Come ready', rsvp: 'Who is coming with you?' },
  demo: {
    cover: { partnerA: 'Little Mango School', subtitle: 'Parents’ Day', heading: 'Nursery to Class 2', message: 'The children have painted, practised and kept many secrets. Please come and see.', date: '2027-07-25', time: '10:00', city: 'Kochi, Kerala' },
    invite: { greeting: 'Dear Amma, Achan and family', hosts: 'The children and teachers (demo)', request: 'invite you to spend Parents’ Day at', message: 'This is a day for whoever ties the shoelaces, packs the lunch and waits at the gate: parents, guardians, and the aunt who always comes. Come as you are, and be ready to get paint on your hands.' },
    events: [['Songs from every class', '10:00', '10:45', 'Short songs in Malayalam, Hindi and English, and one surprise.'], ['The big hand-print wall', '10:45', '11:45', 'You print one hand, your child prints one beside it. We keep the wall all year.', 'Clothes that can take paint'], ['Games & snack table', '11:45', '12:30', 'Three-legged race, lemon and spoon, then upma, banana and lime juice.']],
    venue: ['Little Mango School (demo)', 'Panampilly Nagar, Kochi, Kerala', 'Blue gate opposite the children’s park (demo)'],
    info: [['dress', 'Wear', 'Easy clothes. The paint is safe for skin and washes out with soap.'], ['weather', 'Rain plan', 'It is monsoon. Everything is under a roof.'], ['camera', 'Photos', 'Take many of your child. Ask before you post others.'], ['kids', 'Little ones', 'Brothers and sisters are welcome too.']],
    rsvp: 'Tell us how many hands to mix paint for.', deadline: '2027-07-21', closing: ['Thank you for holding our hands', 'We are keeping two seats and one clean wall for you.', 'The children of Little Mango School']
  }
});
config.demo.gallery = { show: true, title: 'The two of us', items: [{ photo: 'asset:maa', caption: 'Same song every morning' }, { photo: 'asset:bhai', caption: 'And the one who always comes along' }] };
config.assets = {
  maa: { src: '/assets/nyotly-birthday/32-family-moments/family-mother-hug.webp', alt: 'A sample photograph of a mother hugging her daughter' },
  bhai: { src: '/assets/nyotly-birthday/32-family-moments/family-siblings-hug.webp', alt: 'A sample photograph of a brother and sister laughing' }
};
export default config;
