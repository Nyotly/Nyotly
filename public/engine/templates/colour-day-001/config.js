import { design } from '../../kit.js';
// Colour day: a white wall and one fat paint roller. The guest rolls it up and down, everything it touches turns yellow and the pale ducks wake up (own.js). The demo is a Yellow Day.
// Artwork: lit pieces made by scripts/art/lit/rang.py. Demo date: Friday 2 July 2027 (a school's own date; the event has no fixed day).
export const config = design({
  id: 'colour-day-001', name: 'Spin a Colour', occasion: 'education', for: ['colour-day'], titleSuffix: 'Colour Day invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. your school’s name)', date: 'Colour Day date', time: 'Start time' },
  card: { opens: 'Paint the wall yellow', style: 'Playful', palette: 'light',
    summary: 'A Colour Day invitation: a white wall and one fat paint roller. Your guest rolls it up and down, everything it touches turns yellow, and the pale ducks on the wall wake up one by one.',
    features: ['A wall to paint', 'Ducks that squeak', 'A letter with sponge prints', 'Days in a sunflower', 'Mango, paint pots and a tiffin', 'Photos in blots of paint', 'The yellow school bus', 'A sock and a banana for your notes', 'A paper crown with your child’s name', 'Paint to mix at the end'] },
  fonts: ['Unbounded:wght@600;800', 'Onest:wght@400;500;600;700'],
  palette: { yellow: '#FFD91F', amber: '#FFAE00', navy: '#1D1B4C', white: '#FFFFFF', blue: '#1F6FEB' }, coverWide: 'wide.svg',
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'This wall is far too white', sayKick: 'You are invited to', prompt: 'Roll it up and down', label: 'Invitation: Colour Day' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Yellow is coming', events: 'A yellow morning', venue: 'Where to come', info: 'What to send', rsvp: 'Is your child coming?' },
  demo: {
    cover: { partnerA: 'Yellow Day', subtitle: 'at Tiny Kites Nursery School', heading: 'Playgroup to Senior KG', message: 'One colour all morning: on our clothes, in our tiffins and all over our fingers.', date: '2027-07-02', time: '09:00', city: 'Ahmedabad, Gujarat' },
    invite: { greeting: 'Dear parents', hosts: 'The teachers of Tiny Kites Nursery (demo)', request: 'invite you and your child to our', message: 'We learn one colour each month. June was red. July is yellow, the colour of mangoes, marigolds and the school bus.' },
    events: [['Find something yellow', '09:00', '09:40', 'Each child brings one yellow thing from home and tells us its name.'], ['Paint and mix', '09:45', '10:45', 'Sponge prints and sunflowers. Then we add a little red and see what happens.'], ['Yellow tiffin picnic', '10:50', '11:30', 'Parents join us on the mats for tiffin, two songs and a photo.']],
    venue: ['Tiny Kites Nursery (demo)', 'Navrangpura, Ahmedabad, Gujarat', 'Blue gate next to the bakery (demo)'],
    info: [['dress', 'Clothes', 'Anything yellow, even a ribbon or socks. It may get painted.'], ['food', 'Tiffin', 'Dhokla, lemon rice, banana or mango. No nuts, please.'], ['gift', 'One yellow thing', 'Bigger than a fist, safe and named. It goes home the same day.'], ['kids', 'Next colour', 'Green Day is on Friday, 6 August.']],
    rsvp: 'One parent for each child, please. The mats fill up fast.', deadline: '2027-06-28', closing: ['See you in yellow', 'If the yellow shirt is in the wash, come anyway. We have paper crowns.', 'The Tiny Kites teachers']
  }
});
config.demo.gallery = { show: true, title: 'Your teachers, in yellow', items: [{ photo: 'asset:hetal', caption: 'Hetal Miss, Junior KG' }, { photo: 'asset:jignesh', caption: 'Jignesh Sir, who drives the bus and sings' }] };
config.assets = {
  hetal: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  jignesh: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
