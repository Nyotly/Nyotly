import { design } from '../../kit.js';
// Freshers' party: a locker door and one sticker still on its backing. The guest peels it off, it slaps onto the door and everybody else's follow (own.js). College and people are invented.
// Artwork: original stickers drawn in own.js; lit vada pav and can made by scripts/art/lit/garari.py, with the owner's painted disco ball and skateboard. Demo date: Saturday, 7 August 2027.
export const config = design({
  id: 'freshers-party-001', name: 'Locker 11', occasion: 'education', for: ['freshers-party'], titleSuffix: 'Freshers’ Party invitation',
  words: { name: 'Party, school or college name', sub: 'Line below (e.g. your college)', date: 'Party date', time: 'Doors open at' },
  card: { opens: 'Peel the sticker', style: 'Playful', palette: 'festive',
    summary: 'A freshers’ party invitation: a sticker waits on its backing in front of a locker. Your guest peels it off, it slaps onto the door, the others follow and the name appears.',
    features: ['A sticker to peel', 'A locker that fills up with every tap', 'An invitation torn from a notebook', 'Days on a cold can', 'Vada pav, open mic and dance floor', 'Photo booth strips', 'A skateboard that finds the hall', 'Denim patches for your rules', 'The guest’s name sprayed on a wall', 'A locker that will not shut'] },
  fonts: ['Bungee', 'Sora:wght@400;500;600;700'],
  palette: { lime: '#C8F53A', violet: '#6D38EE', pink: '#FF4C9F', cyan: '#2FD8EC', orange: '#FF7F1F', ink: '#23094F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'This one is yours', sayKick: 'You are on the list for', prompt: 'Peel the sticker off', label: 'Invitation: Freshers’ Party' },
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The lock opens in', events: 'What is on', venue: 'Find the hall', info: 'House rules', rsvp: 'Are you in?' },
  demo: {
    cover: { partnerA: 'Freshers’ Party ’27', subtitle: 'Seaface Junior College', heading: 'For the new Class 11', message: 'You have survived the first weeks. Come and meet everyone properly.', date: '2027-08-07', time: '16:30', city: 'Mumbai, Maharashtra' },
    invite: { greeting: 'Hello, new people', hosts: 'Class 12, Seaface Junior College (demo)', request: 'invite you to an evening of music, food and new friends at', message: 'Science, Commerce, Arts: one hall, one playlist. You do not need to know anybody. By the end you will know at least ten of us.' },
    events: [['Stickers and hellos', '16:30', '17:15', 'Pick a sticker, find the person wearing the same one, get a free vada pav together.'], ['The open stage', '17:15', '18:30', 'Two bands, one stand-up set and five minutes for any fresher brave enough.', 'One thing in lime or violet'], ['Dance floor', '18:30', '20:00', 'Requests at the desk. Slow songs are banned.']],
    venue: ['Seaface Junior College (demo)', 'Dadar West, Mumbai, Maharashtra', 'Main hall, second gate (demo)'],
    info: [['info', 'College ID', 'Carry it. No card, no entry.'], ['kids', 'Zero ragging', 'Nobody has to do anything. Tell a teacher if it happens.'], ['food', 'Food', 'Vada pav, pani puri, cold coffee. All vegetarian.'], ['transport', 'Going home', 'We end at 8 PM. The station is five minutes away.']],
    rsvp: 'Say yes so we can cut a sticker for you.', deadline: '2027-08-04', closing: ['Your locker is waiting', 'Bring a friend from your new class, or come and find one here.', 'The Class 12 committee']
  }
});
config.demo.gallery = { show: true, title: 'From the booth', items: [{ photo: 'asset:ira', caption: 'Ira, playlist, no slow songs' }, { photo: 'asset:zubin', caption: 'Zubin, five minutes of stand-up, maybe six' }] };
config.assets = {
  ira: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' },
  zubin: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
