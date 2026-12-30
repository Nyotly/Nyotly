import { design } from '../../kit.js';
// Surprise party: three friends in party hats behind a mustard sofa. The guest pushes each one under, the light goes off, a key turns, and everybody jumps (own.js). Deliberately not a birthday,
// so it suits a homecoming, a new job or a farewell. Artwork: lit pieces made by scripts/art/lit/surprise.py and surprise2.py. No fixed date in the year. Demo: Saturday, 3 April 2027.
export const config = design({
  id: 'surprise-party-001', name: 'Operation Welcome Home', occasion: 'parties', for: ['surprise-party'], titleSuffix: 'Surprise party invitation',
  words: { name: 'Who is the surprise for?', sub: 'Line below the name (e.g. lands at five and knows nothing)', date: 'Party date', time: 'Be in place by' },
  card: { opens: 'Hide everybody behind the sofa', style: 'Playful', palette: 'festive',
    summary: 'A surprise party invitation: three friends in party hats who will not stay down. Your guest pushes them behind the sofa one by one, the light goes off, a key turns, and then everybody jumps.',
    features: ['Friends to push behind a sofa', 'A doorbell with the wrong people', 'Letter with the secrets inked out', 'Days on a combination lock', 'A walkie-talkie for every step of the plan', 'Photos in disguise', 'A present that tiptoes to the house', 'Potted plants with eyes', 'A pass with the guest’s name', 'A light switch, and who is there in the dark'] },
  fonts: ['Rammetto One', 'IBM Plex Sans:wght@400;500;600;700'],
  palette: { manila: '#F2DDB0', red: '#C2272D', teal: '#0F6466', deep: '#0B4A4C', yolk: '#FFD069' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T05:04:00Z',
  opening: { kicker: 'Quick, hide', sayKick: 'Not a word to', prompt: 'Push them down', label: 'Invitation: a surprise party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Stay quiet for', events: 'The secret plan', venue: 'The meeting point', info: 'Rules of the operation', rsvp: 'Are you in?' },
  demo: {
    cover: { partnerA: 'Leena', subtitle: 'lands at five and knows nothing', heading: 'A surprise party for', message: 'Three years in Toronto, and she thinks only Basil is meeting her. We have other plans.', date: '2027-04-03', time: '18:30', city: 'Panampilly Nagar, Kochi' },
    invite: { greeting: 'Dear accomplice', hosts: 'Basil & Reema Kurian (demo)', request: 'need your help, and your silence, to welcome home', message: 'Her flight, her route and her spare key are all taken care of. We only need the people she has missed.' },
    events: [['Everyone in place', '18:30', '19:15', 'Use the back gate. Leave your shoes in the store room, not at the front door.'], ['She turns the key', '19:30', '', 'Basil will say he left the lights off. Wait for the second click of the lock.', 'Something she will recognise you in'], ['Dinner and three years of news', '20:00', '23:00', 'Appam and stew, meen pollichathu, a vegetarian table, and the cake we hid next door.']],
    venue: ['Kurian house, 14 Canal Lane (demo)', 'Panampilly Nagar, Kochi, Kerala', 'Back gate opens from the park side'],
    info: [['parking', 'Hide your car', 'Park beside the playground. She knows every car we own.'], ['camera', 'No posts', 'Please share nothing until she has walked in.'], ['clock', 'Running late?', 'After 7:15, wait at the tea shop until we call.'], ['contact', 'Cover story', 'If she asks, Saturday is just a quiet dinner at home.']],
    rsvp: 'Reply here only. The family group is not safe, she still reads it.', deadline: '2027-03-28', closing: ['Not a word to Leena', 'If she calls you this week, you have not seen this page.', 'Basil & Reema']
  }
});
config.demo.gallery = { show: true, title: 'Nobody will know them', items: [{ photo: 'asset:reema', caption: 'Reema, who can keep a secret' }, { photo: 'asset:basil', caption: 'Basil, who cannot' }] };
config.assets = {
  reema: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  basil: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
