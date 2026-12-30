import { design } from '../../kit.js';
// Company Annual Day: a stage wall sewn all over with sequins. The guest strokes them the other way and violet turns to teal, lilac and light (own.js). The company is invented.
// Artwork: lit rosettes and confetti cannon made by scripts/art/lit/mela.py. No fixed date in the year; sample date Friday, 26 November 2027.
export const config = design({
  id: 'annual-function-001', name: 'The Wall Turns', occasion: 'corporate', for: ['annual-function'], titleSuffix: 'Annual Day invitation',
  words: { name: 'Event or company name', sub: 'Line below (e.g. company name)', date: 'Annual Day date', time: 'Doors open at' },
  card: { opens: 'Stroke the sequin wall', style: 'Modern', palette: 'dark',
    summary: 'A company Annual Day invitation: a stage wall sewn all over with sequins. Your guest strokes them the other way, and deep violet turns to teal, lilac and light.',
    features: ['A sequin wall to stroke', 'A big dotted screen that changes its picture', 'Your words on the only slide of the evening', 'Days on a sequin cushion', 'A photo board, a trophy, dancing chairs and dinner', 'Photos that appear dot by dot', 'The office shuttle past the towers', 'Rosettes for your notes', 'The guest’s name in the end credits', 'Two confetti cannons'] },
  fonts: ['Unbounded:wght@500;600;700', 'Be Vietnam Pro:wght@400;600;700'],
  palette: { night: '#160A33', violet: '#6A34D9', lilac: '#CDB4FF', teal: '#0FB3A3', mint: '#B4F5E8' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Go on, touch it', sayKick: 'You are invited to', prompt: 'Stroke the wall', label: 'Invitation: company Annual Day' },
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Doors open in', events: 'On stage', venue: 'The hall', info: 'Before you come', rsvp: 'Keep a seat for me', closing: 'See you in the front rows' },
  demo: {
    cover: { partnerA: 'Annual Day 2027', subtitle: 'Meruvane Systems', heading: 'For our teams and their families', message: 'One evening for the year we built together. Awards, music from our own people, and a long dinner.', date: '2027-11-26', time: '17:30', city: 'Hyderabad, Telangana' },
    invite: { greeting: 'Dear colleagues', hosts: 'The People Team, Meruvane Systems', request: 'invites you and your family to', message: 'Work stops at three on Friday. Come early, find your team’s row and cheer for the people you sit next to every day.' },
    events: [['Tea and the photo corner', '17:30', '18:15', 'Collect your seat band and take a team photo before the hall fills.'], ['Awards of the year', '18:15', '19:30', 'Eleven awards, chosen by your colleagues. Service awards for five and ten years.', 'Smart evening wear'], ['Our own show', '19:45', '21:00', 'The office band, a short play by the support team and one dance nobody will explain yet.'], ['Dinner', '21:00', '22:30', 'Hyderabadi and pan-Indian buffet, with a children’s table.']],
    venue: ['The Violet Hall', 'Madhapur, Hyderabad, Telangana', 'Gate 2, ground floor'],
    info: [['kids', 'Family', 'Two guests for each employee. Children are welcome.'], ['transport', 'Shuttles', 'Buses leave the office at 4:30 PM and return at 10:30 PM.'], ['essentials', 'Bring', 'Your employee ID for the seat band.'], ['food', 'Food', 'Vegetarian, Jain and non-vegetarian counters.']],
    rsvp: 'Tell us how many seats you need, so that every family sits together.', deadline: '2027-11-18', closing: ['See you in the front rows', 'Thank you for this year. Come and hear it said aloud.', 'Everyone at Meruvane']
  }
});
config.demo.gallery = { show: true, title: 'Faces you know', items: [{ photo: 'asset:host', caption: 'Kavya from support, hosting again' }, { photo: 'asset:band', caption: 'Arvind from finance, on drums' }] };
config.assets = {
  host: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' },
  band: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man in a navy suit' }
};
export default config;
