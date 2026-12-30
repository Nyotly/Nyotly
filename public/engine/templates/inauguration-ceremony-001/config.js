import { design } from '../../kit.js';
// Inauguration: a red velvet curtain on a marble wall and a gold cord. The guest draws the cord, the curtain parts and the name is there, cut in the stone (own.js). Library, trust and people are invented.
// Artwork: lit curtain, marble and lamp made by scripts/art/lit/sabha.py. Demo date: Monday, 15 November 2027.
export const config = design({
  id: 'inauguration-ceremony-001', name: 'Five Wicks', occasion: 'corporate', for: ['inauguration-ceremony'], titleSuffix: 'Inauguration ceremony invitation',
  words: { name: 'Institution or building name', sub: 'Line below (e.g. what is opening)', date: 'Inauguration date', time: 'Lamp lighting time' },
  card: { opens: 'Draw the gold cord', style: 'Luxury', palette: 'light',
    summary: 'An inauguration ceremony invitation: a red velvet curtain on a marble wall. Your guest draws the gold cord, the curtain parts, and the name of the new building is there, cut in the stone.',
    features: ['A curtain your guest draws', 'Five wicks to light, one at a time', 'Your words cut into marble', 'Days carved in a building stone', 'Coffee, the lamp, a microphone and lunch', 'Portraits as book covers', 'A white car to the main steps', 'Brass plates for your notes', 'The guest’s name in the visitors’ book', 'A shelf that fills with books'] },
  fonts: ['Cinzel:wght@500;600', 'Alegreya Sans:wght@400;500;700'],
  palette: { marble: '#FBF9F7', maroon: '#7A1730', brass: '#C08A2A', vein: '#CFC7C0', ink: '#2E1218' },
  coverWide: 'wide.svg',
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'With the blessings of the city', sayKick: 'You are invited to the opening of', prompt: 'Draw the cord down', label: 'Invitation to an inauguration ceremony' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The lamp is lit in', events: 'Order of the ceremony', venue: 'The new building', info: 'For our guests', rsvp: 'Will you honour us?', closing: 'With our regards' },
  demo: {
    cover: { partnerA: 'Shantivan Library', subtitle: 'The new reading hall opens its doors', heading: 'Inauguration ceremony', message: 'Forty thousand books, a children’s room and a quiet garden. Please be with us when the lamp is lit.', date: '2027-11-15', time: '10:30', city: 'Mysuru, Karnataka' },
    invite: { greeting: 'Respected Sir / Madam', hosts: 'The Trustees, Shantivan Library Trust (demo)', request: 'request the honour of your presence at the inauguration of', message: 'Prof. Sharada Hegde, who gave the library its first thousand books, has kindly agreed to light the lamp.' },
    events: [['Arrival & welcome', '10:00', '10:30', 'Coffee in the garden. Please be seated by 10:25.'], ['Lighting of the lamp', '10:30', '10:45', 'Prof. Sharada Hegde lights the lamp and opens the reading hall.'], ['Short addresses', '10:45', '11:30', 'The chief guest, the architect and two young readers.'], ['Walk through & lunch', '11:30', '13:30', 'Librarians will show you around. Lunch is served on the lawn.']],
    venue: ['Shantivan Library (demo)', 'Saraswathipuram, Mysuru, Karnataka', 'Main steps, east side (demo)'],
    info: [['clock', 'Seating', 'Kindly take your seat five minutes before the lamp is lit.'], ['accessible', 'Access', 'A ramp and wheelchairs are at the north door.'], ['parking', 'Parking', 'Guest parking is on the school ground next door.'], ['gift', 'No bouquets', 'A book for the children’s room would make us happier.']],
    rsvp: 'Please tell us if you can come, so we may reserve your seat.', deadline: '2027-11-08', closing: ['With our regards', 'Your presence will mean a great deal to everyone who built this place.', 'The Trustees']
  }
});
config.demo.gallery = { show: true, title: 'With thanks to', items: [{ photo: 'asset:trustee', caption: 'The trustee, who gave the first book' }, { photo: 'asset:librarian', caption: 'The librarian, who read them all' }] };
config.assets = {
  trustee: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man with folded arms' },
  librarian: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman in a saree' }
};
export default config;
