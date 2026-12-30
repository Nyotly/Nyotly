// The look this design had until 2026-12-30T11:20:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Graduation party at home (not the ceremony): a graduate's cardboard model, still flat on the table. The guest pulls it up, the storeys rise one out of the other and the cap lands on the terrace (own.js).
// Artwork: lit pieces made by scripts/art/lit/gatta.py. Demo date: Saturday 10 July 2027 (after the month of Muharram, which many Muslim families keep quiet).
export const config = design({
  id: 'graduation-party-001', name: 'Hats Off', occasion: 'achievements', for: ['graduation-party'], titleSuffix: 'Graduation party invitation',
  words: { name: 'Graduate’s name', sub: 'Line below (e.g. degree, or a proud line)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Pull the model up', style: 'Playful', palette: 'festive',
    summary: 'A graduation party at home: a cardboard model lies flat on the table. Your guest pulls it up, the storeys rise one out of the other, and the graduation cap lands on the terrace.',
    features: ['A model that rises floor by floor', 'A house with lights to switch on', 'A blueprint that unfolds', 'Days cut out of card', 'Samosas, paper caps and biryani', 'Photos under masking tape', 'Dividers that walk the way', 'Studio tools for your notes', 'A nameplate cut for each guest', 'Caps to throw together'] },
  fonts: ['Dela Gothic One', 'Work Sans:wght@400;500;600;700'],
  palette: { coral: '#DD4A35', navy: '#1B2A52', butter: '#FFC857', cream: '#FFF6EA', mint: '#7CC6B8' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T06:22:00Z',
  opening: { kicker: 'Five years, one model', sayKick: 'Caps off for', prompt: 'Pull it up', label: 'Invitation: a graduation party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Days until we party', events: 'The evening', venue: 'The party house', info: 'Read this, no exam', rsvp: 'Are you in?' },
  demo: {
    cover: { partnerA: 'Zoya Contractor', subtitle: 'B.Arch, five years and 212 models later', heading: 'Graduation party', message: 'The scroll is framed, the glue is off her fingers and the terrace is ready.', date: '2027-07-10', time: '18:30', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: '', greeting: 'Dear friends, cousins and neighbours', hosts: 'Rukhsana & Imran Contractor', request: 'are throwing a party at home for our graduate', message: 'You heard about every deadline. Some of you even cut cardboard at two in the morning. Come and celebrate the architect who finished.' },
    events: [['Samosas and nimbu soda', '18:30', '19:30', 'Sign the big blueprint by the door.'], ['The terrace cap toss', '19:30', '20:00', 'We throw together at sunset. Paper caps for everyone.', 'Something coral or navy'], ['Dinner and dancing', '20:00', '22:30', 'Biryani, a vegetarian table, kulfi and her college playlist.']],
    venue: ['Contractor home', 'Navrangpura, Ahmedabad, Gujarat', 'Third floor and terrace'],
    info: [['camera', 'Bring a photo', 'One of you with Zoya, for the polaroid wall.'], ['gift', 'Gifts', 'A book you loved is perfect.'], ['weather', 'If it rains', 'We dance in the living room.'], ['food', 'Food', 'Two separate tables, vegetarian and non-vegetarian.']],
    rsvp: 'Tell us how many paper caps to fold.', deadline: '2027-07-04', closing: ['Caps up at sunset', 'Thank you for cheering all the way.', 'Zoya, Ammi and Abbu']
  }
});
config.demo.gallery = { show: true, title: 'The jury', items: [{ photo: 'asset:rukhsana', caption: 'Rukhsana, who found the glue at midnight' }, { photo: 'asset:imran', caption: 'Imran, who paid for the cardboard' }] };
config.assets = {
  rukhsana: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' },
  imran: { src: '/assets/nyotly-birthday/04-adults/man-maroon-suit-b.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
