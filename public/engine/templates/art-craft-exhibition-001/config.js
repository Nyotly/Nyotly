import { design } from '../../kit.js';
// Art and craft exhibition: a sheet of paper with wet blobs on one half. The guest folds the clean half over and it opens as a butterfly (own.js). School and children are invented.
// Artwork: paintings and splashes drawn in own.js; lit jar, brush and pot made by scripts/art/lit/kapda.py. Demo date: Saturday, 21 August 2027.
export const config = design({
  id: 'art-craft-exhibition-001', name: 'Four Tubes of Paint', occasion: 'education', for: ['art-craft-exhibition'], titleSuffix: 'Art and Craft Exhibition invitation',
  words: { name: 'Exhibition or school name', sub: 'Line below (e.g. your school’s name)', date: 'Exhibition date', time: 'Gallery opens at' },
  card: { opens: 'Fold and press', style: 'Playful', palette: 'light',
    summary: 'A school art and craft exhibition invitation: a sheet of paper with wet paint on one half. Your guest folds the other half over, presses, and it opens as a butterfly.',
    features: ['A paper to fold and press', 'A school wall that still drips', 'An invitation on canvas', 'Days printed with a carved block', 'Paints, a cotton bag and a pot', 'Photos in ice-cream stick frames', 'A snail with painted footprints', 'Splashes for your notes', 'The guest’s name signed on a painting', 'A jar to wash the brush in'] },
  fonts: ['Syne:wght@700;800', 'Figtree:wght@400;500;600;700'],
  palette: { white: '#FFFFFF', red: '#F0413C', blue: '#2B5BE8', yellow: '#FFC61A', green: '#17A673' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Careful, it is wet', sayKick: 'Now on the wall', prompt: 'Fold it over to the left', label: 'Invitation: school art and craft exhibition' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The paint dries in', events: 'In the gallery', venue: 'Where it hangs', info: 'Small notes', rsvp: 'Coming to look?' },
  demo: {
    cover: { partnerA: 'Wet Paint', subtitle: 'Gulmohar Bay School (demo)', heading: 'Art and craft exhibition', message: 'Two hundred pictures, pots and paper birds made by children from Nursery to Class 8.', date: '2027-08-21', time: '10:00', city: 'Panaji, Goa' },
    invite: { greeting: 'Dear families', hosts: 'Lourdes Pinto, art teacher, and 214 artists (demo)', request: 'invite you to our art and craft exhibition', message: 'Every child in school has one work on the wall. Ask your child to be your guide. They know the story behind each colour.' },
    events: [['Gallery opens', '10:00', '13:00', 'Paintings, clay, block prints and a paper garden you can walk through.'], ['Make one with us', '11:00', '12:15', 'Parents and children print a cotton bag together. All colours are provided.', 'Old clothes'], ['Craft table', '10:30', '13:00', 'Cards, pots and bookmarks by the children. The money buys paints for the art room.']],
    venue: ['Gulmohar Bay School, Art Block (demo)', 'Miramar, Panaji, Goa', 'First floor, follow the painted footprints (demo)'],
    info: [['etiquette', 'Look, don’t lean', 'Some of the paint really is wet.'], ['kids', 'Find your artist', 'Works are hung by class. Lists are at the door.'], ['camera', 'Photographs', 'Yes, but without flash, please.'], ['gift', 'Take it home', 'Each child carries their work home after 1 PM.']],
    rsvp: 'Tell us how many are coming, so we can cut enough cotton bags.', deadline: '2027-08-16', closing: ['Mind the wet paint', 'And please ask them about it. That is their favourite part.', 'The art room, Gulmohar Bay School']
  }
});
config.demo.gallery = { show: true, title: 'Sticks and glue', items: [{ photo: 'asset:nysa', caption: 'Nysa, 6, houses mostly' }, { photo: 'asset:joel', caption: 'Joel, 7, not his cat' }] };
config.assets = {
  nysa: { src: '/assets/nyotly-birthday/02-children/girl-painter-c.webp', alt: 'A sample photograph of a girl with a paintbrush' },
  joel: { src: '/assets/nyotly-birthday/02-children/boy-curls-chin-b.webp', alt: 'A sample photograph of a boy with curly hair' }
};
export default config;
